# hwanchang00/Qwen3.5-27B-1225-BuildPair-Build-3ep

## Resumen

Qwen3.5-27B-1225-BuildPair-Build-3ep es un ajuste fino (SFT completo) del modelo multimodal Qwen3.5-27B de Alibaba Qwen, publicado por el usuario hwanchang00. El modelo forma parte de un experimento de ablacion sobre Mini-SWE-Agent, concretamente la condicion "Build environment with skills" (entorno de construccion con habilidades), y se ha entrenado durante tres epocas sobre trayectorias de agente.

El modelo conserva intactos los pesos de vision y de prediccion multi-token del modelo base; solo se actualizaron las capas del decodificador de texto y la cabeza de salida. Con 27.781.427.952 parametros y una longitud de contexto nativa de 262.144 tokens, esta pensado para tareas de generacion de texto y agentes conversacionales con soporte de imagenes.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion reproducible que documenta una configuracion de entrenamiento concreta (3 epocas, 132 pasos de optimizador, 8 GPU H200) y permite restaurar la version de dos epocas desde un archivo de respaldo sin perdidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificador de texto y prediccion multi-token; arquitectura interna qwen3_5 no detallada |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (maximo nativo del tokenizador y plantilla de chat) |
| Tipos de cuantizacion | no disponible (pesos en BF16 con pesos maestros FP32 durante el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado completo (Full SFT) de Qwen3.5-27B. Se actualizaron todas las capas del decodificador de texto y la cabeza de salida, mientras que los pesos de vision y de prediccion multi-token permanecieron sin cambios. La inferencia se realiza con `AutoModelForImageTextToText` y `AutoProcessor` de Transformers, lo que confirma su naturaleza multimodal image-text-to-text.

El entrenamiento utilizo 693 trayectorias por epoca del fichero privado `build_with_skill.jsonl.zst`, con 82.576.120 tokens de entrada y 49.759.923 tokens de perdida de asistente por epoca. Cada trayectoria se vio tres veces en total, sin truncamiento. El proceso consto de 132 pasos de optimizador (88 iniciales mas 44 de continuacion), con LR pico de 1e-5, calentamiento lineal del 3 % (3 pasos) y decaimiento coseno hasta 0; la continuacion arranco en 2,64301632e-06. Se uso AdamW fused distribuido (betas 0,9 y 0,999, epsilon 1e-8, weight decay 0, clipping de gradiente 1.0), batch global de 16 trayectorias, microbatch 1 y empaquetado THD online. La perdida se calculo solo sobre tokens de razonamiento, contenido, llamadas a herramientas y fin de turno del asistente. Precision BF16 con pesos maestros, gradientes y estados de Adam en FP32, sobre 8 GPU H200 con TP 4, CP 2, DP 1 y recomputacion completa de activaciones. Semilla 1234, rebarajada cada epoca.

## Capacidades

- Generacion de texto conversacional y de razonamiento, con modo de pensamiento (etiquetas think) heredado del modelo base.
- Entrada multimodal image-text-to-text: acepta imagenes junto con texto mediante `AutoModelForImageTextToText`.
- Llamadas a herramientas (tool calling) y fin de turno entrenados explicitamente en la perdida.
- Ejecucion de trayectorias de agente en entornos de construccion (condicion Mini-SWE-Agent con habilidades).
- Contexto largo de hasta 262.144 tokens con tokenizador y plantilla de chat nativos.
- Prediccion multi-token (pesos sin cambios respecto al base).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en agentes de software: reproducir la ablacion de Mini-SWE-Agent comparando la condicion "Build environment with skills" frente a otras condiciones con el mismo conjunto de tareas filtradas.
- Evaluacion de estrategias de SFT multi-epoca: el modelo sirve como punto de comparacion entre 2 y 3 epocas, ya que la version de dos epocas se puede restaurar desde el archivo `archive/`.
- Generacion de codigo asistida por herramientas: al haberse entrenado con llamadas a herramientas y fin de turno, puede integrarse en bucles de ejecucion donde el modelo emite comandos y procesa sus resultados.
- Pipelines de CI/CD para tareas de construccion: el ajuste sobre trayectorias de entorno de build permite usarlo como agente que interpreta errores de compilacion y propone correcciones dentro de un flujo automatizado.
- Analisis de capturas o diagramas tecnicos: la torre de vision sin cambios permite alimentar imagenes (capturas de error, diagramas de arquitectura) junto con texto para diagnosticar problemas.
- Procesamiento de documentos largos: con 262.144 tokens de contexto puede analizar repositorios, registros de compilacion o documentacion extensa en una sola pasada.
- Reproduccion de experimentos: el archivo con manifiesto SHA256 permite verificar la integridad de los pesos y repetir resultados de forma auditable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27.781 millones de parametros en BF16 (2 bytes por parametro) los pesos ocupan aproximadamente 55,6 GB, a los que hay que sumar la cache KV para el contexto utilizado (hasta 262.144 tokens).
- GPU recomendadas: el entrenamiento se realizo en 8 GPU H200 con TP 4, CP 2 y DP 1; para inferencia se requiere al menos una GPU con 80 GB de VRAM (A100 80GB, H100, H200) en BF16.
- GPU de consumo: no cabe en GPU de consumo en BF16; seria necesario cuantizar, y no se documentan formatos de cuantizacion disponibles.
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText` con `device_map="auto"`), endpoints compatibles segun los tags del Hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de almacenamiento: el repositorio ocupa 98,9 GB, ya que incluye el archivo de respaldo de la version de dos epocas; se puede descargar solo el modelo con `--exclude 'archive/*'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-1225-BuildPair-Build-3ep | 27.781.427.952 | 262.144 tokens | SFT 3 epocas sobre Mini-SWE-Agent (condicion build with skills) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-27B (base) | no disponible en la informacion | 262.144 tokens (heredado) | Modelo base multimodal de Alibaba Qwen | Apache 2.0 (heredada) | Hugging Face, modelo oficial |
| Qwen3.5-27B-1225-BuildPair-Build-2ep | mismo base | 262.144 tokens | SFT 2 epocas, mismo dataset | Apache 2.0 | Hugging Face, accesible desde el archivo del repo |

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes: no hay validacion comunitaria ni evaluaciones publicadas de calidad.
- Es un ajuste especializado en trayectorias de Mini-SWE-Agent; su comportamiento fuera de ese dominio (conversacion general, otros idiomas) no esta caracterizado y puede degradarse respecto al base.
- No se documentan los idiomas soportados; se desconoce el rendimiento en castellano.
- Los datos de entrenamiento provienen de un fichero privado (`build_with_skill.jsonl.zst`), por lo que no se puede auditar la composicion ni los sesgos del dataset.
- Riesgo de alucinacion: no cuantificado; al ser un SFT sobre trayectorias de agente, puede imitar patrones de llamadas a herramientas aunque no sean correctos.
- La perdida se calculo solo sobre tokens del asistente, lo que puede afectar a la calidad en tareas de finalizacion de texto no conversacional.
- El repositorio incluye un archivo tar.zst de 2 epocas; descargar el repo completo consume 98,9 GB y hay que excluir `archive/*` si solo se quiere el modelo de 3 epocas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-27B y de los datos de entrenamiento.
- Vision y prediccion multi-token no fueron reentrenadas: las capacidades visuales son exactamente las del base.

## Enlaces

- Hugging Face: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-BuildPair-Build-3ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Version de dos epocas: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-BuildPair-Build-2ep
- Dataset de trayectorias: https://huggingface.co/datasets/hwanchang00/data_ablation_1225/blob/f7421f5426412c68e1d0bcf2f3f279b1d6e0a7a1/build_stage/trajectories/build_with_skill.jsonl.zst
- Archivo de respaldo: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-BuildPair-Build-3ep/resolve/main/archive/Qwen3.5-27B-1225-BuildPair-Build-2ep.tar.zst
- Manifiesto de hashes: archive/manifest.json (dentro del repositorio)
