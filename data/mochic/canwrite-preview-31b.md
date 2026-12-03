# MochiC/CanWrite-Preview-31B

## Resumen

CanWrite-Preview-31B (nombre comercial "会写？", que se traduce como "¿sabe escribir?") es un ajuste fino del modelo base google/gemma-4-31B desarrollado por el usuario MochiC, orientado especificamente a la escritura creativa en chino, en particular a la redaccion de novelas web (webnovel). El modelo parte del checkpoint base puro de Gemma 4, sin pasar por la fase de RLHF del modelo instruct, para evitar los vicios de estilo de asistente conversacional (muletillas, formalismos y cierres de cortesia) que degradan la prosa narrativa.

La propuesta del autor es que el modelo no invente historias desde cero, sino que transforme esqueletos argumentales detallados (细纲), esquemas gruesos (粗纲) o borradores toscos en texto narrativo coherente. Con 31.273.086.512 parametros (unos 31B) y licencia Apache 2.0, se posiciona como una alternativa especializada frente a modelos generalistas de tamano similar, a costa de renunciar a capacidades de codigo y de limitar sus idiomas a chino e ingles.

El modelo se publico a finales de noviembre de 2026 como version "Preview", con la advertencia explicita de que el autor esta preparando una segunda iteracion con datos y pipeline de evaluacion reconstruidos. Su relevancia actual radica en que aborda un nicho poco cubierto (prosa larga en chino con control de continuidad fisica y de estado de personajes) mediante SFT con LoRA y una fase posterior de DPO + RPO con muestras negativas especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, multimodal image-text-to-text en el modelo base) |
| Parametros totales | 31.273.086.512 (31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan `--max-model-len 8192` y `-c 8192` |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q6_K, Q8_0; BF16 para pesos completos |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 62,6 GB); GGUF en repositorios separados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base google/gemma-4-31B, un transformer decoder-only de la familia Gemma 4 que en su version original es multimodal (image-text-to-text). Durante el ajuste fino se congelo el modulo de vision y el vocabulario convencional, y solo se entrenaron las capas LoRA del modulo de lenguaje (`r=32, alpha=64`) junto con los embeddings de 6 tokens de control de conversacion propios de Gemma 4. El entrenamiento se hizo en BF16.

El pipeline consta de dos fases. La primera es un SFT con LoRA sobre datos que, segun el autor, no incluyen ninguna destilacion de texto generado por otros modelos: la supervision de prosa proviene exclusivamente de novelas chinas escritas por autores humanos, complementadas con datos de logica y comprension lectora en chino para preservar capacidades de razonamiento, y sin datos de codigo. La segunda fase aplica DPO + RPO con muestras negativas construidas a proposito: incoherencias de estado fisico en tramos cortos, muletillas tipicas de IA, adiciones argumentales no solicitadas y comparativas de segmentacion por lineas en blanco. Ambas fases cubren los modos con y sin razonamiento.

La innovacion principal no es arquitectonica sino de formato: el modelo conserva el modo de "pensamiento" de Gemma 4, con un bloque `<|channel>thought` en el que el modelo resume el estado previo, los nodos del esqueleto y el orden de avance antes de redactar. El autor recomienda activarlo (`enable_thinking=True`) para tareas de expansion y de escritura a partir de esqueleto, y advierte de que al desactivarlo el modelo tiende a tratar el borrador como texto previo y continuarlo en lugar de reescribirlo.

## Capacidades

- Generacion de prosa narrativa larga en chino: capitulos de 1.500 a 2.000 caracteres en una sola pasada con `max_new_tokens=4096`.
- Escritura a partir de esqueleto detallado (细纲): convierte una lista de nodos argumentales en texto continuo respetando el orden de los acontecimientos.
- Expansion de borradores toscos (粗稿扩写): reescribe un texto esquematico en prosa completa.
- Continuacion con restricciones fisicas o de escena explicitas: el autor incluye un ejemplo de pelea en un callejon con un personaje manco y otro con una herida incapacitante, donde el modelo mantiene la coherencia de las limitaciones.
- Modo de razonamiento previo (`enable_thinking=True`) con resumen del estado narrativo en el bloque `<|channel>thought`, y modo directo (`enable_thinking=False`) para escritura secuencial simple.
- Verificacion de estado previo y posterior entre fragmentos (consistencia de escena y de logica de personajes), segun la descripcion del entrenamiento.
- Capacidades multilingues limitadas a chino e ingles.
- No entrena ni declara soporte de tool calling, function calling, agentes multi-paso, vision operativa tras el ajuste, audio ni otras modalidades.

## Casos de uso

- Serializacion de novelas web por capitulos: el modelo recibe el esqueleto del capitulo y el resumen del anterior, y produce el texto completo con continuidad de escena, lo que encaja con el flujo de publicacion diaria de las plataformas de webnovel chinas.
- Expansion de borradores de autor: un escritor entrega un parrafo esquematico con los golpes de la escena y el modelo lo convierte en prosa publicable, reduciendo el tiempo de redaccion sin cambiar la estructura argumental.
- Continuacion de manuscritos con contexto amplio: gracias a la ventana de 8.192 tokens usada en los ejemplos de despliegue, se puede inyectar el capitulo anterior completo y varias fichas de personaje para mantener la coherencia.
- Correccion de continuidad narrativa: el modo de pensamiento permite pedir al modelo que contraste el estado fisico y las posesiones de los personajes antes de escribir, util en sagas con muchos capitulos y objetos recurrentes.
- Generacion de escenas de accion con restricciones verificables: el modelo respeta limitaciones como heridas, numero de atacantes o geometria del espacio, lo que sirve para escenas de artes marciales o suspense donde la fisica debe cuadrar.
- Localizacion y adaptacion al ingles: al declarar soporte de ingles, puede emplearse para producir versiones en ingles de pasajes escritos originalmente en chino, aunque sin garantia de calidad literaria equivalente.
- Prototipado rapido de tramas: dado un esquema grueso, el modelo expande varias variantes de una misma escena para que el autor elija, con control de temperatura entre 0,6 y 0,85.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones literarias, y solo aporta dos muestras cualitativas de generacion directa sin edicion humana.

## Requisitos de hardware

- Pesos completos en BF16: aproximadamente 62,6 GB, por encima de cualquier GPU de consumo; requiere A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`.
- Cuantizacion Q4_K_M: unos 19 GB segun el autor, ejecutable en una GPU de 24 GB (RTX 3090, RTX 4090) o en un Mac con 32 GB de memoria unificada.
- Cuantizaciones Q6_K y Q8_0: disponibles en el repositorio GGUF oficial y en el de bartowski; Q8_0 se acerca al tamano de los pesos originales y exige mas de 24 GB.
- Despliegue soportado: transformers, vLLM (`--reasoning-parser gemma4`), llama.cpp (`llama-server --jinja`), Ollama y LM Studio.
- Contexto de servicio recomendado en los ejemplos: 8.192 tokens (`--max-model-len 8192`, `-c 8192`).
- Latencia y throughput: no disponibles; el autor no publica mediciones de tokens por segundo.
- Parametros de muestreo recomendados: `temperature=0.75`, `top_p=0.92`, `top_k=50`, `repetition_penalty=1.05`, `max_new_tokens=4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CanWrite-Preview-31B | 31B | no disponible (ejemplos a 8.192) | Escritura creativa en chino, ajuste sobre Gemma 4 base | Apache 2.0 | Hugging Face, GGUF oficial y de terceros |
| google/gemma-4-31B (base) | 31B | no disponible | Modelo generalista multimodal | Gemma (terminos propios) | Hugging Face |
| Modelos instruct generalistas de ~30B | variable | variable | Asistente conversacional, codigo, razonamiento | variable | variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de CanWrite-Preview-31B con alternativas de la misma categoria; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Version "Preview": el propio autor la describe como exploratoria y anuncia una segunda version con datos y evaluacion reconstruidos; no debe tratarse como un modelo estable para produccion sin validacion propia.
- El modelo esta pensado para escribir a partir de un esqueleto, no para inventar tramas desde cero; usarlo sin estructura previa puede producir resultados pobres.
- Al desactivar el modo de pensamiento, el modelo puede confundir un borrador con texto previo y continuarlo en lugar de reescribirlo; el autor recomienda activarlo para tareas de expansion.
- Idiomas limitados a chino e ingles; no hay soporte declarado de castellano ni de otras lenguas.
- Sin datos de codigo en el entrenamiento: no es adecuado para tareas de programacion.
- Riesgo de alucinacion y de incoherencias de continuidad fisica pese al entrenamiento con muestras negativas; el autor solicita expresamente reportes de fallos en la seccion de discusiones del repositorio.
- Sesgos no documentados: la model card no incluye analisis de sesgos de genero, culturales o politicos, un aspecto relevante en un modelo entrenado solo con novelas web chinas.
- Licencia Apache 2.0 sobre el ajuste fino, pero el modelo base google/gemma-4-31B tiene sus propios terminos de uso que deben verificarse antes de un despliegue comercial.
- No se declaran capacidades de tool calling, agentes ni vision operativa tras el ajuste, aunque el modelo base sea multimodal.
- Los resultados de busqueda web sobre "MochiC" corresponden a una marca de botellas y no guardan relacion con este modelo; no aportan informacion tecnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MochiC/CanWrite-Preview-31B
- GGUF oficial: https://huggingface.co/MochiC/CanWrite-Preview-31B-GGUF
- GGUF con imatrix de bartowski: https://huggingface.co/bartowski/MochiC_CanWrite-Preview-31B-GGUF
- Foro de discusiones y reporte de fallos: https://huggingface.co/MochiC/CanWrite-Preview-31B/discussions
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Paper, blog o repositorio adicional: no disponible
