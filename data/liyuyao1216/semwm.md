# liyuyao1216/SemWM

## Resumen

SemWM es un adaptador LoRA para el modelo base MiniMax-H3 orientado a la generacion de video interactivo en streaming como world model. Lo desarrolla el usuario liyuyao1216 y se publica bajo licencia Apache 2.0, con dos variantes especializadas: SemWM-FP (navegacion en primera persona) y SemWM-TP (control de personaje y camara en tercera persona). El modelo resuelve el problema de generar video condicionado por acciones discretas del usuario (movimiento WASD, control de camara IJKL) manteniendo coherencia temporal en secuencias de hasta 30 segundos, algo relevante para prototipado de entornos interactivos y simulacion visual.

Tecnicamente no es un modelo completo, sino un par de adaptadores LoRA que se cargan sobre el checkpoint FL2VA de MiniMaxAI/MiniMax-H3. El repositorio ocupa 0,6 GB y solo contiene los pesos LoRA y los bancos de acciones, por lo que es necesario descargar por separado el modelo base. La resolucion de salida es de 720p (1280x736) y el pipeline declarado es image-to-video.

Su interes actual radica en la combinacion de world model, streaming de video e interaccion por acciones en un unico artefacto ligero, lo que permite experimentar con control temporal de video generativo sin reentrenar el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MiniMax-H3 (modelo base de generacion de video) |
| Parametros totales | no disponible (el repo de 0,6 GB contiene solo adaptadores LoRA y bancos de acciones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (secuencias de video de hasta 30 s en los demos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA y action bank) |
| Resolucion de salida | 720p (1280x736) |
| Variantes | SemWM-FP (primera persona), SemWM-TP (tercera persona) |
| Modelo base | MiniMaxAI/MiniMax-H3 (checkpoint FL2VA) |
| Libreria | minimax-h3 |
| Pipeline | image-to-video |

## Arquitectura y entrenamiento

SemWM se distribuye como un adaptador LoRA que se inyecta sobre el checkpoint FL2VA de MiniMax-H3, un modelo de generacion de video image-to-video. Cada variante incluye su propio fichero LoRA (semwm_fp_lora.safetensors y semwm_tp_lora.safetensors) junto a un banco de acciones (action bank) que mapea teclas discretas a segmentos de control. La inferencia se ejecuta con DiffSynth-Studio (commit 59e064d) sobre PyTorch 2.6 o superior.

El condicionamiento se realiza mediante una cadena de acciones con formato `<KEY>:<CHUNKS>`, donde las teclas WASD controlan el desplazamiento y IJKL la camara, permitiendo secuencias como "A:4,W+L:5,I:4,D:4,W:5". La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; unicamente referencia el paper arXiv:2612.10366 como fuente tecnica. La innovacion principal es el uso de un world model de video en streaming con control por acciones discretas, lo que habilita generacion interactiva cuadro a cuadro condicionada por la entrada del usuario.

## Capacidades

- Generacion de video image-to-video condicionada por una imagen inicial y una secuencia de acciones.
- Control de navegacion en primera persona (SemWM-FP) mediante teclas WASD.
- Control de personaje y camara en tercera persona (SemWM-TP) mediante WASD e IJKL.
- Generacion de video en streaming con coherencia temporal en clips de hasta 30 segundos (segun los demos).
- Soporte de multiples estilos visuales (acuarela, tinta, cyberpunk, escenas fotograficas) segun los ejemplos publicados.
- Salida a 720p (1280x736).
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multilingues.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Prototipado de videojuegos en primera persona: usar SemWM-FP para generar transiciones de camara a partir de secuencias WASD y validar sensacion de movimiento antes de construir geometria 3D real.
- Previsualizacion de escenas interactivas: introducir una imagen de entorno y una cadena de acciones para obtener un clip que muestre como se veria la camara desplazandose por la escena.
- Simulacion de camara en tercera persona: emplear SemWM-TP para generar planos de personaje con control de orbita y desplazamiento, util en animatica o storyboards.
- Generacion de video estilizado para contenido creativo: producir clips de 30 s en estilos como acuarela o tinta a partir de una sola imagen y una trayectoria de camara.
- Investigacion en world models: usar los adaptadores como referencia reproducible para experimentar con control por acciones sobre un modelo de video generativo.
- Demos interactivas y pruebas de concepto: integrar el pipeline de inferencia en una interfaz que traduzca pulsaciones de teclado en cadenas de acciones y reproduzca el video generado en streaming.
- Evaluacion de coherencia temporal: comparar SemWM-FP y SemWM-TP sobre la misma escena para estudiar la consistencia del modelo base bajo distintos condicionamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 0,6 GB, pero requiere cargar el modelo base MiniMax-H3 (FL2VA), cuyo tamano no se especifica en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tipo de tarea (generacion de video 720p con un modelo base de gran tamano) se anticipa necesidad de GPU de datacenter, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: inferencia via script `infer.py` del repositorio GitHub, con PyTorch >= 2.6 y DiffSynth-Studio (commit 59e064d). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SemWM (FP/TP) | LoRA sobre MiniMax-H3 | no disponible | clips de hasta 30 s (demos) | Apache 2.0 | Hugging Face |
| MiniMax-H3 (base) | Modelo de video image-to-video | no disponible | no disponible | no disponible en la informacion | Hugging Face (MiniMaxAI) |
| Alternativas de world models de video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar el modelo base MiniMax-H3 (FL2VA) por separado, lo que anade complejidad y coste de almacenamiento.
- La model card no especifica sesgos conocidos, pero al ser un modelo generativo de video hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion visual y de deriva temporal en secuencias largas; la coherencia mas alla de los 30 s no esta documentada.
- El control se limita a acciones discretas predefinidas (WASD, IJKL) mapeadas en el action bank; no se documenta control continuo ni lenguaje natural.
- No se documentan idiomas soportados ni capacidades multilingues.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base MiniMax-H3 deben verificarse por separado antes de un despliegue en produccion.
- Dependencia de una version concreta de DiffSynth-Studio (commit 59e064d) y de PyTorch >= 2.6, lo que puede complicar la reproducibilidad.
- No hay benchmarks publicados que permitan estimar calidad objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liyuyao1216/SemWM
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Paper (arXiv): https://arxiv.org/abs/2612.10366
- Repositorio GitHub: https://github.com/liyuyao1216/SemWM
- Pagina del proyecto con demos: https://liyuyao1216.github.io/SemWM/
- Licencia: https://github.com/liyuyao1216/SemWM/blob/main/LICENSE
- DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
