# Efficient-Large-Model/SANA-Video_2.5

## Resumen

SANA-Video 2.5 es un modelo generativo multimodal desarrollado por NVIDIA Labs (NVlabs) dentro de la familia Efficient-Large-Model, orientado a la generacion conjunta de video y audio sincronizado a partir de texto. Se trata de un modelo de 16B parametros (16.917.427.648 en total) que combina un flujo de video de 14B con un flujo de audio de 2B, capaz de producir clips de 5 a 15 segundos a 1344x768 y 24 FPS con audio estereo de 32 kHz (voz, efectos de sonido, ambiente y musica) en una sola pasada.

Su relevancia actual radica en que escala la arquitectura de atencion hibrida lineal de SANA-Video 2.0 a 16B parametros y 15 segundos de duracion, manteniendo una eficiencia que le permite generar mas rapido que en tiempo real en una unica GPU (un clip de 5 s en 2,6 s y uno de 15 s en 9,0 s sobre una GB200). Ademas, soporta dialogo hablado en ingles y chino, estructura multi-plano y una variante few-step destilada que genera en 8 o 4 pasos sin CFG. Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 77,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SanaVideo25 (hibrida: atencion lineal y softmax en proporcion 3:1 en el backbone de video; flujo de audio con cross-attention alineada en tiempo fisico) |
| Parametros totales | 16B (16.917.427.648): 14B flujo de video + 2B flujo de audio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el text encoder acepta hasta 1024 tokens y el modelo genera clips de 5, 10 o 15 s |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y chino (dialogo hablado); prompts de texto en ingles y chino |
| Licencia | Apache 2.0 (pesos de SANA-Video 2.5); los componentes de terceros mantienen sus propias licencias |
| Formato de pesos | safetensors |

Especificaciones adicionales del modelo:

| Componente | Detalle |
|---|---|
| Backbone de video | Atencion hibrida, 3:1 lineal frente a softmax (disposicion de SANA-Video 2.0) |
| Flujo de audio | 40 capas, intercambio de informacion con cada capa de video mediante cross-attention alineada en tiempo fisico |
| Text encoder | Qwen3-VL-4B (seis caracteristicas de capas ocultas, hasta 1024 tokens) |
| Video VAE | LTX-2.5 VAE (compresion 8 x 32 x 32, 128 canales) |
| Audio VAE | MiniMax-H3 waveform VAE (estereo 32 kHz, 40 latentes por segundo) |
| Salida | 1344 x 768, 24 FPS, 5 / 10 / 15 s, audio estereo 32 kHz |
| Muestreo few-step | Modelo few-step: 8 o 4 pasos, sin CFG |
| Muestreo base | 30 pasos, sampler estocastico (eta = 0,6), flow shift 12 (video) / 3 (audio), video CFG 3 -> 6, audio CFG 7 |

## Arquitectura y entrenamiento

SANA-Video 2.5 emplea una arquitectura hibrida de atencion en la que el backbone de video combina capas de atencion lineal y de atencion softmax en una proporcion 3:1, heredando la disposicion de SANA-Video 2.0. Sobre ese backbone se acopla un flujo de audio de 40 capas que intercambia informacion con cada capa de video mediante cross-attention alineada en tiempo fisico, lo que permite que el audio generado (voz, efectos, ambiente y musica) permanezca sincronizado con los fotogramas. El modelo se apoya en un text encoder Qwen3-VL-4B que extrae seis caracteristicas de capas ocultas con hasta 1024 tokens, un Video VAE LTX-2.5 con compresion 8 x 32 x 32 y 128 canales, y un Audio VAE MiniMax-H3 de forma de onda estereo a 32 kHz con 40 latentes por segundo.

El modelo se distribuye en dos variantes: un modelo base con muestreo de 30 pasos (sampler estocastico con eta = 0,6, flow shift 12 para video y 3 para audio, video CFG de 3 a 6 y audio CFG 7) y un modelo few-step destilado a partir del base que genera en 8 o 4 pasos sin CFG, lo que habilita la generacion mas rapida que en tiempo real. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 1344 x 768, 24 FPS, con duraciones de 5, 10 o 15 segundos.
- Generacion de audio a partir de texto (text-to-audio): voz, efectos de sonido, ambiente y musica.
- Generacion conjunta de audio y video (text-to-audio-video / audio-video) en una sola pasada, con audio sincronizado con los fotogramas.
- Dialogo hablado en ingles y chino, con personajes que pronuncian las lineas escritas en el prompt.
- Estructura multi-plano: un mismo prompt puede describir varios planos, y el modelo corta entre ellos manteniendo la coherencia de personajes y escena.
- Estilos diversos: accion real, anime 2D y animacion 3D.
- Control de prompt estructurado con descripcion multimodal integrada (planos, marcas de tiempo, lineas de dialogo, paisaje sonoro global y musica no diegetica).
- Generacion few-step (8 o 4 pasos, sin CFG) para inferencia rapida, mas rapida que en tiempo real.
- No se mencionan en la informacion disponible capacidades de tool calling, function calling, agentes ni razonamiento multi-paso, al tratarse de un modelo generativo de video y audio, no de un modelo de lenguaje conversacional.

