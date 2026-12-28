# BashCache/temp-llada-instruct-wikitext-semi-2of10-snr-weighted

## Resumen

`BashCache/temp-llada-instruct-wikitext-semi-2of10-snr-weighted` es un checkpoint derivado de `GSAI-ML/LLaDA-8B-Instruct` (familia LLaDA, *Large Language Diffusion Models*) al que se le ha aplicado una poda semi-estructurada. Concretamente, se han llevado a cero 2 de cada 10 pesos de entrada consecutivos en todas las matrices de atención y MLP (ratio keep:group de 8:10), manteniendo las formas densas originales y dejando los ceros en las posiciones podadas.

La selección de pesos a eliminar se realizó con puntuaciones SNR-weighted K-FAC calibradas sobre WikiText-2. El autor publica además adaptadores LoRA enmascarados en un repositorio aparte (`BashCache/temp-llada-instruct-wikitext-semi-2of10-snr-weighted-adapters`). El checkpoint conserva los 8.015.581.184 parámetros del modelo base en el Hub, aunque solo 8 de cada 10 de los pesos de las matrices objetivo son no nulos.

Su relevancia es experimental: sirve como referencia reproducible para comparar estrategias de poda semi-estructurada sobre un modelo de difusión de texto de 8B paramétros, con vistas a reducir predicados no nulos antes de aplicar kernels dispersos o cuantización posterior. El repositorio no documenta evaluación ni licencia propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaDA (modelo de difusión de lenguaje basado en transformer), código personalizado (`custom_code`) |
| Parametros totales | 8.015.581.184 (los del modelo base; metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors; repo de 16,0 GB |

## Arquitectura y entrenamiento

El modelo base es `GSAI-ML/LLaDA-8B-Instruct`, de la familia LLaDA, un transformer de difusión para texto que genera tokens mediante un proceso de denoising en lugar de la generación autorregresiva clásica. El checkpoint aquí descrito no reentrena el modelo: parte de los pesos del instructivo y aplica una poda semi-estructurada de 2 de cada 10 pesos consecutivos en las dimensiones de entrada de cada matriz de atención y MLP (keep:group = 8:10), manteniendo tensores densos con ceros en las posiciones eliminadas.

Los criterios de podado son puntuaciones K-FAC ponderadas por SNR, calibradas sobre el dataset WikiText-2. Además, se publican adaptadores LoRA enmascarados en el repositorio `BashCache/temp-llada-instruct-wikitext-semi-2of10-snr-weighted-adapters`, presumiblemente para recuperar parte de la capacidad tras la poda. No se documentan datos de entrenamiento del modelo base, receta de RLHF/DPO ni detalles de la calibración (tamaño de muestra, número de pasos K-FAC).

## Capacidades

- Generación de texto por difusión enmascarada, heredada del modelo base LLaDA-8B-Instruct.
- Seguimiento de instrucciones: el checkpoint deriva de la variante instructiva de LLaDA.
- Razonamiento y generación de código solo en la medida en que el modelo base los soporta; no se documentan capacidades específicas del checkpoint podado.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no figuran en los metadatos).
- Capacidades especiales: no disponible.

## Casos de uso

- Investigación sobre poda semi-estructurada: usar el checkpoint como punto de partida para medir la caída de calidad de LLaDA-8B-Instruct con 20 % de pesos a cero en matrices de atención y MLP, comparando con otras estrategias de poda.
- Benchmark de calibración: evaluar cómo afecta el calibrado sobre WikiText-2 a tareas de generación en otros dominios, usando el modelo y el repositorio de adaptadores como baseline reproducible.
- Experimentos de adaptación con LoRA: cargar los adaptadores enmascarados y analizar cuánta capacidad recuperan respecto a los pesos densos originales.
- Estudio de kernels dispersas: preparar pipelines que detecten el patrón 8:10 y apliquen kernels de sparse inference para medir aceleración real frente al modelo denso.
- Comparativa de métodos de importancia de pesos: usar las puntuaciones SNR-weighted K-FAC como referencia frente a normas L2, Taylor o movimientos de poda.
- Formación académica y docencia: ejemplo reproducible de flujo de poda con K-FAC y LoRA sobre un modelo de difusión de texto de 8B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible. Como referencia, un modelo de 8,0B parametros en precisión completa (FP32) requiere en torno a 32 GB solo para los pesos, y en BF16/FP16 alrededor de 16 GB, más overhead de activaciones y KV cache; el checkpoint conserva las formas densas, por lo que la memoria no baja de la de un 8B estándar.
- GPU recomendadas: no disponible en la información del repositorio. Por tamaño, cabría esperar despliegues en GPUs de 24 GB o más con cuantización, y de 40-80 GB en BF16, pero el soporte de `custom_code` puede requerir ajustes específicos.
- Consumer GPU: no hay confirmación en la información disponible; con un权重 de 8B y cuantización de 4 bits puede caber en GPUs de 24 GB (RTX 3090/4090), pero no está verificado para LLaDA.
- Opciones de despliegue: no documentadas. El tag `custom_code` implica cargar con `trust_remote_code=True` en `transformers`; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/temp-llada-instruct-wikitext-semi-2of10-snr-weighted | 8,0B (8:10 en matrices objetivo) | no disponible | sin benchmarks publicados | no disponible | Hugging Face |
| GSAI-ML/LLaDA-8B-Instruct | 8,0B | no disponible | publicado en la model card del base | no disponible en esta ficha | Hugging Face |
| Adaptadores LoRA enmascarados (`BashCache/...-adapters`) | adaptadores sobre LLaDA-8B-Instruct | no disponible | sin benchmarks publicados | no disponible | Hugging Face |

## Limitaciones y advertencias

- La poda elimina un 20 % de los pesos de entrada en cada matriz de atención y MLP; degradación de calidad no cuantificada.
- El calibrado de las puntuaciones K-FAC se hizo sobre WikiText-2, lo que puede introducir sesgo hacia ese dominio.
- El checkpoint conserva formas densas con ceros, por lo que no hay ahorro de memoria sin kernels dispersos.
- Requiere `trust_remote_code` para cargar la arquitectura LLaDA personalizada.
- Licencia no indicada: no está claro que el uso comercial esté permitido; conviene verificar la del modelo base (`GSAI-ML/LLaDA-8B-Instruct`).
- Idiomas soportados no documentados.
- Riesgo de alucinación heredado del modelo base; no se han publicado evaluaciones del checkpoint.
- Cero descargas y cero likes: sin uso contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/temp-llada-instruct-wikitext-semi-2of10-snr-weighted
- Adaptadores LoRA enmascarados: BashCache/temp-llada-instruct-wikitext-semi-2of10-snr-weighted-adapters (referenciado en la model card; URL no verificada)
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
