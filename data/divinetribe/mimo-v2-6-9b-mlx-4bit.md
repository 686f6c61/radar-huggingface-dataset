# divinetribe/MiMo-V2.6-9B-MLX-4bit

## Resumen

MiMo-V2.6-9B-MLX-4bit es una cuantizacion en 4 bits (formato MLX) del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicado por el usuario divinetribe. El modelo original lo desarrolla el equipo MiMo de Xiaomi mediante ajuste supervisado fino (SFT) de Qwen3.5-9B sobre datos generados por MiMo que cubren programacion, tareas de agente generales, programacion visual y ciberseguridad. La arquitectura es `Qwen3_5ForConditionalGeneration`, con una torre de vision `qwen3_5_vision` que alimenta el decodificador de texto `qwen3_5_text`, y suma 9,4B de parametros.

La relevancia de esta variante concreta es practica: mantiene intacta la torre de vision y comprime los pesos a 5,059 bits por peso en media (precision mixta, grupo de 64, capas sensibles en mayor precision), con un peso de 5,6 GB, lo que permite ejecutar un modelo multimodal de 9B en equipos Apple Silicon de 8 GB de memoria unificada mediante la libreria mlx-vlm. Es, segun el autor, la version mas pequena de la familia, por debajo de las variantes bf16 y 8 bits.

El contexto de uso es inferencia local en macOS: lectura de imagenes, generacion de codigo y tareas agenticas de un solo equipo, con licencia MIT heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (torre de vision `qwen3_5_vision` + decodificador de texto `qwen3_5_text`) |
| Parametros totales | 9,4B |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX, precision mixta, 5,059 bits por peso de media, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria mlx-vlm |

## Arquitectura y entrenamiento

El checkpoint base es un modelo vision-lenguaje construido sobre Qwen3.5-9B de Alibaba: un transformer con torre de vision (`qwen3_5_vision`) conectada a un decodificador de texto (`qwen3_5_text`), empaquetado bajo la clase `Qwen3_5ForConditionalGeneration`. El equipo MiMo de Xiaomi lo obtuvo mediante ajuste supervisado fino sobre Qwen3.5-9B con datos generados por MiMo que abarcan programacion, tareas de agente, programacion visual y ciberseguridad. El informe tecnico citado, *MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement* (Xiaomi MiMo Team, 2026), situa el trabajo en el marco de escalado de aprendizaje por refuerzo orientado a la auto-mejora, aunque la model card no detalla si el checkpoint SFT concreto incorpora etapas de RLHF o DPO.

