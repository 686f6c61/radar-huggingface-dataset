# mradermacher/Nejtron-1-25M-Base-GGUF

## Resumen

Nejtron-1-25M-Base es un modelo de lenguaje de tipo base, muy pequeno (24,6 millones de parametros), desarrollado por Jadro-ML y entrenado sobre el dataset TinyStories de Ronen Eldan. Este repositorio concreto, publicado por mradermacher, contiene versiones cuantizadas en formato GGUF del modelo original, pensadas para ejecucion local con llama.cpp y herramientas compatibles. La arquitectura es de tipo transformer (etiqueta "llama") y el modelo solo maneja ingles.

Su relevancia es fundamentalmente educativa y de investigacion: por su tamano minimo cabe en cualquier dispositivo, incluso CPU, y sirve para experimentar con cuantizacion, fine-tuning y despliegue de LLM sin necesidad de GPUs. No es un modelo de proposito general: al estar entrenado con TinyStories, su dominio se limita a generar historias infantiles sencillas en ingles, con vocabulario y estructuras sintacticas basicas.

La licencia es Apache 2.0, lo que permite uso comercial y modificacion sin restricciones significativas. El repositorio ocupa 0,2 GB e incluye 12 variantes de cuantizacion, desde Q2_K hasta f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta "llama") |
| Parametros totales | 24.648.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo decoder-only, etiquetada como "llama" en los metadatos, con aproximadamente 24,6 millones de parametros. El modelo base fue entrenado por Jadro-ML sobre el dataset roneneldan/TinyStories, un corpus sintetico de historias cortas en ingles disenado para estudiar el aprendizaje de lenguaje en modelos pequenos. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Este repositorio es una conversion a GGUF realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1), sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion. No se documentan innovaciones tecnicas destacables mas alla de la propia cuantizacion.

## Capacidades

- Generacion de texto en ingles, limitada a historias infantiles sencillas y vocabulario basico (dominio TinyStories).
- Modelo base: no esta ajustado para instrucciones ni para conversacion; requiere prompting por continuacion.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingue: solo ingles.
- Sin capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentacion educativa con cuantizacion GGUF: permite comparar el impacto de Q2_K frente a Q8_0 o f16 en perplejidad y calidad de generacion, usando llama.cpp en un portatil sin GPU.
- Pruebas de despliegue en dispositivos de borde: con menos de 100 MB en Q4_K_M, cabe en microcontroladores con suficiente RAM o en Raspberry Pi para validar pipelines de inferencia local.
- Fine-tuning de juguete: sirve como punto de partida para demostrar tecnicas de ajuste fino (LoRA, full fine-tuning) en un modelo que entrena en minutos en CPU.
- Benchmarking de infraestructura: util para medir latencia y throughput de motores de inferencia (llama.cpp, Ollama) sin depender de hardware especializado.
- Generacion de cuentos infantiles sinteticos en ingles: su dominio de entrenamiento le permite producir historias cortas coherentes dentro de ese genero concreto.
- Investigacion sobre scaling laws y modelos pequenos: util como referencia de un modelo de 25M parametros entrenado con datos sinteticos controlados.
- Tests de integracion en CI: por su tamano minimo, puede incluirse en suites de pruebas automatizadas para verificar que un pipeline de inferencia funciona de extremo a extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en cualquier cuantizacion (Q4_K_M ocupa aproximadamente 0,1 GB segun la tabla del repositorio); el modelo completo en f16 tambien ronda los 0,1 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es mas que suficiente.
- Cabe en cualquier GPU consumer, movil o dispositivo embebido con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base original es compatible con transformers.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera una generacion muy rapida incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nejtron-1-25M-Base (este) | 24,6M | no disponible | en | Apache 2.0 | GGUF, transformers |
| TinyStories-33M (Eldan et al.) | ~33M | no disponible | en | no disponible | transformers |
| TinyStories-1M (Eldan et al.) | ~1M | no disponible | en | no disponible | transformers |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, idioma y licencia.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones ni mantiene conversaciones; genera continuaciones de texto.
- Dominio muy restringido: entrenado con TinyStories, fuera de historias infantiles su calidad cae drasticamente.
- Solo ingles; no soporta castellano ni otros idiomas.
- Riesgo alto de alucinacion y de generar contenido incoherente fuera de su dominio de entrenamiento.
- Longitud de contexto no documentada; se desconoce la ventana efectiva.
- Sesgos: al derivar de datos sinteticos, los sesgos son limitados pero no se han auditado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion en tareas reales por su calidad y alcance.
- Las cuantizaciones Q3_K_M estan marcadas como "lower quality" en la model card; se recomienda Q4_K_S, Q4_K_M o superiores para uso general.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nejtron-1-25M-Base-GGUF
- Modelo base original: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Nejtron-1-25M-Base-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
