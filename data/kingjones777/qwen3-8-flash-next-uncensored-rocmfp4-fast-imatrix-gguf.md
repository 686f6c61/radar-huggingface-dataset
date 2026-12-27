# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF es una cuantización de 4 bits en formato GGUF del modelo Qwen3.8-Flash-Next-Uncensored, publicada por el usuario kingjones777. Derivado de Qwen/Qwen3.8-Flash-Next a través de la variante sin filtros de rechazo orcarouter/Qwen3.8-Flash-Next-Uncensored, el repositorio reempaqueta los pesos con el formato ROCmFP4 (4,25 bits por peso) y una matriz de importancia calibrada (imatrix) para su uso en GPUs AMD.

El paquete está orientado a hardware de gama de escritorio con memoria unificada, en concreto Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GiB, y requiere un fork específico de llama.cpp (kingjones30/ROCmFPX) que incorpora tanto la arquitectura `qwen4exp` como los tipos de tensor ROCmFP4. El repositorio ocupa 95,3 GB e incluye un proyector multimodal MMProj en BF16 de 0,91 GB, lo que indica soporte de visión.

Su relevancia radica en que permite ejecutar un modelo de gran tamaño en un único SoC AMD con receta de cuantización calibrada que reduce la perplejidad frente a la cuantización simple a igual número de bits. La model card advierte explícitamente de que es un artefacto de investigación con el comportamiento de rechazo eliminado, por lo que no debe tratarse como un modelo alineado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura `qwen4exp` (capas recurrentes, capas feed-forward, expertos enrutados, expertos compartidos y cabezal de predicción multi-token MTP); detalles completos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros aparece sin verificar en Hugging Face y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de ejecución de Super Roc) |
| Tipos de cuantizacion | ROCmFP4 4,25 bits por peso con una escala cada 32 pesos (expertos, embedding de entrada, atención, capas recurrentes, capas feed-forward, expertos compartidos); cabezal de salida Q6_K (6,56 bits); routers y capas recurrentes en FP32; media de 4,27 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | `qwen-community-1.0` (campo `license: other` en el repo) |
| Formato de pesos | GGUF dividido en 3 shards (`Q4_0-ROCmFP4-FAST-imatrix-00001-of-00003.gguf` y siguientes) más `mmproj-Qwen3.8-Flash-Next-Uncensored-BF16.gguf` (BF16, 0,91 GB) |

## Arquitectura y entrenamiento

El modelo base presenta una arquitectura denominada `qwen4exp`, combinación de capas de atención, capas recurrentes (previsiblemente del tipo SSM o híbrido, dado el uso de estado recurrente junto a atención), capas feed-forward, arquitectura con expertos enrutados y expertos compartidos, y un cabezal de predicción multi-token (MTP) que permite decodificación especulativa con `--spec-type draft-mtp`. La model card menciona además una matriz de decisión de enrutado en FP32 y capas recurrentes en FP32 pese a la cuantización general.

No hay información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste con RLHF o DPO. La variante "Uncensored" procede de orcarouter/Qwen3.8-Flash-Next-Uncensored y, según la propia model card, elimina el comportamiento de rechazo de manera deliberada, añadiendo que esta modificación no aporta capacidad nueva, sino que elimina barreras de seguridad.

La cuantización de este repositorio emplea una receta "FAST imatrix": los pesos se cuantizan a ROCmFP4 ponderados por una matriz de importancia calibrada, lo que según el autor produce una perplejidad mediblemente menor que la variante FAST sin imatrix, con el mismo tamaño en bits y la misma velocidad. Para cargar el archivo es obligatorio compilar el fork kingjones30/ROCmFPX de llama.cpp y aplicar los parches `qwen4exp-qsa-checkpoint-fix.patch` (siempre) y `qwen4exp-mtp-graph-fork.patch` (si se desea usar `--spec-type draft-mtp`).

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" activable por petición mediante `chat_template_kwargs.enable_thinking` y desactivado por defecto en el comando de ejemplo.
- Capacidad multimodal: el repositorio incluye un proyector MMProj en BF16 de 0,91 GB y la model card registra el resultado de la prueba de visión como "pass".
- Soporte de tool calling: se reportan 7 de 8 llamadas correctas en modo "required" y 7 de 8 en modo "auto".
- Uso por liberación de caché de prompt: con una segunda vuelta que reutiliza 6.961 de 6.986 tokens, lo que hace viable el trabajo multi-turno con prefijo largo.
- Ventana de contexto de 131.072 tokens, validada en la carga del ejemplo de ejecución.
- Decodificación especulativa mediante el cabezal MTP incluido en el modelo base, condicionada a la aplicación del parche correspondiente y a habilitar `--spec-type draft-mtp`.
- Generación de código: el autor mide 33,3 tok/s como media de dos prompts de código.
- Comportamiento sin filtros de rechazo ("Uncensored"), orientado a investigación.