## Casos de uso

- Produccion de anuncios y piezas de marketing: generar clips de 5 a 15 s con voz en off, musica y efectos sincronizados a partir de un prompt estructurado, reduciendo el coste frente a rodaje o animacion tradicional. La generacion mas rapida que en tiempo real permite iterar rapidamente sobre variantes de prompt.
- Creacion de contenido para redes sociales: clips verticales u horizontales de 768p con dialogo en ingles o chino y ambiente sonoro completo, generados en segundos en una unica GPU, adecuado para flujos de publicacion frecuente.
- Previsualizacion de guiones y storyboards animados: el soporte multi-plano con marcas de tiempo permite describir varios planos en un solo prompt y obtener una previsualizacion con audio antes de pasar a produccion.
- Doblaje y localizacion de escenas: el modelo genera dialogo hablado en ingles y chino dentro del propio clip, lo que facilita producir versiones localizadas de una misma escena cambiando las lineas de dialogo del prompt.
- Animacion 2D y 3D para videojuegos o series: la capacidad de mantener coherencia de personajes y escena entre planos permite generar secuencias de animacion con dialogo sincronizado.
- Prototipado de musica y paisaje sonoro para video: el prompt admite descripciones separadas de paisaje sonoro y musica no diegetica, util para generar bandas sonoras provisionales alineadas con la imagen.
- Generacion de material para formacion y simulacion: escenas realistas con dialogo y sonido ambiente para contenidos educativos o demostraciones, gracias a la generacion conjunta de imagen y audio en una pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta cifras de velocidad de inferencia:

| Escenario | Duracion del clip | Tiempo de generacion | Pasos | Hardware |
|---|---|---|---|---|
| 1344 x 768 con audio | 5 s | 2,6 s | 8 (few-step, con Sol-Engine) | 1 x GB200 |
| 1344 x 768 con audio | 15 s | 9,0 s | 8 (few-step, con Sol-Engine) | 1 x GB200 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 77,2 GB y el modelo tiene 16B parametros; las cifras de VRAM por cuantizacion no se detallan en la informacion proporcionada.
- GPU recomendadas: la model card reporta tiempos sobre una GB200 (un clip de 5 s en 2,6 s y uno de 15 s en 9,0 s a 1344 x 768 con audio, 8 pasos con Sol-Engine). No se especifican otras GPU recomendadas.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: la libreria indicada es `sana`; no se detallan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a generacion de video).
- Latencia y throughput: mas rapido que en tiempo real en una GB200 con el modelo few-step de 8 pasos (5 s de video en 2,6 s; 15 s en 9,0 s). No se reportan cifras para el modelo base de 30 pasos ni para otras GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento, licencia y disponibilidad de alternativas de generacion conjunta de video y audio). Por tanto, la comparativa se marca como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como modelo generativo entrenado con datos a gran escala, es previsible que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no se cuantifica; en generacion de video y audio el riesgo se manifiesta como incoherencias visuales, labiales o de sincronizacion entre voz y fotogramas.
- Limitaciones de contexto e idioma: el dialogo hablado solo esta soportado en ingles y chino; la duracion maxima de clip es de 15 s y la resolucion de salida es 1344 x 768 a 24 FPS.
- Restricciones de licencia: los pesos de SANA-Video 2.5 se publican bajo Apache 2.0, pero los componentes de terceros (por ejemplo, el text encoder Qwen3-VL-4B, el Video VAE LTX-2.5 y el Audio VAE MiniMax-H3) mantienen sus propias licencias, que deben revisarse antes de uso comercial.
- Caveats para produccion: el modelo base requiere 30 pasos de muestreo con CFG, mientras que la variante few-step (8 o 4 pasos sin CFG) es la adecuada para inferencia rapida; las cifras de velocidad reportadas corresponden a una GB200 con Sol-Engine y no se han verificado en otro hardware. No se detallan requisitos de VRAM ni opciones de cuantizacion, lo que complica el dimensionamiento en infraestructura propia.
- El prompt estructurado (planos, marcas de tiempo, lineas de dialogo, paisaje sonoro) sigue un formato especifico; los prompts fuera de ese formato pueden degradar la coherencia multi-plano y la sincronizacion de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Pagina del proyecto: https://nvlabs.github.io/Sana/Video25/
- Paper: https://arxiv.org/abs/2611.37711
- Repositorio GitHub: https://github.com/NVlabs/Sana
- Assets y demos: https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets
