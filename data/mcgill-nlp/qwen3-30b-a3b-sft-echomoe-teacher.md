# McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher

## Resumen

McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher es un ajuste supervisado (SFT) del modelo base Qwen3-30B-A3B-Base de Qwen, entrenado por el equipo de McGill NLP sobre el conjunto de datos Dolci-Instruct-SFT de AllenAI. Su función principal no es ser un modelo de chat de propósito general, sino actuar como modelo "teacher" (profesor) en el proyecto EchoMoE: es el modelo sin comprimir del que se destilan todas las variantes estudiante Qwen3-30B-A3B del informe EchoMoE, y la referencia contra la que se comparan sus puntuaciones.

El modelo conserva la arquitectura MoE estándar de Qwen3 (48 capas, 128 expertos con 8 activos por token, tamaño oculto 2.048), con 30.532.122.624 parámetros totales de los cuales aproximadamente 3B están activos por token. Ofrece una ventana de contexto de 32.768 tokens y se distribuye en formato safetensors con precisión bf16. Al tratarse de la arquitectura Qwen3-MoE original, se carga directamente con transformers o vLLM sin necesidad del paquete EchoMoE.

Es relevante para investigadores que quieran reproducir o ampliar los experimentos de destilación y paralelismo de expertos del informe EchoMoE, así como para quienes busquen un modelo instruido de 30B con licencia Apache 2.0 y rendimiento documentado (66.9 de media sobre 18 benchmarks).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-MoE (transformer mixture-of-experts) |
| Parametros totales | 30.532.122.624 (30,5B) |
| Parametros activos | 8 expertos activos de 128 por token (~3B activos, dato del base model) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 (no disponible otra cuantizacion) |
| Idiomas soportados | Ingles (entrenado con Dolci-Instruct-SFT; el base model soporta mas idiomas, no disponible detalle) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (61,1 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo es un fine-tune directo de Qwen3-30B-A3B-Base, que emplea la arquitectura Qwen3-MoE: 48 capas transformer con 128 expertos por capa de los que se activan 8 por token, y un tamaño oculto de 2.048. Esto permite un total de ~30,5B parámetros con un coste computacional por token cercano a un modelo denso de ~3B.

El entrenamiento consistió en ajuste supervisado (SFT) sobre el dataset Dolci-Instruct-SFT de AllenAI durante dos epocas, usando secuencias empaquetadas de 8.192 tokens y un lote efectivo de 1.048.576 tokens por actualizacion, con una tasa de aprendizaje de 2e-5. La model card no menciona fases posteriores de RLHF ni DPO: se trata de un modelo SFT puro, coherente con su rol de teacher para destilacion en el proyecto EchoMoE.

## Capacidades

- Generacion de texto conversacional en ingles, tras el ajuste instruido sobre Dolci-Instruct-SFT.
- Razonamiento y conocimiento general: 77.6 de media en el dominio de conocimiento y razonamiento del informe EchoMoE.
- Resolucion de problemas matematicos: 50.7 de media en el dominio de matematicas.
- Generacion y comprension de codigo: 59.2 de media en el dominio de codigo.
- Seguimiento de instrucciones: 55.6 de media en el dominio de instruction following.
- Uso del chat template de Qwen3 (formato de mensajes multi-turno); la evaluacion usa los valores de generacion non-thinking de Qwen3 (temperature 0.7, top_p 0.8, top_k 20).
- No hay mencion de tool calling, agentes, vision ni audio en la model card: no disponible.
- Al ser SFT puro, no genera etiquetas think ni modo de razonamiento extendido.

## Casos de uso

- Modelo teacher para destilacion: es el checkpoint del que el informe EchoMoE destila las variantes estudiante Qwen3-30B-A3B; ideal para reproducir o extender esos experimentos de compresion de activaciones y paralelismo de expertos.
- Baseline de evaluacion: sirve como referencia sin comprimir para medir la degradacion de calidad de modelos MoE comprimidos o destilados en los 18 benchmarks del informe.
- Asistente conversacional en ingles: con el chat template de Qwen3 y los ajustes non-thinking (temperature 0.7, top_p 0.8, top_k 20), puede gestionar dialogos multi-turno de instruccion general.
- Asistencia en matematicas y codigo: sus puntuaciones de 50.7 en matematicas y 59.2 en codigo lo hacen util para explicaciones, resolucion de problemas y generacion de codigo de complejidad moderada.
- Investigacion en servir MoE: al usar la arquitectura Qwen3-MoE estandar, es un buen sujeto de prueba para pipelines de despliegue con vLLM y expert parallelism, tal como documenta el propio proyecto.
- Prototipado con transformers: cabe en una sola GPU de 80 GB en bf16, lo que facilita experimentos academicos rapidos sin infraestructura multi-nodo.

## Benchmarks y rendimiento

Puntuaciones medias (%) sobre los 18 benchmarks del informe EchoMoE, agrupadas por dominio. El README del repositorio de GitHub lista los benchmarks concretos.

| Dominio | Puntuacion (%) |
| --- | --- |
| Conocimiento y razonamiento | 77.6 |
| Matematicas | 50.7 |
| Codigo | 59.2 |
| Seguimiento de instrucciones | 55.6 |
| **Media total** | **66.9** |

Las evaluaciones se realizaron con vLLM 0.21; las tareas few-shot usan decodificacion greedy y las tareas en formato chat usan los valores non-thinking de Qwen3 con penalty de presencia 1.5. No se ofrecen comparaciones numericas con otros modelos en la model card.

## Requisitos de hardware

- Los pesos en bf16 ocupan 61,1 GB y, segun la propia model card, caben en una sola GPU de 80 GB (A100 u H100 80 GB).
- No cabe en GPUs de consumo tipicas (RTX 4090 con 24 GB) en bf16; no se publican cuantizaciones alternativas (GGUF, AWQ, GPTQ) en la model card: no disponible.
- Para servir con vLLM se sugiere `--data-parallel-size 8 --enable-expert-parallel`, lo que indica un despliegue de referencia sobre multiples GPUs (8 GPUs de 80 GB en el setup del informe).
- Despliegue soportado: vLLM 0.21 y transformers (architectura Qwen3-MoE nativa de la libreria, sin dependencias extra). No se menciona soporte explicito de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la model card; al activar solo ~3B parametros por token, se espera un throughput alto para su clase, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-SFT-EchoMoE-teacher | 30,5B | ~3B | 32.768 | Apache 2.0 | SFT sobre Dolci-Instruct-SFT; teacher de EchoMoE; media 66.9 en 18 benchmarks |
| Qwen/Qwen3-30B-A3B-Base | 30,5B | ~3B | 32.768 | Apache 2.0 | Modelo base sin ajuste instruido; punto de partida de este fine-tune |
| Qwen/Qwen3-30B-A3B (oficial) | 30,5B | ~3B | 32.768 (hasta 128K con YaRN) | Apache 2.0 | Version oficial de Qwen con entrenamiento post-entrenamiento completo (thinking/non-thinking); este teacher usa un SFT distinto |

No hay puntuaciones comparativas directas publicadas entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Entrenado principalmente en ingles (Dolci-Instruct-SFT); el rendimiento en castellano y otros idiomas no esta documentado y probablemente sea inferior al de la version oficial de Qwen3-30B-A3B.
- SFT puro sin RLHF/DPO: puede mostrar alucinaciones y peor alineacion que modelos con entrenamiento por refuerzo posterior; verificar hechos criticos.
- Solo 32.768 tokens de contexto, frente a los 128K (con YaRN) de algunas variantes oficiales de Qwen3-30B-A3B.
- No hay evidencia de soporte de tool calling, agentes, vision ni audio.
- Solo se distribuye en bf16 (61,1 GB); sin cuantizaciones oficiales para hardware de consumo.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo esta orientado a investigacion (teacher de destilacion), no a produccion como asistente final.
- Los ajustes de generacion recomendados provienen del protocolo de evaluacion de EchoMoE; para otros usos conviene calibrar temperatura y penalties.

## Enlaces

- Model card: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Paper: https://arxiv.org/abs/2611.22215
- Codigo (GitHub EchoMoE): https://github.com/McGill-NLP/EchoMoE
- Pagina del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Coleccion de modelos EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
