# alphaedge-ai/gemma-3-270m-it-tgl-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-tgl-16384` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it` de Google, optimizada especificamente para el idioma tagalo (codigo `tl`). El autor, alphaedge-ai, ha aplicado la tecnica de trimming de vocabulario descrita por Hugging Face para reducir el vocabulario original de 262.144 tokens a solo 16.384 tokens, lo que reduce el numero total de parametros del modelo en un 58,67% (de 268.098.176 a 110.811.776 parametros) y el tamano del repositorio a unos 0,2 GB.

El modelo conserva la arquitectura `gemma3_text` del original y esta pensado para tareas de generacion de texto conversacional en tagalo. La reduccion del vocabulario implica que los tokens poco frecuentes en tagalo han sido eliminados, por lo que el rendimiento en otros idiomas puede degradarse notablemente. Es relevante para desarrolladores que necesitan desplegar un modelo de lenguaje muy ligero en entornos con recursos limitados y cuyo dominio de aplicacion sea exclusivamente el tagalo.

El modelo se distribuye en formato safetensors bajo licencia Gemma Terms of Use, compatible con la libreria `transformers` y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer decoder-only, derivado de Gemma 3) |
| Parametros totales | 110.811.776 (frente a 268.098.176 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar posteriormente con herramientas estandar) |
| Idiomas soportados | tagalo (tl) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 16.384 tokens (frente a 262.144 del original) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | google/gemma-3-270m-it |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del Gemma 3 270M instruct de Google, un transformer decoder-only de pequeno tamano disenado para tareas de generacion de texto. La innovacion principal de esta variante no reside en un reentrenamiento desde cero, sino en la aplicacion de la tecnica de trimming de vocabulario: se seleccionan los tokens mas relevantes para el tagalo y se eliminan el resto, reduciendo la matriz de embeddings y la capa de salida (lm_head) y, con ello, el numero total de parametros.

El proceso de minado de tokens se realizo sobre 110.351 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de ajuste, ni si se aplicaron tecnicas de RLHF o DPO adicionales sobre el modelo base. El modelo base Gemma 3 se describe en el informe tecnico arXiv:2503.19786.

## Capacidades

- Generacion de texto conversacional en tagalo (formato instruct, con plantilla de chat).
- Razonamiento basico y respuesta a instrucciones en tagalo.
- Soporte de chat multi-turno mediante `apply_chat_template`.
- Capacidades multilingues muy limitadas: el vocabulario reducido elimina tokens de otros idiomas, por lo que el rendimiento fuera del tagalo puede degradarse.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Compatible con text-generation-inference y endpoints compatibles.

## Casos de uso

- Atencion al cliente en tagalo: el modelo puede gestionar conversaciones multi-turno en tagalo gracias a su plantilla de chat instruct, con un consumo de memoria minimo (0,2 GB de pesos), adecuado para despliegues en entornos con recursos limitados.
- Clasificacion y etiquetado de texto en tagalo: al ser un modelo muy ligero, puede ejecutarse en CPU o GPU de gama baja para tareas de clasificacion, extraccion de entidades o resumen de textos en tagalo.
- Generacion de respuestas en aplicaciones moviles o edge: su tamano reducido (110,8 M de parametros) permite integrarlo en dispositivos con poca memoria para asistentes conversacionales en tagalo.
- Prototipado rapido de pipelines de NLP en tagalo: sirve como baseline ligero para experimentar con tecnicas de trimming o cuantizacion antes de escalar a modelos mayores.
- Filtrado y moderacion de contenido en tagalo: puede usarse para generar o clasificar textos breves en tagalo en pipelines de moderacion con baja latencia.
- Educacion y demos interactivas: su bajo requisito de hardware facilita su uso en entornos de ensenanza o demostraciones en vivo sin necesidad de GPU dedicada.
- Generacion de texto en entornos con restricciones de memoria: al ocupar solo 0,2 GB en safetensors, cabe en practicamente cualquier GPU consumer o incluso en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 110,8 M de parametros, en precision completa (fp32) requiere aproximadamente 0,45 GB; en fp16/bf16 unos 0,22 GB; en cuantizacion de 8 bits unos 0,11 GB y en 4 bits unos 0,06 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; tambien es viable convertirlo a GGUF para llama.cpp u Ollama, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-tgl-16384 | 110,8 M | no disponible | tagalo (tl) | gemma | Hugging Face |
| google/gemma-3-270m-it | 268,1 M | no disponible | multilingue | gemma | Hugging Face |
| Modelos trimmed equivalentes de otros idiomas | no disponible | no disponible | segun idioma | gemma | no disponible |

El modelo es un 58,67% mas pequeno que su base `google/gemma-3-270m-it`, con un vocabulario un 93,75% menor, a costa de perder cobertura multilingue.

## Limitaciones y advertencias

- El vocabulario reducido a 16.384 tokens elimina tokens de otros idiomas; el rendimiento fuera del tagalo puede ser deficiente.
- Riesgo de alucinacion inherente a modelos de 110,8 M de parametros, especialmente en tareas de razonamiento complejo.
- No se documentan sesgos conocidos especificos, pero al derivar de Gemma 3 puede heredar sesgos del modelo base.
- La licencia Gemma Terms of Use impone restricciones de uso comercial; es necesario revisar y aceptar dichos terminos.
- El modelo no esta afiliado ni respaldado por Google.
- La longitud de contexto no esta documentada en la informacion disponible.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- El proceso de trimming puede degradar el rendimiento incluso en tagalo si el corpus de minado no cubre todos los dominios de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-tgl-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
