# jordanwoodson/Assistant-Pepe-8B-mlx-4bit

## Resumen

Assistant-Pepe-8B-mlx-4bit es una cuantizacion en formato Apple MLX de 4 bits del modelo SicariusSicariiStuff/Assistant_Pepe_8B, realizada por el usuario jordanwoodson con mlx-lm 0.32.2 y mlx 0.33.0. El modelo original deriva, a su vez, de SicariusSicariiStuff/Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct_Abliterated, un ajuste sobre la familia Llama 3.1 orientado a conversacion e instrucciones.

El paquete esta pensado para ejecucion local en hardware Apple Silicon mediante el framework MLX, con pesos cuantizados de forma afin con group_size=64 y aproximadamente 4,50 bits por peso, lo que reduce el repositorio a 4,52 GB en un unico shard. La arquitectura declarada es `llama` y el modelo se distribuye bajo licencia llama3.1.

Su relevancia practica es limitada pero concreta: permite probar un modelo conversacional de la familia Llama 3.1 de 8B en equipos Mac con 16 GB o mas de memoria unificada, sin necesidad de GPUs dedicadas. No obstante, el modelo tiene un uso muy escaso (15 descargas, 0 likes) y no publica resultados de evaluacion ni documentacion propia mas alla de los detalles de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (transformer decoder-only de la familia Llama 3.1) |
| Parametros totales | 8B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo upstream se denomina UltraLong-1M, sin confirmacion de contexto efectivo |
| Tipos de cuantizacion | 4-bit affine, group_size=64, ~4,50 bpw; existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors en formato MLX (1 shard, 4,52 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo `llama`, segun el campo `model_type` declarado. La configuracion RoPE utiliza `rope_theta=500000` con factor 128,0, coherente con la familia Llama 3.1 y con la extension de contexto del modelo upstream. La cuantizacion se aplico con mlx-lm 0.32.2 sobre mlx 0.33.0, en modo affine de 4 bits con grupo de 64 y aproximadamente 4,50 bits por peso.

No se dispone de informacion sobre el entrenamiento del modelo original Assistant_Pepe_8B ni sobre el ajuste intermedio Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct_Abliterated: no hay datos publicados de numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento. La model card remite a la ficha del modelo original de SicariusSicariiStuff para la documentacion completa, plantillas de chat y presets de muestreo recomendados.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno, segun el pipeline declarado (`text-generation`).
- Instrucciones y conversacion: el modelo base es un ajuste instruct de la familia Llama 3.1.
- Capacidad de contexto extendido potencial: el upstream se denomina UltraLong-1M y usa RoPE con factor 128,0, aunque no se confirma el contexto efectivo.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado local en Mac: ejecutar un asistente conversacional de 8B en un Mac con 16 GB o mas de memoria unificada usando mlx-lm, sin GPU dedicada, gracias al formato MLX de 4 bits y a los 4,52 GB de pesos.
- Evaluacion rapida de la familia Llama 3.1 en Apple Silicon: comparar el comportamiento de un ajuste instruct de 8B frente a otras variantes antes de decidir un despliegue en produccion.
- Asistente de escritorio offline: integrar el modelo en una aplicacion macOS mediante el paquete `mlx_lm` de Python, manteniendo los datos en local.
- Pruebas de generacion de texto en notebooks: usar el modelo como base para experimentos de prompting, plantillas de chat y presets de muestreo en entornos de investigacion con hardware Apple.
- Desarrollo de pipelines de chat: servir conversaciones multi-turno con la plantilla de chat del modelo original, util para validar interfaces de usuario conversacionales.
- Banco de pruebas de cuantizacion: comparar la variante 4-bit con la 8-bit del mismo autor para medir el impacto de la cuantizacion en calidad y memoria en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada por el autor: 16 GB o mas de memoria unificada en Apple Silicon.
- Tamano de pesos: 4,52 GB en un unico shard safetensors en formato MLX.
- GPU compatibles: hardware Apple Silicon con soporte MLX; no se documenta soporte para GPUs NVIDIA, AMD u otras.
- Cabe en equipos consumer: si, en Mac con 16 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (CLI y Python), segun la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jordanwoodson/Assistant-Pepe-8B-mlx-4bit | 8B (no verificado) | no disponible | MLX 4-bit, safetensors | llama3.1 | Hugging Face, 15 descargas |
| jordanwoodson/Assistant-Pepe-8B-mlx-8bit | 8B (no verificado) | no disponible | MLX 8-bit | llama3.1 | Hugging Face |
| SicariusSicariiStuff/Assistant_Pepe_8B | 8B (no verificado) | no disponible | no disponible | llama3.1 | Hugging Face |
| SicariusSicariiStuff/Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct_Abliterated | 8B (no verificado) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos del modelo original ni del ajuste.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados ni contexto efectivo; el nombre UltraLong-1M del upstream no garantiza un contexto util de 1M en esta cuantizacion.
- Restricciones de licencia: licencia llama3.1, con las condiciones de uso de la licencia comunitaria de Llama 3.1; es necesario revisar sus terminos para uso comercial.
- Caveat de produccion: el modelo tiene un uso muy bajo (15 descargas, 0 likes) y carece de documentacion propia sobre entrenamiento, evaluacion o plantillas de chat; la model card remite al modelo original para esos datos.
- El recuento de parametros de 8B proviene del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Formato exclusivo MLX: no es directamente utilizable en stacks basados en PyTorch, vLLM o llama.cpp sin conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordanwoodson/Assistant-Pepe-8B-mlx-4bit
- Modelo original: https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_8B
- Modelo base upstream: https://huggingface.co/SicariusSicariiStuff/Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct_Abliterated
- Variante 8-bit: https://huggingface.co/jordanwoodson/Assistant-Pepe-8B-mlx-8bit
- Repositorio MLX: https://github.com/ml-explore/mlx-lm
