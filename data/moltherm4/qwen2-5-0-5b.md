# moltherm4/Qwen2.5-0.5B

## Resumen

Qwen2.5-0.5B es el modelo de lenguaje base mas pequeno de la familia Qwen2.5, desarrollada por el equipo Qwen (Alibaba). Se trata de un transformer causal de 0,49 mil millones de parametros (0,36B sin contar los embeddings) con una longitud de contexto completa de 32.768 tokens, disenado para tareas de generacion de texto y como punto de partida para post-entrenamiento (SFT, RLHF o preentrenamiento continuado).

La ficha corresponde a la copia publicada por el usuario `moltherm4` en Hugging Face, que replica el modelo base oficial de Qwen bajo licencia Apache 2.0. Al ser un modelo base y no una version instruction-tuned, no esta pensado para mantener conversaciones directas, sino como base para ajuste fino o para experimentacion en entornos con recursos muy limitados.

Su relevancia radica en que ofrece la arquitectura y el vocabulario de la familia Qwen2.5 en un tamano inferior a 1B, lo que permite ejecutarlo en CPU, GPUs de consumo y dispositivos con poca memoria, manteniendo soporte de contexto largo (32K) y una arquitectura moderna con GQA, RoPE y SwiGLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, Attention QKV bias y tied word embeddings |
| Parametros totales | 494.032.768 (0,49B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (etiqueta `en` en el Hub); la model card oficial menciona soporte multilingue de mas de 29 idiomas para la familia Qwen2.5 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 24 |
| Cabezas de atencion | 14 para Q y 2 para KV (GQA) |
| Parametros no-embedding | 0,36B |
| Libreria | transformers |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal clasica con mejoras habituales en la familia Qwen2.5: codificacion posicional rotatoria (RoPE), activacion SwiGLU, normalizacion RMSNorm, sesgo en las proyecciones QKV y embeddings de palabras compartidos entre entrada y salida. Utiliza Grouped Query Attention (GQA) con 14 cabezas de consulta y solo 2 cabezas de clave/valor, lo que reduce el coste de memoria en la cache KV durante la inferencia con contextos largos.

Segun la model card, este repositorio contiene el modelo base preentrenado, sin etapa de post-entrenamiento (no hay SFT ni RLHF aplicados). La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset. La familia Qwen2.5 se describe como entrenada con modelos expertos especializados en codigo y matematicas, lo que segun el autor mejora esas capacidades respecto a Qwen2, aunque no se aportan cifras concretas de tokens en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles (y, segun la model card de la familia, potencial multilingue en mas de 29 idiomas, aunque la etiqueta del Hub solo declara `en`).
- Razonamiento basico y generacion de texto largo (la familia Qwen2.5 indica capacidad de generar hasta 8K tokens).
- Comprension de datos estructurados como tablas y generacion de salidas estructuradas (JSON) segun la model card de la familia.
- Capacidad de seguir instrucciones mejorada en la familia Qwen2.5, aunque este repo concreto es un modelo base y no esta ajustado para conversacion.
- Soporte de tool calling / function calling: no disponible de forma nativa en el modelo base; requeriria ajuste fino.
- Soporte de agentes y razonamiento multi-paso: no disponible en el modelo base sin post-entrenamiento.
- Modo thinking, vision o audio: no disponible.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible` segun los tags del Hub.

## Casos de uso

- Punto de partida para ajuste fino (SFT): al ser un modelo base de 0,49B, es adecuado para experimentar con tecnicas de post-entrenamiento en un unico GPU de consumo, por ejemplo para crear un asistente de dominio especifico con datos propios.
- Generacion de texto en dispositivos con recursos muy limitados: su tamano inferior a 1B permite ejecutarlo en CPU o en GPUs integradas, util para prototipos de generacion de texto offline o en entornos embebidos.
- Clasificacion y etiquetado de texto mediante prompting: el modelo puede usarse como base para tareas de extraccion de informacion o clasificacion tras un ajuste ligero, aprovechando su contexto de 32K para documentos largos.
- Generacion de datos sinteticos para entrenamiento: al ser un modelo base, puede generar continuaciones de texto que sirvan como datos aumentados en pipelines de entrenamiento de modelos mayores.
- Experimentacion academica con arquitecturas Qwen2.5: investigadores pueden estudiar el comportamiento de GQA, RoPE y SwiGLU en un modelo pequeno antes de escalar a variantes mayores de la familia.
- Base para modelos de codigo o matematicas de bajo coste: la familia Qwen2.5 declara mejoras en codigo y matematicas; este modelo base puede ajustarse con datasets especificos para tareas de generacion de codigo sencillo en entornos con poca VRAM.
- Evaluacion comparativa de tecnicas de cuantizacion: su reducido tamano lo hace idoneo para medir el impacto de cuantizaciones (GGUF, int8, etc.) en calidad y latencia antes de aplicar las mismas tecnicas a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog oficial de Qwen2.5 para resultados detallados de evaluacion, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1 GB para los pesos (0,49B parametros x 2 bytes) mas la cache KV y overhead, en torno a 1,5-2 GB en total para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,5-0,7 GB para pesos; en 4 bits, aproximadamente 0,3-0,5 GB (estimacion basada en el tamano de parametros, no en datos oficiales).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; tambien ejecutable en CPU. GPUs de consumo como RTX 3060, RTX 4060 o superiores lo ejecutan con holgura. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo e incluso en CPU.
- Opciones de despliegue: transformers (libreria oficial), text-generation-inference (segun tags del Hub), y previsiblemente llama.cpp, Ollama o vLLM mediante conversion a GGUF o formatos compatibles, aunque no se confirma en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; la model card remite a la documentacion de Qwen para benchmarks de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B (este repo) | 0,49B | 32K | Apache 2.0 | Hugging Face (copia de usuario) |
| Qwen2.5-0.5B-Instruct (oficial) | 0,49B | 32K | Apache 2.0 | Hugging Face (Qwen) |
| Qwen2-0.5B | 0,49B | 32K | Apache 2.0 | Hugging Face (Qwen) |
| SmolLM2-360M | 360M | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar de la misma familia o de la categoria de modelos pequenos; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. La diferencia principal entre este repo y el oficial `Qwen/Qwen2.5-0.5B` es que se trata de una copia publicada por un usuario, con los mismos pesos y licencia, pero sin el respaldo de descargas ni likes del repositorio oficial.

## Limitaciones y advertencias

- Es un modelo base: la model card advierte explicitamente de que no se recomienda su uso directo para conversacion; requiere post-entrenamiento (SFT, RLHF, etc.) para tareas de chat.
- Riesgo de alucinacion: al ser un modelo de 0,49B sin ajuste de instrucciones, la probabilidad de generar contenido incorrecto o incoherente es alta en tareas complejas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse principalmente en ingles, puede presentar sesgos culturales y linguisticos.
- Limitaciones de idioma: la etiqueta del Hub solo declara ingles (`en`), aunque la model card de la familia menciona soporte multilingue; el rendimiento real en espanol u otros idiomas no esta verificado para este repo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una copia de usuario conviene verificar la procedencia y los pesos frente al repositorio oficial `Qwen/Qwen2.5-0.5B`.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una copia personal sin validacion de la comunidad; para produccion se recomienda usar el repositorio oficial de Qwen.
- Compatibilidad: requiere `transformers>=4.37.0`; versiones anteriores provocan el error `KeyError: 'qwen2'`.
- Contexto: aunque soporta 32K tokens, el rendimiento en contextos muy largos con un modelo de 0,49B puede degradarse notablemente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moltherm4/Qwen2.5-0.5B
- Repositorio oficial del modelo: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
