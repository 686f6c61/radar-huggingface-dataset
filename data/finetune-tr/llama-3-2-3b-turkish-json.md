# finetune-tr/Llama-3.2-3B-Turkish-JSON

## Resumen

Llama-3.2-3B-Turkish-JSON es un ajuste fino (fine-tuning) del modelo base meta-llama/Llama-3.2-3B-Instruct, desarrollado por finetune-tr, especializado en la extracción de datos estructurados en formato JSON a partir de texto libre en turco. El modelo resuelve un problema concreto: convertir mensajes de WhatsApp, facturas, currículums, contratos, anuncios inmobiliarios y solicitudes de soporte en objetos JSON válidos y conformes a un esquema definido, devolviendo `null` en los campos que no aparecen explícitamente en el texto para minimizar alucinaciones.

El modelo tiene 3.212.749.824 parámetros (aproximadamente 3,2 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 6,4 GB. Está entrenado mediante QLoRA sobre el modelo base de Meta, con una ventana de contexto heredada de Llama 3.2 (no especificada en la información disponible). Su relevancia radica en que demuestra que un ajuste fino pequeño y muy dirigido puede llevar la validez JSON del 0 % al 100 % en un dominio concreto, lo que lo convierte en una alternativa ligera y desplegable en local para pipelines de extracción de información en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, vía Ollama); bnb-4bit en el proceso de entrenamiento |
| Idiomas soportados | Turco (tr) |
| Licencia | llama3.2 (Meta Llama 3.2 Community License) |
| Formato de pesos | safetensors (transformers); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se ajusta mediante QLoRA con rango r=16, lora_alpha=32 y adaptadores aplicados a 7 proyecciones lineales, usando enmascaramiento de pérdida únicamente en las respuestas (response-only loss masking). El entrenamiento se realizó sobre unsloth/Llama-3.2-3B-Instruct-bnb-4bit como base cuantizada en 4 bits.

El conjunto de datos consta de 2.400 filas de entrenamiento, 200 de validación y 80 de test no vistas pertenecientes a TR-JSON-Bench v1.0, cubriendo 8 dominios de documentos y negocios turcos. Aproximadamente el 38 % de los ejemplos contienen campos ausentes con valor `null`, lo que entrena al modelo para no inventar información. El prompt de sistema recomendado instruye al modelo a devolver únicamente un objeto JSON válido, sin markdown ni explicaciones, y a usar `null` para los campos no presentes en el texto.

## Capacidades

- Extracción de JSON estructurado a partir de texto libre en turco, con conformidad estricta a un esquema solicitado.
- Dominios cubiertos: mensajes de pedido y envío de WhatsApp/Instagram, facturas y recibos de gasto, triaje de quejas y soporte al cliente, anuncios inmobiliarios, currículums, solicitudes de reunión, fichas de producto y resúmenes de contratos.
- Prevención de alucinaciones mediante devolución de `null` en campos no presentes en el texto fuente.
- Generación de texto conversacional (heredada del modelo base Instruct).
- Soporte de plantilla de chat (`apply_chat_template`) con roles system/user.
- Capacidad multilingüe limitada al turco en la tarea objetivo; el modelo base soporta más idiomas, pero el ajuste está orientado exclusivamente a turco.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Extracción de pedidos desde mensajes de WhatsApp o Instagram: el modelo convierte mensajes informales de clientes en JSON con campos como `musteri_adi`, `telefon`, `sehir`, `urun`, `adet`, `toplam_tutar`, `odeme_tipi` y `acil`, listo para insertar en un sistema de gestión de pedidos.
- Procesamiento de facturas y recibos de gasto: extrae `satici`, `vkn`, `fatura_no`, `tarih`, `kdv_orani`, `ara_toplam` y `genel_toplam` para alimentar un ERP o un sistema contable.
- Triaje automático de soporte al cliente: clasifica quejas en `categoria`, `duygu`, `oncelik`, `siparis_no`, `iade_talebi` y `ozet`, permitiendo enrutar tickets sin intervención humana.
- Enriquecimiento de anuncios inmobiliarios: transforma descripciones libres en fichas estructuradas para portales o bases de datos.
- Parsing de currículums y candidatos: extrae datos de CV en texto libre para ATS (sistemas de seguimiento de candidatos).
- Resumen estructurado de contratos y solicitudes de reunión: genera resúmenes JSON con campos clave para revisiones legales o de agenda.
- Despliegue local en entornos con requisitos de privacidad: al ser un modelo de 3B con versión GGUF Q4_K_M, puede ejecutarse en portátiles o servidores modestos sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre TR-JSON-Bench v1.0 (80 ejemplos de test):

