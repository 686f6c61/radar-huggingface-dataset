# Fuats55/Llama-3.2-3B-TR-JSON-v1

## Resumen

Llama-3.2-3B-TR-JSON-v1 es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct orientado a la extracción de datos estructurados en turco: a partir de texto libre (mensajes de WhatsApp o Instagram, facturas, currículums, anuncios inmobiliarios, resúmenes de contratos) genera objetos JSON válidos y fieles a un esquema definido. Lo desarrolla Fuats55 mediante la plataforma finetune.tr y la herramienta finetune-fit, con un total de 3.212.749.824 parámetros en pesos safetensors y un repositorio de 6,4 GB.

El modelo resuelve un problema concreto de producción: los LLM generalistas de 3B suelen devolver JSON inválido, añadir texto explicativo o inventar campos ausentes. Este ajuste se entrena específicamente para emitir un único objeto JSON sin markdown, respetar el esquema solicitado y devolver `null` cuando un campo no aparece en el texto fuente, lo que lo hace útil como extractor ligero desplegable en local.

Es relevante porque demuestra que un modelo de 3B con QLoRA puede alcanzar un 100 % de validez JSON y de ajuste exacto al esquema en un benchmark propio de 80 casos, con una mejora de 37,5 puntos sobre el modelo base. La contrapartida es que se trata de un ajuste muy especializado, con un dataset pequeño (2.400 filas de entrenamiento) y un benchmark autoevaluado, no validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino QLoRA sobre el modelo base |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; version GGUF Q4_K_M publicada por el autor |
| Idiomas soportados | Turco (objetivo del ajuste); el metadato del Hub declara `en`, mientras que la model card declara `tr` |
| Licencia | llama3.2 (Meta Llama 3.2 Community License) |
| Formato de pesos | safetensors (transformers); GGUF disponible en el repositorio del autor |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` (en concreto de la variante cuantizada `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`) y se ajusta con QLoRA: rango `r=16`, `lora_alpha=32`, adaptadores en 7 proyecciones lineales y enmascaramiento de pérdida solo sobre la respuesta (response-only loss masking), de modo que el entrenamiento se concentra en generar el JSON y no en reproducir el prompt.

El dataset consta de 2.400 filas de entrenamiento, 200 de validación y 80 de test no vistas, repartidas en 8 dominios de documentos y negocios en turco (anuncio inmobiliario, factura o gasto, soporte al cliente, currículum, resumen de contrato, solicitud de reunión, ficha de producto y pedido por WhatsApp). Aproximadamente el 38 % de los ejemplos contienen campos ausentes para enseñar al modelo a emitir `null` en lugar de inventar valores. No se indica en la información disponible el número total de tokens de entrenamiento, la composición detallada del corpus ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de JSON válido y conforme a un esquema indicado en el prompt, sin markdown ni texto explicativo adicional.
- Extracción de entidades y campos desde texto libre en turco: nombres, teléfonos, ciudades, productos, cantidades, importes, fechas, números de factura, VKN, tipos de pago, prioridad, sentimiento, etc.
- Manejo explícito de campos ausentes mediante `null`, con instrucción de sistema que prohíbe estimar o inventar.
- Procesamiento de conversaciones de cliente con contradicciones o lenguaje coloquial ("Plaza Türkçesi", según el autor).
- Dominios cubiertos por el ajuste: pedidos por WhatsApp/Instagram, facturas y recibos de gasto, triaje de quejas y soporte, anuncios inmobiliarios, CV, resúmenes de contrato, solicitudes de reunión y fichas de producto.
- Uso conversacional mediante plantilla de chat (`apply_chat_template`), compatible con `text-generation-inference` y `endpoints_compatible`.
- No consta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Extracción de pedidos desde mensajes de WhatsApp o Instagram: el modelo recibe el texto del cliente y un esquema con `musteri_adi`, `telefon`, `sehir`, `urun`, `adet`, `toplam_tutar`, `odeme_tipi`, `acil` y `not`, y devuelve un JSON listo para insertar en el sistema de gestión de pedidos; el entrenamiento específico en ese dominio y el 99,6 % de acierto en `whatsapp_siparis` lo hacen adecuado para ese flujo.
- Digitalización de facturas y recibos de gasto: a partir de texto OCR se piden campos como `satici`, `vkn`, `fatura_no`, `tarih`, `kdv_orani`, `ara_toplam` y `genel_toplam`; el 99,1 % en `fatura_gider` respalda su uso en contabilidad, aunque el propio autor advierte que los términos reales de e-Arşiv del GİB (por ejemplo "Mal Hizmet Toplamı") requerirían una v2.
- Triaje automático de soporte al cliente: clasificación de quejas en `kategori`, `duygu`, `oncelik`, `siparis_no`, `iade_talebi` y `ozet` para enrutar tickets; es el dominio con mayor mejora respecto al base (+58 puntos), aunque su puntuación absoluta (86 %) es la más baja de los ocho dominios.
- Enriquecimiento de anuncios inmobiliarios y fichas de producto: conversión de descripciones libres en registros estructurados (`emlak_ilani` 98,2 %, `urun_ozelligi` 100 %) para catálogos o buscadores.
- Parsing de currículums y solicitudes de reunión: extracción de datos de candidatos y de peticiones de agenda (`ozgecmis_cv` y `toplanti_talebi`, ambos 100 % en el benchmark propio) en pipelines de RR. HH.
- Resumen estructurado de contratos: obtención de campos clave en JSON (`sozlesme_ozeti` 100 %) para revisiones preliminares o indexación documental.
- Despliegue en local o en el borde con Ollama y GGUF Q4_K_M: al ser un modelo de 3B, cabe en equipos de consumo y permite extracción de datos sin enviar textos de clientes a la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor en `TR-JSON-Bench v1.0` (80 casos de test, 10 por dominio):

| Metrica (TR-JSON-Bench v1.0, 80 test) | Base | Fine-Tuned v1 | Diferencia |
|---|---:|---:|---:|
| Puntuacion general | 60,4 % | 97,9 % | +37,5 |
| Validez de JSON puro | 0,0 % | 100,0 % | +100,0 |
| Ajuste exacto al esquema | 72,5 % | 100,0 % | +27,5 |
| Precision de campos | 64,8 % | 94,7 % | +29,9 |
| Acierto en campos ausentes (`null`) | 98,9 % | 100,0 % | +1,1 |

| Dominio (10 test por dominio) | Base | Fine-Tuned v1 | Diferencia |
|---|---:|---:|---:|
| `emlak_ilani` | 67,6 % | 98,2 % | +30,6 |
| `fatura_gider` | 62,2 % | 99,1 % | +36,9 |
| `musteri_destek` | 28,0 % | 86,0 % | +58,0 |
| `ozgecmis_cv` | 45,1 % | 100,0 % | +54,9 |
| `sozlesme_ozeti` | 67,4 % | 100,0 % | +32,6 |
| `toplanti_talebi` | 73,1 % | 100,0 % | +26,9 |
| `urun_ozelligi` | 68,0 % | 100,0 % | +32,0 |
| `whatsapp_siparis` | 71,3 % | 99,6 % | +28,3 |

No hay resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras proceden de un benchmark propio y autoevaluado, con 80 casos.

## Requisitos de hardware

- Inferencia en fp16/bf16: aproximadamente 6,4 GB de pesos, por lo que se necesita del orden de 7-8 GB de VRAM incluyendo caché KV y overhead; el repositorio ocupa 6,4 GB.
- Inferencia cuantizada GGUF Q4_K_M (versión publicada por el autor): alrededor de 2-2,5 GB de pesos, apta para GPUs de consumo con 4-6 GB de VRAM.
- GPUs recomendadas: A100, H100 o L40S para servicio de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para cargas moderadas en fp16; RTX 3060 12 GB o GPUs de 6-8 GB para la versión Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en fp16 y en tarjetas de 4-6 GB con GGUF Q4_K_M.
- Opciones de despliegue: `transformers` con `device_map="auto"`, Ollama (`ollama run hf.co/finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF:Q4_K_M`), llama.cpp mediante GGUF, y `text-generation-inference` (el modelo está marcado como `endpoints_compatible`). No consta soporte específico verificado para vLLM en la información disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-TR-JSON-v1 | 3,2 B | No disponible (heredado del base) | Extraccion JSON en turco | llama3.2 | Hugging Face, GGUF |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | No disponible en la informacion | Instrucciones generales multilingues | llama3.2 | Hugging Face |
| Otros ajustes de extraccion JSON en turco | No disponible | No disponible | Extraccion estructurada | No disponible | No disponible |

Frente al modelo base, la diferencia medida es clara: la validez de JSON puro pasa del 0 % al 100 % y el ajuste exacto al esquema del 72,5 % al 100 % en el benchmark del autor. No se dispone de comparaciones con otros modelos de la misma categoría (por ejemplo, ajustes JSON en turco o modelos de extracción de 3B) en la información proporcionada.

## Limitaciones y advertencias

- El benchmark es propio, autoevaluado y de tamaño reducido (80 casos de test, 10 por dominio); las cifras de 100 % en varios dominios no están validadas de forma independiente.
- El dataset de entrenamiento es pequeño (2.400 filas) y cubre 8 dominios concretos; el rendimiento fuera de esos esquemas y dominios no está medido.
- El propio autor reconoce debilidades en listas anidadas de múltiples productos y en terminología real de facturación electrónica turca (e-Arşiv del GİB), lo que limita su uso como extractor empresarial sin trabajo adicional.
- `musteri_destek` es el dominio más flojo (86 %), por lo que el triaje de tickets requiere revisión humana o ejemplos adicionales.
- Riesgo de alucinación reducido por diseño (entrenamiento con ~38 % de campos ausentes y devolución de `null`), pero no eliminado: el 94,7 % de precisión de campos implica errores residuales en valores extraídos.
- Inconsistencia de metadatos: el Hub declara idioma `en` y la model card declara `tr`; el modelo está ajustado para turco y no se ha evaluado su comportamiento en otros idiomas.
- Licencia Meta Llama 3.2 Community License: el uso comercial está permitido con condiciones (incluida la cláusula de "Built with Llama" y el cumplimiento de la política de uso aceptable de Meta); conviene revisar los términos antes de desplegarlo en producción.
- El modelo se distribuye con 112 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni soporte comunitario.
- No hay información sobre el contexto máximo efectivo tras el ajuste ni sobre el impacto del QLoRA en capacidades generales distintas de la extracción JSON.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fuats55/Llama-3.2-3B-TR-JSON-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 4-bit usada para el ajuste: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Plataforma de ajuste finetune.tr: https://finetune.tr
- Repositorio de la herramienta finetune-fit: https://github.com/fuatsinecek/finetune-fit
- Versión GGUF (referenciada en la model card): https://huggingface.co/finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF
