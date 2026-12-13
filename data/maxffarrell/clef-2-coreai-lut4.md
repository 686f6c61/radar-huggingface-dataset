# maxffarrell/clef-2-coreai-lut4

## Resumen

Clef 2 Core AI LUT4 es una conversion independiente del modelo Cloudflare Clef 2, un modelo de decision multimodal disenado para devolver distribuciones de probabilidad sobre opciones concretas a partir de un estado textual o visual y un esquema de preguntas. El autor, maxffarrell, ha empaquetado los pesos originales para ejecutarse en Macs con Apple Silicon mediante el runtime Core AI, con una cuantizacion propia de 4 bits basada en codebooks escalares aprendidos (LUT4) combinada con INT8 simetrico para las matrices densas de mayor tamano.

El modelo no es un generador de texto al uso: recibe un registro compuesto por un estado, un conjunto de preguntas tipadas (`noul` para verdadero/falso, `choice` para alternativas nombradas y `score` para criterios ordenados) y, opcionalmente, imagenes, y produce probabilidades por opcion. Internamente combina 40 bloques de decodificador de texto con expertos enrutados, 27 bloques de vision transformer y una cabeza de decision conjunta, lo que lo situa en la categoria de modelos de decision multimodales con arquitectura tipo MoE.

La relevancia de esta publicacion es doble: por un lado, ofrece un formato ejecutable en hardware de consumo Apple (probado en un Mac de 64 GB) para un modelo que de otro modo requeriria infraestructura CUDA; por otro, documenta con detalle el proceso de cuantizacion weight-only sin datos de calibracion, con comparativas de error relativo frente a NF4, affine min-max y least squares. El paquete completo ocupa 31,98 GB repartidos en 33 shards de pesos y 21 assets de Core AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido texto-vision con MoE (40 bloques de decodificador de texto, expertos enrutados, 27 bloques de vision transformer, cabeza de decision conjunta) |
| Parametros totales | No disponible de forma agregada; el desglose de pesos cuantizados suma aproximadamente 55,8B valores (32,21B en expertos enrutados, 20,48B en valores n-gram, 3,11B en matrices densas) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 2.048 tokens codificados por registro (prompt, esquema y media); longitudes soportadas de 256, 512, 1.024 y 2.048 |
| Tipos de cuantizacion | LUT4 (4 bits con codebooks escalares aprendidos, 64 valores por escala FP16) para expertos y n-gram; INT8 simetrico con una escala FP16 por cada 64 valores para embeddings y matrices grandes; tipos originales para routers, norms, biases y buffers; float32 para la cabeza de esquema |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards propietarios Core AI (33 shards + 21 assets); no compatible con Transformers, MLX ni Core ML genericos |

## Arquitectura y entrenamiento

La arquitectura combina una torre de texto con 40 bloques de decodificador y expertos enrutados (MoE) con una torre de vision de 27 bloques de transformer. El texto utiliza atencion causal sobre todo el prefijo dentro del presupuesto de 2.048 tokens del indexador, e incorpora inyeccion de embeddings por capa y un mixer final antes de la cabeza de decision conjunta. La ruta de vision soporta hasta 4.096 parches por segmento de imagen; el video esta marcado como no verificado. El export omite el modulo de prediccion multi-token del modelo original por no ser necesario para la inferencia de decision.

El entrenamiento original corresponde a Cloudflare Clef 2 (no se documentan en esta ficha el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO). La innovacion tecnica destacable de esta conversion es el esquema de cuantizacion LUT4: niveles no uniformes aprendidos por tensor de proyeccion o shard de embedding, inicializados con NF4 y refinados alternando asignacion de codigos, ajuste de centroides y reajuste de escalas por minimos cuadrados. Es cuantizacion weight-only post-entrenamiento, sin datos de calibracion de tarea. El error relativo L2 medio reportado es del 9,01% en pesos (frente a 9,27% de NF4 con reajuste, 9,72% de NF4 y 11,34% de affine min-max) y del 9,73% en salidas de expertos sobre activaciones reales.

## Capacidades

- Decision probabilistica estructurada: devuelve una distribucion de probabilidad por opcion para cada pregunta del esquema.
- Preguntas booleanas mediante el tipo `noul`.
- Eleccion entre alternativas nombradas mediante el tipo `choice` con diccionario de criterios.
- Puntuacion sobre listas de criterios ordenados mediante el tipo `score`.
- Procesamiento multimodal de imagenes: acepta listas de imagenes PIL en el campo `images` del registro, con hasta 4.096 parches por segmento.
- Razonamiento sobre estado textual con contexto de hasta 2.048 tokens codificados.
- Soporte de hasta 16 preguntas y 128 opciones totales por registro.
- Ejecucion asincrona con reutilizacion del motor en un mismo event loop para multiples peticiones.
- No se documentan capacidades de generacion de texto libre, tool calling ni agentes multi-paso.

## Casos de uso

- Clasificacion documental automatizada: dado el texto de un documento y un esquema de preguntas (`noul`, `choice`), el modelo devuelve probabilidades por categoria, lo que permite umbralizar decisiones y derivar casos ambiguos a revision humana.
- Verificacion de facturas y condiciones comerciales: el ejemplo incluido evalua si una factura esta vencida y si su importe supera los 1.000 USD, un patron directamente reutilizable en pipelines de cuentas a pagar.
- Triaje de tickets de soporte: con un estado que describa la incidencia y preguntas de tipo `choice` sobre prioridad o categoria, se obtiene una distribucion que alimenta el enrutado a colas.
- Analisis de imagenes con decision asociada: al aceptar imagenes PIL junto al estado, permite responder preguntas booleanas o de eleccion sobre contenido visual, por ejemplo validacion de documentos escaneados.
- Scoring de candidatos o items contra criterios: el tipo `score` con criterios ordenados sirve para ranking relativo en procesos de seleccion o evaluacion de respuestas.
- Inferencia local en Mac Apple Silicon: al ejecutarse en un Mac de 64 GB con Python 3.12, habilita prototipado y procesamiento offline sin red tras la descarga, util para datos sensibles que no deben salir del dispositivo.
- Evaluacion de incertidumbre en produccion: al devolver probabilidades en lugar de etiquetas, permite calibrar umbrales y monitorizar la confianza del sistema en cada decision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica validacion reportada es de equivalencia de pipeline: el runner Core AI y una referencia PyTorch capa por capa con pesos BF16 originales y aritmetica float32 coincidieron en 8 de 8 elecciones top en cuatro registros de smoke test, con una variacion maxima absoluta de 0,00140 en cualquier probabilidad de opcion.

| Metodo de cuantizacion | Error relativo L2 medio en pesos | Error relativo L2 en salidas de expertos |
|---|---:|---:|
| Affine min-max, grupos de 128 | 11,34% | 11,52% |
| Affine least squares, grupos de 128 | 10,64% | 10,91% |
| NF4, grupos de 64 | 9,72% | 10,27% |
| NF4 con reajuste de escala | 9,27% | 9,82% |
| LUT4 con codebooks aprendidos (publicado) | 9,01% | 9,73% |

## Requisitos de hardware

- Espacio en disco: 31,98 GB para el paquete completo (33 shards de pesos y 21 assets de Core AI).
- RAM: probado en un Mac Apple Silicon de 64 GB; el runtime mapea los shards en memoria, por lo que el tamano de fichero no equivale al pico de RAM, aunque no se publica una cifra exacta de pico.
- GPU: exclusivamente Apple Silicon; no se soportan GPUs NVIDIA ni el backend CUDA.
- No cabe en GPUs de consumo tipo RTX 4090 por incompatibilidad de formato, no por tamano.
- Sistema operativo: macOS 27.3.
- Python 3.12 con `huggingface-hub==2.7.0` y las dependencias de `requirements.txt` (PyTorch y Transformers para tokenizacion, preprocesado y proyeccion de parches).
- Despliegue: driver Python incluido (`infer.py`) con clase `Engine` y API asincrona `predict`; no compatible con vLLM, llama.cpp, Ollama, TGI, MLX ni Core ML.
- Latencia y throughput: no disponibles; el autor advierte de costes significativos de dispatch en Python y movimiento de datos, y no reclama rendimiento especifico en Swift ni en Neural Engine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef 2 Core AI LUT4 (esta ficha) | No disponible agregado; ~55,8B valores cuantizados | 2.048 tokens | Shards Core AI propietarios | Apache 2.0 | Hugging Face, solo macOS Apple Silicon |
| Cloudflare Clef 2 (original) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| NF4 / bitsandbytes (metodo de cuantizacion) | No aplica | No aplica | Multiples | MIT | Amplia |
| Modelos de decision multimodales genericos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de tarea para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo produce probabilidades sobre opciones definidas en el esquema, lo que limita su uso a tareas de decision predefinidas.
- Limite estricto de 2.048 tokens codificados por registro, incluyendo prompt, esquema y media; el runtime rechaza registros mayores.
- Maximo de 16 preguntas y 128 opciones por registro.
- Vision limitada a 4.096 parches por segmento; el soporte de video esta marcado como no verificado.
- Solo ejecutable en macOS 27.3 sobre Apple Silicon con el driver Python incluido; no funciona con cargadores genericos de Transformers, MLX ni Core ML, lo que complica el despliegue en servidor.
- La validacion publicada se limita a cuatro registros de smoke test y no mide precision de tarea, calibracion ni rendimiento en contexto largo.
- La cuantizacion LUT4 no tiene calibracion de tarea; el propio autor advierte que la comparativa de error de pesos no establece que metodo sea mas preciso para decisiones downstream.
- Riesgo de alucinacion y sesgo: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingue.
- Implementacion de referencia con costes notables de dispatch en Python; no apta para cargas de produccion de alta concurrencia sin trabajo adicional de optimizacion.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime propietario de Core AI y de macOS 27.3 condiciona la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxffarrell/clef-2-coreai-lut4
- Modelo base Cloudflare Clef 2: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Comparativa de metodos de cuantizacion: build/comparison.csv (incluido en el repositorio)
- Test de activaciones: build/activation.py (incluido en el repositorio)
- Notas de construccion: build/README.md (incluido en el repositorio)
- Ejemplos de validacion: validation.py (incluido en el repositorio)
- Ejemplo de registro: example.json (incluido en el repositorio)
- Paper de referencia citado en los tags (QLoRA, arXiv:2305.14314): https://arxiv.org/abs/2305.14314
