# guangzhaoli/DragAV

## Resumen

DragAV es un adaptador de generacion conjunta de audio y video con control de movimiento, desarrollado por Guangzhao Li, Jiaming Wang, Huayu Zheng, Qingyan Wei, Xiufeng Song, Yunan Ding, Chaoyang Zhang y Xiaohong Liu (publicado con el identificador arXiv 2612.34078). El modelo convierte un primer fotograma, un texto descriptivo y una serie de trayectorias de puntos en un video con audio estereo sincronizado, sin necesidad de audio de referencia.

Tecnicamente es un adaptador sobre la particion FL2VA del modelo base MiniMax-H3 (MiniMaxAI/MiniMax-H3). Las trayectorias de puntos alimentan dos representaciones distintas: tokens de memoria de movimiento (que agrupan puntos que se desplazan de forma coordinada) para la rama de video, y tokens de cinematica muestreados a 40 Hz para la rama de audio. Un transformer compartido aplica denoising sobre ambos flujos y decodificadores separados generan video y audio estereo.

Su relevancia radica en que el control de movimiento y la generacion de audio sincronizado se resuelven con las mismas trayectorias: la trayectoria indica donde se mueve un objeto y, simultaneamente, cuando ese movimiento debe producir sonido. El checkpoint ocupa 2.8 GB en el repositorio y requiere el modelo base MiniMax-H3 para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de denoising compartido para video y audio, con adaptador (motion memory tokens para video y kinematics tokens a 40 Hz para audio) sobre MiniMax-H3 FL2VA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (DragAV.safetensors, con config.json y SHA256SUMS) |

## Arquitectura y entrenamiento

DragAV es un adaptador (base_model_relation: adapter) sobre la particion FL2VA de MiniMax-H3. La entrada son tres elementos: un primer fotograma, una descripcion textual y trayectorias de puntos. Las trayectorias se procesan por dos vias. Por un lado, los tokens de memoria de movimiento agrupan los puntos que se desplazan conjuntamente y alimentan la rama de video. Por otro, los tokens de cinematica codifican los cambios de movimiento a 40 Hz y se inyectan en la rama de audio. Un transformer compartido aplica el proceso de denoising a ambos flujos, y dos decodificadores independientes producen el video y el audio estereo.

La generacion no requiere audio de referencia: el audio se deriva de la trayectoria de movimiento y del texto. El modelo se publica junto con el dataset DragAV-500K y un banco de evaluacion (DragAV-Bench). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion conjunta de video y audio estereo sincronizado a partir de un primer fotograma, un texto y trayectorias de puntos.
- Control de movimiento guiado por trayectorias: las mismas rutas determinan el desplazamiento de los objetos y el momento en que su movimiento produce sonido.
- Generacion de audio sin audio de referencia, con estereo a 32 kHz.
- Salida de video a 24 fps (en el ejemplo de demostracion, 124 fotogramas a 704 x 384).
- Codificacion de cinematica a 40 Hz para alinear el audio con los cambios de movimiento.
- Pipeline any-to-any segun los metadatos del repositorio.
- No se documentan capacidades de tool calling, agentes, vision general ni modo de razonamiento.

## Casos de uso

- Efectos de sonido sincronizados en postproduccion: dado un primer fotograma y trayectorias del movimiento de un objeto, DragAV genera el video y el audio del impacto o roce en el mismo paso, evitando el trabajo manual de alinear pistas de Foley.
- Generacion de clips para redes sociales: a partir de una imagen fija y un texto, se obtienen clips verticales u horizontales con ambiente sonoro a 24 fps, utiles para prototipado rapido de contenido.
- Previsualizacion de storyboards: el equipo de direccion define trayectorias de camara o de personajes y obtiene una previsualizacion animada con sonido para validar la secuencia antes de rodar.
- Creacion de animaciones con objetos rigidos: las trayectorias de puntos permiten controlar el desplazamiento de un objeto concreto y obtener el sonido de su movimiento (rodadura, impacto, deslizamiento) sin grabacion adicional.
- Simulacion de escenas fisicas para investigacion: el modelo sirve como banco de pruebas para estudiar la correlacion entre cinematica y audio, dado que expone tokens de cinematica a 40 Hz y el dataset DragAV-500K.
- Generacion de assets para videojuegos: clips cortos con audio sincronizado a partir de una imagen y trayectorias, para animaciones de entorno o efectos ambientales de baja duracion.
- Evaluacion comparativa de generacion audio-video: DragAV-Bench permite medir la calidad de la sincronizacion y del control de movimiento frente a otros metodos de generacion conjunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador DragAV ocupa 2.8 GB en el repositorio, pero la inferencia necesita el modelo base MiniMax-H3 (particion FL2VA) en `weights/MiniMax-H3/FL2VA/`, cuyo tamano no esta disponible en la informacion proporcionada; la VRAM total necesaria es, por tanto, no disponible.
- No se indican GPU recomendadas ni si el modelo cabe en GPU de consumo.
- Se desprende de la arquitectura de denoising compartido que la generacion requiere un proceso de difusion/denoising sobre video y audio, pero no se publican cifras de throughput ni latencia.
- Opciones de despliegue documentadas: el repositorio de GitHub proporciona un script `infer_demo.sh` y la descarga se realiza con `hf download` (cliente de Hugging Face) mas la verificacion con `sha256sum`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Salida de referencia del ejemplo de demostracion: 124 fotogramas a 704 x 384 y 24 fps, mas audio estereo a 32 kHz.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada; los datos del modelo base MiniMax-H3 no se detallan en la model card, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DragAV (guangzhaoli) | no disponible | no disponible | no disponible | no disponible | repositorio publico en Hugging Face, 74 descargas, 4 likes |
| Alternativas de generacion conjunta audio-video | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; debe verificarse antes de cualquier uso comercial.
- No se declaran los idiomas soportados, por lo que no se puede garantizar el comportamiento del control textual en castellano ni en otros idiomas.
- El modelo es un adaptador: no funciona de forma autonoma y exige descargar y colocar la particion FL2VA de MiniMax-H3 en la ruta `weights/MiniMax-H3/FL2VA/`. La licencia y las condiciones del modelo base pueden restringir adicionalmente el uso.
- Riesgo de alucinacion en el texto descriptivo y de incoherencias entre el audio generado y la fisica del movimiento; no se han publicado metricas que cuantifiquen este riesgo.
- La fidelidad del control depende de la calidad de las trayectorias de puntos: la model card no documenta tolerancias ni casos de fallo.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a otros metodos.
- El numero de descargas (74) y de likes (4) es bajo, lo que indica un uso y una validacion en comunidad reducidos.
- Es necesario verificar la integridad del checkpoint con `SHA256SUMS` antes de la inferencia, segun indica la propia documentacion.
- No se documentan sesgos conocidos ni restricciones de contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/guangzhaoli/DragAV
- Paper en arXiv: https://arxiv.org/abs/2612.34078
- Version del paper en Hugging Face: https://huggingface.co/papers/2612.34078
- Repositorio de codigo en GitHub: https://github.com/guangzhaoli/DragAV
- Pagina del proyecto: https://drag-av.github.io/
- Vista de arquitectura: https://drag-av.github.io/#method
- Video del metodo: https://drag-av.github.io/#film
- Ejemplos de salida con audio: https://drag-av.github.io/#examples
- Ejemplos de entrada en GitHub: https://github.com/guangzhaoli/DragAV/tree/main/examples/demo
- Dataset DragAV-500K: https://huggingface.co/datasets/guangzhaoli/DragAV-500K
- DragAV-Bench: https://huggingface.co/datasets/guangzhaoli/DragAV-500K/tree/main/bench
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