| Metrica (TR-JSON-Bench v1.0, 80 test) | Base | Fine-Tuned v1 | Diferencia |
|---|---:|---:|---:|
| Puntuacion general | 60,4 % | 97,9 % | +37,5 |
| Validez JSON pura | 0,0 % | 100,0 % | +100,0 |
| Conformidad completa con el esquema | 72,5 % | 100,0 % | +27,5 |
| Precision de campos | 64,8 % | 94,7 % | +29,9 |
| Acierto en campos ausentes (`null`) | 98,9 % | 100,0 % | +1,1 |

Desglose por dominio (10 ejemplos por dominio):

| Dominio | Base | Fine-Tuned | Diferencia |
|---|---:|---:|---:|
| `emlak_ilani` | 67,6 % | 98,2 % | +30,6 |
| `fatura_gider` | 62,2 % | 99,1 % | +36,9 |
| `musteri_destek` | 28,0 % | 86,0 % | +58,0 |
| `ozgecmis_cv` | 45,1 % | 100,0 % | +54,9 |
| `sozlesme_ozeti` | 67,4 % | 100,0 % | +32,6 |
| `toplanti_talebi` | 73,1 % | 100,0 % | +26,9 |
| `urun_ozelligi` | 68,0 % | 100,0 % | +32,0 |
| `whatsapp_siparis` | 71,3 % | 99,6 % | +28,3 |

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en fp16 (3,2B parámetros); alrededor de 2-2,5 GB en cuantización Q4_K_M.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). Para Q4_K_M basta con GPUs de 4 GB o incluso CPU con suficiente RAM.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior en fp16, y en GPUs de 4-6 GB con cuantización Q4_K_M.
- Opciones de despliegue: Ollama (vía `hf.co/finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF:Q4_K_M`), transformers con `AutoModelForCausalLM`, vLLM y TGI (el modelo está etiquetado como `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Turkish-JSON | 3,2B | no disponible | Extraccion JSON en turco | llama3.2 | Hugging Face (safetensors + GGUF) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | no disponible | Instrucciones generales | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1B | no disponible | Instrucciones generales multilingues | Apache 2.0 | Hugging Face |
| Gemma-2-2B-it | 2,6B | no disponible | Instrucciones generales | Gemma Terms | Hugging Face |

El modelo ajustado supera claramente al base en la tarea de extracción JSON en turco (97,9 % frente a 60,4 % en TR-JSON-Bench v1.0), mientras que los modelos generalistas comparables no están especializados en JSON turco y no ofrecen garantías de conformidad de esquema.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado solo con datos turcos, su comportamiento fuera de ese idioma no está garantizado.
- Riesgo de alucinación: mitigado mediante entrenamiento con `null` (38 % de ejemplos con campos ausentes), pero no eliminado; el modelo puede inventar valores en esquemas muy alejados de los dominios de entrenamiento.
- Limitaciones de contexto o idioma: el ajuste está orientado exclusivamente al turco; no se especifica la longitud de contexto soportada.
- Restricciones de licencia: la licencia llama3.2 (Meta Llama 3.2 Community License) impone condiciones de uso comercial, atribución ("Built with Llama") y restricciones para empresas con más de 700 millones de usuarios mensuales.
- Caveats para producción: el autor indica que el modelo es sólido en esquemas JSON planos, facturas/pedidos, conversaciones de cliente contradictorias y "Plaza Türkçesi", pero que las listas de productos anidadas complejas y los términos OCR reales de e-Arşiv (GİB) requerirían una versión v2 para alcanzar nivel de extractor empresarial.
- El conjunto de test es pequeño (80 ejemplos), por lo que las métricas pueden no generalizar a dominios fuera de los 8 cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetune-tr/Llama-3.2-3B-Turkish-JSON
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Versión GGUF (referenciada en la model card): https://huggingface.co/finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF
- Sitio del autor: https://finetune.tr
- Repositorio de herramientas de entrenamiento: https://github.com/fuatsinecek/finetune-fit
