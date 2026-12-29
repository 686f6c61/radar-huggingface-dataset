# ahrazzle/LFM3-1.7B-SphereMap-LUT4-Deconv-v2

## Resumen

LFM3-1.7B-SphereMap-LUT4-Deconv-v2 es un checkpoint cuantizado a 4 bits del modelo LiquidAI/LFM3-1.7B, publicado por el usuario ahrazzle en Hugging Face. Se trata de una conversion experimental que combina una cuantizacion LUT de 4 bits con una transformada de Hadamard por grupos de 64 pesos, 16 niveles gaussianos y una escala FP16 por grupo, sobre la que se han ajustado las escalas mediante un procedimiento de calibracion en dos pasadas conocido como M2 (dos pasadas de Jacobi).

El modelo resuelve un problema concreto de la cuantizacion agresiva: reducir la deriva de las probabilidades de siguiente token respecto al modelo BF16 original sin aumentar el tamano del checkpoint ni anadir operaciones de inferencia adicionales. El checkpoint declara 1.018.577.152 parametros en metadatos del Hub y un tamano de repositorio de 1,3 GB, con un fichero `model.safetensors` de 1.304.068.752 bytes.

Su relevancia es fundamentalmente metodologica: demuestra que es posible ajustar las escalas FP16 de las 153 proyecciones lineales de un modelo ya cuantizado a 4 bits mediante calibracion con salidas del profesor, obteniendo reducciones de KL de entre el 20 % y el 27 % respecto a la conversion base a 4 bits, sin coste adicional en velocidad de decodificacion medido en una RTX 3080 Laptop. Es un artefacto de investigacion con muy poca difusion (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM3 (segun modelo base LiquidAI/LFM3-1.7B), con proyecciones empaquetadas en LUT de 4 bits |
| Parametros totales | 1.018.577.152 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la model card indica que un contexto unico de 16K no ha sido probado |
| Tipos de cuantizacion | 4 bits empaquetados con indices LUT; escalas en FP16; se menciona tambien etiqueta "8-bit" en los tags del Hub |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (`model.safetensors`), con cargador personalizado `lut4.load_packed` y `custom_code` |

## Arquitectura y entrenamiento

El checkpoint parte del modelo LiquidAI/LFM3-1.7B y lo transforma en una representacion cuantizada a 4 bits. Cada grupo de 64 pesos pasa por una transformada de Hadamard con signo, se mapea a 16 niveles gaussianos y se le asigna una escala FP16. El cargador reconstruye las proyecciones empaquetadas y ata los pesos de embedding y de salida. El modelo resultante contiene 22.910.464 escalas ajustadas y modifica las escalas FP16 de las 153 proyecciones lineales, manteniendo fijos los indices empaquetados de 4 bits y la normalizacion final original.

El ajuste de calibracion se realizo en dos pasadas (arm M2): la primera ajusta las escalas a las salidas del profesor (modelo BF16 original) y la segunda aplica los pesos originales sobre las entradas observadas por el primer modelo comprimido. El conjunto de calibracion empleo 48 ventanas de entrenamiento de WikiText-2 y 16 ventanas de codigo: las primeras 48 ventanas ajustaron las escalas, las 8 siguientes sintonizaron hiperparametros y las 8 finales seleccionaron el checkpoint. Se comprobo que ni los n-gramas de 8 tokens ni los fragmentos de 64 caracteres de calibracion solapaban con las ventanas de evaluacion ni con los prompts.

Adicionalmente se compararon brazos secuenciales (GS1, GS2 y GS_block) con penalizacion ridge uniforme frente al brazo M2 con busqueda en rejilla de penalizaciones ridge; la model card advierte que estos brazos difieren tambien en escalas iniciales y penalizacion, por lo que la comparacion no aisla el efecto del orden de actualizacion.

## Capacidades

- Generacion de texto autoregresiva mediante la libreria `transformers` con soporte nativo de LFM3 y un cargador personalizado (`lut4.load_packed`) que requiere Triton.
- Modelo de tipo conversacional (etiqueta `conversational` en el Hub).
- Ejecucion de inferencia en GPU con `torch.no_grad()`, incluyendo decodificacion con cache (`use_cache=True`) y prefill.
- Capacidad de verificacion determinista: el directorio incluye scripts `test_cpu.py` y `verify_gpu.py`, sumas SHA-256 y un fichero `measurements.json` con valores de referencia.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Inferencia local en portatil con GPU consumer: el checkpoint ocupa 1,3 GB y se midio a unos 60 tok/s en una RTX 3080 Laptop con un pico de memoria de aproximadamente 1813 MiB, lo que permite ejecutar un modelo de 1.7B cuantizado a 4 bits en equipos portatiles sin necesidad de GPU de datacenter.
- Investigacion sobre tecnicas de cuantizacion post-entrenamiento: el modelo sirve como caso reproducible para comparar metodos de ajuste de escalas (LUT + Hadamard frente a ajuste secuencial con ridge), con scripts de verificacion y valores de referencia incluidos.
- Evaluacion de fidelidad frente al profesor BF16: util para medir KL y perplejidad en WikiText-2, GSM8K y ARC-Challenge y validar si una cuantizacion de 4 bits preserva la distribucion de siguiente token del modelo original.
- Despliegue experimental de generacion de texto conversacional en entornos con restricciones de memoria, siempre que se asuma el estado de artefacto de investigacion y se validen las respuestas antes de produccion.
- Generacion de codigo a pequena escala con cuantizacion de 4 bits: la model card incluye 16 ventanas de codigo en la calibracion y evalua GSM8K, aunque no se reporta exactitud de respuestas.
- Reproduccion de mediciones de eficiencia energetica y rendimiento: el repositorio incluye metricas de tok/s, vatios NVML, julios por token, tokens por julio y Wh por ejecucion, utiles para estudios de consumo en GPU consumer.
- Pruebas de integracion de cargadores personalizados en `transformers` con `trust_remote_code` desactivado, usando el patron `load_packed(config, "model.safetensors")`.

## Benchmarks y rendimiento

La model card reporta metricas de divergencia respecto al profesor BF16 (KL en nats por objetivo, menor es mejor) y perplejidad (PPL) en cuatro conjuntos. "A" es la conversion original a 4 bits; "v1" ajusta tambien la normalizacion final; "Selected" es el checkpoint publicado.

| Split | A KL | v1 KL | Selected KL | Reduccion vs A | Ganancia vs v1 (pp) | A PPL | v1 PPL | Selected PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Wiki 2K | 0.129376239 | 0.101188097 | 0.093935029 | 27,3939 % | +5,6062 | 39,8400 | 37,93458 | 38,17294 |
| Wiki 16K | 0.112889467 | 0.086890674 | 0.082183966 | 27,1996 % | +4,1693 | 22,3622 | 21,34933 | 21,36116 |
| GSM8K | 0.076908744 | 0.064831378 | 0.061388936 | 20,1795 % | +4,4760 | 6,0615 | 5,89918 | 5,94656 |
| ARC-C | 0.080685116 | 0.067998091 | 0.063131916 | 21,7552 % | +6,0311 | 12,6814 | 12,28857 | 12,33241 |

Respecto a la coincidencia con el profesor, el checkpoint seleccionado reprodujo los 16 tokens greedy del profesor en 0 de 8 prompts de GSM8K y en 1 de 8 prompts de ARC-Challenge. La exactitud de respuestas y un contexto unico de 16K quedan sin probar.

Mediciones de decodificacion (tres pares alternos, prefill de 64 tokens, 16 pasos de calentamiento, nuevo prefill y 128 pasos con cache, en una RTX 3080 Laptop GPU):

| Brazo | tok/s | Vatios NVML | J/token | tokens/J | Wh/run | Pico MiB |
|---|---:|---:|---:|---:|---:|---:|
| A | 60,032056 | 59,288854 | 0,987620 | 1,012535 | 0,035115 | 1813,1875 |
| BEST | 60,160401 | 58,045812 | 0,964851 | 1,036430 | 0,034306 | 1813,1875 |

La model card anota explicitamente que estas ejecuciones no estan controladas en un portatil y que no pueden establecer una ganancia de eficiencia. No se publican resultados de MMLU, HumanEval ni otros benchmarks estandar de capacidad.

## Requisitos de hardware

- Memoria: el checkpoint pesa aproximadamente 1,3 GB en disco; el pico de memoria medido en inferencia fue de unos 1813 MiB en una RTX 3080 Laptop GPU, por lo que cabe en GPUs consumer con 4 GB o mas de VRAM.
- GPU recomendadas: la unica medicion publicada corresponde a una RTX 3080 Laptop GPU; el cargador depende de Triton y CUDA, por lo que se requiere una GPU compatible con Triton. No hay datos para A100, H100 ni otras GPUs.
- Ejecucion en CPU: el repositorio incluye `test_cpu.py`, lo que indica que existe una ruta de prueba en CPU, aunque no se reportan velocidades.
- Entorno de despliegue: Python 3.12, PyTorch, Transformers con soporte nativo de LFM3, Triton y safetensors. La ejecucion de referencia uso PyTorch 2.15.0+cu132, Transformers 5.24.0 y Triton 3.9.
- Cargador: `lut4.load_packed(config, "model.safetensors")`, ejecutado desde el directorio del modelo con `local_files_only=True` y `trust_remote_code=False` en el ejemplo de la model card.
- Latencia y throughput: aproximadamente 60,16 tok/s en la RTX 3080 Laptop (mediana), sin diferencia significativa frente al baseline a 4 bits (100,3095 % en tasa medida por pares).
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-SphereMap-LUT4-Deconv-v2 | 1.018.577.152 | no disponible | KL 0,0614-0,0939 en 4 splits; ~60 tok/s en RTX 3080 Laptop | LFM Open License v1.0 | Hugging Face, con cargador personalizado |
| LiquidAI/LFM3-1.7B (modelo base BF16) | no disponible en la ficha | no disponible | referencia "teacher" de la que se mide KL | lfm1.0 | Hugging Face |
| Conversion base a 4 bits (brazo "A") | no disponible | no disponible | KL 0,0769-0,1294; ~60,03 tok/s; PPL 6,06-39,84 | lfm1.0 (derivada) | definida dentro de la model card, no como repo independiente |
| Variante v1 (ajusta normalizacion final) | no disponible | no disponible | KL 0,0648-0,1012; PPL 5,90-37,93 | lfm1.0 (derivada) | definida dentro de la model card |

No se dispone de informacion suficiente para comparar con alternativas externas de tamano similar en parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un artefacto experimental con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria ni uso en produccion documentado.
- El modelo solo modifica las escalas FP16 de las proyecciones lineales; los indices empaquetados de 4 bits y las operaciones de inferencia permanecen identicos al modelo base a 4 bits, por lo que la calidad sigue acotada por la cuantizacion de 4 bits.
- La seleccion de hiperparametros se hizo unicamente por KL, no por exactitud en tareas; la model card admite que la exactitud de respuestas no se ha probado.
- La coincidencia con los 16 tokens greedy del profesor fue baja: 0/8 en GSM8K y 1/8 en ARC-Challenge.
- Un contexto unico de 16K no ha sido probado, aunque los metadatos del modelo base indiquen un contexto mayor.
- Riesgo de alucinacion: no se reportan mediciones de alucinacion; al ser un modelo de 1,7B cuantizado a 4 bits, debe tratarse con cautela en tareas factuales.
- Sesgos: no disponibles; no se documenta composicion del dataset de entrenamiento del modelo base.
- Idiomas: no se documenta cobertura multilingue.
- Licencia: LFM Open License v1.0. Deben revisarse las condiciones de uso comercial del fichero LICENSE incluido; la model card indica que el snapshot original no tiene NOTICE separado y que el fichero NOTICE del repo reproduce la licencia upstream.
- Ejecucion ligada a hardware y versiones concretas: la model card advierte que los logits exactos pueden variar segun hardware o versiones de kernel; la verificacion de referencia usa PyTorch 2.15.0+cu132, Transformers 5.24.0 y Triton 3.9.
- Las mediciones de consumo energetico se hicieron sin condiciones controladas y el autor declara explicitamente que no pueden establecerse ganancias de eficiencia.
- El uso requiere Triton y un cargador personalizado (`lut4`), lo que complica la portabilidad a otros runtimes de inferencia.
- La comparativa entre metodos de ajuste (M2 frente a GS1, GS2, GS_block) no aisla el efecto del orden de actualizacion, segun reconoce la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/LFM3-1.7B-SphereMap-LUT4-Deconv-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia en el repositorio: https://huggingface.co/ahrazzle/LFM3-1.7B-SphereMap-LUT4-Deconv-v2/blob/main/LICENSE
- Valores de referencia de verificacion: https://huggingface.co/ahrazzle/LFM3-1.7B-SphereMap-LUT4-Deconv-v2/blob/main/verification.json
- Mediciones de decodificacion y recarga en frio: https://huggingface.co/ahrazzle/LFM3-1.7B-SphereMap-LUT4-Deconv-v2/blob/main/measurements.json
