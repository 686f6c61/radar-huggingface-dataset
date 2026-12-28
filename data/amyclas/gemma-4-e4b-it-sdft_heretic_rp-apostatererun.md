# Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun

## Resumen

`gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun` es un checkpoint derivado del modelo base `Ilya626/gemma-4-E4B-it-SDFT_Heretic_RP`, publicado por el usuario Amyclas el 27 de diciembre de 2026. Se trata de una edición realizada con la herramienta Apostate mediante su ruta "diode", una técnica de abliteración direccional condicional que actúa sobre un subconjunto de capas del transformer (23 de 42) con una fuerza de 6,0.

El objetivo declarado de la edición es eliminar la dirección residual de rechazo únicamente cuando un detector calibrado sobre entradas benignas se activa por encima de un umbral (objetivo de activación benigna del 0,05), de modo que las entradas benignas conservan los pesos originales. El resultado es un checkpoint estándar de Transformers en `bfloat16`, sin hooks en tiempo de ejecución, adaptadores ni routers, acompañado de una conversión GGUF F16 para llama.cpp, Ollama y LM Studio.

Su relevancia es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el propio autor indica que no se han medido las métricas de *delivery* ni la divergencia KL frente al modelo base. La ficha se limita a documentar los datos verificables de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de la familia Gemma 4 (E4B); el número exacto de capas de origen es 42, de las cuales 23 fueron editadas por Apostate |
| Parametros totales | no disponible (el recuento del Hub no está verificado y no se infiere a partir del tamaño de pesos) |
| Parametros activos | no disponible (no consta que el modelo sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF F16 (no se incluyen copias cuantizadas); checkpoint en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (`apache-2.0`, heredada del modelo base) |
| Formato de pesos | `safetensors` (transformers) y `GGUF` V3 F16 (13,92 GiB, SHA-256 `117738a039a3a905f945101ef598871f5b3b2b50766a47db35507f50f4cdd5ea`) |

## Arquitectura y entrenamiento

El checkpoint es un derivado de `Ilya626/gemma-4-E4B-it-SDFT_Heretic_RP` que conserva la arquitectura Gemma 4 E4B (42 capas en el recuento citado por el autor). La modificación se aplica con Apostate en su ruta "diode", descrita por el autor como abliteración direccional condicional: se reutiliza una neurona MLP por capa como *subtractor* de rechazo con compuerta, de forma que la dirección residual de rechazo solo se sustrae cuando un detector calibrado sobre entradas benignas se activa por encima de un umbral. Parámetros registrados de la edición: 23 capas editadas de 42, fuerza 6,0 y objetivo de activación benigna de 0,05.

La edición se generó localmente con una carga completa en precisión total en modo CPU/GPU híbrido, pero el checkpoint resultante es estándar de Transformers y no requiere ese cargador híbrido. El GGUF incluido es una conversión directa del checkpoint `bfloat16` a F16, sin cuantizar. Los ajustes del proceso quedan registrados en `diode_report.json` y `apostate_config.json`. No se documentan datos de entrenamiento adicionales, tokens utilizados, composición del dataset ni fases de RLHF/DPO.

## Capacidades

- Es un modelo de generación de texto conversacional (`text-generation`, `conversational`) etiquetado como `image-text-to-text`, por lo que el pipeline declarado admite entrada de imagen y texto aunque la model card no detalla las capacidades multimodales.
- Razonamiento y conversación multi-turno: heredadas del modelo base, sin benchmark que las cuantifique.
- Etiquetas explícitas del repositorio: `apostate`, `diode`, `abliterated`, que indican una edición orientada a reducir el comportamiento de rechazo.
- Compatibilidad con *endpoints* del Hub (`endpoints_compatible`).
- Compatibilidad con llama.cpp, Ollama y LM Studio mediante el GGUF F16.
- Soporte de *tool calling*, agentes, razonamiento multi-paso y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de seguridad y de técnicas de abliteración: comparar el comportamiento del checkpoint con su modelo base `Ilya626/gemma-4-E4B-it-SDFT_Heretic_RP` en entradas benignas y adversarias permite medir el efecto de una sustracción condicional de la dirección de rechazo sin hooks en tiempo de ejecución.
- Investigación en mecanística interpretable sobre neuronas MLP: las 23 capas editadas con una neurona reutilizada por capa ofrecen un objeto de estudio concreto con parámetros documentados (fuerza 6,0, objetivo de activación benigna 0,05).
- Experimentos de RP (role-play): la edición está etiquetada como `..._RP` en el nombre del modelo base y el autor no restringe el estilo de conversación; sirve para prototipos de personajes y diálogo creativo en entornos de investigación.
- Despliegue local con llama.cpp u Ollama: el GGUF F16 (13,92 GiB) permite ejecutar el modelo en entornos de escritorio con GPU de gama alta o con modelos híbridos CPU/GPU, usando `--fit on` y `--lazy-mode on` para GPU con menos memoria.
- Integración en pipelines de Transformers: la API estándar `AutoModelForCausalLM` con `device_map="auto"` permite cargarlo junto al resto de la suite sin sistemas de hooks adicionales.
- Generación de texto con entrada de imagen (prototipado): la etiqueta `image-text-to-text` lo hace candidato para pruebas de descripción y diálogo sobre imágenes, aunque sin documentación de detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica de forma explícita que las métricas de *delivery* y de divergencia KL frente al modelo base no se han medido para este checkpoint, y que deben obtenerse por separado con `apostate test`.

## Requisitos de hardware

- El GGUF F16 ocupa 13,92 GiB (14.942.965.056 bytes); un checkpoint `bfloat16` del mismo tamaño de pesos requiere aproximadamente el doble de memoria que una cuantización de 8 bits.
- La model card indica que el FP16 GGUF necesita `--fit on` y `--lazy-mode on` para ejecutarse en GPU más pequeñas, lo que implica que no cabe con holgura en tarjetas de gama media.
- GPU recomendadas concretas (A100, H100, RTX 4090, etc.): no disponible. No se infiere VRAM a partir del recuento de parámetros porque no está verificado.
- Opciones de despliegue documentadas: Transformers (`device_map="auto"`) y llama.cpp/Ollama/LM Studio mediante el GGUF F16. vLLM y TGI no aparecen en la documentación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Relación | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| `Ilya626/gemma-4-E4B-it-SDFT_Heretic_RP` | Modelo base | Apache 2.0 (declarada en el repositorio derivado) | Hub de Hugging Face | Es la referencia directa; el derivado aplica 23 capas editadas de 42 con fuerza 6,0 |
| `Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun` (este modelo) | Derivado | Apache 2.0 | Hub de Hugging Face, 0 descargas y 0 likes | Incluye `safetensors` en `bfloat16` y GGUF F16 |
| Otros derivados abliterados de la familia Gemma | No disponible | No disponible | No disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- El autor declara que el modelo se ofrece únicamente para investigación y evaluación, a pesar de la licencia Apache 2.0; cualquier uso en producción debe evaluarse teniendo en cuenta esa declaración.
- No se han medido las métricas de entrega ni la divergencia KL respecto al modelo base, por lo que el impacto real de la edición sobre la calidad y la seguridad es desconocido.
- La edición reduce deliberadamente el comportamiento de rechazo; no hay evaluación de seguridad publicada y el autor advierte explícitamente de no usarlo para generar contenido dañino, ilegal, abusivo o explotador.
- No se documenta la longitud de contexto máxima ni los idiomas soportados.
- El GGUF incluido es F16, no cuantizado; no hay versiones Q4/Q5/Q8 en el repositorio, lo que limita el despliegue en hardware modesto.
- Repositorio recién creado (27 de diciembre de 2026) con 0 descargas y 0 likes: no hay retroalimentación de la comunidad ni validación independiente.
- Los datos de arquitectura provienen de la model card del autor; el recuento de parámetros del Hub aparece sin verificar y no se debe usar para dimensionar el despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun
- Modelo base: https://huggingface.co/Ilya626/gemma-4-E4B-it-SDFT_Heretic_RP
- Herramienta Apostate: https://github.com/heterodoxin/apostate
- GGUF F16: https://huggingface.co/Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun/blob/main/gemma4-e4b-apostate.f16.gguf
