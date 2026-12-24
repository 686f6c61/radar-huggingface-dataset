# amphora/qwen3.5-9b-dexbench-15m-lora

## Resumen

`amphora/qwen3.5-9b-dexbench-15m-lora` es un conjunto de adaptadores LoRA PEFT entrenados sobre el modelo base Qwen/Qwen3.5-9B para controlar un robot simulado de dos manos mediante las herramientas `observe` y `execute_goal` del entorno DexBench. Lo publica el usuario amphora en Hugging Face el 17 de diciembre de 2026 y se enmarca en la categoría image-text-to-text, ya que el modelo consume observaciones visuales de cámara y estado medido del robot junto con instrucciones textuales. El repositorio ocupa 1,7 GB e incluye diez adaptadores públicos (SFT y ORPO, épocas 1 a 5); los checkpoints finales son SFT época 5 y ORPO época 5, este último continuando los pesos del primero.

El problema que aborda es el control de un robot de dos manos en ventanas de hasta 15 movimientos aceptados, donde el modelo debe emitir llamadas a herramientas con argumentos válidos en cinemática inversa (IK). La relevancia práctica está en la combinación de dos etapas: aprendizaje supervisado sobre 499 episodios exitosos (486 estados iniciales) y aprendizaje de preferencias ORPO sobre 442 pares donde se rechaza un comando IK inválido y se acepta una revisión, más 262 pares sintéticos con violaciones de límites. El entrenamiento empleó LoRA de rango 16 y alpha 32 sobre 248 proyecciones de atención y feed-forward del modelo de lenguaje, con 43.278.336 parámetros entrenables, dejando congelados los pesos base, el codificador de imágenes y el merger.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-9B, modelo multimodal Qwen3_5ForConditionalGeneration (image-text-to-text); adaptadores de rango 16, alpha 32, sin dropout, sobre 248 proyecciones de atención y feed-forward del modelo de lenguaje |
| Parametros totales | 9B (base Qwen/Qwen3.5-9B); 43.278.336 parámetros entrenables del adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de entrenamiento limitadas a 65.536 tokens; contexto máximo del modelo base: no disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se almacenan en FP32 con forward en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEft adapters), biblioteca `peft` |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-9B, un modelo multimodal que acepta texto e imágenes (pipeline `image-text-to-text`) y se carga con `AutoProcessor`, `Qwen3_5ForConditionalGeneration` y `PeftModel`. El modelo base y el codificador de imagen permanecen congelados; solo se entrena un LoRA de rango 16 con alpha 32 sin dropout sobre 248 proyecciones de atención y feed-forward, lo que suma 43.278.336 parámetros entrenables en FP32 con forward en BF16. El uso de la generación se hace con la plantilla de chat del base y `enable_thinking=False`. Las observaciones del robot se presentan como respuestas de herramienta con JSON redondeado y las imágenes de cámara a continuación; las continuaciones aportan un resumen determinista del estado medido, acciones recientes, errores de IK recientes y las cuatro últimas vistas de cámara con su marca de tiempo y calibración.

El entrenamiento se hizo en dos fases sobre el dataset `amphora/dexbench-astra-success` (547 episodios simulados exitosos, 499 de entrenamiento desde 486 estados iniciales y 48 de validación desde 48 estados distintos). La fase SFT usó 1.185 ventanas de entrenamiento y 126 de validación, con máscara de pérdida para comandos rechazados; los objetivos incluyen llamadas aceptadas, observaciones solicitadas por el modelo y mensajes de cierre. Se ejecutó 5 épocas, 370 actualizaciones, learning rate máximo 0,00008 con AdamW, decaimiento coseno hasta el 10 % del pico y 5 % de warmup, lote nominal de 16, sobre 4 GPU H200 SXM. La fase ORPO partió de SFT época 5 con optimizador nuevo: 5 épocas, 220 actualizaciones, learning rate máximo 0,000004, beta 0,025, sobre 3 GPU H200 SXM. Los pares de preferencia fueron 442 pares grabados de comando IK rechazado frente a revisión aceptada desde el mismo estado, más 262 pares sintéticos con violaciones de límites; solo los argumentos objetivo entran en la pérdida. La validación de preferencia separó 39 pares de ajuste y 42 pares de test final por estado inicial.

