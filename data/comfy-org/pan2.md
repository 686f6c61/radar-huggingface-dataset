# Comfy-Org/PAN2

## Resumen

PAN2 es un modelo de difusion texto-a-video desarrollado por IFM y redistribuido por Comfy-Org como ficheros de un solo archivo ("single-file") listos para cargar en ComfyUI. El repositorio `Comfy-Org/PAN2` no contiene el modelo original, sino un reempaquetado de los pesos de `IFM/PAN2` y `IFM/FastPAN2` en formatos bf16 e int8, junto con el text encoder y el VAE necesarios para su ejecucion en el nodo de difusion de ComfyUI. Resuelve el problema de integracion: en lugar de descargar y convertir manualmente los pesos originales, el usuario coloca tres safetensors en las carpetas `diffusion_models`, `text_encoders` y `vae` y obtiene un pipeline texto-a-video funcional.

El modelo se publica bajo licencia Apache 2.0 y el repositorio ocupa 152 GB, lo que refleja la presencia de varias variantes de pesos (bf16 e int8) y del text encoder Qwen 3.5 de 9B. La informacion disponible no detalla la arquitectura interna, el numero de parametros ni la longitud de contexto, por lo que esos datos se marcan como no disponibles en esta ficha. La relevancia actual del modelo radica en su integracion directa en el ecosistema ComfyUI, que es hoy uno de los entornos de referencia para experimentar con generacion de video por difusion.

