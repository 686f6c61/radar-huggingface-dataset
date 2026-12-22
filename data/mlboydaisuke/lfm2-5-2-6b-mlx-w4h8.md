# mlboydaisuke/LFM2.5-2.6B-MLX-w4h8

## Resumen

LFM2.5-2.6B-MLX-w4h8 es una version cuantizada en formato MLX del modelo LiquidAI/LFM2.5-2.6B, publicada por el usuario mlboydaisuke. Se trata de un checkpoint de 2,6 mil millones de parametros convertido con mlx-lm 0.32.2 mediante cuantizacion afina (affine quantization) con un esquema mixto: 4 bits para todas las capas lineales del cuerpo y 8 bits para el token embedding, con el output head atado al embedding. El objetivo del autor no es otro que servir de referencia reproducible en el benchmark edge-llm-bench, que compara runtimes (MLX, LiteRT-LM, llama.cpp) solo cuando cada runtime almacena cuerpo, embedding y cabeza de salida con las mismas anchuras de cuantizacion.

El modelo hereda la arquitectura, el contexto y las capacidades del LFM2.5-2.6B original de LiquidAI, pensado para despliegue en dispositivos de borde (edge) y ejecucion local. Su relevancia practica radica en que permite ejecutar un modelo conversacional de 2,6B en Apple Silicon con un peso de repositorio de 1,8 GB, facilitando la comparacion justa entre motores de inferencia y el despliegue en portatiles y equipos sin GPU dedicada.

La licencia es LFM Open License v1.0, que permite uso comercial solo a personas o entidades con ingresos anuales inferiores a 10 millones de dolares estadounidenses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura LFM2.5 de LiquidAI; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 2,6B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits en capas lineales del cuerpo, 8 bits en token embedding, bfloat16 en tensores pequenos (99, p. ej. norms), group_size 32 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | MLX (safetensors), libreria mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM2.5-2.6B pertenece a la familia LFM2.5 de LiquidAI, orientada a inferencia en el borde. La informacion proporcionada no detalla la arquitectura interna (tipo de atencion, capas, dimensiones ocultas) ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se documentan innovaciones tecnicas especificas del modelo base.

