# adityag-india/gemma4-e2b-medical-multiseed

## Resumen

Gemma 4 E2B Medical Multiseed es un adaptador LoRA (QLoRA de 4 bits) entrenado sobre el modelo base Gemma 4 E2B de Google para tareas de conversación médica supervisada (chat-SFT). Lo publica el usuario adityag-india en Hugging Face y no se trata de un modelo preentrenado desde cero, sino de un artefacto experimental de ajuste fino reproducible: el repositorio contiene el código de entrenamiento y evaluación, no solo los pesos. El objetivo declarado es servir como plantilla metodológica para experimentos multi-seed con controles previos (preflight y model gate) que detectan fallos antes de consumir tiempo de GPU.

La relevancia del proyecto es metodológica más que de rendimiento: documenta un pipeline completo de QLoRA sobre Gemma 4 con cuantización NF4 de doble cuantización, checkpointing de gradientes, LoRA r=32 sobre las siete proyecciones del modelo de lenguaje y un bucle de entrenamiento propio que garantiza un cálculo de pérdida exacto a nivel de token a través de la acumulación de gradientes. El entrenamiento se diseñó para RunPod con una RTX A6000 de 48 GB, PyTorch 2.8 y CUDA 12.8, con 10 épocas por semilla y 5 semillas por defecto.

No hay información publicada sobre el número de parámetros del modelo base, la longitud de contexto, los idiomas soportados ni los resultados de benchmarks. El tamaño del repositorio es de 2,2 GB, coherente con adaptadores LoRA y artefactos de entrenamiento más que con pesos completos. La licencia no está disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B) con adaptadores LoRA; el checkpoint base es multimodal (audio/vision deshabilitados en el gate) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usa `max_length` 1536) |
| Tipos de cuantizacion | NF4 de 4 bits con doble cuantizacion para el base; adaptadores LoRA en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA; el repo pesa 2,2 GB) |

## Arquitectura y entrenamiento

El ajuste se realiza sobre un checkpoint Gemma 4 E2B con arquitectura transformer decoder-only. El gate de modelo exige un checkpoint de nivel superior `gemma4`, deshabilita las torres de audio y visión y trata como fatal cualquier clave de lenguaje ausente o inesperada. Los adaptadores LoRA se aplican exclusivamente a rutas `*.language_model.*` reales de módulos bnb de 4 bits, con r=32, alpha=64 y dropout 0,05 sobre q, k, v, o, gate, up y down. El congelado es manual, sin upcast a FP32 (con guarda si se supera 1 GiB en FP32), y solo los parámetros LoRA son entrenables. Se verifica que los recuentos de K/V sigan el esquema de KV-sharing del modelo.

El entrenamiento usa micro-lote 4 con acumulación de gradientes 2 (lote efectivo 8), AdamW, schedule coseno con warmup del 3 % expresado como número entero de pasos, `max_length` 1536 y 10 épocas por semilla. En lugar de `Trainer` se emplea un bucle propio que calcula la pérdida como suma de NLL dividida entre el total de tokens supervisados de toda la ventana de acumulación. Los tokens supervisados son el contenido del asistente más `<turn|>`; el salto de línea posterior no se supervisa, verificado contra la plantilla de chat real de Gemma 4. Las semillas (42, 1337, 2024, 3407, 31337) controlan la inicialización LoRA, el dropout y el orden de datos. La validación se ejecuta cada época y se conservan `adapter_best` (menor pérdida de validación) y `adapter_last` (época 10), sin early stopping.

## Capacidades

