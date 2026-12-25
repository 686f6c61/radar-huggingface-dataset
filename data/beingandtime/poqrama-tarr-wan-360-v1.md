# beingandtime/PoQrama.Tarr.WAN.360.v1

## Resumen

PoQrama.Tarr.WAN.360.v1 es un par de adaptadores LoRA desarrollados por Being & Time, LLC para el modelo base Wan2.2-I2V-A14B de Wan-AI. Su funcion es anadir movimiento a panoramas equirectangulares (ERP) completos de 2:1, generando videos cortos de 360 grados con punto de vista fijo a partir de una imagen ERP y un prompt de movimiento. No es un modelo independiente, sino un adaptador que se carga sobre los dos expertos de denoising (alto y bajo ruido) del modelo base.

El proyecto forma parte de la investigacion PoQrama, orientada a reconstruir entornos a partir de medios personales para su reutilizacion como memoria episodica. Mientras que el adaptador hermano PoQrama.Tarr.FLUX.360.v1 completa panoramas estaticos parciales, este adaptador WAN anade movimiento a panoramas ya completos. Es relevante porque aborda una tarea poco cubierta: la generacion de video 360 con continuidad esferica, aunque el propio autor advierte que la evaluacion de la continuidad de la costura esferica y la consistencia polar aun no es exhaustiva.

El repositorio ocupa 0,6 GB y contiene dos ficheros safetensors de 306.801.576 bytes cada uno, uno para cada experto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan2.2-I2V-A14B (modelo de difusion image-to-video con dos expertos de denoising, alto y bajo ruido) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Wan2.2-I2V-A14B es de 14B) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de difusion de video; no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (la inferencia de referencia usa BF16) |
| Idiomas soportados | Ingles (prompts de texto) |
| Licencia | Apache 2.0 para los adaptadores; el modelo base Wan2.2-I2V-A14B se distribuye bajo su propia licencia upstream |
| Formato de pesos | Safetensors (dos ficheros: high_noise_lora.safetensors y low_noise_lora.safetensors) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 32 con tasa de aprendizaje 1e-4, aplicados sobre los modulos `q`, `k`, `v`, `o`, `ffn.0` y `ffn.2` de cada experto del modelo base. Wan2.2-I2V-A14B emplea dos expertos de denoising separados (alto y bajo ruido), y cada fichero LoRA se carga en su experto correspondiente. El entrenamiento se realizo en DiffSynth-Studio con precision BF16 y gradient checkpointing con offload activado.

El dataset de entrenamiento consistio en 131 clips ERP de punto de vista estacionario a 960 x 480, cada uno de 49 fotogramas a 16 FPS, con captions generadas por Qwen3-VL-8B. El material procedia de fuentes publicas de NASA, Wikimedia Commons y Pexels, con una parte importante de 360 Content Exchange en Pexels. Se entreno una epoca por experto con el dataset repetido ocho veces, lo que supone 1.048 iteraciones por experto. Las fracciones de indice del scheduler fueron 0-0.358 para el experto de alto ruido y 0.358-1.0 para el de bajo ruido.

## Capacidades

- Generacion de video image-to-video a partir de una imagen equirectangular completa de 2:1 y un prompt de movimiento.
- Punto de vista estacionario: el movimiento se genera dentro de la escena sin desplazar la camara.
- Salida por defecto de 960 x 480 con 49 fotogramas a 16 FPS; opcion de 2048 x 1024 mediante `--width 2048`.
- Inferencia con 50 pasos de denoising y VAE con tiles.
- Carga de ambos adaptadores con alpha 1.
- Captions de entrenamiento generadas con Qwen3-VL-8B, lo que implica que el modelo responde a prompts descriptivos en ingles.
- No dispone de tool calling, modo thinking, vision de entrada mas alla de la imagen ERP ni capacidades de audio.

## Casos de uso

