# MVRL/Track2View

## Resumen
Track2View es un modelo de generacion de video condicionada por camara desarrollado por MVRL (Feng Qiao, Zhaochong An, Zhexiao Xiong, Serge Belongie y Nathan Jacobs), presentado en ICLR 2027. Su tarea es la re-renderizacion de un video bajo una trayectoria de camara nueva (novel view synthesis en video), condicionada por pares de trayectorias de puntos 3D que enlazan pixeles de origen y destino. Se distribuye como un LoRA de rango 64 aplicado sobre el DiT de Wan2.1-T2V-1.3B, junto con un acondicionador de trayectorias 3D emparejadas, en un unico checkpoint de 437 MB.

Es relevante porque aborda la consistencia 4D (espacio-tres dimensiones mas tiempo) en generacion de video con control explicito de camara, un problema donde los modelos de video-to-video suelen producir parpadeo geometrico y deriva de identidad al cambiar el punto de vista. Al heredar la base Wan2.1-T2V-1.3B, el modelo es ligero (1.300 millones de parametros en la base) y desplegable en GPU de consumo, lo que facilita experimentar con control de camara sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de Wan2.1-T2V-1.3B con LoRA de rango 64 y acondicionador de trayectorias 3D emparejadas |
| Parametros totales | 1.300 millones en el modelo base Wan2.1-T2V-1.3B; el adaptador LoRA y el acondicionador suman 437 MB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `track2view.pth`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`track2view.pth`); requiere descargar aparte el modelo base Wan2.1-T2V-1.3B |

## Arquitectura y entrenamiento
Track2View se construye sobre Wan2.1-T2V-1.3B, un Diffusion Transformer para generacion de video texto-a-video. Sobre ese backbone se aplica un LoRA de rango 64 y se anade un modulo acondicionador que consume pares de trayectorias de puntos 3D (source y target) y las inyecta en el proceso de difusion para guiar la re-renderizacion hacia la trayectoria de camara objetivo. La condicion incluye tanto el video de entrada como las trayectorias emparejadas, de modo que el modelo aprende a trasladar la apariencia y geometria del video fuente al nuevo punto de vista de forma temporalmente coherente.

El entrenamiento se realizo sobre MultiCamVideo-Dataset (KlingTeam) con anotaciones propias de trayectorias 3D emparejadas, publicadas como FQiao/Track2View-MultiCamVideo-Tracks, y sobre Kubric-4D. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacada es el uso de trayectorias de puntos 3D emparejadas como senal de control de camara para lograr consistencia 4D.

## Capacidades
- Generacion de video condicionada por camara (camera-controlled video generation) a partir de un video de entrada y una trayectoria objetivo.
- Novel view synthesis en video: re-renderizacion de una escena bajo un nuevo recorrido de camara.
- Control mediante trayectorias de puntos 3D emparejadas (source y target) que enlazan pixeles entre vistas.
- Consistencia 4D (espacio-tiempo) segun la formulacion del paper.
- Condicionamiento por prompt textual adicional, heredado del backbone Wan2.1-T2V-1.3B.
- Pipeline de video-to-video.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio y capacidades multilingues: no disponible (el modelo es especificamente de generacion de video).

## Casos de uso
- Re-renderizado de planos en postproduccion: dado un video rodado y una trayectoria de camara alternativa, Track2View genera una nueva toma del mismo contenido manteniendo coherencia temporal, util para corregir encuadres sin volver a rodar.
- Aumento de datos para vision por computador: generar vistas sinteticas adicionales de escenas reales con trayectorias controladas para entrenar modelos de deteccion, segmentacion o reconstruccion 3D.
- Prototipado rapido de storyboards y prevision de camara: aplicar el modelo sobre clips de baja fidelidad para evaluar movimientos de camara antes de la produccion final.
- Generacion de contenido para publicidad y e-commerce: crear variaciones de angulo de un producto a partir de un video base, con control preciso del recorrido de camara.
- Investigacion en novel view synthesis y consistencia 4D: el modelo sirve como baseline reproducible para comparar metodos de control de camara en video, con pesos y anotaciones publicados.
- Simulacion de escenarios para conduccion autonoma o robotica: re-renderizar videos de trafico o entornos con trayectorias de camara alternativas para ampliar la cobertura de puntos de vista en datasets de entrenamiento.
- Edicion creativa de video con control de camara: aplicar movimientos de camara especificos (por ejemplo, arcos o travelling) sobre clips existentes mediante trayectorias definidas por el usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; al estar construido sobre Wan2.1-T2V-1.3B (1.300 millones de parametros) mas el LoRA y el acondicionador (437 MB), se espera que quepa en GPU de consumo de gama alta con precision reducida, aunque no se proporcionan cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano del backbone (1.3B) sugiere viabilidad en RTX 4090 y similares, pero no hay datos oficiales.
- Opciones de despliegue: inferencia mediante el repositorio oficial `inference.py` (PyTorch), con descarga de pesos via `huggingface-cli` y del modelo base Wan2.1-T2V-1.3B por separado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Track2View (MVRL) | 1.3B base + LoRA rango 64 | no disponible | Video-to-video con control de camara y trayectorias 3D | Apache 2.0 | Pesos en Hugging Face y codigo en GitHub |
| Wan2.1-T2V-1.3B (Wan-AI) | 1.3B | no disponible | Texto-a-video | Apache 2.0 | Pesos en Hugging Face |
| Alternativas de novel view synthesis en video | no disponible | no disponible | no disponible | no disponible | no disponible |

Track2View se diferencia de su base Wan2.1-T2V-1.3B en que anade control explicito de camara mediante trayectorias 3D emparejadas y opera en modo video-to-video en lugar de texto-a-video puro. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo generativo de difusion, puede producir contenido no fiel a la escena fuente.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el condicionamiento textual depende del backbone Wan2.1-T2V-1.3B.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base Wan2.1-T2V-1.3B se descarga por separado y debe verificarse su licencia y terminos.
- Caveats para produccion: el checkpoint es un LoRA mas acondicionador, no un modelo autonomo; requiere el backbone Wan2.1-T2V-1.3B y el repositorio de codigo para inferencia. Las trayectorias de puntos 3D deben calcularse sobre el video de entrada con las herramientas del repositorio. El modelo esta orientado a investigacion (ICLR 2027) y no se han publicado metricas de rendimiento ni requisitos de hardware en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/MVRL/Track2View
- Codigo: https://github.com/mvrl/Track2View
- Pagina del proyecto: https://qjizhi.github.io/track2view/
- Paper: https://arxiv.org/abs/2606.15534
- Dataset de anotaciones: https://huggingface.co/datasets/FQiao/Track2View-MultiCamVideo-Tracks
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Dataset MultiCamVideo: https://huggingface.co/datasets/KlingTeam/MultiCamVideo-Dataset
- Kubric-4D: https://gcd.cs.columbia.edu/