- Generación de texto conversacional en formato `user -> assistant` para dominios médicos, entrenado sobre datos JSONL de chat-SFT.
- Ajuste fino parametrizado eficiente (QLoRA) sobre el modelo de lenguaje de Gemma 4, sin tocar las torres de audio ni visión.
- Pipeline reproducible multi-seed con agregación de métricas (media, desviación típica, mínimo, máximo e intervalo de confianza del 95 %).
- Evaluación con pérdida de test, perplejidad, precisión por token y ROUGE-1/2/L sobre generación greedy en un subconjunto fijo de 200 ejemplos.
- Comparación contra el modelo base sin adaptar (`--with-base`) en la primera semilla.
- Reanudación de experimentos: las semillas terminadas se omiten y una semilla interrumpida continúa desde la última época completada.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Investigación metodológica en ajuste fino médico: el repositorio sirve como plantilla reproducible para comparar variantes de hiperparámetros (learning rate, subconjunto de proyecciones LoRA, longitud máxima) manteniendo fijas las particiones y el commit del modelo base.
- Evaluación de estabilidad multi-seed: con 5 semillas y agregación estadística, permite estimar la varianza del ajuste antes de comprometer un modelo en producción, algo crítico en dominios regulados como el sanitario.
- Prototipado de asistentes de conversación clínica: el adaptador puede cargarse sobre Gemma 4 E2B cuantizado en 4 bits para generar respuestas de estilo asistente en un entorno de investigación, siempre con revisión humana.
- Docencia y formación en MLOps: los gates de preflight y model gate (comprobación de kernels reales, esquema de datos, sha256, plantilla de chat) son un ejemplo didáctico de controles previos al gasto de GPU.
- Reproducción de experimentos en infraestructura de alquiler: el diseño con micro-lote 4 × acumulación 2 permite reproducir la configuración de una L4 de 22 GiB en una A6000 de 48 GB, facilitando la validación cruzada entre hardware.
- Auditoría de pipelines de datos médicos: la verificación de recuentos de filas, sha256 y ausencia de rebarajado en los ficheros de entrenamiento, validación y test facilita la trazabilidad exigida en entornos clínicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe las métricas que el pipeline calcula (pérdida de test, perplejidad, precisión por token y ROUGE-1/2/L), pero no incluye sus valores numéricos.

## Requisitos de hardware

- Entrenamiento de referencia: una GPU NVIDIA RTX A6000 de 48 GB en RunPod con la plantilla PyTorch 2.8.0 y CUDA 12.8.
- El preflight exige al menos 20 GiB de VRAM y ejecuta una sonda de kernels reales (matmul, SDPA, NF4 forward/backward de bitsandbytes) en la GPU exacta antes de descargar los pesos.
- Configuración alternativa documentada: una L4 de 22 GiB con micro-lote 1 y acumulación 8 (mismo problema de optimización); en la A6000 se usa micro-lote 4 × acumulación 2.
- El gate calcula el paso forward/backward/optimizador en el peor caso (las secuencias más largas, agrupadas con padding al micro-lote configurado) e imprime el pico de memoria medido.
- Despliegue: no se documentan opciones de inferencia (vLLM, llama.cpp, Ollama, TGI); el repositorio está orientado a entrenamiento y evaluación con transformers, bitsandbytes y PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador se entrena sobre datos de chat médico no especificados; no se documenta su procedencia, tamaño ni proceso de anotación, lo que impide evaluar sesgos clínicos.
- No hay resultados de benchmarks ni métricas publicadas, por lo que no puede afirmarse ninguna calidad del ajuste.
- El modelo base es multimodal, pero el entrenamiento deshabilita audio y visión; el adaptador solo afecta al modelo de lenguaje.
- La licencia no está disponible: no puede verificarse si se permite uso comercial. El modelo base Gemma de Google tiene sus propios términos que deben comprobarse por separado.
- Los runs no son bit-reproducibles por el uso de kernels BF16 y de 4 bits, aunque las particiones, el commit del modelo, los hiperparámetros y el código sí son idénticos entre semillas.
- El uso en contexto clínico real requiere validación externa, revisión por profesionales sanitarios y cumplimiento normativo; el proyecto es un experimento de investigación, no un producto sanitario.
- Riesgo de alucinación inherente a los modelos de lenguaje en dominio médico, agravado por la ausencia de evaluación publicada.
- La longitud de contexto real del modelo base no se documenta; el entrenamiento se limita a 1536 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityag-india/gemma4-e2b-medical-multiseed
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
