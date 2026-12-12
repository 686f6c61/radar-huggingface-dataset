# ausboss/Qwen-Image-2.1-Restore-LoRA

## Resumen

Qwen-Image-2.1-Restore-LoRA es un adaptador LoRA de rango 32 entrenado por ausboss sobre el modelo base Qwen/Qwen-Image-2.1, un modelo de difusion para edicion de imagen de Qwen (Alibaba). El adaptador resuelve un problema concreto y muy especifico: cuando Qwen-Image-2.1 reescala o restaura una imagen pequena o danada por si solo, tiende a sobreactuar, generando poros, pecas y arrugas que no estaban en la foto original, envejeciendo los rostros y desplazando la composicion varios pixeles. Este LoRA suaviza ese comportamiento, manteniendo el detalle pero permaneciendo mas fiel a la imagen de entrada.

El modelo se distribuye como un unico archivo safetensors de aproximadamente 0,3 GB, en formato de claves compatible con ComfyUI, y se aplica sobre los pesos oficiales de Qwen Image 2.1. No requiere palabra de activacion (trigger word) y su uso previsto es el pipeline image-to-image para restauracion de fotografias, eliminacion de ruido, artefactos de compresion y desenfoque, y limpieza de impresiones antiguas con rayones o desvanecimiento.

Es relevante ahora porque los flujos de upscaling y restauracion con modelos de difusion de gran tamano sufren de "alucinacion de detalle": el modelo inventa textura que no existe. Este LoRA cuantifica esa mejora de fidelidad (de mas de 2 px de desviacion a unos 0,3 px en su conjunto de prueba) y ofrece un dial de intensidad documentado para adaptar el resultado segun la calidad de la imagen de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion de imagen Qwen-Image-2.1 |
| Parametros totales | no disponible (el repositorio ocupa 0,3 GB; rango 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors (fp16/bf16 presumiblemente) |
| Idiomas soportados | no disponible (los prompts del autor estan en ingles) |
| Licencia | qwen-research-license (license: other) |
| Formato de pesos | safetensors, formato de claves ComfyUI |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 32 que se carga sobre los pesos de Comfy-Org de Qwen Image 2.1. El autor lo entreno con ai-toolkit (segun los tags) y publica dos checkpoints: el paso 1.500 (`qwen-image-2.1-restore.safetensors`, recomendado como punto de partida) y el paso 1.250 (`qwen-image-2.1-restore-1250.safetensors`, que dibuja mas detalle fino y conserva mas textura de piel en fotos de movil con ruido, a costa de una fidelidad ligeramente menor).

El entrenamiento se realizo con pares de imagenes reducidas y sus versiones a tamano completo, de modo que el adaptador aprende a reconstruir sin inventar textura. El autor valido sobre 37 imagenes propias reducidas artificialmente, comparando el resultado con la imagen original a tamano completo. No se especifican el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF/DPO (no aplica en un modelo de difusion). La innovacion tecnica principal es el control de fidelidad mediante la intensidad del LoRA, que actua como un dial entre el detalle agresivo del modelo base y la fidelidad a la entrada.

## Capacidades

- Restauracion de fotografias: elimina desenfoque, ruido y artefactos de compresion recuperando detalle natural.
- Upscaling fiel: reescala imagenes pequenas manteniendo la composicion, las personas y los colores.
- Limpieza de impresiones antiguas: elimina rayones, polvo, desvanecimiento y grano.
- Control de intensidad: el strength del LoRA (0,25 / 0,5 / 0,75 / 1,0) ajusta el equilibrio entre suavidad y fidelidad.
- Sin palabra de activacion: se aplica directamente con un prompt descriptivo en ingles.
- Compatibilidad con ComfyUI y con el modelo Turbo (Viggle Turbo a 8 pasos) o sin Turbo a 25 pasos.
- Integracion en flujos de tiles para resultados por encima de 2 megapixeles.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un adaptador de imagen, no un LLM).

## Casos de uso

- Restauracion de fotos familiares antiguas: aplicar el prompt de "old photo" para eliminar rayones y polvo en impresiones escaneadas, con la ventaja de que el LoRA reduce la desviacion de color y brillo del 15 % al 4 % en las pruebas del autor.
- Recuperacion de selfies y fotos de movil de baja resolucion: usar strength 0,5 en fotos borrosas o trepidadas para recuperar nitidez sin que el rostro envejezca ni se inventen poros.
- Upscaling de material de archivo para publicacion web: reescalar a unos 2 megapixeles (ambos lados divisibles por 32) manteniendo la composicion original, util para catalogos o archivos historicos.
- Pipeline de restauracion por tiles para imagenes grandes: combinar con el flujo "Tiled Upscale" del autor para llevar fotos a 8 megapixeles manteniendo la fidelidad.
- Limpieza de fotogramas de video: extraer frames, restaurarlos con strength 0,5 y reensamblar, para material grabado con camaras de baja calidad.
- Preprocesado para impresion o venta de copias: restaurar retratos de clientes antes de imprimir, evitando el aspecto "sobreprocesado" tipico del upscaling con difusion.
- Normalizacion de imagenes en datasets de vision: reducir ruido y artefactos de compresion en imagenes de entrenamiento sin alterar la identidad de las personas.