- Animacion de panoramas 360 para memoria episodica: a partir de un panorama ERP reconstruido con el adaptador FLUX, se genera un clip con movimiento ambiental (viento en arboles, gente caminando) para revisitar el entorno.
- Creacion de contenido inmersivo para visores VR: el video ERP de 960 x 480 o 2048 x 1024 puede reproducirse en visores con proyeccion equirectangular para experiencias de camara fija.
- Prototipado de escenas para produccion audiovisual: generar variantes de movimiento sobre un panorama base antes de decidir el rodaje o la animacion final.
- Demos de investigacion en generacion de video 360: el adaptador sirve como referencia reproducible para estudiar continuidad de costura esferica y consistencia polar.
- Archivado de espacios con vida: anadir movimiento plausible a fotografias panoramicas de espacios publicos o naturales para presentaciones y documentales breves.
- Integracion en pipelines de reconstruccion con FLUX: el ejemplo del autor encadena el adaptador FLUX (panorama estatico) con este adaptador WAN (movimiento), mostrando compatibilidad preliminar entre ambas etapas.
- Generacion de fondos animados en bucle para instalaciones o pantallas: los clips de 49 fotogramas a 16 FPS pueden reproducirse en loop, aunque el autor advierte de posibles cortes visibles al volver al primer fotograma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta tiempos de denoising en una RTX PRO 6000 Blackwell (96 GB): aproximadamente 5 minutos 44 segundos para 960 x 480 y 60 minutos para 2048 x 1024, sin incluir el resto del pipeline.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica que se necesita un entorno CUDA con soporte BF16 y memoria suficiente para ambos expertos de Wan, el text encoder y el VAE.
- GPU de referencia del autor: RTX PRO 6000 Blackwell con 96 GB, donde la denoising tarda unos 5 min 44 s a 960 x 480 y unos 60 min a 2048 x 1024.
- No hay datos publicados sobre si cabe en GPU de consumo (RTX 4090, etc.); el requisito de cargar dos expertos de 14B en BF16 junto con text encoder y VAE sugiere necesidades de VRAM elevadas, pero no se confirma en la informacion disponible.
- Despliegue: DiffSynth-Studio (version 2.2.4, con PyTorch 2.11.0 y CUDA 12.8 en el entorno de validacion). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput y latencia: solo los tiempos de denoising citados; no se reportan metricas de throughput por fotograma ni latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PoQrama.Tarr.WAN.360.v1 | LoRA sobre Wan2.2-I2V-A14B (image-to-video 360) | Adaptador LoRA r=32; base 14B | No aplica | Apache 2.0 (adaptador) | Hugging Face |
| Wan2.2-I2V-A14B | Modelo base image-to-video | 14B | No aplica | Licencia upstream de Wan-AI | Hugging Face |
| PoQrama.Tarr.FLUX.360.v1 | Adaptador para completar panoramas estaticos | No disponible | No aplica | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de otros adaptadores comparables de video 360 en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base y el adaptador hermano del mismo proyecto.

## Limitaciones y advertencias

- La continuidad de la costura esferica, la consistencia polar y la generalizacion entre escenas no se han evaluado de forma exhaustiva.
- La apariencia y el movimiento pueden desviarse de la imagen de origen; los detalles y el movimiento generados deben interpretarse como reconstruccion plausible, no como fidelidad al material original.
- El demo en bucle puede mostrar un corte visible al volver al primer fotograma.
- El modelo solo admite prompts en ingles y fue entrenado con 131 clips, un dataset pequeno que limita la diversidad de escenas.
- La licencia Apache 2.0 cubre los adaptadores y el ejemplo de inferencia, pero Wan2.2-I2V-A14B se distribuye aparte bajo su propia licencia upstream, que debe revisarse para uso comercial.
- Requiere cargar dos ficheros LoRA en sus expertos correspondientes; una carga incorrecta o con alpha distinto de 1 puede degradar el resultado.
- La inferencia a 2048 x 1024 tarda aproximadamente una hora de denoising en una GPU de 96 GB, lo que limita su uso interactivo.
- No hay datos publicados sobre sesgos, tasas de alucinacion visual ni comportamiento en escenas fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/beingandtime/PoQrama.Tarr.WAN.360.v1
- Modelo base Wan2.2-I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Adaptador hermano PoQrama.Tarr.FLUX.360.v1: https://huggingface.co/beingandtime/PoQrama.Tarr.FLUX.360.v1
- Investigacion PoQrama: https://poqrr.com/research/poqrama
- DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Demo nativo 2048 x 1024 (MP4): https://storage.poqrr.com/assets/research/ugc-flux-directed-2048.mp4
- Fuente de clips 360 en Pexels: https://www.pexels.com/@360-content-exchange-911305817/
