# abhaysachan/InfiniGPT-SanaSprint

## Resumen

InfiniGPT-SanaSprint es un repositorio de pesos exportados en formato MNN para la aplicacion movil InfiniGPT en Android, desarrollado por el usuario abhaysachan. No se trata de un modelo de lenguaje generativo al uso, sino de un paquete de componentes de generacion de imagenes: el transformer Sana Sprint (0,6B parametros, 1024 px) y los autoencoders DC-AE/DC-AE-Lite/DC-AE-Mini, junto con MobileSAM para segmentacion. El objetivo es ejecutar generacion de imagenes en dispositivo (on-device) en telefonos Android mediante el motor MNN.

El flujo de generacion combina estos componentes con un encoder de texto Gemma 2 2B cuantizado en Q4_K_M, que no se redistribuye en este repositorio sino que la aplicacion descarga por separado desde `bartowski/gemma-2-2b-it-GGUF`. El repositorio ocupa 2,5 GB y esta etiquetado para generacion de imagenes en ingles.

Es relevante porque ilustra el patron de despliegue de difusion en movil: exportaciones cuantizadas (INT4 para el transformer, INT8 para el VAE decoder) con verificacion de integridad SHA-256 y seleccion adaptativa de CPU/GPU. El autor indica que las pruebas se han realizado en un POCO X6 Pro y que el rendimiento en otros dispositivos requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion Sana Sprint + autoencoder DC-AE; encoder de texto Gemma 2 2B (externo) |
| Parametros totales | 0,6B en el transformer Sana Sprint (1024 px); tamano del VAE y MobileSAM no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | INT4 (transformer `sana_t_int4.mnn`), INT8 (VAE decoder `sana_vae_dec_1024_int8.mnn`), Q4_K_M en el encoder Gemma externo |
| Idiomas soportados | ingles (`en`) |
| Licencia | Mixta Apache-2.0 y MIT (`mixed-apache-2.0-and-mit`); componentes bajo Apache-2.0 (Sana Sprint, DC-AE-Lite, MobileSAM) y MIT (DC-AE-Mini) |
| Formato de pesos | MNN (`.mnn`) para ejecucion en Android; GGUF para el encoder Gemma externo |

## Arquitectura y entrenamiento

El componente principal es el transformer de difusion Sana Sprint de 0,6B parametros a 1024 px, procedente de `Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers`. Se exporta a MNN en INT4 para el transformer y en INT8 para el decoder del VAE, sin que se incluya ninguna exportacion INT8 del transformer. Los autoencoders DC-AE-Lite y DC-AE-Mini provienen de MIT-HAN-Lab, y MobileSAM se usa para rutas opcionales de segmentacion.

La condicion de texto se obtiene de Gemma 2 2B instruido (`gemma-2-2b-it-Q4_K_M.gguf`), descargado aparte por la aplicacion, de modo que el pipeline completo es texto (Gemma) -> difusion (Sana Sprint) -> decodificacion latente (DC-AE). El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo ajuste por RLHF/DPO, ya que solo redistribuye artefactos de inferencia exportados. Como innovaciones de despliegue destacan la verificacion de tamanos fijados y checksums SHA-256 antes de la instalacion, y una prueba de preparacion del dispositivo que ejecuta una muestra por el motor adaptativo CPU/GPU sin guardar imagen.

## Capacidades

- Generacion de imagenes a partir de texto en ingles mediante el pipeline Sana Sprint + DC-AE + Gemma 2 2B.
- Decodificacion latente con el VAE decoder INT8 a 1024 px.
- Rutas opcionales de decodificacion, edicion de imagen y segmentacion (MobileSAM).
- Ejecucion on-device en Android con el motor MNN y seleccion adaptativa de CPU/GPU.
- Verificacion de integridad de pesos por tamano y SHA-256 antes de instalar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje conversacional.
- Capacidad multilingue limitada al ingles en la condicion de texto.

## Casos de uso

