# liaoweiduo/sae-ministral3-14b-instruct-l18-gs0.0-step1200

## Resumen

SAE TopK del decimoctavo bloque del modelo Ministral 3 14B Instruct (version 2512, BF16), desarrollado por el usuario de Hugging Face liaoweiduo. No es un modelo generativo: es un autoencoder disperso (sparse autoencoder) entrenado para descomponer la corriente residual (residual stream) tras el bloque decodificador 18 de `mistralai/Ministral-3-14B-Instruct-2512-BF16` en 163.840 caracteristicas interpretables, con un TopK de 256 activas por token. Su relevancia reside en que permite analisis de interpretabilidad mecanistica sobre un modelo de 14.000 millones de parametros, algo poco documentado en el ecosistema Mistral/Ministral. El checkpoints corresponde al paso 1.200 con las penalizaciones GS y ES desactivadas, y se distribuye en safetensors con un diseno de claves propio que no es compatible con PEFT estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre la corriente residual del bloque 18 (indexado desde cero) de Ministral 3 14B Instruct |
| Parametros totales | No disponible explicitamente; el repo pesa 6,7 GB y contiene cuatro tensores FP32 (anchos de encoder/decoder y sesgos) |
| Parametros activos | No aplica (no es MoE). TopK = 256 caracteristicas activas por token |
| Longitud de contexto | No aplica al SAE; hereda la del modelo base (no disponible en esta ficha) |
| Tipos de cuantizacion | No disponible; pesos del SAE en FP32, modelo base en BF16 |
| Idiomas soportados | No disponibles (hereda los del modelo base) |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | safetensors (`adapter_model.safetensors`) con esquema de claves TOPK_SAE personalizado y `adapter_config.json` |

## Arquitectura y entrenamiento

El SAE reconstruye la salida del bloque `model.language_model.layers.18` antes de que entre en el siguiente bloque (en Transformers 4.57; si la salida es una tupla, se toma el primer elemento). La anchura de entrada es 5.120, el diccionario tiene 163.840 caracteristicas y se aplica TopK = 256. El rango de cuatro tensores FP32 —`sae_encoder.weight`, `sae_encoder.bias`, `sae_W_dec` y `sae_b_dec`— implementa una codificacion lineal seguida de ReLU y TopK, y una decodificacion lineal para reconstruir la activacion. La funcion `reconstruct` publicada en la model card ilustra el flujo completo con un lote de ejemplo `[256, 5120]`.

El entrenamiento comenzo desde cero y completo 1.200 pasos de optimizador sobre 120.000 ejemplos imagen-texto, con un total de 133.751.236 tokens. Las penalizaciones GS y ES se desactivaron (el nombre `gs0.0` del repositorio refleja GS = 0,0). Se utilizo vLLM con embeddings destados (`untied embeddings`) y escalado de atencion YaRN desactivado para coincidir con la configuracion nativa del modelo base, y se excluyo el ultimo token predicho del objetivo de reconstruccion.

## Capacidades

