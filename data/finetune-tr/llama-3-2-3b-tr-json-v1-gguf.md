# finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF

## Resumen

Llama-3.2-3B-TR-JSON-v1 es un ajuste fino mediante QLoRA del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por finetune-tr (finetune.tr) y especializado en extracción de datos estructurados en turco: convierte texto libre en turco (mensajes de WhatsApp, facturas, currículums, anuncios inmobiliarios, resúmenes de contratos, etc.) en objetos JSON válidos que respetan un esquema predefinido. El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 de 3B parámetros y se distribuye en formato GGUF, lo que permite ejecutarlo localmente con Ollama o llama.cpp en hardware de consumo.

Su relevancia radica en que aborda un problema práctico muy habitual en producción: los modelos base de 3B parámetros rara vez generan JSON estrictamente válido ni respetan esquemas de forma fiable, y además tienden a inventar campos ausentes. Este ajuste fino eleva la validez JSON del 0 % al 100 % y la conformidad completa con el esquema del 72,5 % al 100 % en el benchmark propio TR-JSON-Bench v1.0, con una tasa de acierto del 100 % al devolver `null` en campos no presentes en el texto. Es un modelo pequeño, de nicho lingüístico (turco) y de tarea muy acotada, pero bien documentado y con métricas reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino QLoRA sobre Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.888 (~3,2 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2, no confirmada) |
| Tipos de cuantizacion | GGUF (variantes publicadas en el repo, p. ej. Q4_K_M); el modelo base se entrenó en bnb-4bit |
| Idiomas soportados | Turco (tr) como idioma principal; el modelo base soporta mas idiomas, pero el ajuste esta orientado a turco |
| Licencia | llama3.2 (Meta Llama 3.2 Community License) |
| Formato de pesos | GGUF (repo principal); el modelo base original en safetensors no se distribuye en este repo |
| Tamano del repositorio | 5,4 GB |
| Libreria | transformers (compatible con Ollama y endpoints) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3,2 B parámetros con atención causal estándar. Sobre esa base se aplicó un ajuste fino QLoRA con rango r=16, lora_alpha=32, adaptadores en las 7 proyecciones lineales y enmascarado de pérdida limitado a las respuestas (response-only loss masking), lo que evita que el modelo aprenda a reproducir los prompts y concentra el aprendizaje en la generación del JSON.

El conjunto de datos de entrenamiento consta de 2.400 ejemplos de entrenamiento, 200 de validación y 80 de test no vistos dentro del benchmark propio TR-JSON-Bench v1.0, cubriendo 8 dominios documentales en turco (mensajes de pedido de WhatsApp, facturas y gastos, triaje de soporte al cliente, anuncios inmobiliarios, CV, resúmenes de contratos, solicitudes de reunión y fichas de producto). Aproximadamente el 38 % de los ejemplos incluyen campos ausentes para entrenar explícitamente el comportamiento `null` y penalizar la invención de datos. No se indica si hubo fases de RLHF o DPO adicionales; el ajuste descrito es exclusivamente supervisado con QLoRA. La innovación técnica destacable no es arquitectónica, sino de datos y objetivo: el enmascarado de pérdida sobre respuestas y la proporción controlada de campos ausentes para conseguir un comportamiento de extracción conservador (devolver `null` en lugar de alucinar).

## Capacidades

