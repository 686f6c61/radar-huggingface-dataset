# IamPradeep/Ternary-Bonsai-2-27B-GGUF-Colab-Prebuilt-GPU

## Resumen
Ternary-Bonsai-2-27B es una version cuantizada en ternario (pesos en {-1, 0, +1}) de un modelo de lenguaje y vision de 27B de parametros, derivado de Bonsai-2-27B y basado en la arquitectura Qwen3.5-27B. El repositorio, publicado por el usuario IamPradeep, distribuye exclusivamente ficheros GGUF junto con un paquete precompilado de llama.cpp (fork PrismML) pensado para ejecutar el modelo en la GPU T4 gratuita de Google Colab en aproximadamente 1-2 minutos, incluyendo descarga y arranque.

La relevancia principal es de eficiencia: la variante por defecto `PTQ1_0` reduce el modelo de 53,8 GB en F16 a aproximadamente 5,95 GB, manteniendo soporte de contexto largo (por defecto 65.536 tokens en la interfaz de servidor) y entrada de vision. Se trata de un artefacto de despliegue y empaquetado para un modelo base de terceros; el autor no publica informacion sobre el entrenamiento, la licencia ni la evaluacion del modelo original.

No hay datos de benchmarks, licencia ni idiomas en la informacion disponible; la ficha recoge estos vacios como "no disponible" en lugar de inferirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen3.5-27B (sin detalle adicional en la informacion disponible) |
| Parametros totales | 26.895.998.464 (~27B) segun metadatos del Hub |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens por defecto en la interfaz de servidor de Colab (configurable con `-c`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF ternario disponible en `PTQ1_0` (trits densos, ~5,95 GB), `PQ2_0` y `F16` (~53,8 GB); proyector de vision en `Q8_0` (~629 MB) y `BF16` |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (y proyector multimodal GGUF `mmproj`) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3.5-27B, por lo que el componente principal es un transformer de aproximadamente 27B de parametros. Sobre esa base se aplica una cuantizacion ternaria post-entrenamiento (PTQ, segun los nombres de las variantes) con pesos restringidos al conjunto {-1, 0, +1}, lo que reduce el almacenamiento en mas de un orden de magnitud frente a F16 sin cambiar la topologia del modelo. Los ficheros distribuidos son GGUF y se ejecutan con llama.cpp; el repositorio incluye un binario precompilado (fork PrismML) y librerias CUDA 12 (`nvidia-cuda-runtime-cu12`, `nvidia-cublas-cu12`).

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre fases de RLHF o DPO. Tampoco se documenta que proceso de reconstruccion se aplico a los pesos ternarios. Si se mencionan dos elementos funcionales en la interfaz: un modo de razonamiento activable (etiquetas think) y un proyector de vision separado para entrada de imagenes.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Modo de razonamiento con etiquetas think, activable con `--reasoning on` en llama-cli o mediante el conmutador Think / Instant de la UI de Colab.
- Entrada multimodal de imagenes mediante el proyector `mmproj` (variantes `Q8_0` y `BF16`, o modo solo texto sin proyector).
- Contexto largo: el servidor de la interfaz fija 65.536 tokens por defecto.
- Renderizado de matematicas en LaTeX (KaTeX) en la interfaz de chat del cuaderno.
- Adjuntos de imagenes y ficheros de codigo, y guardado/carga de sesiones en `.json`.
- Ajuste de muestreo y persona desde la interfaz (temperatura, top-p, top-k, min-p, penalizacion de presencia y repeticion).
- Soporte de tool calling / function calling y de agentes: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso
- Ejecucion gratuita en Colab para pruebas rapidas: con `PTQ1_0` (~5,95 GB) y el paquete de binarios incluido, el modelo arranca en una T4 gratuito en 1-2 minutos, lo que permite validar prompts y tareas antes de mover cargas a un despliegue propio.
- Analisis de imagenes con contexto largo: subiendo una imagen al cuaderno y usando el proyector `Q8_0` (~629 MB), se pueden hacer preguntas sobre capturas, diagramas o graficas con hasta 65.536 tokens de contexto acumulado.
- Asistencia con razonamiento explicito en tareas de matematica o logica: activando `--reasoning on` y con `--temp 1.0 --top-p 0.95` y un minimo de 8.192 tokens de salida, el modelo puede emitir cadenas de pensamiento largas (la documentacion advierte de que un prompt sencillo puede consumir mas de 3.000 tokens de pensamiento).
- Prototipado de chat interactivo para evaluacion de modelos: la interfaz de dos celdas ofrece conmutador Think / Instant, adjuntos de codigo, ajuste de muestreo y guardado de sesiones, util para comparar variantes `PTQ1_0`, `PQ2_0` y `F16` sobre los mismos prompts.
- Despliegue local con llama.cpp en un PC con GPU: los GGUF pueden cargarse con `llama-cli` o el servidor de llama.cpp usando `-ngl 99 -fa on`, lo que permite servir el modelo fuera de Colab con aproximadamente 6 GB de pesos.
- Documentacion tecnica con apoyo visual: revision de capturas de errores, esquemas de arquitectura o tablas exportadas como imagen, combinando la entrada de vision con el contexto extendido.
- Evaluacion de cuantizacion ternaria para investigacion: comparar `PTQ1_0` (~5,95 GB) y `PQ2_0` frente a `F16` (~53,8 GB) sobre un mismo conjunto de prompts para medir la perdida de calidad introducida por los trits.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 5,95 GB de pesos para `PTQ1_0`, mas el proyector de vision `Q8_0` (~629 MB) y el coste de la cache KV, que crece con el contexto elegido. En F16 los pesos ocupan 53,8 GB.
- GPU objetivo documentada: una sola T4 de Google Colab (tier gratuito) con la variante `PTQ1_0`.
- Otras GPU: no disponible en la informacion proporcionada; los ejemplos usan `-ngl 99 -fa on` y libs CUDA 12, por lo que se espera compatibilidad con GPU NVIDIA CUDA 12 susceptibles de cargar toda la capa.
- Cabe en GPU de consumo: si, en tarjetas con al menos suficientes 6-8 GB de VRAM para `PTQ1_0` (mas cache KV y proyector), aunque el autor no lista modelos concretos.
- Opciones de despliegue: llama.cpp (CLI y servidor) mediante el fork PrismML precompilado del repo; vLLM, TGI y Ollama no se mencionan, y los ficheros GGUF no son directamente compatibles con vLLM o TGI.
- Latencia y throughput: no disponible. El autor solo indica un tiempo de descarga y arranque de 1-2 minutos en Colab y recomienda `-n 2048` para texto y al menos 8.192 tokens de salida en modo razonamiento.
- Nota de despliegue: requiere anadir `./llama_bin` y las rutas de `nvidia-cuda-runtime-cu12` y `nvidia-cublas-cu12` a `LD_LIBRARY_PATH` para localizar `libcudart.so.12`.

## Comparativa con modelos similares
No se han publicado datos comparativos en la informacion disponible. La unica comparacion interna documentada es entre variantes del propio modelo: `PTQ1_0` (~5,95 GB, trits densos) frente a `F16` (53,8 GB), ambas derivadas de Bonsai-2-27B (Qwen3.5-27B). No se identifican en la fuente alternativas ternarias o multimodal de 27B con las que contrastar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B `PTQ1_0` | ~27B (26.895.998.464) | 65.536 por defecto en la UI | no disponible | no disponible | GGUF en Hugging Face (565 descargas) |
| Ternary-Bonsai-2-27B `PQ2_0` | ~27B | no disponible | no disponible | no disponible | GGUF en el mismo repo |
| Ternary-Bonsai-2-27B `F16` | ~27B (~53,8 GB) | no disponible | no disponible | no disponible | GGUF en el mismo repo |
| Bonsai-2-27B (base) | ~27B | no disponible | no disponible | no disponible | no disponible en la info |

## Limitaciones y advertencias
- Licencia no declarada: usarlo en produccion comercial o redistribuirlo requiere verificar previamente los terminos del modelo base Bonsai-2-27B y de Qwen3.5-27B; el repo no los indica.
- La cuantizacion ternaria PTQ introduce degradacion respecto a F16, y no hay benchmarks publicados que la cuantifiquen; no se debe asumir paridad de calidad con el modelo original.
- No es un modelo entrenado por el autor del repo: es un artefacto de cuantizacion y empaquetado sobre un modelo de terceros, por lo que la calidad depende enteramente de la base Bonsai-2-27B.
- Riesgo de alucinacion no evaluado; no hay datos de MMLU, HumanEval ni GSM8K que permitan acotarlo.
- Idiomas soportados no documentados; no se puede garantizar buen rendimiento en castellano.
- La interfaz de chat y la sesion `.json` se ejecutan en un entorno efimero de Colab: las sesiones no persisten entre ejecuciones si no se descargan.
- El modo razonamiento puede consumir mas de 3.000 tokens en prompts simples y la documentacion desaconseja decodificacion greedy (`--temp 0`) en ese modo; hay que dimensionar la ventana de salida en consecuencia.
- La UI fija 65.536 tokens de contexto por defecto: en una T4 la cache KV a esa longitud puede limitar la VRAM disponible, y no se documenta el consumo.
- El fork de llama.cpp (PrismML) y las librerias CUDA 12 son dependencias obligatorias del ejemplo; un llama.cpp estandar podria no cargar los pesos ternarios.
- Repositorio con 0 likes y 565 descargas: ecosistema de mantenimiento minimo, sin garantias de soporte.
- Funciones de vision y tool calling pueden no estar disponibles en todas las variantes: el modo solo texto omite el proyector, y el tool calling no esta documentado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/IamPradeep/Ternary-Bonsai-2-27B-GGUF-Colab-Prebuilt-GPU
- Cuaderno interactivo de Colab: https://colab.research.google.com/#fileId=https://huggingface.co/IamPradeep/Ternary-Bonsai-2-27B-GGUF-Colab-Prebuilt-GPU/blob/main/Ternary-Bonsai-2-27B-GGUF-Interactive-UI.ipynb
- Captura de la celda de configuracion: https://huggingface.co/IamPradeep/Ternary-Bonsai-2-27B-GGUF-Colab-Prebuilt-GPU/resolve/main/Ternary-Bonsai-2-27B-Server-Setup.png
- GIF de generacion de respuesta: https://huggingface.co/IamPradeep/Ternary-Bonsai-2-27B-GGUF-Colab-Prebuilt-GPU/resolve/main/Ternary-Bonsai-2-27B-Response-Generation.gif
- Modelo base citable (Bonsai-2-27B): no disponible en la informacion proporcionada.
