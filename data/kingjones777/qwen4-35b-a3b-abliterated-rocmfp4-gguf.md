# kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo abliterado derivado de Qwen/Qwen4-35B-A3B, publicada por el usuario kingjones777. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos, optimizado específicamente para hardware AMD "Strix Halo" (Ryzen AI Max+ 395, gfx1151) mediante el formato ROCmFP4 y el motor de inferencia Super ROC.

La relevancia de esta ficha radica en dos aspectos. Primero, el proceso de construcción es técnicamente inusual: en lugar de recuantizar el GGUF abliterado del editor original (lo que apilaría un segundo redondeo de 4 bits), el autor reconstruyó los tensores afectados por la abliteración a partir de los pesos oficiales en BF16, identificando que la operación de abliteración consiste en proyectar un subespacio tridimensional del residual stream (de 2.048 dimensiones) fuera de 122 tensores concretos. Segundo, el modelo está diseñado para exprimir el hardware de memoria unificada de AMD, alcanzando 2.808 tok/s en prompt processing y 91,9 tok/s en generación con un drafter MTP.

El modelo hereda la licencia Apache 2.0 del modelo base y conserva capacidades de visión, tool calling y modo de razonamiento, según las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas SSM y mecanismo MTP; detalles completos no disponibles |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP4 (4 bits), imatrix, Q8_0 y BF16 en tensores concretos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. Según los tensores descritos en la model card, la arquitectura incluye atención con proyecciones Q/K/V y output, capas SSM (State Space Model), tensores de "hyper-connection", routers de expertos, expertos compartidos (shared experts) y una capa MTP (Multi-Token Prediction) que actúa como drafter para decodificación especulativa. También se menciona una tabla de embeddings n-gram y un tensor `ple_value`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

La innovación técnica principal de esta ficha es el proceso de abliteración y reconstrucción. El editor original publicó el modelo abliterado solo como dos GGUF mixtos sin pesos en precisión completa. El autor de esta cuantización comparó cada tensor del archivo `Mix-33G` con los pesos oficiales en BF16 y determinó que la abliteración equivale a proyectar un subespacio tridimensional (las mismas tres direcciones en todas las capas) fuera de todo peso que escriba al residual stream de 2.048 dimensiones. De los 882 tensores del modelo principal, 760 resultaron inalterados por la abliteración y se tomaron directamente de los pesos BF16 oficiales (idénticos byte a byte a los de la cuantización regular del autor); 122 tensores (`attn_output`, `ssm_out`, `ffn_down_exps`, `ffn_down_shexp`, `ple_value` y `token_embd`) se reconstruyeron a precisión completa como W − R Rᵀ W a partir de los pesos BF16. Las tres direcciones recuperadas concentran el 99,3 % de la energía de diferencia de los tensores de escritura en 8 bits, y dos estimaciones independientes coinciden con un coseno de 0,99998.

## Capacidades

- Generación de texto y razonamiento, según la etiqueta `text-generation` y las capacidades heredadas del modelo base.
- Capacidades de visión, indicadas por la etiqueta `vision`.
- Soporte de tool calling / function calling, indicado por la etiqueta `tool-calling`.
- Modo de razonamiento con etiquetas think, inferido de la etiqueta `qwen4exp` y del ecosistema Qwen4.
- Decodificación especulativa mediante capa MTP integrada, con aceptación de borradores del 64,9–68,4 % en las pruebas realizadas.
- Capacidades multilingües: no disponibles (el repositorio no declara idiomas).
- Comportamiento "uncensored"/abliterado: la alineación de seguridad está sustancialmente reducida y el modelo cumple con solicitudes que el original rechazaría.

## Casos de uso