## Capacidades

- Generación de texto multimodal: recibe texto y vistas de cámara (image-text-to-text) y produce comandos estructurados en JSON.
- Tool calling / function calling sobre dos herramientas concretas de DexBench: `observe` y `execute_goal`.
- Control de robot bimanual simulado con secuencias de hasta 15 movimientos aceptados por ventana, manteniendo la continuidad del estado físico del robot al abrir una nueva ventana.
- Emisión de argumentos de cinemática inversa (IK) con rectificación cuando un comando es rechazado; la fase ORPO prioriza revisions aceptadas frente a comandos IK inválidos.
- Seguimiento de contexto largo en la ventana de entrenamiento: hasta 65.536 tokens por ejemplo, incluyendo resúmenes deterministas del estado, acciones recientes y cuatro vistas de cámara calibradas.
- Razonamiento en modo no-thinking (`enable_thinking=False`), sin cadena de razonamiento explícita; no hay evidencia en la información disponible de que el adaptador haya sido entrenado para modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Control de manipuladores bimanuales en simulación: el adaptador puede cerrar secuencias de hasta 15 movimientos enviando `observe` y `execute_goal` con argumentos IK, usando las cámaras calibradas para decidir la siguiente acción. Es adecuado porque el entrenamiento se hizo directamente sobre episodios Dexter de DexBench con estados continuos entre ventanas.
- Evaluación de políticas robóticas en entornos tipo benchmark: se puede usar como política de referencia frente a la que comparar otras aproximaciones sobre los 15 inicios de DexBench v1 Train, con prompts y semillas fijos para reproducibilidad.
- Generación de trayectorias de agarre con validación de IK: el modelo produce comandos con argumentos IK y la fase ORPO reduce la probabilidad de sugerir comandos que el simulador rechaza por límites cinemáticos o de longitud de texto.
- Investigación en aprendizaje de preferencias para agentes de herramientas: el adaptador sirve como caso de estudio reproducible de ORPO aplicado a pares de aceptación/rechazo con el mismo contexto, evaluando rankings de argumentos antes de pasar al simulador.
- Integración como componente en un pipeline de agentes robóticos con vLLM: el model card documenta una evaluación con vLLM 0.35.0, temperatura 0,7, top-p 0,8 y top-k 20, lo que facilita desplegar el adaptador como endpoint compatible con la API de vLLM para control de robots simulados.
- Prototipado de interfaces de texto a acciones físicas: al consumir JSON del estado del robot y devolver llamadas de herramienta, el adaptador puede integrarse en un sistema que traduzca instrucciones de alto nivel a movimientos concretos validados por un simulador.

## Benchmarks y rendimiento

Resultados declarados por el autor en validación de Preferencias (42 pares de test, 20 estados iniciales) y supervisada (126 ventanas):

| Metrica | SFT epoca 5 | ORPO epoca 5 |
|---|---:|---:|
| Perdida supervisada (126 ventanas) | 0,8011 | 0,8144 |
| Perdida supervisada del modelo inicial | 1,1012 | — |
| Objetivo de preferencia | 0,308151 | 0,255288 |
| Recompensa elegida | -0,006237 | -0,005873 |
| Recompensa rechazada | -0,005765 | -0,006076 |
| Diferencia elegida menos rechazada | -0,000472 | +0,000203 |
| Objetivo aceptado mejor clasificado | 24/42 | 28/42 |
| Pares IK grabados | 8/26 | 12/26 |
| Pares sinteticos de limite | 16/16 | 16/16 |

