# eval-apply/silvann_tq_D4_qwen3.5_2b

## Resumen

silvann_tq_D4_qwen3.5_2b es un empaquetado cuantizado del modelo Qwen/Qwen3.5-2B, publicado por el usuario eval-apply para el motor de inferencia SiLVANN (Eval-Apply GPU Interpreter y su librería de redes neuronales). No se trata de un modelo nuevo ni de un fine-tuning: los pesos del modelo base de Qwen se han recodificado a un formato propietario denominado `silvann-packed-v3`, en el que cada matriz de capa se almacena a 4 bits por peso mediante TurboQuant con escala por fila, mientras que el embedding y la cabeza de salida se mantienen a 8 bits y las normas y tensores pequeños se conservan sin pérdida.

La motivación del autor es explícita: permitir que un modelo de 2.000 millones de parámetros se ejecute en un teléfono móvil dentro del espacio libre de memoria disponible. Por ello se eliminan la torre de visión y la capa de predicción multi-token, quedando un modelo exclusivamente de texto de aproximadamente 1,7 GB. El repositorio incluye `pack.json` con la descripción del códec y la política de anchura por tensor, `layers/NNN/` con los registros de cada capa y `global.pkl` con embedding, cabeza y norma final.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización agresiva (4 bits con rotación Hadamard bloqueada y signos) aplicada a un transformer denso; por otro, advierte de que el formato solo es legible por el runtime de SiLVANN, no por transformers, lo que limita su uso a ese ecosistema concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-2B); sin capa de predicción multi-token ni torre de visión en este empaquetado |
| Parametros totales | 2B (heredados del modelo base; el empaquetado excluye visión y MTP) |
| Parametros activos | No aplica (modelo denso, sin expertos; el sufijo D4 indica "dense 4") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Matrices de capa a 4 bits por peso (TurboQuant, escala por fila, rotación Hadamard y signos bloqueada); embedding y cabeza a 8 bits; normas y tensores pequeños sin pérdida |
| Idiomas soportados | No disponible (heredados del modelo base, no documentados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `silvann-packed-v3` (pack.json + layers/NNN/ + global.pkl); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer denso de 2.000 millones de parámetros desarrollado por el equipo Qwen. Este repositorio no entrena ni afina nada: únicamente transforma el almacenamiento de los pesos. La innovación técnica reside en el códec TurboQuant: cada matriz de capa se cuantiza a 4 bits por peso con una escala por fila y se rota a lo largo de su eje de entrada mediante una rotación de Hadamard y signos por bloques, una técnica habitual para reducir el error de cuantización distribuyendo la energía de los valores antes de redondear. El embedding y la cabeza de salida, que el modelo base tiene atados (tied), se guardan a 8 bits; el resto de tensores pequeños (normas) se mantienen en precisión original.

El autor declara una validación frente al forward de los pesos originales en Hugging Face: la continuación greedy coincide token a token y los cinco logits superiores difieren 0,35 de media. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque no se ha reentrenado el modelo. El empaquetado excluye explícitamente la torre de visión y la capa de predicción multi-token para ajustarse al espacio de memoria de un teléfono.

## Capacidades

- Generación de texto: conserva las capacidades del modelo base Qwen3.5-2B en tareas de lenguaje natural.
- Razonamiento y matemáticas: heredadas del modelo base, sin evaluación específica publicada en este repositorio.
- Generación de código: presumiblemente heredada del base, aunque no se documenta en la model card.
- Sin visión: la torre de visión se ha eliminado del empaquetado.
- Sin predicción multi-token: la capa MTP también se ha excluido.
- Tool calling y function calling: no documentado en la model card; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: no documentado; depende de los idiomas del modelo base.
- Modo thinking: no documentado en este empaquetado.

## Casos de uso

- Inferencia en dispositivos móviles Android: el caso de uso principal declarado por el autor. El modelo se ejecuta en Termux sobre un Razer Edge (Snapdragon G3x Gen 1) a 7,0-7,7 tokens por segundo con multiplicación entera (`SILVANN_ARM_INT8=1`) y 4,5 tokens por segundo sin ella, con un peso de aproximadamente 1,7 GB.
- Prototipado de asistentes de texto offline: al no requerir conexión ni GPU dedicada, permite construir asistentes de conversación que funcionan íntegramente en el dispositivo, útil en entornos sin conectividad o con requisitos de privacidad estrictos.
- Evaluación de técnicas de cuantización extrema: sirve como referencia reproducible para investigadores que quieran medir el impacto de 4 bits con rotación Hadamard frente a otros esquemas, dado que el autor publica la comparación de logits contra los pesos originales.
- Despliegue en CPU de bajo coste: el autor reporta 7,6 tokens por segundo en cuatro hilos de un Xeon E5-2680 v4, lo que permite usar el modelo en servidores sin GPU para tareas de generación de texto de baja concurrencia.
- Generación de texto en aplicaciones de escritorio con recursos limitados: cualquier aplicación que integre el runtime SiLVANN puede cargar el modelo sin necesidad de una GPU dedicada.
- Educación y demostraciones: el formato abierto y la licencia Apache 2.0 facilitan su uso en cursos y talleres sobre cuantización e inferencia en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor únicamente reporta métricas de rendimiento de inferencia y una comparación de fidelidad frente a los pesos originales:

| Metrica | Valor |
|---|---|
| Coincidencia de token greedy vs. pesos originales | Token a token |
| Diferencia media en los cinco logits superiores | 0,35 |
| Throughput en Razer Edge (Snapdragon G3x Gen 1), SILVANN_ARM_INT8=1 | 7,0-7,7 tokens/s |
| Throughput en Razer Edge sin multiplicación entera | 4,5 tokens/s |
| Throughput en CPU Xeon E5-2680 v4 (4 hilos) | 7,6 tokens/s |
| Tamano del repositorio | 1,7 GB |

## Requisitos de hardware

- VRAM estimada: no aplica en el caso móvil; el modelo está pensado para ejecutarse en CPU y en GPU integrada. En el caso de GPU dedicada, el peso de 1,7 GB cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: no documentadas por el autor; el runtime SiLVANN se describe como "GPU Interpreter", pero las mediciones publicadas son en CPU (ARM y x86).
- GPU de consumo: sí cabe en cualquier GPU de consumo con 4 GB o más de VRAM, aunque no se han publicado mediciones en ese escenario.
- Opciones de despliegue: exclusivamente el runtime de SiLVANN. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `silvann-packed-v3` no es legible por transformers.
- Latencia y throughput: 7,0-7,7 tokens/s en un Snapdragon G3x Gen 1 con enteros de 8 bits y 4,5 tokens/s sin ellos; 7,6 tokens/s en cuatro hilos de Xeon E5-2680 v4.
- Almacenamiento: aproximadamente 1,7 GB para los pesos empaquetados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| silvann_tq_D4_qwen3.5_2b | 2B | No disponible | silvann-packed-v3 | Apache 2.0 | Hugging Face (144 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de modelos 2B | 2B | Depende del base | GGUF | Depende del base | Amplia, compatible con llama.cpp/Ollama |

La comparación relevante es con el propio modelo base: este empaquetado reduce el tamaño a aproximadamente 1,7 GB y permite ejecución móvil, a costa de eliminar visión y MTP y de quedar atado al runtime SiLVANN. Frente a cuantizaciones GGUF equivalentes en bits, la ventaja es el tamaño y la portabilidad a Android; la desventaja es la falta de compatibilidad con el ecosistema estándar.

## Limitaciones y advertencias

- Formato propietario: los pesos solo son legibles por el runtime de SiLVANN; no funcionan con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Pérdida de capacidades: la torre de visión y la capa de predicción multi-token se han eliminado, por lo que el modelo es exclusivamente de texto.
- Cuantización agresiva a 4 bits: aunque el autor reporta una diferencia media de 0,35 en los cinco logits superiores, no se han publicado evaluaciones en benchmarks estándar (MMLU, HumanEval, GSM8K) que cuantifiquen la degradación en tareas reales.
- Sesgos: no documentados; se heredan los del modelo base Qwen3.5-2B, que no se describen en la model card.
- Riesgo de alucinación: no evaluado en este empaquetado; es de esperar un comportamiento similar al del modelo base, sin datos concretos.
- Idiomas: no documentados; la model card no especifica qué idiomas conserva el empaquetado.
- Contexto: no documentado; se desconoce si el empaquetado preserva la ventana de contexto completa del modelo base.
- Licencia: Apache 2.0, que permite uso comercial, pero el autor recuerda que todo el crédito del modelo pertenece al equipo Qwen y que se aplica la licencia original.
- Madurez: el soporte en Android se describe como experimental (`docs/android.md`), y el repositorio tiene 0 likes y 144 descargas, lo que sugiere poca validación por parte de la comunidad.
- Dependencia de un único mantenedor: el runtime SiLVANN y el formato están controlados por eval-apply, sin garantías de soporte a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eval-apply/silvann_tq_D4_qwen3.5_2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