## Casos de uso

- Asistente local con contexto largo: con 131.072 tokens de ventana y caché de prompt operativa en torno a 6.961 de 6.986 tokens reutilizados, encaja en flujos de análisis de documentación extensa o sesiones multi-turno sostenidas sobre una sola máquina Strix Halo.
- Integración en pipelines de agentes con tool calling: el modelo resuelve 7/8 llamadas a herramientas en ambos modos probados, lo que permite orquestar llamadas a APIs, ejecución de comandos o consultas a bases de datos mediante `llama-server` o Super Roc expuesto por HTTP en `127.0.0.1:8080`.
- Generación de código asistida en local: a 33,3 tok/s sobre Strix Halo, resulta adecuado para autocompletado y generación de funciones en edición interactiva sin depender de servicios en la nube.
- Análisis de imágenes y documentos con texto: el proyector MMProj en BF16 permite pasar imágenes junto al prompt (prueba de visión superada), útil para extracción de información de capturas, gráficos o formularios en un entorno local.
- Investigación sobre alineación y seguridad: al tratarse de una variante con el rechazo eliminado, sirve como objeto de estudio controlado para comparar comportamiento entre un modelo alineado y uno sin guardarraíles.
- Despliegue en clúster de SoC AMD: para probar la pila ROCmFP4 y `qwen4exp` en gfx1151, y como base para validación del fork ROCmFPX en otras GPUs AMD (RDNA 3, RDNA 3.5 y RDNA 4 con la compilación AMD Preview 1).
- Evaluación de cuantización imatrix: permite medir empíricamente la ganancia en perplejidad de la calibración por matriz de importancia frente a la receta FAST sin calibración, a igual bitaje y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en cuanto a puntuaciones de MMLU, HumanEval, GSM8K u otros. La model card sí aporta métricas de velocidad en Ryzen AI Max+ 395 (128 GB, una petición a la vez):

| Metrica | Valor | Contexto |
|---|---|---|
| Carga del modelo | 13 s | Super Roc 0.20.2, 2026-11-24 |
| Prompt tok/s (p1k) | 1.449,9 | Super Roc 0.20.2 |
| Prompt tok/s (p8k) | 1.558,4 | Super Roc 0.20.2 |
| Generación tok/s (p1k) | 34,03 | Super Roc 0.20.2 |
| Generación tok/s (p8k) | 33,15 | Super Roc 0.20.2 |
| Generación de código tok/s | 33,3 | Media de 2 prompts |
| Tool calls (required / auto) | 7/8 / 7/8 | Super Roc 0.20.2 |
| Caché de prompt, vuelta 2 | 6.961 / 6.986 tokens | Super Roc 0.20.2 |
| Visión | pass | Super Roc 0.20.2 |
| Prompt tok/s (p8k) | 2.171 | Super Roc 0.22.8, ROCm 7.13, con drafter MTP, build STRIX_LEAN |
| Prompt tok/s (p2k) | 2.063 | Mismo benchmark de 0.22.8 |
| Generación tok/s | 86,5 | Lemonade con Super Roc 0.26.6, mediana de 3 peticiones |
| Prompt tok/s en Lemonade | 1.909 | Prompts de 14.400 a 22.200 tokens, ROCm 7.13 |
| Prompt tok/s en Lemonade | 1.909 (frente a 2.062) | Comparativa con ROCm 10.2, ~8 % inferior, 2026-12-20 |
| Medición previa (0.20.2) | 1.449,9 prompt; 34,03 generación; 33,3 código | Ryzen AI Max+ 395, 128 GB |