- Generacion de imagenes offline en Android: la aplicacion InfiniGPT descarga `sana_t_int4.mnn` y `sana_vae_dec_1024_int8.mnn` junto con el encoder Gemma Q4_K_M y genera imagenes 1024 px sin conexion, aprovechando las exportaciones cuantizadas para caber en memoria movil.
- Edicion de imagen en dispositivo: las rutas opcionales de edicion permiten modificar imagenes existentes localmente, util en escenarios con requisitos de privacidad donde no se quiere enviar contenido a la nube.
- Segmentacion de objetos en movil: MobileSAM incluido en el repositorio permite segmentar regiones de una imagen en el telefono, por ejemplo para recortes o mascaras previas a la edicion.
- Integracion en aplicaciones Android personalizadas: desarrolladores pueden empaquetar los `.mnn` y el GGUF de Gemma en su propia app y reutilizar el patron de verificacion SHA-256 y prueba de preparacion del dispositivo.
- Prototipado de difusion en movil: sirve como referencia de exportacion MNN INT4/INT8 de Sana Sprint para medir latencia y calidad en distintos SoC Android.
- Evaluacion de pipeline texto-a-imagen con encoder externo: util para comparar el uso de Gemma 2 2B Q4_K_M como encoder de texto frente a alternativas en dispositivos con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que el rendimiento medido es especifico del dispositivo y que las exportaciones se han probado en un POCO X6 Pro, sin cifras de latencia, throughput ni metricas de calidad (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el repositorio ocupa 2,5 GB y el transformer INT4 mas el VAE decoder INT8 y el encoder Gemma Q4_K_M deben caber en memoria del dispositivo.
- GPU recomendadas: no aplica GPU de escritorio; el objetivo es GPU integrada en SoC Android. El autor cita pruebas en POCO X6 Pro.
- Cabe en consumer GPU: no disponible; el despliegue previsto es movil, no escritorio.
- Opciones de despliegue: motor MNN en Android (formato `.mnn`); el encoder Gemma se ejecuta en GGUF Q4_K_M. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput: no disponible; depende de drivers y memoria del dispositivo, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfiniGPT-SanaSprint | 0,6B (transformer) + Gemma 2 2B externo | no aplica (generacion de imagen) | sin benchmarks publicados | Mixta Apache-2.0/MIT | Hugging Face, formato MNN |
| Sana Sprint 0.6B 1024px (Efficient-Large-Model) | 0,6B | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face, formato diffusers |
| DC-AE-Lite / DC-AE-Mini (MIT-HAN-Lab) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 / MIT | Hugging Face |
| Gemma 2 2B IT Q4_K_M (bartowski) | 2B | no disponible en esta ficha | no disponible en esta ficha | Terminos de Gemma de Google | Hugging Face, formato GGUF |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; solo imagenes a partir de texto en ingles.
- Solo ingles en la condicion de texto; no hay soporte multilingue documentado.
- Rendimiento y calidad dependen del dispositivo; solo se ha probado en POCO X6 Pro y el autor advierte que otros dispositivos requieren pruebas.
- La licencia es mixta y cubre la coleccion, no una relicencia de los componentes; hay que respetar Apache-2.0, MIT y los Terminos de Gemma por separado.
- Gemma no se redistribuye en el repositorio; la aplicacion lo descarga de un tercero, lo que anade una dependencia externa y obligaciones de licencia adicionales.
- No se incluye exportacion INT8 del transformer, lo que limita las opciones de precision en dispositivos con restricciones de memoria.
- Riesgo de alucinacion visual y sesgos del modelo de difusion subyacente no evaluados en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado ni benchmarks, lo que reduce su madurez para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/abhaysachan/InfiniGPT-SanaSprint
- Modelo base Sana Sprint: https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers
- Encoder Gemma 2 2B GGUF: https://huggingface.co/bartowski/gemma-2-2b-it-GGUF
- Licencias del repositorio: https://huggingface.co/abhaysachan/InfiniGPT-SanaSprint/blob/main/README.md
