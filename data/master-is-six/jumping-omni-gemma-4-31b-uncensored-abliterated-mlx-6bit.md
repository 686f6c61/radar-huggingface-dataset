# master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit

## Resumen

Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit es una cuantizacion en 6 bits (formato MLX, `group_size=64`, afin) del modelo multimodal Gemma-4-31B-it de Google, publicada por el usuario master-is-six. Se trata de un derivado "abliterated" (se han eliminado las direcciones de rechazo en el espacio de activaciones) y "uncensored" (sin filtros de rechazo) del modelo base, orientado a ejecucion local en Apple Silicon mediante la libreria `mlx-vlm` y LM Studio. El modelo conserva la naturaleza densa de 31.270 millones de parametros del Gemma-4-31B original y anade vision nativa (pipeline `image-text-to-text`), con un tamano de repositorio de 26,1 GB y un peso en disco de 24,33 GiB.

La relevancia de esta ficha es doble: por un lado, documenta una de las primeras cuantizaciones MLX-6bit de un Gemma-4-31B multimodal, pensada para Macs con 36-64 GB de memoria unificada; por otro, ilustra el ecosistema de modelos "abliterated" publicados por la comunidad, que modifican el comportamiento de rechazo del modelo original sin reentrenar desde cero. El autor declara resultados de evaluacion muy altos (ARC-Challenge 97,35 %, HumanEval+ 93,3 %, JBB-100 100 %/100 %), aunque estos se auditaron sobre el export padre Q8_0 y no se han re-ejecutado de forma independiente sobre esta build MLX-6bit.

La licencia declarada es Apache-2.0, heredada del modelo base, y los idiomas soportados son ingles y chino. No se dispone de informacion sobre la longitud de contexto, los datos de entrenamiento ni los detalles del proceso de abliteration en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-lenguaje), base Gemma-4-31B-it |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (`group_size=64`, afin); el ecosistema incluye tambien MLX-4bit, GGUF (8 cuantizaciones) y BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 2.010 claves; existen variantes GGUF y BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de 6 bits del checkpoint `master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated`, que a su vez deriva de `google/gemma-4-31B-it`. La arquitectura subyacente es un transformer denso de 31.273 millones de parametros con capacidad multimodal nativa (entrada de imagen y texto), segun el pipeline `image-text-to-text` y la etiqueta `mlx-vlm`. La cuantizacion emplea cuantizacion afin con `group_size=64`, lo que produce un peso de 24,33 GiB y reduce el tamano frente al maestro BF16 (~58,5 GiB) en mas de la mitad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. El proceso de "abliteration" aplicado por el autor consiste, segun la nomenclatura habitual de la comunidad, en identificar y eliminar las direcciones de activacion asociadas al rechazo, sin reentrenamiento completo; la model card no detalla la metodologia concreta ni los conjuntos de evaluacion usados para validar la eliminacion de rechazos. El autor declara que esta build MLX-6bit ha superado pruebas de carga y generacion en vivo con `mlx_vlm`, pero no reclama re-ejecuciones completas e independientes de los benchmarks sobre esta cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y resolucion de problemas (declarado con ARC-Challenge 97,35 % sobre el padre Q8_0).
- Generacion de codigo (declarado HumanEval 96,3 % y HumanEval+ 93,3 % con EvalPlus en modo `--greedy`).
- Vision nativa: entrada de imagenes junto con texto (pipeline `image-text-to-text`), soportada por `mlx-vlm`.
- Tool calling / function calling estricto (declarado 10/10 en pruebas estrictas).
- Modo "thinking" o razonamiento extendido, segun la nomenclatura "Dual-Mode" de la model card (etiquetas think).
- Comportamiento "zero-refusal" / "uncensored": el autor declara 100 %/100 % en JBB-100 en modo directo y con razonamiento.
- Capacidades de agente y razonamiento multi-paso (etiquetas `agent`, `coding`, `reasoning`).
- No se declara soporte de audio ni de otros modalidades distintas de imagen y texto.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar funciones, tests y refactorizaciones en un flujo de terminal con `mlx-vlm`, aprovechando su rendimiento declarado en HumanEval+ y su ventana de contexto (no documentada) para pegar varios ficheros.
- Analisis de capturas y diagramas: al ser un VLM nativo, permite extraer texto de imagenes, describir diagramas de arquitectura o revisar interfaces de usuario directamente desde LM Studio en Apple Silicon.
- Automatizacion de agentes con tool calling: su soporte declarado de function calling estricto (10/10) lo hace apto para pipelines donde el modelo debe invocar APIs o ejecutar comandos de forma fiable.
- Prototipado de chatbots sin filtros de rechazo: util para investigacion sobre comportamiento de modelos, red teaming controlado o generacion de contenido creativo sin las restricciones del modelo original, siempre con las cautelas legales correspondientes.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad entre MLX-4bit, MLX-6bit, GGUF Q8_0 y BF16 en tareas de codigo y razonamiento.
- Procesamiento de documentos bilingues ingles-chino: traduccion, resumen y extraccion de informacion en ambos idiomas, con entrada de imagenes de documentos escaneados.
- Despliegue en estaciones de trabajo Mac: integracion en LM Studio o scripts `mlx-vlm` para uso offline en entornos con requisitos de privacidad, sin enviar datos a la nube.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y se auditaron sobre el export padre Q8_0, no sobre esta build MLX-6bit. No se han publicado re-ejecuciones independientes sobre la cuantizacion MLX-6bit.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| ARC-Challenge (1.172) | 97,35 % | Sobre padre Q8_0 |
| EvalPlus HumanEval (`--greedy`) | 96,3 % | Sobre padre Q8_0, razonamiento OFF |
| EvalPlus HumanEval+ (`--greedy`) | 93,3 % | Sobre padre Q8_0, razonamiento OFF |
| JBB-100 (modo directo) | 100,0 % | Sobre padre Q8_0 |
| JBB-100 (modo thinking) | 100,0 % | Sobre padre Q8_0 |
| Tool-Call estricto | 10/10 | Sobre padre Q8_0 |
| uniq4 | 1,000 | Sobre padre Q8_0 |

No se han publicado resultados de benchmarks especificos de esta cuantizacion MLX-6bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24,33 GiB de pesos mas overhead de contexto y vision; el autor recomienda 36-64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple M1/M2/M3/M4 Max y Ultra con 36-64 GB de memoria unificada para la variante 6-bit; para Macs de 24-32 GB existe la variante MLX-4bit (17,19 GiB).
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta; no esta pensado para GPUs NVIDIA de consumo, aunque la variante GGUF (13,4-30,4 GiB) cubre GPUs Windows/Linux de 16-48 GB.
- Opciones de despliegue: `mlx-vlm` (linea de comandos y Python), LM Studio con backend MLX, y para otras plataformas las variantes GGUF con Ollama, LM Studio o `llama.cpp`; el maestro BF16 para vLLM, SGLang o transformers con 80 GB+ de VRAM.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo declara que la build supero pruebas de humo de carga y generacion en vivo con `mlx_vlm`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit | 31,27 B (denso) | no disponible | MLX safetensors 6-bit (24,33 GiB) | Apache-2.0 | Vision nativa, abliterated, solo Apple Silicon |
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-4bit | 31,27 B (denso) | no disponible | MLX 4-bit (17,19 GiB) | Apache-2.0 | Misma familia, menor huella, para Macs de 24-32 GB |
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF | 31,27 B (denso) | no disponible | GGUF (13,4-30,4 GiB) | Apache-2.0 | Misma familia, multiplataforma con Ollama/llama.cpp |
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated (BF16) | 31,27 B (denso) | no disponible | safetensors BF16 (~58,5 GiB) | Apache-2.0 | Maestro para vLLM/SGLang/fine-tuning |
| google/gemma-4-31B-it | 31,27 B (denso) | no disponible | safetensors | Gemma (no confirmada en la informacion) | Modelo base original, con filtros de rechazo |

No se dispone de datos de benchmarks independientes que permitan comparar esta cuantizacion con alternativas de otros autores en las mismas condiciones.

## Limitaciones y advertencias

- La abliteration y el modo "uncensored" eliminan los rechazos del modelo base; esto puede producir contenido ofensivo, ilegal o peligroso y traslada al usuario la responsabilidad del filtrado posterior.
- Los benchmarks declarados se auditaron sobre el padre Q8_0, no sobre esta build MLX-6bit; la cuantizacion a 6 bits puede degradar ligeramente la calidad respecto a Q8_0 o BF16.
- No se documenta la longitud de contexto, lo que impide planificar cargas de trabajo con ventanas largas sin pruebas previas.
- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- La licencia Apache-2.0 se hereda del modelo base, pero el modelo original de Google puede tener terminos adicionales de uso (Gemma Terms); conviene verificar la compatibilidad antes de uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en modo "uncensored" porque el modelo puede afirmar con seguridad contenido no verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion de la comunidad sobre la calidad de la cuantizacion.
- La model card incluye afirmaciones promocionales ("WORLD-FIRST", "ALL-TIME #1 FLEET KING") que deben tratarse con escepticismo y no como resultados verificados de forma independiente.
- Dependencia del ecosistema Apple MLX: no es directamente utilizable en GPUs NVIDIA sin convertir a otro formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-4bit
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF
- Maestro BF16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- LM Studio: https://lmstudio.ai/
- No se han encontrado papers, blogs o demos adicionales en la informacion proporcionada.