- Extraccion de caracteristicas interpretables de la activacion residual del bloque 18 de Ministral 3 14B Instruct (16.3840 caracteristicas, 256 activas por token).
- Reconstruccion de la activacion original a partir del codigo disperso, util para medir fidelidad de reconstruccion.
- Analisis de activaciones y circuitos para interpretabilidad mecanistica: visualizacion de caracteristicas, atribucion de neuronas, busqueda de direcciones semantica.
- Codificacion y decodificacion por lotes de tokens (el ejemplo usa `[256, 5120]`), sin ejecucion del modelo base integrada.
- Compatibilidad condicionada: requiere cargar manualmente los tensores con `safetensors.torch` y llamar a la funcion publicada; PEFT estandar no lo soporta.
- No realiza generacion de texto, razonamiento, codigo, tool calling, agentes ni vision por si mismo; es un modulo de inspeccion que necesita el modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16` para producir activaciones.

## Casos de uso

- Interpretabilidad de seguridad y alineamiento: conectar el SAE a la salida del bloque 18 y, a partir de las 256 activas por token, inspeccionar que caracteristicas se activan ante prompts adversarios o contenido sensible antes de la ultima capa.
- Auditoria de un modelo de 14B en produccion: usando el checkpoint como sonda, localizar direcciones que controlan estilos o dominios concretos y verificar si el modelo base depende de ellas en tareas de cliente.
- Investigacion de mecanismos de razonamiento: alimentar el SAE con activaciones de trazas de cadena de pensamiento y rastrear cuales de las 163.840 caracteristicas correlacionan con estados intermedios del bloque 18.
- Extraccion de caracteristicas para clasificacion ligera: usar los indices y valores TopK como representacion dispersa de 256 dimensiones por token para tareas de monitoreo o moderacion, aprovechando que el codigo es mas ligero que el residual completo de 5.120.
- Experimentos de steering o ablacion: manipular la salida del decodificador a partir de `sae_W_dec` y `sae_b_dec` para comprobar el efecto de activar o desactivar caracteristicas concretas en la generacion del modelo base.
- Benchmarking de SAE en Mistral/Ministral: reutilizando la misma captura (`layers.18`) y el mismo esquema de claves TOPK_SAE, comparar este paso 1.200 con otros pasos o configuraciones de GS/ES en una linea de evaluacion reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el SAE: los cuatro tensores FP32 ocupan 6,7 GB en disco; en inferencia en FP32 requieren aproximadamente esa misma cifra mas el lote de activaciones (el ejemplo `[256, 5120]` en FP32 supone unos 5 MB).
- VRAM estimada para el modelo base BF16 (14B): alrededor de 28 GB solo en pesos, mas cache KV; probablemente mas de 32 GB con contexto largo.
- GPU recomendadas para el modelo base: A100 40/80 GB, H100 SXM, o dos RTX 4090 24 GB; el SAE por si solo puede residir en una RTX 4090 o incluso en una GPU de 8-12 GB si se ejecuta en un proceso separate sin el modelo base.
- Cabe en GPU de consumo para el SAE aislado; para end-to-end con captura de activaciones de un 14B no cabe en una RTX 4090 de 24 GB en BF16 sin cuantizar el base.
- Opciones de despliegue: el SAE usa `safetensors` + PyTorch directamente; el modelo base puede servirse con vLLM (se menciona vLLM en el entrenamiento del SAE), llama.cpp u Ollama, aunque para extraer `layers.18` conviene un entorno Transformers 4.57 o superior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Anchura / diccionario | TopK | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liaoweiduo/sae-ministral3-14b-instruct-l18-gs0.0-step1200 | SAE TopK, bloque 18 de Minsitral 3 14B | 5.120 / 163.840 | 256 | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros SAE del mismo autor sobre Mistral/Ministral | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |
| Gemma Scope (SAEs sobre Gemma 2) | Coleccion de SAEs publica | no disponible en esta ficha | no disponible | no disponible | publico |

No se dispone de datos suficientes para una comparativa cuantitativa en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para responder prompts; solo para analizar activaciones del modelo base.
- Requiere reproducear fielmente la captura `model.language_model.layers.18` en Transformers 4.57 (o compatible) y, si la salida es tupla, quedarse con el primer elemento; cualquier desviacion invalida la reconstruccion.
- El esquema de claves TOPK_SAE no sigue el formato PEFT y no se carga con `AutoPeftModel`; hay que usar el codigo manual de la model card.
- Se entrenaron 1.200 pasos sobre 133,75 millones de tokens; ese presupuesto de entrenamiento es reducido y puede implicar caracteristicas poco consolidadas o fidelidad de reconstruccion limitada (no se aportan cifras de MSE ni de densidad de activacion).
- Penaltis GS y ES desactivadas: no hay control explicito de colapso o de especializacion de caracteristicas; conviene validar antes de conclusiones fuertes.
- Licencia no disponible: no se puede confirmar si se permite uso comercial ni redistribution; ademas, el modelo base (Mistral) tiene sus propias condiciones.
- El checkpoint no incluye el modelo base; el repo de 6,7 GB solo contiene los tensores del adaptador SAE.
- Sin benchmarks publicados y sin descargas ni likes, no hay evidencia comunitaria de calidad; en produccion debe validarse internamente con un conjunto propio de reconstruccion.
- Entrenado con datos imagen-texto; puede estar subrepresentado en dominios puramente textuales o de codigo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/liaoweiduo/sae-ministral3-14b-instruct-l18-gs0.0-step1200
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- No se encontraron otros enlaces (paper, blog, demo o repositorio) en la informacion proporcionada.