La unica transformacion aplicada en este repositorio es la cuantizacion a 4 bits en formato MLX con precision mixta: se conservan en mayor precision las capas sensibles y se mantiene la torre de vision sin cuantizar de forma agresiva, de modo que el modelo sigue pudiendo leer imagenes. El autor indica que esta variante paso la misma prueba de lectura de poses que las versiones bf16 y 8 bits antes de publicarse.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 9,4B de parametros.
- Generacion y edicion de codigo, con enfasis declarado en tareas agenticas de programacion.
- Comprension de imagenes: descripcion de escenas, lectura de figuras y poses, generacion de texto alternativo (alt-text) para imagenes de producto e interfaz.
- Lectura de capturas de pantalla para reconstruir codigo a partir de ellas.
- Tareas de agente y razonamiento multi-paso (etiqueta `agentic` en el repositorio).
- Capacidades de ciberseguridad segun los datos de entrenamiento declarados por el equipo MiMo.
- Modo solo texto: funciona con `num_images=0` y sin argumento `image=`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Control de calidad de vision por computador en local: el propio autor documenta un caso real de verificacion de poses en un juego de movimiento, donde el modelo comprueba si la silueta dibujada tiene el numero correcto de extremidades y una postura anatomicamente plausible. Sirve como filtro previo barato en pipelines de captura de movimiento o animacion.
- Generacion de alt-text accesible: a partir de imagenes de producto o de interfaz, el modelo produce descripciones textuales que se pueden volcar a un CMS o a un pipeline de accesibilidad web, ejecutandose en un portatil Apple Silicon sin GPU dedicada.
- Reconstruccion de codigo desde capturas de pantalla: leer una captura de una interfaz o de un fragmento de codigo y devolver codigo editable, util en migraciones de prototipos o en documentacion tecnica.
- Asistente de programacion local sobre repositorio: con 9,4B de parametros y entrenamiento en tareas agenticas, puede integrarse en un flujo tipo `claude-code-local` (el repositorio del autor) para resolver issues acotados sin enviar codigo a la nube.
- Analisis de imagenes con requisitos de privacidad: al ejecutarse en local con mlx-vlm, permite procesar capturas de pantalla, documentos escaneados o fotos que no deben salir de la maquina.
- Prototipado rapido de aplicaciones multimodales en macOS: la API de mlx-vlm (`load`, `generate`, `apply_chat_template`) permite montar una demo de pregunta-respuesta sobre imagen en pocas lineas y con 5,6 GB de pesos.
- Evaluacion comparativa de cuantizaciones: al existir versiones bf16, 8 bits y 4 bits del mismo checkpoint, sirve para medir la degradacion real de precision en tareas de vision y codigo antes de decidir el despliegue.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos proceden del informe tecnico de MiMo-V2.6 y de la model card del autor de la cuantizacion. Otras metricas mencionadas en el informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluacion internos de los autores y no leaderboards externos. El autor advierte que la cuantizacion a 4 bits introduce una pequena perdida de precision, por lo que los valores exactos pueden variar respecto al checkpoint original; no se han publicado mediciones especificas de esta variante de 4 bits.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 5,6 GB de pesos en esta variante de 4 bits; el autor la situa como la build para equipos de 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M) con al menos 8 GB de memoria unificada, que es el objetivo de diseno de MLX. No hay soporte declarado para CUDA en este repositorio.
- Cabe en GPU de consumo: si, en Mac con 8 GB o mas de memoria unificada. No aplica a GPU NVIDIA de consumo porque el formato es MLX.
- Opciones de despliegue: `mlx-vlm` (libreria declarada), con carga mediante `load("divinetribe/MiMo-V2.6-9B-MLX-4bit")` y generacion con `generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio: 6,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| divinetribe/MiMo-V2.6-9B-MLX-4bit | 9,4B | no disponible | MLX 4 bits (5,059 bits/peso) | MIT | Vision intacta, 5,6 GB, para equipos de 8 GB |
| divinetribe/MiMo-V2.6-9B-MLX-8bit | 9,4B | no disponible | MLX 8 bits | MIT | Version intermedia de la misma familia |
| divinetribe/MiMo-V2.6-9B-MLX-bf16 | 9,4B | no disponible | MLX bf16 | MIT | Version de calidad completa |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | safetensors | MIT | Checkpoint original sin cuantizar |
| Qwen/Qwen3.5-9B | ~9B | no disponible | safetensors | no disponible en la informacion | Modelo base sobre el que se hizo el SFT; 60,0 en SWE-bench Verified |

## Limitaciones y advertencias

- La cuantizacion a 4 bits reduce la precision respecto al checkpoint bf16; el autor recomienda la version bf16 como referencia de calidad y advierte de que las puntuaciones pueden moverse.
- El autor documenta un sesgo concreto de percepcion en vision: en la prueba de poses, el modelo coloco los brazos abajo en lugar de en guardia alta, comportamiento que tambien aparece en las versiones bf16 y 8 bits, por lo que es una caracteristica del modelo y no de la cuantizacion.
- Riesgo de alucinacion en descripcion de imagenes: el propio ejemplo del autor reconoce ambiguedad en la alineacion de articulaciones cuando la figura esta superpuesta a una persona real; conviene validar salidas de vision en tareas de control de calidad.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar el comportamiento en conversaciones largas ni en idiomas distintos del ingles sin evaluacion previa.
- Restriccion de plataforma: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; no es directamente desplegable en infraestructura CUDA sin reconvertir los pesos.
- Licencia MIT heredada del checkpoint base: permite uso comercial, pero conviene revisar las condiciones del modelo Qwen3.5-9B subyacente, cuya licencia no se detalla en la informacion disponible.
- El repositorio no incluye datos de benchmarks propios de la variante de 4 bits; las cifras de SWE-bench Verified corresponden al checkpoint SFT original.
- El recuento de parametros del repositorio esta marcado como no verificado; el dato de 9,4B procede de la model card del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Checkpoint base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion MiMo: https://huggingface.co/XiaomiMiMo
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Version bf16: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Version 8 bits: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Perfil del autor: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Proyecto mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- SWE-bench: https://www.swebench.com/