## Benchmarks y rendimiento

Resultados publicados por el autor (desviacion en pixeles respecto a la imagen original a tamano completo, sobre 37 imagenes de prueba reducidas artificialmente):

| Configuracion | Desviacion (px) |
|---|---|
| Sin LoRA | mas de 2 px |
| LoRA a 0,5 | 1,3 px |
| LoRA a 0,75 | 0,4 px |
| LoRA a 1,0 | 0,3 px |

Prueba con 26 fotos reales de baja resolucion (selfies antiguos y fotos de movil):

| Metrica | Resultado |
|---|---|
| Fotos mas borrosas (6): strength 1,0 | resultado blando |
| Fotos mas borrosas (6): strength 0,75 | apenas mejora |
| Fotos mas borrosas (6): strength 0,5 | resultado nitido |
| Fotos restantes (20): los tres strengths | funcionan; 1,0 el mas suave |
| Coincidencia facial a 1,0 y 0,75 | 0,94 |
| Coincidencia facial a 0,5 | 0,91 |

Prueba con cuatro impresiones antiguas no vistas en entrenamiento:

| Configuracion | Desviacion de color y brillo |
|---|---|
| Antes de restaurar | 15 % |
| Prompt normal tras restaurar | 7 % |
| Prompt de foto antigua tras restaurar | 4 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de imagen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base Qwen-Image-2.1 y de la resolucion de salida (unos 2 MP de referencia).
- El adaptador en si ocupa 0,3 GB, pero requiere cargar el modelo base completo de difusion.
- GPU recomendadas: no especificadas por el autor; para modelos de difusion de este tamano se suele requerir GPU con 16-24 GB de VRAM o superior.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; probablemente en RTX 4090 (24 GB) segun el modelo base, pero no verificado.
- Opciones de despliegue: ComfyUI (formato de claves nativo), con soporte para Viggle Turbo a 8 pasos o inferencia estandar a 25 pasos.
- Latencia y throughput: no disponibles; el autor reporta 8 pasos con Turbo y 25 pasos sin Turbo, pero sin tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Restore-LoRA | LoRA de restauracion sobre Qwen Image 2.1 | rango 32, repo 0,3 GB | no aplica | qwen-research-license | Hugging Face, Civitai |
| Qwen Image 2.1 (base) | Modelo de difusion image-to-image | no disponible | no aplica | qwen-research-license | Hugging Face (Comfy-Org) |
| Viggle Turbo | Acelerador de inferencia para Qwen Image 2.1 | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros LoRA de restauracion en la informacion proporcionada.

## Limitaciones y advertencias

- Es un redibujado, no una recuperacion: el detalle fino se inventa para encajar; no recupera informacion real perdida.
- En fotos borrosas, strength 1,0 devuelve resultados blandos; hay que bajar a 0,5.
- Ciertos tipos de desvanecimiento no vistos en entrenamiento pueden persistir (el autor reporta un caso con dos imagenes donde el color desvanecido se mantuvo).
- La licencia qwen-research-license puede restringir el uso comercial; hay que revisar sus terminos antes de usarlo en produccion.
- Los prompts documentados estan en ingles; el comportamiento con otros idiomas no esta verificado.
- Riesgo de sesgo y alucinacion de rasgos faciales si se usa con strength alto en imagenes de baja calidad.
- Requiere preprocesado: imagen de entrada a unos 2 megapixeles con ambos lados divisibles por 32.
- No hay garantia de fidelidad en composiciones complejas o con multiples personas.
- El repositorio tiene 0 descargas en el momento de la consulta; validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ausboss/Qwen-Image-2.1-Restore-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Viggle Turbo: https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo
- Pagina en Civitai: https://civitai.com/models/2989697/qwen-image-21-restore-lora
- Workflow Tiled Upscale en Civitai: https://civitai.com/models/2988629/qwen-image-21-tiled-upscale
- Video de demostracion con Turbo: https://youtu.be/ZX7RrPFGL_4?t=410
- Video comparativo con FLUX 3 Klein y FIBO 2: https://youtu.be/GociGWQQDSs
