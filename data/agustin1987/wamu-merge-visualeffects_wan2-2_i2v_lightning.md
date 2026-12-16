# Agustin1987/WAMU-Merge-VisualEffects_WAN2.2_I2V_LIGHTNING

## Resumen

WAMU-Merge-VisualEffects_WAN2.2_I2V_LIGHTNING es un modelo de difusion para generacion de video a partir de imagen (image-to-video, I2V) publicado en Hugging Face por el usuario Agustin1987. Por su nombre y la etiqueta de pipeline `diffusers:WanImageToVideoPipeline`, se trata de un merge o ajuste fino derivado de la familia Wan 2.2, orientado a efectos visuales y con la variante "LIGHTNING" que sugiere destilacion para reducir pasos de muestreo. El repositorio ocupa 68,8 GB y contiene pesos en formato safetensors con 14.288.901.184 parametros.

La model card esta practicamente vacia: es la plantilla automatica de diffusers sin rellenar, por lo que no hay informacion sobre datos de entrenamiento, licencia, idiomas ni evaluacion. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un checkpoint reciente y sin validacion comunitaria. Su relevancia es limitada y debe tratarse como un experimento de la comunidad, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline diffusers `WanImageToVideoPipeline`, probablemente difusion latente de video basada en Wan 2.2) |
| Parametros totales | 14.288.901.184 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion de video) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/FP8) |
| Idiomas soportados | no disponible (la generacion de video no depende de idioma; prompts probablemente en ingles y chino por la familia Wan) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | diffusers |
| Tamano del repositorio | 68,8 GB |
| Pipeline declarado | `WanImageToVideoPipeline` |
| Fecha de creacion | 2026-12-16 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna en la model card. Por el identificador del pipeline (`WanImageToVideoPipeline`) y el nombre del checkpoint, cabe inferir que se trata de un modelo de difusion latente para generacion de video condicionada por imagen, derivado de Wan 2.2, con una variante "LIGHTNING" que en la practica de la comunidad suele corresponder a destilacion por trayectoria (distillation) para permitir inferencia en pocos pasos (tipicamente 4-8 en lugar de 20-50). El sufijo "Merge" y "VisualEffects" sugiere una fusion de pesos o un ajuste fino orientado a efectos visuales, pero no se documenta ni la receta de merge ni el dataset utilizado.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (poco habitual en modelos de difusion) ni innovaciones tecnicas como atencion lineal o decodificacion especulativa. Cualquier afirmacion al respecto seria especulativa.

## Capacidades

- Generacion de video a partir de una imagen de entrada (image-to-video) mediante el pipeline `WanImageToVideoPipeline` de diffusers.
- Generacion condicionada por prompt textual (text-to-video como caso derivado del pipeline I2V, segun la implementacion estandar de Wan).
- Orientacion declarada a efectos visuales ("VisualEffects") por el nombre del checkpoint, aunque no se detalla que tipo de efectos.
- Variante "LIGHTNING" que, por convencion de la comunidad, apunta a inferencia acelerada con pocos pasos de denoising.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision de entrada mas alla de la imagen condicionante, audio ni modo "thinking".
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado de efectos visuales para video corto: el checkpoint puede usarse en un pipeline diffusers para animar una imagen fija con efectos estilizados, aprovechando la variante LIGHTNING para reducir el numero de pasos y el coste de generacion en iteraciones de diseno.
- Animacion de fotogramas clave en preproduccion: a partir de un still generado o capturado, el modelo produce clips breves que sirven como animatic para validar encuadres y movimiento antes de rodar o renderizar en 3D.
- Generacion de clips para redes sociales: con prompts en ingles o chino y una imagen base, se pueden producir clips de pocos segundos para pruebas de concepto creativas, siempre que se valide visualmente la calidad por la ausencia de benchmarks.
- Investigacion sobre merges de modelos de difusion: el checkpoint es util como objeto de estudio para comparar el efecto de fusionar pesos de Wan 2.2 con ajustes de efectos visuales y destilacion LIGHTNING.
- Integracion en pipelines de diffusers para pruebas automatizadas: al cargarse con `WanImageToVideoPipeline`, puede incorporarse a scripts de generacion por lotes en entornos con GPU de gran memoria para evaluar latencia y consumo.
- Experimentacion con inferencia de pocos pasos: la variante LIGHTNING permite medir el compromiso entre calidad y numero de pasos (por ejemplo, 4 frente a 8 frente a 20) en una GPU concreta, aunque los resultados no estan publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 14.288.901.184 parametros, en precision completa (fp32) los pesos ocupan aproximadamente 57 GB; en bf16/fp16, unos 28,6 GB; en fp8, unos 14,3 GB. A esto hay que sumar activaciones y el codificador de texto/VAE del pipeline, por lo que en la practica se requiere una GPU de 40-80 GB para bf16 y al menos 24-32 GB para variantes cuantizadas.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para bf16 sin cuantizar; RTX 4090 24 GB o RTX A6000 48 GB para variantes cuantizadas o con offloading.
- Cabe en GPU de consumo: posible en RTX 4090 24 GB solo con cuantizacion agresiva y tecnicas de offloading a CPU/RAM; en GPUs de 16 GB o menos no es viable sin comprometer fuertemente la calidad o la velocidad.
- Opciones de despliegue: diffusers (pipeline `WanImageToVideoPipeline`) es la via documentada por la etiqueta del repositorio; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de video.
- Latencia y throughput: no disponibles. La variante LIGHTNING sugiere inferencia en pocos pasos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAMU-Merge-VisualEffects_WAN2.2_I2V_LIGHTNING | 14.288.901.184 | Difusion I2V (derivado de Wan 2.2) | no aplica | no disponible | Hugging Face, 0 descargas |
| Wan 2.2 I2V (original) | no disponible en esta ficha | Difusion I2V | no aplica | no disponible en esta ficha | Hugging Face |
| Otros modelos I2V de la comunidad (p. ej. derivados de Wan, CogVideoX, LTX-Video) | no disponible en esta ficha | Difusion I2V | no aplica | variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- La model card esta sin rellenar: no hay informacion sobre licencia, datos de entrenamiento, sesgos ni evaluacion, lo que impide valorar su uso comercial o su calidad de forma rigurosa.
- Licencia no disponible: no debe asumirse permiso de uso comercial; conviene contactar con el autor o revisar el repositorio base Wan 2.2 antes de desplegarlo.
- Riesgo de alucinacion visual y artefactos: al ser un modelo de difusion de video sin benchmarks publicados, la coherencia temporal y la fidelidad a la imagen condicionante no estan verificadas.
- Posibles sesgos heredados del modelo base Wan 2.2 y de los datos de ajuste, no documentados.
- El checkpoint es un merge experimental con 0 descargas y 0 likes: no hay evidencia comunitaria de estabilidad ni de reproducibilidad.
- El tamano del repositorio (68,8 GB) implica costes de almacenamiento y descarga elevados, y la carga en memoria requiere GPUs de gran capacidad.
- No se documenta soporte multilingue de prompts; la familia Wan suele estar entrenada principalmente en ingles y chino.
- No apto para produccion sin validacion previa: no hay pruebas de latencia, throughput ni calidad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Agustin1987/WAMU-Merge-VisualEffects_WAN2.2_I2V_LIGHTNING
- Paper citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Documentacion del pipeline en diffusers: https://huggingface.co/docs/diffusers/api/pipelines/wan
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