Lo que si esta documentado es el proceso de cuantizacion: a partir de la revision 3048f2902ed66200b45e63a9610e026785fc3607 de LiquidAI/LFM2.5-2.6B, se aplico `mlx_lm.convert` con `q_bits=4`, `q_group_size=32` y un predicado de cuantizacion (`quant_predicate`) que asigna 8 bits y group_size 32 a `embed_tokens` y `lm_head`, y 4 bits con group_size 32 al resto de modulos con metodo `to_quantized`. Los tensores pequenos como las normas quedan en bfloat16. Este esquema w4h8 (4 bits cuerpo, 8 bits head/embedding) iguala las anchuras de cuantizacion de `LFM2.5-2.6B_int4.litertlm` de litert-community y del GGUF `LFM2.5-2.6B-Q4_0-head-emb-Q8_0.gguf` de mlboydaisuke/edge-llm-bench-files, lo que habilita comparaciones de rendimiento entre runtimes sin sesgo por precision.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a preguntas basicas: el autor reporta que, con mlx-lm 0.32.2 sobre CPU Linux x86_64, el modelo respondio correctamente a cuatro preguntas cortas en una comprobacion funcional basica.
- Ejecucion local en Apple Silicon mediante mlx-lm.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Benchmarking de runtimes de inferencia en el borde: el proposito declarado del checkpoint es alimentar edge-llm-bench, comparando MLX frente a LiteRT-LM y llama.cpp con anchuras de cuantizacion identicas (w4h8). Se usaria cargando el modelo con mlx-lm y midiendo latencia y throughput bajo el mismo prompt y max_tokens.
- Asistente conversacional local en Mac: con 1,8 GB de pesos y cuantizacion de 4 bits, el modelo cabe en memoria unificada de cualquier Mac con Apple Silicon y puede servir como chatbot offline mediante `mlx_lm.generate` o `mlx_lm.server`.
- Prototipado rapido de aplicaciones de texto en portatiles: desarrolladores que quieran iterar sobre prompts y flujos conversacionales sin depender de API externas ni de GPU dedicada pueden ejecutarlo en CPU o GPU integrada.
- Validacion de pipelines de cuantizacion: el script de conversion documentado sirve como plantilla reproducible para generar variantes w4h8 de otros modelos LFM2.5 y verificar que la perdida de calidad es aceptable.
- Educacion e investigacion sobre cuantizacion mixta: permite estudiar el impacto de mantener el embedding y la cabeza de salida a 8 bits mientras el cuerpo baja a 4 bits, comparando contra variantes uniformes.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, es adecuado para tareas de generacion de texto sobre datos sensibles que no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una comprobacion funcional cualitativa (cuatro preguntas cortas respondidas correctamente con mlx-lm 0.32.2 en CPU Linux x86_64) y remite a edge-llm-bench para las comparativas de rendimiento entre runtimes.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 1,8 GB en disco; en inferencia se requiere aproximadamente esa cantidad de memoria mas la sobrecarga del runtime MLX y la cache KV (no se dispone de cifra oficial).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante Metal y MLX. El autor confirma ejecucion en CPU Linux x86_64 con mlx-lm 0.32.2.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; en PC con GPU NVIDIA/AMD no es el formato nativo (requeriria convertir a GGUF o usar otra variante).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.server`), integracion en aplicaciones MLX; para otros runtimes existen variantes equivalentes en LiteRT-LM y llama.cpp (GGUF Q4_0-head-emb-Q8_0) con las mismas anchuras de cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlboydaisuke/LFM2.5-2.6B-MLX-w4h8 | 2,6B | No disponible | 4 bits cuerpo / 8 bits embedding (MLX) | LFM Open License v1.0 | Hugging Face, libreria mlx |
| LiquidAI/LFM2.5-2.6B | 2,6B | No disponible | Pesos originales sin cuantizar | LFM Open License v1.0 | Hugging Face, modelo base |
| litert-community/LFM2.5-2.6B (int4.litertlm) | 2,6B | No disponible | 4 bits cuerpo / 8 bits embedding (LiteRT-LM) | LFM Open License v1.0 | Hugging Face, runtime LiteRT-LM |
| mlboydaisuke/edge-llm-bench-files (GGUF Q4_0-head-emb-Q8_0) | 2,6B | No disponible | 4 bits cuerpo / 8 bits embedding (GGUF) | LFM Open License v1.0 | Hugging Face, llama.cpp |

Las tres variantes cuantizadas comparten exactamente las mismas anchuras de cuantizacion, por lo que la comparativa entre ellas mide el rendimiento del runtime, no diferencias de precision.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizada del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de 2,6B suelen tener mayor propension a errores factuales que modelos de mayor tamano.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion proporcionada.
- Restricciones de licencia: la LFM Open License v1.0 permite copias y obras derivadas bajo las condiciones de su seccion 4 (entre ellas, entregar una copia de la licencia a cada destinatario) y solo autoriza uso comercial a personas o entidades con ingresos anuales inferiores a 10 millones de USD (secciones 1 y 5). Debe leerse la licencia antes de cualquier uso comercial.
- Caveat de produccion: este checkpoint difiere del modelo fuente en la cuantizacion descrita; no se han publicado evaluaciones de calidad tras la cuantizacion, por lo que conviene validar en el caso de uso concreto antes de desplegarlo.
- Formato especifico: los pesos estan en formato MLX, por lo que no son directamente utilizables en vLLM, TGI u Ollama sin conversion previa a otro formato.
- El recuento de parametros del repositorio aparece sin verificar en la informacion de Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/LFM2.5-2.6B-MLX-w4h8
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Benchmark edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Variante LiteRT-LM: https://huggingface.co/litert-community/LFM2.5-2.6B
- Variante GGUF de comparacion: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Licencia: archivo LICENSE en el repositorio del modelo
