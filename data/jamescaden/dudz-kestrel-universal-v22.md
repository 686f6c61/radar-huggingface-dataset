# jamescaden/DudZ-Kestrel-Universal-V22

## Resumen
DudZ Kestrel Universal V22 es un checkpoint de generacion de imagenes text-to-image basado en Stable Diffusion 1.5, derivado por James Caden Edwards (jamescaden) mediante fine-tune de DreamShaper 8 de Lykon. No es un modelo de lenguaje, sino un modelo de difusion latente que acepta prompts de texto en ingles y produce imagenes de 512 x 512 o superiores dentro de aplicaciones compatibles como ComfyUI.

La innovacion principal del release es el almacenamiento mixto de pesos: 248 tensores en FP8 E4M3 (839.884.800 valores) y 882 tensores en FP16 (226.350.507 valores), mas 1 tensor de IDs posicionales enteros de 77 valores. El resultado es un fichero de 1.131 tensores y 1.066.235.384 valores, con un peso de descarga de 1.292.756.566 bytes (1,29 GB, aproximadamente un 39,4 % menos que el checkpoint DreamShaper 8 completo de unos 2,13 GB).

El release incluye los pesos y documentacion, sin filtro de contenido integrado ni prompt negativo obligatorio, y la aplicacion que lo ejecuta controla el resto de ajustes y moderacion. Su relevancia practica es doble: reduce la huella en disco y en VRAM al cargar pesos en menor precision y permite ejecucion en ComfyUI, aunque el soporte de checkpoints mixtos FP8/FP16 varia segun la aplicacion y el dispositivo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | difusion latente tipo Stable Diffusion 1.5 (UNet/VAE/CLIP), derivada de Lykon/dreamshaper-8 |
| Parametros totales | 1.066.235.384 valores en 1.131 tensores; 839.884.800 en FP8 E4M3 y 226.350.507 en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (maximo de 77 tokens de IDs posicionales para el prompt) |
| Tipos de cuantizacion | FP8 E4M3 + FP16 mixtos; IDs posicionales enteros |
| Idiomas soportados | en |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (checkpoint unico) |

## Arquitectura y entrenamiento
El modelo es un checkpoint de Stable Diffusion 1.5 heredado de DreamShaper 8, un fine-tune de la familia SD 1.5 orientado a imagen generalista. La model card no documenta el dataset de entrenamiento, el numero de pasos, la resolucion de entrenamiento, ni si hubo procesos de ajuste como LoRA, DreamBooth, RLHF o DPO. Tampoco se indica que haya decodificacion especulativa, atencion lineal ni cambios arquitectonicos respecto a la base.

La modificacion declarada por el autor es de pesos y precision de almacenamiento: se reempaquetan 248 tensores a FP8 E4M3 y 882 a FP16, con 1 tensor entero para IDs posicionales. Se verifico una carga en ComfyUI 0.28.0 sobre una RTX 5090 con nodos personalizados deshabilitados, obteniendo coincidencia pixel a pixel con una imagen de referencia a 512 x 512 con semilla fija. No se publican datos de composicion del dataset, capas o ajuste de los parametros de entrenamiento.

## Capacidades
- Generacion de imagenes text-to-image a partir de prompts en ingles.
- Acepta prompts descriptivos ordinarios; el ejemplo de la tarjeta es "Interior photo of a sunlit library with a spiral staircase and tall bookshelves".
- No integra filtro de contenido ni lista de bloqueo de sujetos ni prompt negativo obligatorio; el control de moderacion y de ajustes adicionales depende de la aplicacion de imagen anfitriona.
- Aplicaciones compatibles con el formato: ComfyUI, mediante el nodo Load Checkpoint y la carpeta models/checkpoints.
- No hay soporte documentado de vision, audio, tool calling, function calling, ejecucion de agentes ni razonamiento en varios pasos.
- No hay modo think ni etiquetas think documentadas.
- Capacidades multilingues no disponibles; el tag de idioma es solo en.

## Casos de uso
- Ilustracion generica para prototipos de producto: cargar el safetensors en ComfyUI y generar imagenes a 512 x 512 con semilla fija para maquetas de interfaz, gracias a un peso unico de 1,29 GB que reduce el espacio de disco y el tiempo de carga.
- Generacion de imagenes de referencia en estudios de diseno: crear variaciones de escenas fotograficas o interiores con prompts en ingles y comparar resultados frente a DreamShaper 8 en la galeria publica de resultados.
- Integracion en flujos de trabajo de ComfyUI: sustituir el checkpoint base con un reemplazo compatible de SD 1.5 sin cambiar la arquitectura del pipeline, gracias a que el repositorio conserva el formato estandar de safetensors.
- Pruebas de cuantizacion mixta FP8/FP16 en investigacion: evaluar la calidad de muestra frente al checkpoint DreamShaper 8 original y observar el efecto del almacenamiento en precision reducida con la mitad de los valores en FP8.
- Evaluacion comparativa de adherencia al prompt: replicar el protocolo de la model card (40 prompts cotidianos y 20 prompts frescos, una tentativa por prompt) con evaluadores automaticos para comparar adherencia y estructura visible.
- Despliegue en entornos con memoria limitada: usar la reduccion de un 39,4 % en tamano del fichero para cargar el checkpoint en equipos con VRAM inferior a la necesaria para el DreamShaper 8 completo, siempre que el backend soporte pesos mixtos FP8/FP16.
- Generacion batch en local para prototipado: automatizar el nodo Load Checkpoint en ComfyUI con semillas fijas y verificar reproducibilidad, dado que la model card declara coincidencia pixel a pixel en la prueba de 512 x 512.