El autor señala que solo cuatro estados iniciales mejoraron en precisión de preferencia y los otros 16 quedaron empatados, y que ambos checkpoints prefirieron el objetivo rechazado en los siete pares de test donde apareció antes en una llamada rechazada por longitud del texto. La evaluación de simulador se realizó sobre 15 inicios de DexBench v1 Train (uno por tarea), verificados contra 1.563 episodios Astra públicos; los resultados numéricos de esa evaluación no estaban completos en la información proporcionada.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, un modelo base de 9B en BF16 requiere aproximadamente 18 GB de VRAM solo para pesos, a lo que habría que sumar el adaptador (43,3 M de parámetros entrenables), el activo del procesador multimodal y la caché KV hasta 65.536 tokens de contexto, lo que eleva el requisito muy por encima de lo cómodo en GPU consumer.
- GPU recomendadas: el autor entrenó con H200 SXM (4 GPU para SFT, 3 para ORPO). Para inferencia, el model card documenta el uso de vLLM 0.35.0; GPU con 80 GB como A100 o H100 son las más seguras para el contexto de 65k, aunque no hay cifras de latencia publicadas.
- GPU consumer: no hay confirmación en la información disponible de que el adaptador se haya probado en GPU consumer. En una RTX 4090 (24 GB) cabría potencialmente con cuantización, pero el autor no aporta datos al respecto.
- Despliegue: `peft` + `transformers` con `AutoProcessor` y `Qwen3_5ForConditionalGeneration`, `dtype=torch.bfloat16`, `device_map="auto"`; servidores con vLLM 0.35.0 según la evaluación del autor. No se indica soporte con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El author indica únicamente los parámetros de generación usados en la evaluación (temperatura 0,7, top-p 0,8, top-k 20, modo no-thinking) y que semillas coincidentes no garantizan salidas idénticas en peticiones repetidas.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información disponible. Los adaptadores se han entrenado específicamente para DexBench y no se encontraron ejecuciones de otros modelos sobre el mismo benchmark en esta búsqueda. El modelo base directo (Qwen/Qwen3.5-9B sin adaptadores) es la única referencia explícita, con pérdida supervisada de 1,1012 frente a 0,8011 tras SFT.

## Limitaciones y advertencias

- Adaptador especializado: los pesos están entrenados exclusivamente para las herramientas `observe` y `execute_goal` de DexBench; fuera de ese dominio no se reporta rendimiento.
- Licencia no disponible: el repositorio no declara licencia, lo que impide determinar condiciones de uso comercial o redistribución. La licencia del modelo base Qwen/Qwen3.5-9B no se detalla en la información proporcionada.
- Sesgos: no hay información sobre sesgos demográficos o de otro tipo; los datos son episodios simulados de un robot bimanual, lo que traslada el sesgo del simulador y del dataset Astra.
- Alucinación y validez: el autor advierte explícitamente de que que el simulador acepte un comando no establece que el robot haya completado la tarea. Las métricas de preferencia miden únicamente el ranking de alternativas fijas, no la generación de una secuencia completa.
- Preferencia limitada: en el conjunto de test, 16 de 20 estados iniciales empataron y solo 4 mejoraron; los pares con rechazos por longitud de texto preferían aún el objetivo rechazado (7/7), lo que indica un sesgo del adaptador hacia la opción despreciada cuando el rechazo fue por longitud.
- Determinismo: semillas de petición coincidentes no garantizaron salidas idénticas en peticiones repetidas con vLLM, por lo que la reproducibilidad en producción puede verse afectada.
- Idiomas: no se declaran idiomas soportados; las prompts y resúmenes de estado están en inglés.
- Carga de adaptadores: debe cargarse un adaptador cada vez sobre el base original (`sft/epoch-N` o `orpo/epoch-N`); los checkpoints de ORPO continúan los pesos de SFT época 5.
- Tamaño de muestra: el propio autor califica los resultados de preferencia como muestras pequeñas (42 pares de test, 15 inicios de simulador).
- Etiquetas think: el autor impone `enable_thinking=False`, por lo que no se debe esperar razonamiento explícito; no hay evidencia de comportamiento en modo thinking.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/amphora/qwen3.5-9b-dexbench-15m-lora
- Checkpoints SFT: https://huggingface.co/amphora/qwen3.5-9b-dexbench-15m-lora/tree/main/sft/epoch-5
- Checkpoints ORPO: https://huggingface.co/amphora/qwen3.5-9b-dexbench-15m-lora/tree/main/orpo/epoch-5
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset Astra: https://huggingface.co/datasets/amphora/dexbench-astra-success/tree/0ee326dd54baf1adf893236dd4b607268b01bf8f

Los resultados de búsqueda web sobre "Amphora" devuelven entidades no relacionadas (editorial Éditions Amphora, Wikipedia sobre ánforas, lubricantes Amphora), por lo que no se han incluido como enlaces relevantes. No se dispone de enlaces a paper, blog, repositorio de código ni demo en la información proporcionada.
