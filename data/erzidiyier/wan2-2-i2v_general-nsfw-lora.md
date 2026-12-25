# erzidiyier/Wan2.2-I2V_General-NSFW-LoRA

## Resumen

Wan2.2-I2V_General-NSFW-LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo base Wan-AI/Wan2.2-I2V-A14B, un modelo de difusion de video imagen-a-video de la familia Wan 2.2. Lo publica el usuario erzidiyier en Hugging Face como espejo de una publicacion original en Civitai, con el objetivo de anadir al modelo base la capacidad de generar contenido explicito para adultos a partir de una imagen de entrada.

El adaptador se distribuye en formato diffusers con la etiqueta `template:diffusion-lora` y una unica palabra de activacion (`nsfwsks`). El repositorio ocupa 1,2 GB, lo que es coherente con un LoRA de rango completo o de rango alto sobre un modelo de 14B de parametros. La licencia declarada es MIT, aunque el modelo base tiene sus propias condiciones de uso que conviene revisar.

Su relevancia es limitada y muy especifica: no es un modelo generalista sino un ajuste fino orientado a un caso de uso concreto, con 0 descargas y 0 likes en el momento de la consulta y con la etiqueta `not-for-all-audiences`, lo que restringe su visibilidad y su uso en entornos productivos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion imagen-a-video; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | no disponible (el adaptador pesa 1,2 GB en disco; el modelo base Wan2.2-I2V-A14B tiene 14B segun su nomenclatura) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | diffusers (adaptador LoRA); tamano del repo 1,2 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA disenado para inyectarse en el modelo base Wan-AI/Wan2.2-I2V-A14B, que pertenece a la familia Wan 2.2 de generacion de video a partir de imagen. La model card no documenta el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni la resolucion de entrenamiento; solo indica que se trata de un espejo de una publicacion de Civitai y que el disparador es la palabra `nsfwsks`.

El entrenamiento se realizo sobre una mezcla de siete datasets alojados en Hugging Face, todos ellos de contenido para adultos: vBogdan/blowjob_dataset, d14945921/wan_blowjob-dataset, d14945921/blowjob, Deenchik/blowjob_1, Amberamberamber/LoraNsfwRedLSP_extracted_lora_full_rank, yesidobyte/nsfw1024 e Intuit-GenSRF/sexting-nsfw-adultconten. No se especifica el numero de imagenes o clips, la composicion porcentual de cada fuente ni si hubo filtrado o curaduria. Tampoco se documenta el uso de tecnicas como decodificacion especulativa, atencion lineal o destilacion, propias de otros modelos de la familia.

## Capacidades

- Generacion de video imagen-a-video condicionada por una imagen de entrada, heredada del modelo base Wan2.2-I2V-A14B.
- Aplicacion de un estilo o contenido especifico mediante la palabra de activacion `nsfwsks`.
- Contenido explicito para adultos, que es el proposito declarado del adaptador.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni modo de pensamiento, dado que no es un modelo de lenguaje.
- Capacidades multilingues: solo ingles segun la etiqueta de idioma.
- No se documentan capacidades de vision, audio ni otras modalidades distintas de la imagen/video.

## Casos de uso

- Generacion de video para adultos en plataformas especializadas: el adaptador se aplicaria sobre Wan2.2-I2V-A14B para producir clips a partir de una imagen fija, usando `nsfwsks` como disparador en el prompt.
- Prototipado de pipelines de difusion imagen-a-video: util para desarrolladores que quieran probar la integracion de un LoRA en diffusers antes de entrenar el suyo propio.
- Investigacion sobre adaptadores de bajo rango en modelos de video: sirve como ejemplo de LoRA de 1,2 GB aplicado a un modelo de 14B, aunque la ausencia de documentacion de hiperparametros limita su valor reproducible.
- Pruebas de seguridad y moderacion de contenido: permite generar muestras controladas para evaluar clasificadores de contenido explicito y sistemas de filtrado.
- Evaluacion de la transferencia de estilo en modelos de video: comparar la salida con y sin el adaptador para medir el efecto del LoRA sobre la fidelidad temporal.
- Uso interno en entornos con control de acceso: despliegue en infraestructura privada con la etiqueta `not-for-all-audiences` respetada, evitando la exposicion publica del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa 1,2 GB, pero la inferencia requiere cargar el modelo base Wan2.2-I2V-A14B (14B de parametros), cuyo consumo depende de la precision y de la resolucion de video.
- GPU recomendadas: no disponible. Por el tamano del modelo base, se espera que requiera GPUs de datacenter (A100, H100) o, como minimo, GPUs de gama alta con suficiente VRAM; no se confirma en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es diffusers, por lo que el despliegue natural es mediante pipelines de diffusers. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V_General-NSFW-LoRA (este) | LoRA sobre Wan2.2-I2V-A14B | Adaptador de 1,2 GB; base de 14B | No aplica | MIT | Hugging Face, 0 descargas |
| lopi999/Wan2.2-I2V_General-NSFW-LoRA | Version referenciada como `new_version` en la model card | No disponible | No aplica | No disponible | Hugging Face |
| Wan-AI/Wan2.2-I2V-A14B | Modelo base imagen-a-video | 14B segun nomenclatura | No aplica | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de comparativas cuantitativas con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido explicito para adultos: el modelo esta marcado con `not-for-all-audiences` y su proposito declarado es generar material NSFW. No es apto para entornos publicos ni para productos dirigidos a menores.
- Licencia: el adaptador declara MIT, pero el modelo base Wan-AI/Wan2.2-I2V-A14B tiene sus propias condiciones de uso que no se detallan en la informacion disponible; es necesario verificar su compatibilidad antes de cualquier uso comercial.
- Documentacion muy escasa: no se especifican hiperparametros de entrenamiento, rango del LoRA, composicion del dataset ni resolucion, lo que impide reproducir el entrenamiento o predecir su comportamiento fuera del caso de uso previsto.
- Sesgos: los datasets de entrenamiento son de contenido para adultos y de origen diverso; no se documenta ningun analisis de sesgos ni de representacion demografica.
- Riesgo de alucinacion y artefactos: al ser un modelo de difusion de video, pueden aparecer artefactos temporales, incoherencias entre fotogramas y deformaciones, agravados por la falta de benchmarks publicados.
- Idioma: solo se declara ingles; el comportamiento con prompts en castellano no esta documentado.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Fecha de creacion y actualizacion: 2026-12-25, sin historial de versiones documentado.

## Enlaces

- Hugging Face: https://huggingface.co/erzidiyier/Wan2.2-I2V_General-NSFW-LoRA
- Publicacion original en Civitai: https://civitai.com/models/1307155
- Version referenciada como nueva version: https://huggingface.co/lopi999/Wan2.2-I2V_General-NSFW-LoRA
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Datasets citados:
  - https://huggingface.co/datasets/vBogdan/blowjob_dataset
  - https://huggingface.co/datasets/d14945921/wan_blowjob-dataset
  - https://huggingface.co/datasets/d14945921/blowjob
  - https://huggingface.co/datasets/Deenchik/blowjob_1
  - https://huggingface.co/datasets/Amberamberamber/LoraNsfwRedLSP_extracted_lora_full_rank
  - https://huggingface.co/datasets/yesidobyte/nsfw1024
  - https://huggingface.co/datasets/Intuit-GenSRF/sexting-nsfw-adultconten
