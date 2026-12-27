# abbuibuibui/Hanaboushi-Lora

## Resumen
Hanaboushi-Lora es un LoRA de personaje no oficial para el modelo de difusion de imagenes Hanaboushi, del anime *Hazure Skill: Kinomi Master*, publicado por el usuario abbuibuibui en Hugging Face. Se trata de un adaptador de tipo LoRA entrenado sobre la linea AutismMix Pony (derivada de SDXL) y distribuido en formato safetensors dentro de la libreria diffusers. El repositorio tiene un tamano de 3,2 GB e incluye pesos, imagenes de muestra y la receta de inferencia recomendada.

El modelo resuelve un problema acotado: permitir la generacion consistente del personaje con su identidad visual fijada (pelo verde lima, dos trenzas, ojos morados) en pipelines de SDXL/Pony. No aporta capacidades nuevas de lenguaje ni de razonamiento; su utilidad es la fidelidad del personaje en generacion texto-a-imagen. Su relevancia radica en que documenta de forma inusualmente precisa los hiperparametros de entrenamiento (rango, alpha, pasos, epocas) y la receta de prompt, lo que facilita la reproducibilidad.

El entrenamiento se realizo con 59 imagenes fijas, 2 repeticiones y 7 epocas, con unos 315 pasos del optimizador. El autor indica que el repositorio solo contiene de momento la variante AutismMix Pony, y advierte de que los pesos no deben cargarse sobre modelos Illustrious ni MOSS.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de SDXL (linea AutismMix Pony), libreria diffusers |
| Parametros totales | no disponible (el fichero recomendado pesa 456.523.876 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible (safetensors fp16/bf16 presumible por tamano; no confirmado) |
| Idiomas soportados | en, zh (prompts en ingles y chino) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA de rango 64 y alpha 32, entrenado sobre la linea AutismMix Pony, que a su vez es una derivacion de SDXL especializada en el estilo Pony. El autor no especifica arquitectura interna detallada ni datos de pre-entrenamiento; el LoRA se limita a modificar las capas del UNet para incorporar la identidad del personaje. No hay RLHF, DPO ni fases de alineacion: el procedimiento es de ajuste supervisado sobre un dataset de imagenes y captions.

Los datos de entrenamiento son 59 imagenes fijas, con 2 repeticiones por imagen, 7 epocas y 315 pasos de entrenamiento. Los captions se redactaron en prosa natural (descripcion en lenguaje natural), sin token especifico de vestuario: la ropa se describe en el prompt y no existe un trigger token separado para atuendos. En prompts cerrados de ojos se omite el color de ojos. El repositorio incluye seis checkpoints numerados (E1 a E6, de `hanaboushi-000001.safetensors` a `hanaboushi-000006.safetensors`) y un fichero sin numerar, `autism_pony/hanaboushi.safetensors`, identificado como E7 y no recomendado.

## Capacidades
- Generacion de imagenes texto-a-imagen de un personaje concreto, fidelidad a razgos faciales y peinado.
- Reproduccion de poses y composiciones variadas: perfil, mirada ladeada, brazos en alto, sombrero, escena al atardecer.
- Control de vestuario mediante descripcion textual en el prompt (sin token de ropa dedicado).
- Compatibilidad con prompts en ingles y chino.
- Funciona con la linea de checkpoints AutismMix Pony; el autor indica explicitamente que no debe cargarse sobre Illustrious ni MOSS.
- No dispone de capacidades de razonamiento, codigo, tool calling, agentes, vision ni audio: no es un modelo multimodal ni de lenguaje.

## Casos de uso
- Ilustracion de fan art con consistencia de personaje: generar ilustraciones de Hanaboushi en un estilo anime coherente usando la receta recomendada (E6 @ 1.0, 832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2).
- Creacion de hojas de personaje y referencias para animacion o videojuego: usar poses controladas (perfil, mirada ladeada, brazos en alto) para documentar la identidad visual.
- Generacion de portadas y fondos ilustrados para proyectos de anime: aprovechar las variaciones de entorno como atardecer y sombrero.
- Prototipado rapido de escenas para guiones visuales: iterar prompts en ingles con descripcion natural de ropa.
- Demostraciones de finetuning de LoRA en pipelines SDXL: usar los hiperparametros publicados (rank 64, alpha 32, 7 epocas, 315 pasos) como referencia reproducible.
- Evaluacion de tecnicas de captioning en prosa natural: el repositorio documenta el uso de captions descriptivos sin trigger token de vestuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas cuantitativas de calidad, FID, CLIP score ni evaluacion humana. Solo se documentan las 8 imagenes seleccionadas del showcase de E6 y su configuracion de inferencia.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa aproximadamente 456 MB, por lo que se suma al peso del checkpoint base AutismMix Pony, que requiere VRAM adicional no especificada en la informacion.
- GPU recomendadas: no disponibles en la informacion. Por el tamano del adaptador, el cuello de botella sera el checkpoint base SDXL, no el LoRA.
- Cabe en GPU de consumo: presumiblemente si, en tarjetas con VRAM suficiente para SDXL, pero el autor no lo confirma.
- Opciones de despliegue: diffusers es la libreria indicada. No se mencionan vLLM, llama.cpp, Ollama (no aplican a difusion) ni TGI.
- Latencia y throughput: no disponibles. La configuracion mostrada (832x1216, 24 pasos, CFG 6, CLIP skip 2, Euler a) indica tiempos de inferencia de tipo SDXL, pero sin cifras.

## Comparativa con modelos similares
| Modelo | Base | Tipo | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hanaboushi-Lora (este) | AutismMix Pony (SDXL) | LoRA de personaje | Texto-a-imagen | creativeml-openrail-m | Repo de 3,2 GB, 0 descargas |
| Otros LoRA de personaje SDXL/Pony | SDXL | LoRA | Texto-a-imagen | Varía por autor | Comunidad, no disponible en esta informacion |
| WAI / Illustrious (mencionados) | SDXL | Checkpoint base | Texto-a-imagen | Varía | Mencionados por el autor como incompatibles |
| MOSS-Image (mencionado) | SDXL | Checkpoint base | Texto-a-imagen | Varía | Mencionado por el autor como incompatibles |

No se dispone de un LoRA de personaje comparable con metricas publicadas en la informacion proporcionada. La comparativa con otros modelos queda como no disponible.

## Limitaciones y advertencias
- Es un derivado no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares; el autor lo califica de fan-made.
- El repositorio solo contiene, de momento, la variante AutismMix Pony; los ficheros de WAI/Illustrious y MOSS-Image se anuncian para el futuro y no estan disponibles.
- No cargar los pesos sobre Illustrious ni sobre MOSS: el autor lo advierte explícitamente.
- El fichero sin numerar `hanaboushi.safetensors` (E7) no es el recomendado; el autor recomienda E6 (`hanaboushi-000006.safetensors`).
- El LoRA tiene una capacidad muy especifica: no sirve como modelo de lenguaje ni para tareas fuera de generacion de imagenes.
- Solo hay 59 imagenes de entrenamiento y 8 imagenes de showcase; lo que no supone una evaluacion exhaustiva.
- Riesgo de deriva de estilo fuera de los checkpoints base declarados (AutismMix Pony / AutismMix Confetti).
- Licencia creativeml-openrail-m: establece restricciones de uso comercial y de redistribucion propias; conviene revisar sus terminos antes de produccion.
- Los sesgos heredados del checkpoint base SDXL/Pony y de los datasets de imagenes no estan documentados en el repositorio.
- No se ofrecen datos de cuantizacion (`no disponible`), y el tamano exacto del modelo base requerido no se especifica.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/abbuibuibui/Hanaboushi-Lora
- README_zh (referenciado en la model card): lectura en chino dentro del mismo repositorio.
- No se encontraron papers, blogs, repositorios de comunidad ni demos adicionales en la informacion disponible.