Las métricas de 0.22.8 y de Lemonade corresponden al build STRIX_LEAN del modelo con su cabezal MTP, mientras que los archivos de este repositorio usan la receta FAST imatrix sobre los pesos sin censura; el autor afirma que comparten tamaño de 4 bits y velocidad.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 95,3 GB de pesos (94,41 GB del modelo en 4,27 bits por peso más 0,91 GB del proyector BF16), por lo que se necesita del orden de 128 GiB de memoria para cargar las tres partes con contexto de 131.072 tokens.
- GPU recomendada: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB, la única plataforma con velocidades medidas por el autor.
- Otras GPUs AMD: compilación AMD Preview 1 con soporte para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estos chips.
- GPUs consumer con menos memoria: una GPU con menos memoria que el modelo puede mantener parte de las capas en memoria del sistema, con menor velocidad; disponible pero sin cifras.
- Despliegue obligatorio con fork: `llama.cpp` estándar no carga el archivo; hay que compilar kingjones30/ROCmFPX con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151` y aplicar los parches incluidos. Alternativas operativas: Super Roc (`superroc serve ... --context 131072`) y Lemonade apuntando a `/opt/superroc/lemonade`.
- Versión de ROCm: se recomienda ROCm 7.13, ya que con ROCm 10.2 el procesamiento de prompt cae alrededor de un 8 %.
- Latencia y throughput: según la tabla de benchmarks anteriores, hasta 2.171 tok/s de procesamiento de prompt y 86,5 tok/s de generación con drafter MTP en la configuración 0.22.8/0.26.6; 34,03 tok/s de generación con Super Roc 0.20.2.
- Cabe en GPU consumer convencional: no disponible para este tamaño de archivo; solo es viable en plataformas con memoria unificada grande (Strix Halo) o GPUs AMD profesionales con memoria suficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen3.8-Flash-Next-Uncensored ROCmFP4 FAST imatrix GGUF) | No disponible | 131.072 | 34,03 tok/s gen (0.20.2); 86,5 tok/s gen y 2.171 tok/s prompt (0.22.8) | qwen-community-1.0 | GGUF en Hugging Face, requiere fork ROCmFPX |
| Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF (mismo autor) | No disponible | 131.072 | Mismo tamaño de 4 bits y misma velocidad que este repo; perplejidad según el autor mediblemente mayor por no usar imatrix | qwen-community-1.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-Flash-Next (modelo base) | No disponible | No disponible | No disponible | qwen-community-1.0 | Pesos originales en Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored (modelo base sin censura) | No disponible | No disponible | No disponible | No disponible | Pesos en Hugging Face |

No se han facilitado datos de modelos comparables de otros proveedores, por lo que no se puede elaborar una comparativa numérica con alternativas de terceros.

## Limitaciones y advertencias

- Modelo "Uncensored": la model card advierte de que el comportamiento de rechazo se ha eliminado, sin añadir capacidad, y que debe usarse de forma deliberada y asumiendo la responsabilidad sobre las salidas.
- Riesgo de alucinación: no hay datos de benchmarks de fiabilidad en la información disponible; la ausencia de guardarraíles agrava el riesgo de respuestas inventadas o problemáticas.
- Restricciones de licencia: `qwen-community-1.0` bajo el campo `license: other`; no se detallan los términos completos en la información proporcionada, por lo que hay que revisar el texto completo de la licencia antes de un uso comercial.
- Compatibilidad de herramientas: no funciona con `llama.cpp` estándar ni con los tipos de tensor que Hugging Face reconoce; la etiqueta de precisión que muestre Hugging Face puede no coincidir con la real del archivo (4,27 bits por peso según cabeceras).
- Requisitos de compilación: hay que aplicar los parches `qwen4exp-qsa-checkpoint-fix.patch` y, si se quiere MTP, `qwen4exp-mtp-graph-fork.patch` antes de `cmake`; sin ellos el modelo no carga o el drafter no funciona.
- Regresión con ROCm 10.2: el procesamiento de prompt cae alrededor de un 8 %; hay que fijar la compilación con ROCm 7.13 hasta que se corrija.
- Cobertura de hardware limitada: las velocidades publicadas se miden solo en Ryzen AI Max+ 395; para RDNA 3, 3.5 y 4 hay compilación preview sin mediciones públicas, y el desbordamiento a memoria del sistema degrada la velocidad.
- Idiomas no especificados: no hay lista oficial de idiomas soportados en la información disponible.
- Tamaño del repositorio: 95,3 GB requieren sistema de archivos y memoria suficiente, lo que descarta su uso en la mayoría de configuraciones de escritorio convencionales.
- Modo "thinking" desactivado por defecto en el comando de ejemplo; activarlo altera la longitud de salida y la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Variante FAST sin imatrix: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF
- Fork de llama.cpp necesario: https://github.com/kingjones30/ROCmFPX
- Fork upstream con tipos ROCmFP4: https://github.com/charlie12345/ROCmFPX
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Compilación AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de resultados en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Video de demostración: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
