# HankYang428/UniMundi-MG

## Resumen

UniMundi-MG es un modelo de generacion de video condicionado por camara y geometria, presentado como un world model de primera persona. Lo publica el usuario HankYang428 en Hugging Face y consiste en un ajuste fino a parametros completos del DiT de primera persona de Matrix-Game-3.5-Base (RiemannDynamics), entrenado sobre el conjunto de datos UniMundi-Data. Su tarea principal es renderizar video desde el punto de vista de un jugador a partir de un "clay video" (geometria sin texturas renderizada siguiendo la trayectoria de camara objetivo) mas un primer fotograma, de modo que varios jugadores que observan una misma escena compartida obtengan contenido coherente entre sus vistas.

El modelo esta pensado para escenarios multijugador y multivista: city streets, pueblos nevados, plazas fantasticas, entornos CARLA o mundos tipo Minecraft. El repositorio ocupa 20,0 GB y contiene un unico fichero de pesos en safetensors de precision float32 (`unimundi_mg_dit_fp32.safetensors`), mientras que el VAE y el codificador de texto se reutilizan sin cambios desde Matrix-Game-3.5-Base y Wan2.2-TI2V-5B. Se distribuye bajo licencia Apache-2.0, aunque los datos de entrenamiento (UniMundi-Data) se publican aparte bajo CC BY-NC 4.0.

Resulta relevante ahora porque propone una via practica para generar video coherente entre multiples camaras en un mismo mundo a partir de una representacion geometrica compartida (el clay render), un problema central en world models orientados a simulacion, videojuegos y conduccion autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de primera persona, condicionado por camara y clay render; hereda el canal de memoria (mosaic) de Matrix-Game-3.5 |
| Parametros totales | no disponible (los pesos DiT en fp32 ocupan 20,0 GB) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible; generacion en bloques de 257 fotogramas para mc/cs2/carla y de 1-2 bloques para synthv |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en float32) |
| Idiomas soportados | no disponible (el modelo genera video; las prompts se describen en la model card pero no se listan idiomas) |
| Licencia | Apache-2.0 para el modelo; los datos UniMundi-Data, CC BY-NC 4.0 |
| Formato de pesos | safetensors (`unimundi_mg_dit_fp32.safetensors`, float32) mas VAE y text encoder de Matrix-Game-3.5-Base / Wan2.2-TI2V-5B |

## Arquitectura y entrenamiento

UniMundi-MG es un ajuste fino a parametros completos del transformer de difusion (DiT) de primera persona de Matrix-Game-3.5-Base. Se inicializa desde `first-person.safetensors` del modelo base y se entrenan todos los parametros del DiT; el VAE y el codificador de texto no se modifican. La condicion de entrada combina un primer fotograma, informacion de camara, una prompt textual y una imagen de clay render que se introduce, bloque a bloque, por el canal de memoria (mosaic) de Matrix-Game-3.5. Esta señal es lo que permite al modelo alinear la salida de cada jugador con una misma geometria compartida.

El entrenamiento se realizo sobre el split de entrenamiento de UniMundi-Data abarcando los cuatro dominios (`synthv`, `mc`, `cs2`, `carla`), manteniendo el split de test fuera del proceso. La configuracion reportada es: 4 epocas, 9.788 pasos, 32 GPU, optimizador AdamW, learning rate 4e-5, scheduler coseno con 200 pasos de warmup descendiendo hasta 0,1x, weight decay 0,01, grad clip 1,0, computo en bf16 con pesos maestros en fp32. La inferencia de referencia se valido en una unica GPU H200; el muestreo usa 25 pasos, CFG 5,0 y seed 3407.

## Capacidades

- Generacion de video image-to-video condicionada por un primer fotograma y por una trayectoria de camara.
- Control de camara implicito mediante el clay render de la trayectoria objetivo, inyectado por el canal de memoria (mosaic).
- Coherencia multivista entre varios jugadores o camaras de una misma escena (el showcase incluye escenas con 2, 4 y 5 jugadores o vehiculos).
- Generacion en bloques largos: 257 fotogramas por bloque en mc/cs2/carla y 1-2 bloques en synthv.
- Soporte de dominios especificos: sinteticos (synthv, reescalados a 1280x704 y 20 fps), Minecraft, CS2 y CARLA Town02.
- Salida alineada fotograma a fotograma con la vista de entrada (`frame i` del resultado coincide con `frame i` del input, respetando su frame rate).
- No se documentan en la informacion disponible capacidades de texto, tool calling, agentes ni otros idiomas.

## Casos de uso