Es importante subrayar que esta ficha describe el reempaquetado de Comfy-Org, no la model card original de IFM, que no se ha proporcionado. Cualquier dato tecnico ausente debe consultarse en el repositorio original `IFM/PAN2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion texto-a-video (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 e int8 (variante int8 con "convrot") |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |
| Tamano del repositorio | 152,0 GB |
| Modelo base | IFM/PAN2 (finetune: IFM/FastPAN2) |
| Text encoder | Qwen 3.5 9B (bf16 e int8) |
| VAE | wan2.2_vae |
| Pipeline | text-to-video |
| Descargas | 61.298 |
| Likes | 54 |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye detalles sobre la arquitectura interna de PAN2: no se especifica si se trata de un transformer de difusion puro, un modelo hibrido o una variante con atencion lineal, ni se documenta el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Lo unico deducible del reempaquetado es que el pipeline combina un text encoder Qwen 3.5 de 9B para la codificacion de prompts, un VAE heredado de Wan 2.2 (`wan2.2_vae`) para la codificacion y decodificacion de video, y el modelo de difusion propiamente dicho, disponible en variantes bf16 e int8.

La existencia de una variante "FastPAN2" en el repositorio original sugiere la publicacion de una version optimizada para inferencia rapida, presumiblemente mediante destilacion de pasos o decodificacion acelerada, aunque no se confirma en la informacion disponible. La cuantizacion int8 con "convrot" indica una conversion de pesos orientada a reducir huella de VRAM manteniendo las convoluciones en un formato rotado compatible con el cargador de ComfyUI. No se dispone de informacion sobre el proceso de entrenamiento ni sobre innovaciones tecnicas especificas del modelo.

## Capacidades

- Generacion de video a partir de prompts de texto mediante difusion, con el pipeline `text-to-video` declarado en el repositorio.
- Dos variantes de inferencia: `pan2_bf16` para maxima calidad y `pan2_int8_convrot` para menor consumo de VRAM.
- Variante adicional `fastpan2_int8_convrot` orientada a generacion acelerada.
- Codificacion de prompts mediante el text encoder Qwen 3.5 9B, lo que habilita instrucciones en lenguaje natural relativamente complejas.
- Integracion nativa con ComfyUI como nodo de difusion single-file.
- No se documenta soporte de tool calling, function calling, agentes, vision de entrada, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de video generativo en ComfyUI: el usuario descarga los tres safetensors, los coloca en las carpetas indicadas y obtiene un grafo texto-a-video funcional sin conversion manual de pesos, lo que acelera la experimentacion.
- Generacion de clips para previsualizacion de guiones: equipos de produccion pueden convertir descripciones textuales de escenas en borradores de video para validar encuadres y ritmo antes del rodaje.
- Creacion de contenido para redes sociales: la variante `fastpan2_int8_convrot` permite iterar rapidamente sobre prompts y producir clips cortos en hardware de gama alta consumer.
- Generacion de material de apoyo en docencia y divulgacion: ilustrar conceptos abstractos con clips generados a partir de descripciones textuales, ajustando el prompt hasta obtener el resultado deseado.
- Investigacion en difusion de video: al estar bajo Apache 2.0 y en formato safetensors, el modelo sirve como base para fine-tuning, ablaciones o comparativas de tecnicas de muestreo.
- Automatizacion de pipelines creativos: integracion del nodo de difusion en flujos de ComfyUI que combinan generacion de imagen, upscaling y composicion para producir secuencias completas.
- Demos y pruebas de concepto de producto: validar la viabilidad de una funcionalidad de video generativo en una aplicacion antes de invertir en infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 152 GB, pero ese tamano incluye todas las variantes (bf16 e int8) y el text encoder Qwen 3.5 9B, no la huella de inferencia de una sola configuracion.
- La variante `pan2_int8_convrot` reduce el peso del modelo de difusion respecto a `pan2_bf16`, lo que la hace preferible en GPUs con VRAM limitada.
- El text encoder Qwen 3.5 9B en bf16 requiere por si solo del orden de 18 GB de VRAM, por lo que en GPUs consumer de 24 GB conviene usar la variante int8 del encoder o descargarlo en CPU.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del text encoder y del modelo de difusion, se requiere previsiblemente una GPU de gama alta (serie RTX 4090 o superior, A100/H100 para produccion), aunque esta estimacion no esta confirmada por el autor.
- Opciones de despliegue: ComfyUI es el entorno soportado oficialmente por este reempaquetado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a modelos de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAN2 (Comfy-Org/PAN2) | difusion texto-a-video | no disponible | no disponible | Apache 2.0 | Hugging Face, ComfyUI |
| IFM/PAN2 (original) | difusion texto-a-video | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Wan 2.2 (referencia por VAE) | difusion texto-a-video | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La unica relacion documentada es que PAN2 reutiliza el VAE de Wan 2.2, lo que sugiere compatibilidad de espacio latente pero no implica equivalencia de calidad ni de arquitectura.

## Limitaciones y advertencias

- El repositorio es un reempaquetado para ComfyUI, no la publicacion original; para detalles de entrenamiento, sesgos y evaluacion debe consultarse `IFM/PAN2`.
- No se documentan sesgos conocidos, pero todo modelo de difusion entrenado con datos web puede reproducir estereotipos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion visual: la difusion de video puede generar movimiento incoherente, deformaciones anatomicas y artefactos temporales, especialmente en clips largos o prompts ambiguos.
- No se especifican los idiomas soportados por el text encoder en el contexto de este modelo; el rendimiento con prompts en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias del text encoder Qwen 3.5 y del VAE Wan 2.2, que pueden tener terminos propios.
- El tamano del repositorio (152 GB) exige espacio en disco considerable y una descarga planificada; conviene descargar solo la variante de pesos necesaria.
- No hay garantias de soporte a largo plazo por parte de Comfy-Org sobre este reempaquetado; la actualizacion del modelo depende del repositorio original de IFM.
- Para produccion, la ausencia de benchmarks publicados en esta ficha impide estimar calidad objetiva frente a alternativas.

## Enlaces

- Repositorio del reempaquetado: https://huggingface.co/Comfy-Org/PAN2
- Modelo original: https://huggingface.co/IFM/PAN2
- Variante rapida original: https://huggingface.co/IFM/FastPAN2
- ComfyUI (GitHub): https://github.com/Comfy-Org/ComfyUI