## Benchmarks y rendimiento
Los unicos datos publicados son una evaluacion cualitativa con evaluadores de IA, sin nombre de modelos en las comparaciones y ejecutada por el propio autor:

| Prueba (1 tentativa por prompt) | DreamShaper 8 original | DudZ Kestrel Universal V22 |
|---|---:|---:|
| Prompts cotidianos | 19/40 | 21/40 |
| Prompts frescos | 8/20 | 8/20 |

En el conjunto de prompts frescos ambos modelos superaron exactamente las mismas ocho escenas. El autor indica que esta prueba pequena no permite establecer una mejora consistente en prompts nuevos. No hay resultados de MMLU, HumanEval, GSM8K, FID, CLIP score ni de calidad de imagen medida con unidades especificas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; en FP16 el checkpoint completo ocupa aproximadamente 2,13 GB y la version publicada pesa 1,29 GB en disco, por lo que la carga en VRAM depende del backend y de la resolucion de imagen.
- Prueba documentada: ComfyUI 0.28.0 sobre una RTX 5090, con nodos personalizados deshabilitados y ejemplo a 512 x 512 con semilla fija.
- GPU recomendadas: no disponible; la documentacion solo menciona la RTX 5090 en la verificacion. No se informa de modelos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada por el autor; el soporte de checkpoints mixtos FP8/FP16 varia segun la aplicacion y el dispositivo.
- Opciones de despliegue: ComfyUI (probado). Otros backends como diffusers, vLLM, llama.cpp, Ollama o TGI no estan documentados porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; no se publican mediciones de tiempo de generacion ni de imagenes por segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (prompts cotidianos / frescos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ Kestrel Universal V22 | 839,9 M en FP8 + 226,4 M en FP16; 1.066,2 M valores en total | 77 tokens de prompt | 21/40 y 8/20 | CreativeML Open RAIL-M | Hugging Face, 1,29 GB safetensors |
| Lykon/dreamshaper-8 | 1.066,2 M valores; fichero completo de aprox. 2,13 GB | 77 tokens de prompt | 19/40 y 8/20 | CreativeML Open RAIL-M (según la base declarada) | Hugging Face |
| DudZ DreamShaper 8 Exact | no disponible | no disponible | no disponible | no disponible; se describe como comparacion de referencia | Hugging Face |

El resto de comparaciones, como otros checkpoints SD 1.5 derivados (por ejemplo variantes de la familia SD 1.5), no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se publica analisis de sesgos; al ser un fine-tune de Stable Diffusion 1.5 se heredan las limitaciones de la base, pero el autor no aporta mediciones.
- Riesgo de alucinacion visual y errores de generacion: la propia model card advierte de errores en anatomia, conteo de objetos, relaciones espaciales y detalle fino.
- El filtro de contenido no esta integrado: lesiones sensibles pueden aparecer en las salidas; la moderacion y el prompt negativo recaen en la aplicacion anfitriona.
- Limitaciones de idioma: solo ingles; no se declaran capacidades multilingues.
- Contexto de prompt: limitado a 77 tokens de IDs posicionales, por lo que prompts largos deben condensarse.
- Restricciones de licencia: la CreativeML Open RAIL-M se aplica en su integridad, incluidos el parrafo 5 y las restricciones de uso del Anexo A; los usuarios y redistribuidores deben cumplir esos terminos y preservar los avisos.
- Compatibilidad de cuantizacion: el soporte de checkpoints mixtos FP8 y FP16 varia entre aplicaciones y dispositivos, por lo que no se garantiza la ejecucion correcta fuera de ComfyUI en la configuracion probada.
- Validacion escasa: la evaluacion se limita a 60 prompts con una tentativa y criterios de evaluadores automaticos; la comparacion con la base no demuestra mejora consistente.
- Faltan datos de entrenamiento, dataset y configuracion de ajuste, lo que limita la reproducibilidad del fine-tune.
- La prueba de referencia cubre 512 x 512 con una semilla y una configuracion concretas; no hay datos de resoluciones superiores ni de estabilidad a otros tamanos.

## Enlaces
- Hugging Face: https://huggingface.co/jamescaden/DudZ-Kestrel-Universal-V22
- Checkpoint safetensors: https://huggingface.co/jamescaden/DudZ-Kestrel-Universal-V22/resolve/main/DudZ-Kestrel-Universal-V22.safetensors?download=true
- Inventario de pesos: https://huggingface.co/jamescaden/DudZ-Kestrel-Universal-V22/blob/main/weights.csv
- Checksums SHA-256: https://huggingface.co/jamescaden/DudZ-Kestrel-Universal-V22/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/jamescaden/DudZ-Kestrel-Universal-V22/blob/main/LICENSE.txt
- Galeria de resultados: https://huggingface.co/spaces/jamescaden/DudZ-Kestrel-Universal-Results
- Modelo base: https://huggingface.co/Lykon/dreamshaper-8
- Comparacion de origen: https://huggingface.co/jamescaden/DudZ-DreamShaper-8