- Renderizado de vistas de jugador en mundos compartidos: dado un clay render de la geometria comun y una trayectoria de camara, el modelo genera la vista texturizada del jugador coherente con la del resto, util en prototipado de videojuegos y simuladores.
- Generacion de video para conduccion autonoma: en escenas CARLA Town02 con 4 vehiculos, UniMundi-MG sintetiza vistas consistentes desde cada camara, lo que sirve para augmentar datos de entrenamiento de percepcia.
- Efectos de demo o cinematica en motores de juego: se puede generar video de alta fidelidad desde una representacion sin texturas, acelerando iteracion de arte y previsualizacion.
- World models para agentes: al condicionar la generacion por geometria y por camara, el modelo actua como simulador visual para evaluar politicas de agentes en entornos 3D.
- Sincronizacion de vistas multijugador: en escenas con varios jugadores (Minecraft, CS2), el modelo asegura que todos vean el mismo contenido a partir de un clay compartido, un paso hacia entornos colaborativos generados.
- Investigacion en video generativo multivista: la combinacion de clay render, primer fotograma y prompt permite estudiar como modelos DiT resuelven coherencia geometrica entre multiples camaras.
- Prototipado rapido de escenarios sinteticos: `synthv` con prompts definidas y salida a 1280x704 a 20 fps permite generar clips de alta resolucion para demos o evaluaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe cualitativamente el resultado en escenas de test (neon city, snowy town, fantasy plaza, CARLA Town02 y Minecraft) mediante videos comparativos, pero no aporta metricas numericas (FVD, PSNR, coherencia multivista, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio publica un unico fichero de pesos en float32 de 20,0 GB, por lo que solo cargar el DiT en fp32 exige ~20 GB de VRAM, a lo que hay que sumar el VAE y el codificador de texto heredados de Wan2.2-TI2V-5B; no se especifican cifras exactas para variantes cuantizadas.
- GPU recomendadas: la model card reporta pruebas en una unica H200; no se documentan otras GPU recomendadas.
- Cabe en consumer GPU: no se documenta; en la informacion disponible solo se indica ejecucion en H200. Dado el tamano del DiT en fp32, encajarlo en GPU consumer requeriria cuantizacion no publicada.
- Opciones de despliegue: el repositorio incluye un directorio `inference/` con `inference/run_infer.sh`, `prepare_inputs.py` y un fork de Matrix-Game-3.5 con los cambios de clay guidance. No se mencionan vLLM, llama.cpp ni Ollama, ya que no aplica a simulacion de difusion de video.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la informacion proporcionada; los unicos referencia explicitos son el modelo base y el VAE/text encoder de los que depende.

| Modelo | Rol | Licencia | Disponibilidad |
|---|---|---|---|
| UniMundi-MG (este modelo) | DiT de primera persona con clay guidance multivista | Apache-2.0 | Hugging Face, safetensors fp32, 20,0 GB |
| Matrix-Game-3.5-Base (RiemannDynamics/Matrix-Game-3.5-Base) | Modelo base DiT de primera persona | Apache-2.0 (referenciada en la card) | Hugging Face |
| Wan2.2-TI2V-5B (Wan-AI/Wan2.2-TI2V-5B) | Proporciona VAE y codificador de texto | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no disponible; el modelo hereda los sesgos de UniMundi-Data y de Matrix-Game-3.5-Base, no se documentan analisis al respecto.
- Riesgo de alucinacion visual: no se reporta ninguna evaluacion cuantitativa sobre deriva entre bloques; la generacion en 4 bloques de 257 fotogramas podria acumular inconsistencias no medidas en la model card.
- Dependencia de la geometria de entrada: la inferencia requiere un directorio de vista con `video.mp4`, `clay.mp4`, `camera.npz` y `prompt.txt`, y el modelo necesita pesos auxiliares (`Wan2.2-TI2V-5B`, `DA3NESTED-GIANT-LARGE-1.1`), lo que condiciona su despliegue.
- Restricciones de licencia: el modelo se distribuye bajo Apache-2.0, pero los datos de entrenamiento UniMundi-Data tienen licencia CC BY-NC 4.0; conviene revisar si el uso comercial del modelo derivado puede verse afectado por los datos.
- Advertencia de produccion: solo se ha validado en una GPU H200 y con configuracion concreta (25 pasos, CFG 5,0, seed 3407); no hay informacion publica sobre throughput, latencia o estabilidad en otros entornos.
- Idiomas: la model card no lista idiomas; el condicionamiento textual depende del codificador heredado de Wan2.2-TI2V-5B, no verificado en la informacion disponible.
- Cita y publicacion: acompaña al paper UniMundi, pero la entrada BibTeX se anadira al publicarse, por lo que la referencia academica aun no esta disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HankYang428/UniMundi-MG
- Dataset UniMundi-Data: https://huggingface.co/datasets/HankYang428/UniMundi-Data
- Modelo base Matrix-Game-3.5-Base: https://huggingface.co/RiemannDynamics/Matrix-Game-3.5-Base
- Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Depth Anything 3 (DA3NESTED-GIANT-LARGE-1.1): https://huggingface.co/depth-anything/DA3NESTED-GIANT-LARGE-1.1
- Videos de muestra en el repositorio: https://huggingface.co/HankYang428/UniMundi-MG/resolve/main/assets/neon_city.mp4, https://huggingface.co/HankYang428/UniMundi-MG/resolve/main/assets/snow_town.mp4, https://huggingface.co/HankYang428/UniMundi-MG/resolve/main/assets/fantasy_plaza.mp4, https://huggingface.co/HankYang428/UniMundi-MG/resolve/main/assets/carla_town02.mp4, https://huggingface.co/HankYang428/UniMundi-MG/resolve/main/assets/minecraft.mp4
