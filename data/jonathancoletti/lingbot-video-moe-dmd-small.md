# JonathanColetti/LingBot-Video-MoE-DMD-Small

## Resumen
LingBot-Video-MoE-DMD-Small es una version comprimida, creada por el usuario JonathanColetti, del modelo de generacion de video texto-a-video LingBot-Video-MoE-DMD-30B-A3B de Robbyant. El modelo original es una arquitectura Mixture-of-Experts (MoE) de tipo diffusion, orientada a la sintesis de video a partir de descripciones textuales. Esta version reduce el modelo de aproximadamente 60 GB a unos 8 GB mediante la eliminacion del 25 % de los expertos y el almacenamiento de los pesos restantes en 2 bits, sin ningun entrenamiento adicional.

El problema que resuelve es el de la generacion de video en hardware de consumo: la variante Small permite ejecutar un pipeline texto-a-video completo en tarjetas gráficas con 8 GB de VRAM (incluso 4 GB o 2 GB con ajustes), produciendo clips de hasta 5 segundos a 832x480 y 24 fps. Es relevante ahora porque lleva la inferencia de video generativo basado en MoE a GPUs de gama media y de consumo, un escenario tradicionalmente limitado a modelos mucho menores o a infraestructura de centro de datos.

Se distribuye bajo licencia Apache 2.0, en formato safetensors para diffusers y con una integracion propia para ComfyUI. Los metadatos del Hub registran 6.712.538.176 parametros almacenados en pesos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo diffusion para texto-a-video (derivada de LingBot-Video-MoE-DMD-30B-A3B) |
| Parametros totales | 6.712.538.176 (pesos almacenados en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de generacion de video; no se especifica ventana de tokens) |
| Tipos de cuantizacion | 2 bits (pesos de expertos), 8-bit (tag del repositorio); sin cuantizaciones adicionales documentadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers; integracion adicional para ComfyUI) |

## Arquitectura y entrenamiento
El modelo parte de LingBot-Video-MoE-DMD-30B-A3B, una arquitectura Mixture-of-Experts de difusion para generacion de video texto-a-video. La variante Small se obtiene por magistrado de compresion sin entrenamiento (segun la model card, "no hay entrenamiento"): se elimina el 25 % de los expertos y se reduce los routers para adaptarlos, y los pesos de los expertos restantes se almacenan en 2 bits en lugar de 16 bits. La lista de expertos conservados se documenta en el archivo `transformer/vmcompressor.json` incluido en el repositorio.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se utilizaron tecnicas de RLHF o DPO en la generacion del modelo base. La compresion se realizo con la herramienta Video-Model-Compressor, del mismo autor.

## Capacidades
- Generacion de video texto-a-video: entrada una descripcion textual (una frase, que el nodo de ComfyUI convierte en una descripcion larga), salida un clip de hasta 5 segundos a 832x480, 24 fps, sin audio.
- Generacion a resoluciones menores: 480x272 para configuraciones de 2 GB de VRAM.
- Integracion con ComfyUI mediante nodos propios y plantilla de workflow (`lingbot_small_t2v`).
- Uso en modo diffusers (los archivos se etiquetan con la libreria diffusers, aunque segun la model card algunas operaciones requieren el nodo propio).
- No soporta generacion desde imagen (image-to-video no implementado).
- Sin funcionalidades de tool calling, razonamiento multi-paso o agentes: no es un modelo de lenguaje, sino de difusion de video.
- Capacidades multilingues: no disponible (no se documentan idiomas soportados del prompt).

## Casos de uso
- Generacion de video en equipos de escritorio con GPU de consumo: un desarrollador con una RTX 5060 Ti u otra tarjeta de 8 GB puede producir clips de 5 segundos sin depender de servicios en la nube, gracias a la reduccion a 6.8 GB de pico de memoria.
- Prototipado rapido de clips para redes sociales o presentaciones: con 5 segundos a 832x480 y 24 fps en unos 7.6 minutos por clip, es adecuado para iterar en borradores antes de renderizar versiones de mayor calidad con el modelo completo.
- Integracion en flujos ComfyUI para diseno de storyboards: el nodo convierte una frase en la descripcion larga necesaria para el modelo, lo que simplifica la creacion iterativa de escenas.
- Demostraciones locales y entornos educativos: el despliegue en 4 GB o 2 GB (resolucion 480x272) permite ejecutar el modelo en tarjetas muy antiguas o limitadas, util para laboratorios y pruebas didacticas.
- Generacion de metraje de fondo para videojuegos o prototipos web: clips cortos sin audio que se pueden usar como fondos animados o interludios en prototipos.
- Investigacion sobre compresion de modelos MoE: el repositorio incluye `vmcompressor.json` y la herramienta Video-Model-Compressor, por lo que sirve como caso de estudio reproducible de destilacion por eliminacion de expertos y cuantizacion a 2 bits.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card si incluye mediciones de rendimiento de inferencia (tiempo y pico de memoria) en una RTX 5060 Ti con memoria limitada artificialmente:

| Memoria de tarjeta | Video generado | Tiempo | Pico de memoria |
|---|---:|---:|---:|
| 8 GB (7.5 GB utiles) | 832x480, 5 segundos | 7.6 minutos | 6.8 GB |
| 4 GB (3.7 GB utiles) | 832x480, 4 segundos | 6.6 minutos | 3.2 GB |
| 2 GB (1.75 GB utiles, experimental) | 480x272, 5 segundos | 5.1 minutos | 1.7 GB |

## Requisitos de hardware
- VRAM estimada para inferencia: 6.8 GB de pico para 832x480 y 5 segundos; 3.2 GB para 4 segundos a 832x480; 1.7 GB en configuracion experimental a 480x272 y 5 segundos.
- Requisitos adicionales indicados por el autor: 32 GB de RAM de sistema y 18 GB de disco (8 GB del modelo mas 10 GB del codificador de texto y decodificador originales, que se descargan aparte).
- GPU recomendadas: RTX 5060 Ti (medida por el autor); cualquier GPU NVIDIA con al menos 8 GB de VRAM como objetivo principal. Las tarjetas reales de poca memoria seran mas lentas, y muchas de 2 GB son demasiado antiguas para PyTorch actual.
- Cabe en consumer GPU: si, en tarjetas de 8 GB, 4 GB y (experimentalmente) 2 GB.
- Opciones de despliegue: ComfyUI mediante el nodo de Video-Model-Compressor y la plantilla `lingbot_small_t2v`; diffusers (con la reserva de que algunos flujos requieren el nodo propio). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplica a un modelo de difusion).
- Latencia y throughput estimados: 7.6 minutos para 5 segundos de video en 8 GB; 6.6 minutos para 4 segundos en 4 GB; 5.1 minutos para 5 segundos a 480x272 en 2 GB (alla en una RTX 5060 Ti limitada en memoria). Con la misma semilla y prompt el resultado no es identico al del modelo completo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto/tamano | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingBot-Video-MoE-DMD-Small (este) | 6.712.538.176 pesos almacenados | hasta 5 s, 832x480, 24 fps, sin audio | 7.6 min en 8 GB (RTX 5060 Ti limitada) | Apache 2.0 | Hugging Face, ComfyUI via nodo propio |
| LingBot-Video-MoE-DMD-30B-A3B (original) | 30B-A3B (aproximadamente 60 GB) | no disponible | no disponible | Apache 2.0 | Hugging Face (robbyant) |
| Otros modelos texto-a-video comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es la misma salida que el modelo completo: cada version produce su propia interpretacion de un prompt, aunque se fijen prompt y semilla.
- Artefactos visuales: en comparacion visual de 8 videos, aparecen detalles erroneos (una pantalla en el techo de una sala de reuniones, piernas extra en el fondo de una cafeteria).
- Subtitulos sin sentido ocasionales, problema que el modelo original tambien presenta.
- Solo texto-a-video: no se soporta generacion desde imagen.
- No hay audio en los videos generados.
- Requiere el nodo propio de ComfyUI; los archivos no cargan en diffusers ni en otros nodos de LingBot segun la model card (contradiccion parcial con el tag diffusers, que conviene verificar).
- Compatibilidad de sistema: no probado en Windows; muchas tarjetas de 2 GB no son compatibles con PyTorch actual.
- Es una version no oficial: no creada ni aprobada por Robbyant, el autor del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y la atribucion al autor original.
- Riesgo de sesgos y alucinaciones visuales propio de los modelos de difusion: no hay documentacion sobre sesgos en la informacion disponible.
- Rendimiento medido en una tarjeta con memoria limitada artificialmente; en tarjetas reales de baja memoria los tiempos seran mayores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/JonathanColetti/LingBot-Video-MoE-DMD-Small
- Modelo base (LingBot-Video-MoE-DMD): https://huggingface.co/robbyant/lingbot-video-moe-dmd-30b-a3b
- Repositorio de la herramienta de compresion: https://github.com/JonathanColetti/Video-Model-Compressor
- Issues del repositorio: https://github.com/JonathanColetti/Video-Model-Compressor/issues
- Muestras de video en el repositorio del modelo:
  - https://huggingface.co/JonathanColetti/LingBot-Video-MoE-DMD-Small/resolve/main/samples/river.mp4
  - https://huggingface.co/JonathanColetti/LingBot-Video-MoE-DMD-Small/resolve/main/samples/lingbot_building_3way.mp4
  - https://huggingface.co/JonathanColetti/LingBot-Video-MoE-DMD-Small/resolve/main/samples/lingbot_car.mp4
