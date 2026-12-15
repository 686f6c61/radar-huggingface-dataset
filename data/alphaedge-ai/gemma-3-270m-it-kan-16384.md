# alphaedge-ai/gemma-3-270m-it-kan-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-kan-16384` es una version podada (trimmed) del modelo `google/gemma-3-270m-it` de Google, optimizada para el idioma kannada (codigo ISO `kn`). El autor, `alphaedge-ai`, ha aplicado la tecnica de trimming de vocabulario descrita por Hugging Face para reducir el vocabulario original de 262.144 tokens a 16.384 tokens, lo que elimina el 93,75% de las entradas del vocabulario y reduce el numero total de parametros de 268.098.176 a 110.811.776 (un 58,67% menos).

El modelo conserva la arquitectura y los pesos del Gemma 3 270M instruct original, pero con una capa de embeddings y una cabeza de salida mucho mas pequenas, lo que reduce el tamano del repositorio a 0,2 GB. Es relevante porque permite desplegar un modelo conversacional en entornos con recursos muy limitados y con un sesgo fuerte hacia el kannada, a costa de perder cobertura en otros idiomas.

La ficha se basa exclusivamente en la informacion publicada en el Hub y en la model card; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only), tipo `gemma3_text` |
| Parametros totales | 110.811.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo `-16384` del nombre sugiere 16.384 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | kannada (`kn`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es una version trimmed de `google/gemma-3-270m-it`. La arquitectura subyacente es la de Gemma 3 en su variante de texto (`gemma3_text`), un transformer decoder-only. La intervencion del autor consiste en reducir el vocabulario del tokenizador de 262.144 a 16.384 tokens y recortar en consecuencia las matrices de embeddings y la cabeza de salida, conservando el resto de pesos del modelo instruct original.

La seleccion de tokens del nuevo vocabulario se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientada al kannada. No se indica en la informacion disponible si hubo reentrenamiento adicional, fine-tuning posterior al recorte ni datos sobre el numero de tokens de entrenamiento originales de Gemma 3 270M. Tampoco se detallan tecnicas de alineacion (RLHF, DPO) en la model card; se heredan las del modelo base.

## Capacidades

- Generacion de texto conversacional en formato instruct (chat template de Gemma).
- Razonamiento basico y respuesta a instrucciones, heredados del modelo base `gemma-3-270m-it`.
- Generacion de codigo y matematicas basicas: capacidad limitada por el tamano de 270M del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: restringidas al kannada; la model card advierte explicitamente de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es solo de texto.

## Casos de uso

- Generacion de texto en kannada en dispositivos con poca memoria: el modelo ocupa 0,2 GB en safetensors, por lo que puede cargarse en CPU o en GPUs de gama baja para tareas de generacion conversacional en kannada.
- Chatbot de atencion al cliente en kannada: el modelo acepta el chat template de Gemma y puede gestionar conversaciones multi-turno, aunque su ventana de contexto efectiva no esta confirmada en la documentacion.
- Prototipado rapido de aplicaciones NLP en kannada: al ser un modelo de 110M de parametros, permite iterar en local sin infraestructura dedicada.
- Educacion y experimentacion: util como caso de estudio de trimming de vocabulario y de sus efectos en el rendimiento multilingue.
- Generacion de resumenes o respuestas cortas en kannada: adecuado para tareas de longitud moderada donde el coste computacional es critico.
- Integracion en pipelines de `transformers` y `text-generation-inference`: el modelo es compatible con endpoints y con la libreria estandar, lo que facilita su despliegue en servidores ligeros.
- Filtrado o clasificacion de texto en kannada: aunque no es su proposito principal, puede usarse para tareas generativas sencillas con prompts controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 110,8M de parametros, los pesos en fp32 ocupan aproximadamente 0,44 GB y en fp16/bf16 unos 0,22 GB; con cuantizacion de 8 bits o 4 bits el consumo baja a decenas de megabytes.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU con RAM suficiente.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y en principio `llama.cpp` u `Ollama` si se convierte a GGUF, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-kan-16384` | 110,8M | no disponible | kannada | Gemma Terms of Use | Hugging Face (66 descargas) |
| `google/gemma-3-270m-it` | 268,1M | no disponible | multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de Gemma 3 270M | no disponible | no disponible | segun idioma | Gemma Terms of Use | no disponible |

La comparativa se limita al modelo base original, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el modelo puede rendir mal en idiomas distintos del kannada, ya que se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion: inherente a un modelo de 270M de parametros; el recorte de vocabulario puede agravarlo en contextos fuera del dominio.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Gemma 3.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- La longitud de contexto no esta confirmada en la documentacion; el sufijo `-16384` sugiere 16.384 tokens, pero debe verificarse antes de usarlo en produccion.
- El modelo esta etiquetado como `quantized` respecto al base, por lo que su calidad puede diferir de la del original.
- No se han publicado benchmarks que respalden el rendimiento tras el trimming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-kan-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