- Generación de texto en turco orientada a extracción de información estructurada.
- Producción de JSON estrictamente válido y conforme a un esquema proporcionado en el prompt (100 % de validez JSON en el benchmark propio).
- Extracción de campos concretos en 8 dominios: pedidos de WhatsApp/Instagram, facturas y recibos de gasto, triaje de quejas de clientes, anuncios inmobiliarios, resúmenes de CV, solicitudes de reunión, fichas de producto y resúmenes de contratos.
- Comportamiento de no alucinación: devuelve `null` en los campos que no aparecen explícitamente en el texto (100 % de acierto en el benchmark).
- Capacidad de manejar conversaciones de cliente contradictorias y registro formal ("Plaza Türkçesi") según la model card.
- Soporte de chat mediante plantilla de chat (conversacional, roles system/user/assistant).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Extracción de pedidos desde mensajes de WhatsApp o Instagram: el modelo recibe el texto libre del cliente y devuelve un JSON con `musteri_adi`, `telefono`, `sehir`, `urun`, `adet`, `toplam_tutar`, `odeme_tipi`, `acil` y `not`, listo para alimentar un ERP o un sistema de gestión de pedidos sin intervención manual.
- Automatización de contabilidad y gastos: a partir de la descripción textual de una factura o recibo se extraen `satici`, `vkn`, `fatura_no`, `tarih`, `kdv_orani`, `ara_toplam` y `genel_toplam`, lo que permite conciliar gastos de forma semiautomática en un flujo de back office.
- Triaje de soporte al cliente: clasificación automática de quejas en `categoria`, `duygu`, `oncelik`, `siparis_no`, `iade_talebi` y `ozet`, enrutando cada ticket al equipo adecuado y priorizando los urgentes.
- Enriquecimiento de anuncios inmobiliarios: normalización de descripciones libres de portales inmobiliarios a campos estructurados (precio, superficie, habitaciones, ubicación), facilitando la indexación y la comparación entre anuncios.
- Procesamiento de currículums: extracción de datos de candidatos desde CV en texto plano a un JSON con formación, experiencia y habilidades, útil para integrar en un ATS.
- Resumen estructurado de contratos y solicitudes de reunión: conversión de documentos o correos en resúmenes JSON con las cláusulas o datos clave, acelerando la revisión documental.
- Fichas de producto desde descripciones: generación de JSON con atributos de producto a partir de texto libre de catálogo, para poblar bases de datos de e-commerce.
- Ejecución local en entornos con requisitos de privacidad: al ser un modelo de 3B en GGUF, puede desplegarse en una máquina de oficina sin enviar datos de clientes a la nube, algo relevante para datos personales y facturación.

## Benchmarks y rendimiento

Resultados publicados por el autor en TR-JSON-Bench v1.0 (80 ejemplos de test no vistos):

| Metrica (TR-JSON-Bench v1.0, 80 test) | Base (Llama-3.2-3B-Instruct) | Fine-tuned (v1) | Diferencia |
|---|---:|---:|---:|
| Puntuacion general | 60,4 % | 97,9 % | +37,5 |
| Validez JSON estricta | 0,0 % | 100,0 % | +100,0 |
| Conformidad completa con el esquema | 72,5 % | 100,0 % | +27,5 |
| Precision por campo | 64,8 % | 94,7 % | +29,9 |
| Acierto en campos ausentes (`null`) | 98,9 % | 100,0 % | +1,1 |

Desglose por dominio (10 ejemplos por dominio):

| Dominio | Base | Fine-tuned | Diferencia |
|---|---:|---:|---:|
| `emlak_ilani` (anuncio inmobiliario) | 67,6 % | 98,2 % | +30,6 |
| `fatura_gider` (factura/gasto) | 62,2 % | 99,1 % | +36,9 |
| `musteri_destek` (soporte al cliente) | 28,0 % | 86,0 % | +58,0 |
| `ozgecmis_cv` (curriculum) | 45,1 % | 100,0 % | +54,9 |
| `sozlesme_ozeti` (resumen de contrato) | 67,4 % | 100,0 % | +32,6 |
| `toplanti_talebi` (solicitud de reunion) | 73,1 % | 100,0 % | +26,9 |
| `urun_ozelligi` (ficha de producto) | 68,0 % | 100,0 % | +32,0 |
| `whatsapp_siparis` (pedido WhatsApp) | 71,3 % | 99,6 % | +28,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; todas las cifras anteriores proceden del benchmark propio del autor y deben interpretarse con la cautela habitual de una evaluación autodeclarada.

## Requisitos de hardware

