# Dr8g0nZ/BFS-Best-Face-Swap

## Resumen

BFS-Best-Face-Swap es una colección de adaptadores LoRA y flujos de trabajo para ComfyUI orientados a la sustitución de cara, cabeza y cuerpo en imágenes, distribuida como espejo (mirror) por el usuario Dr8g0nZ del proyecto original de Alissonerdx. No es un modelo independiente: cada LoRA requiere su modelo base correspondiente (Qwen-Image-2.1, Qwen-Image-Edit-2511, la familia FLUX.2-klein en variantes de 4B y 9B, y Krea-2-Raw), junto con el orden de entrada, el prompt y el flujo de trabajo adecuados.

El repositorio ocupa 13,28 GB y contiene 63 ficheros entre adaptadores y ejemplos de flujo de trabajo, lo que refleja la multiplicidad de bases soportadas más que el peso de un único modelo en tiempo de ejecución. La licencia declarada es MIT y el pipeline es image-to-image, con soporte exclusivo para inglés en las etiquetas de idioma.

Su relevancia actual radica en que agrupa en un solo lugar adaptadores de intercambio facial para varias de las bases de edición de imagen más recientes, lo que simplifica la evaluación comparativa, aunque el propio espejo advierte de que no añade derechos nuevos y recomienda acudir al repositorio original para documentación autoritativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos base de difusion (Qwen-Image, FLUX.2-klein, Krea-2-Raw); no disponible la arquitectura interna de cada base |
| Parametros totales | No disponible (coleccion de adaptadores; el tamano del repo es 13,28 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible; se referencian variantes fp8 de las bases FLUX.2-klein (9b-fp8, 4b-fp8) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | Adaptadores LoRA para diffusers/ComfyUI; formatos concretos de fichero no disponibles |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: es un conjunto de adaptadores LoRA de bajo rango pensados para inyectarse sobre modelos base de difusion de edicion de imagen. Las bases declaradas incluyen Qwen/Qwen-Image-2.1, Qwen/Qwen-Image-Edit-2511, black-forest-labs/FLUX.2-klein-9B, FLUX.2-klein-4B, FLUX.2-klein-base-4B, FLUX.2-klein-base-9B, FLUX.2-klein-9b-fp8, FLUX.2-klein-4b-fp8 y krea/Krea-2-Raw. Cada adaptador está asociado a una base concreta y no funciona de forma autónoma.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, ni sobre si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del propio mecanismo LoRA y de los flujos de trabajo de ComfyUI incluidos. El espejo indica que los registros de subida (`hf_upload.err.log`, `hf_upload.out.log`) están presentes en el repositorio y deberían revisarse o eliminarse en una limpieza aprobada aparte.

## Capacidades

- Sustitución de cara, cabeza y cuerpo en imágenes mediante adaptadores LoRA específicos por modelo base.
- Edición de imagen image-to-image con flujos de trabajo de ComfyUI incluidos.
- Compatibilidad con múltiples bases: Qwen-Image-2.1, Qwen-Image-Edit-2511, familia FLUX.2-klein (4B y 9B, incluidas variantes fp8) y Krea-2-Raw.
- Requiere prompt, orden de entrada y flujo de trabajo coincidentes con cada adaptador; no es un modelo autónomo.
- Soporte de idioma limitado al inglés en las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Producción audiovisual y doblaje: sustituir el rostro de un actor por el de un doble o una versión envejecida del personaje en planos concretos, usando el LoRA correspondiente a la base FLUX.2-klein o Qwen-Image y un flujo de ComfyUI con la máscara de la región facial.
- Prototipado de personajes en videojuegos: generar variantes de un mismo personaje con distintas identidades faciales sobre una base coherente, manteniendo iluminación y encuadre gracias al pipeline image-to-image.
- Edición fotográfica profesional con consentimiento: retocar retratos (por ejemplo, corregir una expresión o sustituir una cara en una foto de grupo) siempre que se cuente con derechos sobre las imágenes y las identidades implicadas.
- Investigación en detección de deepfakes: generar un conjunto controlado de imágenes sintéticas con identidades sustituidas para entrenar o evaluar clasificadores de manipulación facial, documentando el origen sintético.
- Evaluación comparativa de bases de edición: al reunir adaptadores para Qwen-Image, FLUX.2-klein y Krea-2-Raw en un mismo repositorio, permite comparar la fidelidad de la sustitución facial entre bases con el mismo flujo de trabajo.
- Flujos de previsualización en ComfyUI para artistas técnicos: integrar los LoRA en grafos existentes para probar distintas intensidades de adaptador y prompts antes de fijar una configuración de producción.
- Creación de contenido con identidades ficticias: construir avatares sintéticos consistentes para materiales de marketing o narrativa, evitando el uso de identidades reales sin autorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; depende del modelo base elegido, no del adaptador LoRA. Los adaptadores añaden una sobrecarga pequeña frente a la base.
- GPU recomendadas: no disponibles en la documentación; el espejo indica flujos de trabajo para GPU en la nube o de escritorio, sin especificar modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada; el espejo señala explícitamente que no está probado en teléfono y que el tamaño de 13,28 GB corresponde a muchos adaptadores y ejemplos, no al runtime completo.
- Opciones de despliegue: ComfyUI (flujos incluidos) y diffusers como librería declarada; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BFS-Best-Face-Swap (Dr8g0nZ) | Coleccion de LoRA sobre bases de difusion | No disponible (repo 13,28 GB) | No aplica | Sin benchmarks publicados | MIT | Hugging Face (espejo del original de Alissonerdx) |
| Alissonerdx/BFS-Best-Face-Swap | Proyecto original upstream | No disponible | No aplica | Sin benchmarks publicados en esta ficha | MIT (segun metadatos del espejo) | Hugging Face |
| Modelos base (Qwen-Image-2.1, FLUX.2-klein, Krea-2-Raw) | Modelos de difusion de edicion de imagen | No disponible en esta informacion | No aplica | No disponible en esta informacion | No disponible en esta informacion | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de sustitución facial fuera de esta familia.

## Limitaciones y advertencias

- Es un espejo personal de Dr8g0nZ: no fue entrenado ni publicado originalmente por ese usuario y no añade derechos nuevos; la documentación autoritativa está en el repositorio upstream.
- No es un modelo autónomo: cada LoRA exige su base correspondiente, un orden de entrada concreto, un prompt y un flujo de trabajo específicos; usarlo con otra base o flujo produce resultados incorrectos.
- Riesgo ético y legal alto: la sustitución facial puede emplearse para suplantación de identidad o desinformación; el propio repositorio pide usar solo imágenes sobre las que se tengan derechos y no presentar ediciones sintéticas de identidad como reales.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación visual: no documentado; en modelos de difusion se traduce en artefactos o inconsistencias faciales, pero no hay datos específicos en esta ficha.
- Limitaciones de idioma: las etiquetas indican solo inglés.
- Restricciones de licencia: MIT en los metadatos, pero el uso queda sujeto también a la licencia de cada modelo base, que no se detalla aquí; conviene revisar los ficheros LICENSE/NOTICE del repositorio.
- Caveat de producción: el repositorio contiene registros de subida (`hf_upload.err.log`, `hf_upload.out.log`) que deberían revisarse o eliminarse en una limpieza aprobada; el tamaño de 13,28 GB no representa el runtime completo y las bases son adicionales.
- No está probado en dispositivos móviles ni se documentan requisitos de hardware verificados.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/Dr8g0nZ/BFS-Best-Face-Swap
- Proyecto original (upstream): https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap
- Modelo base Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Modelo base FLUX.2-klein-9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Modelo base FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
