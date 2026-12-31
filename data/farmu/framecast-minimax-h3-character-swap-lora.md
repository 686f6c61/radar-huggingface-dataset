# farmu/FrameCast-MiniMax-H3-Character-Swap-LoRA

## Resumen

FrameCast-MiniMax-H3-Character-Swap-LoRA es un adaptador LoRA desarrollado por farmu para el modelo base Comfy-Org/MiniMax-H3, orientado a la edicion de video mediante intercambio de personajes (character swap). El adaptador permite sustituir una persona presente en un video corto por otra persona a partir de un retrato de referencia, manteniendo el movimiento y el encuadre originales. No es un modelo de lenguaje: es un adaptador de difusion de video, por lo que sus capacidades se centran en video, no en texto.

El repositorio publica tres checkpoints de un mismo entrenamiento (step 1200, step 2000 y step 2542), cada uno con un perfil distinto de rendimiento (mejor puntuacion global y movimiento de torso, mejor preservacion de fondo, y mejor variacion de expresiones faciales, respectivamente). El tamano del repositorio es de 0,5 GB, coherente con adaptadores de rango bajo.

Su relevancia actual reside en que ofrece una solucion especifica y ligera (LoRA) para tareas de edicion de video por referencia, integrable en flujos de trabajo de ComfyUI sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre difusion de video (modelo base MiniMax-H3) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en bfloat16 durante el entrenamiento) |
| Idiomas soportados | Ingles (segun metadatos; los prompts de ejemplo estan en ingles) |
| Licencia | MiniMax H3 Community License Agreement (con restricciones territoriales) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango/alpha 16/16 entrenado con AI Toolkit sobre el modelo base Comfy-Org/MiniMax-H3. El entrenamiento se inicio con 895 pares de video-ejemplo y se anadieron 752 pares adicionales en el paso 895, alcanzando un total de 1647 pares. Se entreno hasta el paso 2542 con AdamW de 8 bits, tasa de aprendizaje de 5e-5, batch size 1, precision bfloat16 y buckets de relacion de aspecto a resolucion 512.

La evaluacion del autor comparo cinco adaptadores sobre 17 escenas cortas con una semilla por escena, ponderando por igual la similitud facial, la expresion, el movimiento de la parte superior del cuerpo y la preservacion del fondo. El autor advierte que el parecido facial puede derivar durante los giros y que la precision de dedos y el parpadeo/centelleo quedaron fuera del benchmark. No se dispone de detalles adicionales sobre la arquitectura interna del modelo base.

## Capacidades

- Intercambio de personajes en video: sustituye a una persona del video por otra a partir de un retrato de referencia.
- Edicion por referencia a video (reference-to-video) sobre flujos de ComfyUI.
- Preservacion del movimiento y del encuadre originales del video fuente.
- Tres variantes de checkpoint con enfasis distintos: puntuacion global y movimiento de torso (step 1200), preservacion de fondo (step 2000) y variacion de expresiones faciales (step 2542).
- Aplicacion mediante nodo Load LoRA (Model Only) en ComfyUI a fuerza 1.0.
- No se documentan capacidades de generacion de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Edicion de contenido de video corto: sustituir el presentador de un clip por un actor o avatar de referencia, manteniendo la coreografia y el encuadre, utiles para pruebas de casting o prototipos.
- Prototipado de anuncios: generar variantes de un anuncio con distintos rostros de modelo sin grabar de nuevo, aplicando el LoRA sobre un video base en ComfyUI.
- Personalizacion de contenido para usuarios: reemplazar la persona de un video plantilla por el retrato del cliente como experiencia personalizada.
- Produccion de video para redes sociales: crear versiones alternativas de un clip con un personaje distinto eligiendo el checkpoint segun la prioridad (fondo o expresiones).
- Postproduccion y correccion de cásting: cambiar un actor por otro en escenas cortas sin rehacer el rodaje.
- Investigacion en edicion de video: utilizar los tres checkpoints como referencia para estudiar comportamientos de preservacion de fondo frente a fidelidad facial en adaptadores LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que no es un modelo de lenguaje.

La evaluacion interna del autor arrojo los siguientes resultados cualitativos entre cinco adaptadores sobre 17 escenas cortas:

| Checkpoint | Resultado destacado |
|---|---|
| Step 1200 | Mejor puntuacion global y mejor puntuacion de movimiento de la parte superior del cuerpo |
| Step 2000 | Mayor puntuacion en preservacion de fondo |
| Step 2542 | Empatado con step 1200 en rango promedio de expresion sobre seis pruebas de retrato |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador pesa 0,5 GB en total, pero la VRAM real depende del modelo base MiniMax-H3 y de la resolucion/longitud del video, datos no disponibles.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI mediante el nodo Load LoRA (Model Only) en un flujo reference-to-video de MiniMax-H3; AI Toolkit para reentrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El parecido facial puede derivar durante los giros de la cabeza, segun la evaluacion del autor.
- La precision de dedos y el parpadeo/centelleo no formaron parte del benchmark y no estan validados.
- El idioma soportado segun metadatos es unicamente ingles.
- La licencia MiniMax H3 Community License Agreement incluye restricciones territoriales; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Es un adaptador dependiente del modelo base Comfy-Org/MiniMax-H3; no funciona de forma autonoma.
- No hay datos publicados de benchmarks estandar ni de requisitos de hardware.
- Recomendaciones de checkpoint segun el autor: iniciar con step 1200 y probar step 2000 si el fondo cambia demasiado, o step 2542 para una segunda variante de expresiones.

## Enlaces

- Hugging Face: https://huggingface.co/farmu/FrameCast-MiniMax-H3-Character-Swap-LoRA
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/farmu/FrameCast-MiniMax-H3-Character-Swap-LoRA/blob/main/LICENSE
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
