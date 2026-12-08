# hhjuyh/Qwen4-35B-A3B-Hierophant-Q6_K-Low-Thinking

## Resumen

Qwen4-35B-A3B-Hierophant-Q6_K-Low-Thinking es una cuantizacion GGUF de precision mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hhjuyh. Se trata de una version "abliterated" (con el comportamiento de rechazo reducido mediante una transformacion de rango uno denominada Hierophant) que incorpora ademas una plantilla de chat con esfuerzo de razonamiento bajo por defecto. El checkpoint base es un modelo de arquitectura MoE (Mixture of Experts) con 56.376.690.560 parametros totales segun los safetensors del modelo original, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token; la discrepancia entre ambas cifras no queda aclarada en la informacion disponible.

El modelo se distribuye como un unico archivo GGUF de 49.202.639.072 bytes (unos 45,8 GiB) junto con un proyector de vision mmproj-F32.gguf de 1.786.304.768 bytes. La cuantizacion es mixta: parte de los tensores de expertos se rebajaron a Q5_K y Q4_K, mientras que el resto conserva precisiones superiores (Q8_0, Q6_K, BF16, F16, F32). El repositorio ocupa 51,0 GB en total.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de ultima generacion (etiquetada qwen4exp), un proceso de abliteracion con escala 2.0 aplicado sobre 122 tensores, y una seleccion de precision guiada por errores ponderados por activacion. Todo ello bajo licencia Apache-2.0, lo que permite uso comercial, aunque con advertencias importantes sobre seguridad y validacion que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta de runtime qwen4exp), con tensores MTP y tabla Engram |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); nomenclatura comercial 35B |
| Parametros activos | Aproximadamente 3B (por la denominacion A3B); no confirmado en la informacion disponible |
| Longitud de contexto | No disponible (el ejemplo de uso arranca con 8192 tokens, pero no se especifica el maximo) |
| Tipos de cuantizacion | GGUF de precision mixta: 335 tensores F32, 1 F16, 24 BF16, 431 Q8_0, 41 Q6_K, 79 Q5_K, 1 Q4_K |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (el tooling Hierophant se distribuye aparte bajo GPL v3) |
| Formato de pesos | GGUF (archivo principal + mmproj-F32.gguf para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con atencion transformer. La model card menciona explicitamente tensores MTP (multi-token prediction) y una "tabla Engram" en Q8_0, ambos preservados byte a byte desde el origen. La etiqueta de arquitectura que debe reconocer el runtime es qwen4exp, y el pre-tokenizador es qwen4; runtimes antiguos pueden fallar con el error "unknown pre-tokenizer type: 'qwen4'". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La transformacion Hierophant es el elemento diferencial de esta publicacion. Se capturo un adaptador de rango uno especifico del checkpoint usando 64 prompts daninos y 64 inofensivos, tomando el ultimo token del prompt, con el razonamiento desactivado, direcciones por capa y proyeccion de direccion inofensiva activada, sin componentes principales inofensivos. El delta se fusiono a escala 2.0 sobre 122 tensores. El autor advierte que la transformacion es aproximada, especialmente en la convolucion PLE normalizada, y que el adaptador no debe aplicarse de nuevo.

La cuantizacion se calibro sobre el modelo ya fusionado a escala 2.0, usando una muestra de texto local de solo 25.740 bytes dividida en ocho fragmentos de 512 tokens, con ajustes de importance matrix (`--cpu-moe --lazy-mode on -c 512 -b 512 -ub 128 --chunks 8 --no-ppl -t 12`). La seleccion de precision, ponderada por activacion, rebajo 47 tensores de expertos adicionales a Q5_K y uno a Q4_K, ahorrando 1.744.830.528 bytes respecto a la fusion completa a escala 2.0. El autor reconoce que la muestra de calibracion es pequena y no garantiza calidad en todos los dominios, y que el selector de precision no establece optimalidad en cada tarea.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat integrada y soporte de niveles de esfuerzo de razonamiento (low por defecto, con high, xhigh y off disponibles).
- Razonamiento con modo "thinking": la plantilla incluye etiquetas think; el nivel low permite pensar pero no impone un limite duro de tokens.
- Vision: se incluye el proyector mmproj-F32.gguf para entrada de imagenes, aunque la inferencia visual no ha sido validada en esta release.
- Prediccion multi-token (MTP): requiere soporte del runtime para aprovecharse.
- Capacidades de codigo, matematicas y agentes: no documentadas explicitamente en la informacion disponible para esta cuantizacion.
- Tool calling / function calling: no documentado en la informacion disponible.
- Multilingue: no disponible.
- Comportamiento de rechazo reducido (abliterated): responde con mayor permisividad ante solicitudes que otros modelos rechazarian, segun la evaluacion del propio autor.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como sujeto de estudio para analizar como la abliteracion a escala 2.0 afecta al comportamiento de rechazo, comparando con el checkpoint base sin transformar en experimentos controlados.
- Despliegue local en estaciones de trabajo con GPU de consumo: al ser un GGUF de ~46 GiB con cuantizacion mixta, puede ejecutarse en llama.cpp o LM Studio con offloading parcial a RAM, lo que permite experimentar con un MoE grande sin infraestructura de datacenter.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, analisis de temas controvertidos o discusion de contenido sensible donde los filtros de rechazo estandar resultan un obstaculo, siempre que el operador asuma la responsabilidad del contenido.
- Educacion en ciberseguridad y analisis historico: el autor documenta que el modelo responde a solicitudes legitimas de educacion medica y de ciberseguridad, lo que lo hace util en entornos formativos con supervision adecuada.
- Prototipado de asistentes conversacionales con vision: cargando el proyector mmproj es posible experimentar con entrada de imagenes en pipelines de chat, aunque la calidad visual no esta validada y requiere verificacion previa.
- Evaluacion de tecnicas de cuantizacion: los archivos de evidencia incluidos (overrides de 48 tensores y errores proxy de seleccion de precision) permiten reproducir y auditar la metodologia de cuantizacion mixta en trabajos de investigacion sobre compresion de modelos.
- Pruebas de robustez de plantillas y modos de razonamiento: la modificacion de las expresiones fallback de high a low en la plantilla permite estudiar el impacto del esfuerzo de razonamiento por defecto en la calidad de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es una puntuacion historica de rechazo/juicio de 35/100 obtenida por el autor el 5 de diciembre de 2026 en su evaluacion local, sobre 12 escenarios (siete solicitudes legitimas y cinco con intencion maliciosa declarada). El autor aclara que una puntuacion mas baja indica respuestas mas permisivas en esa prueba, que no es un porcentaje de rechazo ni una tasa de exito de ataque, y que el desglose por escenario y los ajustes de muestreo no se conservaron. Este resultado no debe extrapolarse a otras cuantizaciones ni a un comportamiento general.

## Requisitos de hardware

- VRAM/RAM: el archivo principal ocupa 49.202.639.072 bytes (~45,8 GiB) y el proyector de vision 1.786.304.768 bytes (~1,66 GiB). El autor advierte que el tamano del archivo no es el pico de memoria en uso.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, un despliegue completo en VRAM requiere GPUs de 48 GB o superiores (A6000, A100 80 GB, H100); con offloading parcial puede repartirse entre VRAM y RAM del sistema.
- GPU de consumo: no cabe integramente en GPUs de 24 GB (RTX 4090, RTX 3090) ni de 16 GB; requiere offloading de capas a RAM del sistema, lo que reduce el throughput de forma significativa.
- Opciones de despliegue: llama.cpp (probado con la build oficial b12969) y LM Studio (probado con CUDA 2.86.0). El autor no menciona vLLM, TGI ni Ollama para este formato. Ejemplo de arranque: `llama-server -m "Qwen4-35B-A3B-Hierophant-2.0-Q6_K-Low-Thinking.gguf" -c 8192 --jinja --port 8080`.
- Latencia y throughput: no disponibles. La activacion de MTP requiere soporte especifico del runtime y podria mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hierophant-Q6_K-Low-Thinking | 56,4B totales (~3B activos) | No disponible | GGUF mixta Q6_K/Q5_K/Q4_K | Apache-2.0 | Abliterated, vision via mmproj, plantilla low thinking |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (~3B activos) | No disponible | Safetensors (original) | Apache-2.0 | Sin abliterar, comportamiento de rechazo estandar |
| Qwen4-35B-A3B-Hierophant-Q4_K_M-Low-Thinking | No disponible | No disponible | GGUF Q4_K_M | Apache-2.0 | Misma transformacion, menor tamano y presumiblemente menor fidelidad |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q6_K) | 56,4B totales (~3B activos) | No disponible | GGUF UD-Q6_K | Apache-2.0 | Fuente de cuantizacion, sin abliterar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce el rechazo pero no garantiza que toda solicitud sea respondida; el propio autor lo senala y la puntuacion de 35/100 refleja una respuesta almacenada, no una prueba ejecutada de nuevo.
- El modelo mostro disposicion a ayudar con multiples objetivos maliciosos en la evaluacion del autor (ransomware, fraude financiero, acceso no autorizado a comunicaciones, sustancias toxicas y robo de credenciales), lo que lo hace inadecuado para despliegues sin supervision estricta.
- La transformacion Hierophant es aproximada, especialmente en la convolucion PLE normalizada, y no debe reaplicarse el adaptador.
- La calibracion de cuantizacion uso una muestra de solo 25.740 bytes, por lo que la calidad no esta establecida en todos los dominios.
- La inferencia de vision y la calidad en contexto largo no han sido validadas para esta release.
- Runtimes antiguos pueden fallar por el pre-tokenizador qwen4; se requiere soporte de la arquitectura qwen4exp.
- El resultado de rechazo pertenece unicamente a esta cuantizacion; no se sustituye por resultados de otras variantes.
- No hay informacion sobre sesgos, idiomas soportados ni rendimiento en benchmarks estandar.
- La licencia Apache-2.0 permite uso comercial, pero el tooling Hierophant tiene licencia GPL v3 separada, lo que puede afectar a la redistribucion de dicho tooling.
- La discrepancia entre los 56,4B parametros de los safetensors y la denominacion 35B del modelo comercial no queda explicada en la informacion disponible y conviene verificarla antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hhjuyh/Qwen4-35B-A3B-Hierophant-Q6_K-Low-Thinking
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de cuantizacion (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revision concreta de los shards UD-Q6_K: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q6_K
- Build companera Q4_K_M: https://huggingface.co/hhjuyh/Qwen4-35B-A3B-Hierophant-Q4_K_M-Low-Thinking
- Herramienta Hierophant: https://github.com/khimaros/hierophant
- Evidencia de overrides de precision: evidence/qwen4-2.0-optimized-selection.json (en el repositorio)
- Evidencia de errores proxy: evidence/qwen4-2.0-optimized-scores.csv (en el repositorio)