- Investigación en interpretabilidad y mecanismos de rechazo: el modelo permite estudiar cómo se comporta un modelo sin alineación de seguridad, comparando sus respuestas con las del Qwen4-35B-A3B original en tareas de refusal y robustez.
- Red teaming y evaluación de seguridad: útil para generar ataques y casos límite en pipelines de evaluación de robustez, dado que el modelo produce respuestas que el original censuraría.
- Inferencia local en equipos AMD Strix Halo: con 35,6 GB de repo y cuantización de 4 bits, cabe en la memoria unificada de 128 GiB de un Ryzen AI Max+ 395, alcanzando 91,9 tok/s de generación con drafter MTP y 2.808 tok/s de prompt processing.
- Asistentes de código y agentes con tool calling en entornos de desarrollo: el soporte de function calling y la ventana de contexto (no disponible) permiten integrarlo en pipelines de CI/CD o asistentes de IDE en hardware AMD.
- Procesamiento de documentos con visión: la etiqueta `vision` sugiere capacidad de análisis de imágenes, aplicable a extracción de información de capturas o documentos escaneados en local.
- Estudio de cuantización y reconstrucción de pesos: el método documentado (proyección de subespacio recuperada de diferencias entre BF16 y GGUF) sirve como referencia para reconstruir modelos abliterados sin apilar cuantizaciones.
- Despliegue en servidores de inferencia con Super ROC o llama.cpp: el formato GGUF y la compatibilidad con ROCm/Vulkan permiten servir el modelo en hardware AMD con motores como llama.cpp o Super ROC.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Los únicos datos publicados son de velocidad de inferencia en un Ryzen AI Max+ 395 (gfx1151, 128 GiB), sobre un prompt de 3.231 tokens, temperatura 0, caché fría y media de 2 rondas:

| Configuracion | Prompt processing | Generacion |
|---|---:|---:|
| Este archivo + overlay, Super ROC 0.22.1, drafter MTP | 2.808 tok/s | 91,9 tok/s |
| `Mix-33G` del editor, llama.cpp Vulkan, MTP, 2 draft tokens | 931 tok/s | 72,2 tok/s |
| `Mix-33G` del editor, llama.cpp ROCm, MTP, 2 draft tokens | 1.122 tok/s | 68,3 tok/s |
| Valores del editor re-codificados para Super ROC, MTP | 2.151 tok/s | 87,3 tok/s |
| Qwen4 ROCmFP4 regular + overlay, Super ROC, MTP (referencia) | 2.822 tok/s | 98,6 tok/s |

En nueve prompts adicionales (256 tokens generados, temperatura 0), este archivo promedió 90,6 y 90,9 tok/s frente a 89,0 y 89,3 tok/s del archivo regular, con aceptación de borradores del 67,4 % y 67,0 % respectivamente.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 35,6 GB; la cuantización ROCmFP4 de 4 bits requiere aproximadamente esa cifra de memoria unificada o VRAM para cargar los pesos completos.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151) con 128 GiB de memoria unificada, hardware objetivo del build; también compatible con GPUs AMD con ROCm y con Vulkan vía llama.cpp.
- Cabe en GPU de consumo: sí, en equipos con al menos ~36 GB de memoria disponible, como el Ryzen AI Max+ 395 o GPUs con 48 GB de VRAM; no cabe en GPUs de 24 GB sin offloading.
- Opciones de despliegue: Super ROC 0.22.1 (motor del autor), llama.cpp (ROCm o Vulkan), y presumiblemente otros motores GGUF; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 2.808 tok/s de prompt processing y 91,9 tok/s de generación con drafter MTP en el hardware objetivo; sin drafter, la model card indica que ambos archivos (abliterado y regular) corren a la misma velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF (este) | 35B totales / 3B activos | no disponible | 91,9 tok/s gen, 2.808 tok/s prompt (Strix Halo) | apache-2.0 | Hugging Face, 15.122 descargas |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales / 3B activos | no disponible | no disponible | apache-2.0 | Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF (`Mix-33G`) | 35B totales / 3B activos | no disponible | 68,3–72,2 tok/s gen en llama.cpp (Strix Halo) | apache-2.0 | Hugging Face |
| Qwen4 ROCmFP4 regular (referencia del autor) | 35B totales / 3B activos | no disponible | 98,6 tok/s gen, 2.822 tok/s prompt (Strix Halo) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está abliterado: su alineación de seguridad está sustancialmente reducida y cumplirá con solicitudes dañinas, poco éticas, ofensivas o ilegales que el original rechazaría. Es imprescindible añadir capas propias de moderación y prevención de abuso antes de cualquier despliegue.
- El comportamiento de rechazo no se midió en este archivo; las cifras de refusal y capacidades del editor se midieron en su modelo de precisión completa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni benchmarks de calidad para este archivo.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; el repositorio no declara idiomas ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 heredada del modelo base; el uso debe cumplir la licencia y la legislación aplicable. Los autores no aceptan responsabilidad por mal uso.
- Los parámetros (35B totales / 3B activos) provienen del nombre del modelo y el recuento está sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La velocidad reportada depende del drafter MTP y de la aceptación de borradores; sin drafter el rendimiento es menor.
- El modelo está optimizado para hardware AMD Strix Halo; en otras plataformas el rendimiento puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF abliterado del editor original: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Motor Super ROC: https://github.com/kingjones30/superroc