- VRAM estimada para inferencia: en GGUF Q4_K_M, alrededor de 2-2,5 GB de pesos, por lo que cabe con holgura en GPUs de 4-6 GB; en FP16 (no distribuido en este repo) serían unos 6,4 GB solo de pesos.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100, H100, L4 o T4 funcionan sin problema, aunque el modelo está claramente orientado a entornos modestos.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con 6 GB o más; también puede ejecutarse en CPU con llama.cpp u Ollama, con mayor latencia.
- Opciones de despliegue: Ollama (`ollama run hf.co/finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF:Q4_K_M`), llama.cpp, transformers con el modelo base en safetensors, y servidores compatibles con la API de OpenAI/endpoints (el repo está marcado como `endpoints_compatible`). vLLM y TGI no están documentados explícitamente para este repo GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 3B en Q4_K_M, en una GPU consumer se espera una generación de decenas de tokens por segundo, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-TR-JSON-v1 (este) | 3,2 B | no disponible | Extraccion JSON en turco | llama3.2 | GGUF en HF, ~699 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 k tokens (modelo base) | Instrucciones generales multilingues | llama3.2 | Safetensors en HF, ampliamente usado |
| Qwen2.5-3B-Instruct | ~3,1 B | 32 k tokens | Instrucciones generales, buen rendimiento en JSON y codigo | Apache 2.0 | Safetensors y GGUF en HF |
| Gemma 2 2B Instruct | ~2,6 B | 8 k tokens | Instrucciones generales multilingues | Gemma Terms of Use | Safetensors y GGUF en HF |

Frente al modelo base, este ajuste gana de forma clara en la tarea concreta de extracción JSON en turco (validez JSON del 0 % al 100 % en el benchmark propio), a costa de perder generalidad fuera de esa tarea. Frente a alternativas como Qwen2.5-3B o Gemma 2 2B, la comparación directa no está disponible en los datos proporcionados: no hay evaluación cruzada en TR-JSON-Bench ni resultados de benchmarks estándar. La ventaja diferencial de este modelo es la especialización en turco y en extracción estructurada con comportamiento `null` consistente, junto con una licencia permisiva para uso comercial bajo los términos de Llama 3.2.

## Limitaciones y advertencias

- Ámbito muy restringido: está entrenado para extracción JSON en turco; su rendimiento en otras tareas (generación abierta, razonamiento, código, matemáticas) o en otros idiomas no está evaluado y probablemente sea inferior al del modelo base.
- El propio autor reconoce debilidades en listas anidadas de múltiples productos y en terminología real de facturación electrónica turca (GİB e-Arşiv, "Mal Hizmet Toplamı"), lo que limita su uso directo en facturación oficial sin trabajo adicional.
- Riesgo de alucinación: aunque el modelo está entrenado para devolver `null` en campos ausentes, no hay garantía absoluta; en producción conviene validar el JSON con un esquema (JSON Schema, Pydantic) y aplicar comprobaciones posteriores.
- El benchmark TR-JSON-Bench v1.0 es propiedad del autor y de dominio muy específico; las cifras del 100 % deben tomarse como indicativas y no como garantía de generalización.
- Licencia llama3.2 (Meta Llama 3.2 Community License): permite uso comercial con condiciones, pero exige cumplir la política de uso aceptable de Meta y atribuir "Built with Llama"; conviene revisar los términos antes de integrarlo en un producto.
- El repositorio solo publica pesos GGUF; para fine-tuning adicional o integración en transformers habría que partir del modelo base o convertir los pesos.
- El modelo tiene muy poca tracción en el Hub (0 likes, ~699 descargas) y no hay evidencia de mantenimiento continuado ni de una v2 publicada.
- La longitud de contexto efectiva no está documentada en la información disponible; no asumir 128 k tokens sin verificar el comportamiento real con prompts largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Base cuantizada usada en entrenamiento: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Sitio del autor: https://finetune.tr
- Herramienta de entrenamiento del autor (finetune-fit): https://github.com/fuatsinecek/finetune-fit
