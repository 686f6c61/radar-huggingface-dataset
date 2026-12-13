# lightx2v/SenseNova-Realita-V1.0-GGUF

## Resumen

SenseNova-Realita-V1.0-GGUF es la version cuantizada en formato GGUF del modelo SenseNova-Realita-V1.0, un modelo generativo de video a partir de imagen y texto (image-text-to-video) desarrollado por el equipo lightx2v. El repositorio incluye unicamente los pesos cuantizados del transformer de difusion (DiT) audio-video, del codificador de texto y del VAE de video; no es un modelo autonomo, sino un complemento del modelo base que aporta configuracion, tokenizer, pesos de vision y VAE de audio.

El modelo base cuenta con aproximadamente 33.100 millones de parametros (33.122.992.896 segun los pesos en safetensors) y esta orientado a la sintesis de video condicionada por imagen y texto, con soporte de audio segun la estructura de componentes descrita. Esta version GGUF permite ejecutar los componentes principales en precisiones reducidas (Q4_0, Q6_K y Q8_0), lo que reduce significativamente los requisitos de memoria frente a los pesos originales.

La relevancia de esta publicacion radica en que facilita el despliegue local de un modelo de generacion de video de gran tamano mediante cargadores GGUF especializados para las arquitecturas de Realita, con un rango de descarga total que va de 34,66 GiB en Q4_0 a 62,17 GiB en Q8_0. La licencia Apache 2.0 permite uso comercial, aunque las limitaciones propias de la generacion de video (coherencia temporal, sesgos de datos y coste computacional) siguen aplicando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) audio-video con codificador de texto y VAE de video |
| Parametros totales | 33.122.992.896 (modelo base, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q6_K, Q8_0 (por componente: DiT, text encoder y video VAE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 159,6 GB |
| Pipeline | image-text-to-video |
| Componentes incluidos | DiT, text encoder, video VAE (el VAE de audio y los pesos de vision estan en el modelo base) |
| Descargas | 4070 |
| Likes | 15 |

Desglose de tamano por precision:

| Precision | DiT | Text encoder | Video VAE | Total descarga |
|---|---:|---:|---:|---:|
| Q4_0 | 18,49 GiB | 14,22 GiB | 1,95 GiB | 34,66 GiB |
| Q6_K | 29,17 GiB | 20,08 GiB | 2,53 GiB | 51,77 GiB |
| Q8_0 | 33,52 GiB | 25,57 GiB | 3,07 GiB | 62,17 GiB |

## Arquitectura y entrenamiento

El modelo se basa en un transformer de difusion (DiT) para la generacion conjunta de audio y video, acompanado de un codificador de texto y un VAE de video. La model card del repositorio GGUF no detalla la composicion interna del DiT (numero de bloques, dimensiones de atencion, mecanismos de atencion temporal) ni el esquema de condicionamiento imagen-texto mas alla de la etiqueta del pipeline.

Respecto al entrenamiento, la informacion proporcionada no incluye el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino preferencial. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La unica informacion tecnica disponible es la estructura de componentes cuantizados y la advertencia de que la inferencia requiere un cargador GGUF compatible con las arquitecturas de Realita, ademas del modelo base para configuracion, tokenizer, pesos de vision y VAE de audio.

## Capacidades

- Generacion de video condicionada por imagen y texto (image-text-to-video).
- Generacion de audio asociada al video, segun la presencia de un transformer audio-video y un VAE de audio en el modelo base.
- Codificacion de texto mediante un codificador dedicado cuantizado de forma independiente.
- Decodificacion de video mediante un VAE de video cuantizado.
- Ejecucion en precisiones reducidas (Q4_0, Q6_K, Q8_0) para adaptarse a distintos presupuestos de memoria.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio como capacidades de lenguaje: no disponible (el modelo es generativo de video, no un LLM conversacional).

## Casos de uso

- Prototipado de generacion de video local: usar la variante Q4_0 (34,66 GiB totales) para experimentar con sintesis image-text-to-video en estaciones de trabajo con GPU de gran memoria, reduciendo el coste frente a los pesos originales.
- Produccion de clips cortos para redes sociales: generar videos a partir de una imagen de referencia y un prompt textual, aprovechando el condicionamiento imagen-texto para mantener la identidad visual del sujeto.
- Previsualizacion de storyboards: convertir imagenes clave de un guion en clips animados para validar ritmo y composicion antes de la produccion final.
- Generacion de video con audio sincronizado: emplear el VAE de audio del modelo base junto con los componentes cuantizados para obtener clips con pista sonora asociada.
- Despliegue en infraestructura propia con requisitos de privacidad: al ser Apache 2.0 y ejecutarse con cargadores GGUF, permite procesar material visual sensible sin enviarlo a servicios en la nube.
- Investigacion en eficiencia de cuantizacion: comparar la calidad de salida entre Q4_0, Q6_K y Q8_0 para estudiar el impacto de la precision en modelos de difusion de video de 33.000 millones de parametros.
- Integracion en pipelines de generacion de contenido: encadenar el modelo con herramientas de edicion y montaje para automatizar la creacion de material audiovisual a partir de catalogos de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 34,66 GiB en Q4_0, 51,77 GiB en Q6_K y 62,17 GiB en Q8_0, solo para los pesos cuantizados; hay que anadir la memoria de activaciones y del VAE de audio del modelo base.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 48 GB o mas para las variantes Q4_0 y Q6_K; Q8_0 requiere aproximadamente 80 GB o reparto entre varias GPU.
- Cabe en GPU de consumo: no de forma completa en una unica GPU de consumo; una RTX 4090 (24 GB) no puede alojar ni la variante Q4_0 completa, por lo que seria necesario repartir componentes entre GPU y CPU o entre varias GPU.
- Opciones de despliegue: cargadores GGUF compatibles con las arquitecturas de Realita (requisito explicito de la model card); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de generacion image-text-to-video que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio GGUF no es autonomo: requiere el modelo base lightx2v/SenseNova-Realita-V1.0 para configuracion, tokenizer, pesos de vision y VAE de audio.
- La inferencia exige un cargador GGUF especifico para las arquitecturas de Realita; las herramientas genericas pueden no ser compatibles.
- La cuantizacion Q4_0 puede degradar la calidad visual y la coherencia temporal del video generado frente a Q8_0 o a los pesos originales.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de video entrenado con datos no especificados, puede reproducir sesgos de representacion y estereotipos presentes en dichos datos.
- Riesgo de alucinacion visual: el modelo puede generar contenido incoherente con la imagen o el texto de entrada, especialmente en escenas complejas o movimientos rapidos.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento uniforme en prompts en castellano.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base y de los datos de entrenamiento, no documentadas en esta ficha.
- El coste de memoria (34,66 GiB minimo) limita el despliegue a hardware profesional o a configuraciones multi-GPU.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-GGUF
- Modelo base: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0
- Componente DiT Q4_0: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-GGUF/blob/main/dit/SenseNova-Realita-V1.0-DiT-Q4_0.gguf
- Componente text encoder Q4_0: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-GGUF/blob/main/text_encoder/SenseNova-Realita-V1.0-TextEncoder-Q4_0.gguf
- Componente video VAE Q4_0: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-GGUF/blob/main/video_vae/SenseNova-Realita-V1.0-VideoVAE-Q4_0.gguf
