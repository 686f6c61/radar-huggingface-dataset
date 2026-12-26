# BuboAI/minicpm5-2b-lora-sk-v3

## Resumen

`BuboAI/minicpm5-2b-lora-sk-v3` es un adaptador LoRA de precisión FP16 pensado para ser intercambiable en tiempo de ejecución sobre el modelo base `openbmb/MiniCPM5-2B`. Lo publica el usuario BuboAI y está orientado a despliegues en Apple Silicon, con soporte declarado para MLX (`mlx-swift-lm`), CoreML con ejecución en Neural Engine y `peft` en Hugging Face. El adaptador tiene rango `r=32`, `scale=1.0000` y `use_rslora=False`, con un total de 588 tensores distribuidos en 42 capas y un peso en disco de 100,5 MB.

El ajuste se realizó según el autor sobre el modelo intermedio `BuboAI/bubo-vlm-sft-v3` y menciona como objetivos el tool calling con JSON Schema de OpenAI, integración con Home Assistant (`hyb5`), citas de RAG mediante `# KNOWLEDGE`, concisión en modo voz y fluidez nativa en SK (eslovaco) e inglés (EN). El repositorio ocupa 0,3 GB y se publica con licencia Apache 2.0.

Su relevancia es limitada y muy específica: no es un modelo completo, sino un delta de pesos que requiere el modelo base para funcionar, y su interés principal reside en la portabilidad entre runtimes de inferencia en hardware Apple y en el esquema unificado de empaquetado (adaptador raíz, `lora_adapter/` para PEFT y paquete para CoreML ANE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (base `openbmb/MiniCPM5-2B`); `r=32`, `scale=1.0000`, `use_rslora=False`, 42 capas |
| Parametros totales | No disponible como cifra de parametros; orientativo: el adaptador LoRA ocupa 100,5 MB en FP16 (588 tensores). El modelo base 2B no se detalla en la informacion proporcionada |
| Parametros activos | No disponible (el modelo base no es MoE según la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en FP16. No se documentan variantes cuantizadas |
| Idiomas soportados | Ingles (EN) y eslovaco (SK) segun el autor; campos de idioma en Hugging Face no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adaptador LoRA); empaquetado compatible con MLX (`adapters.safetensors` + `adapter_config.json`), PEFT (`lora_adapter/`) y CoreML ANE (`lora_pack`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) de rango 32 con escala 1,0 y sin aplicación de LoRA+ (`use_rslora=False`), embebido en 42 capas del modelo base `openbmb/MiniCPM5-2B`. El adaptador se entrenó, según la model card, partiendo del checkpoint intermedio `BuboAI/bubo-vlm-sft-v3`, lo que indica un pipeline de post-entrenamiento por etapas en el que este LoRA pertenece a una fase posterior de especialización funcional.

Los datos de optimización y selección de checkpoint son escasos en la información proporcionada: se reporta una *eval loss* mínima de 1,3945 en el paso 540 y un chequeo posterior al entrenamiento con 6 de 7 sondas superadas. No se indican el número total de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni técnicas de optimización específicas. La especialización declarada se centra en cuatro ejes: invocación de herramientas con JSON Schema de OpenAI, control de domótica Home Assistant mediante la interfaz denominada `hyb5`, generación de citas de RAG con el marcador `# KNOWLEDGE`, y brevedad en respuestas de modo voz.

## Capacidades

- Generación de texto en inglés y eslovaco (SK/EN) sobre el modelo base MiniCPM5-2B.
- Tool calling y function calling con salida ajustada al formato JSON Schema de OpenAI.
- Integración de citas de recuperación aumentada (RAG) mediante el marcador `# KNOWLEDGE` en la respuesta.
- Control de Home Assistant a través del esquema específico `hyb5` denominado en la model card.
- Modo voz con restricciones de concisión (respuestas breves).
- Capacidades heredadas del modelo base `openbmb/MiniCPM5-2B`, no enumeradas en la información disponible.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni agentes multi-paso más allá de lo indicado.

## Casos de uso

- Asistente de voz en dispositivos Apple: el adaptador está entrenado explícitamente para respuestas breves en modo voz, lo que reduce la longitud de la salida y la latencia percibida en interacción hablada.
- Automatización de hogar con Home Assistant: el ajuste sobre el esquema `hyb5` permite traducir intenciones en lenguaje natural a llamadas de servicio y entidades de Home Assistant sin un mapeo manual extenso.
- Asistente con grounding documental: el formato de citas `# KNOWLEDGE` facilita que el modelo marque las respuestas con referencias a los fragmentos recuperados, útil en consultas de soporte en las que se requiere trazabilidad.
- Aplicaciones de escritorio o móviles nativas en Apple Silicon: el soporte de `mlx-swift-lm` mediante `LoRAContainer` permite cargar el adaptador en Swift sin servidor externo, con inferencia local.
- Procesamiento en Neural Engine: el paquete `lora_pack` para `BuboCoreMLRunner` posibilita ejecución en CoreML aprovechando el ANE, pensado para escenarios de batería reducida.
- Gestión de llamadas a herramientas en agentes ligeros: el formato JSON Schema estándar permite conectar el modelo a APIs internas con validación estricta de parámetros.
- Interoperabilidad con ecosistema PEFT: la carpeta `lora_adapter/` permite cargar el adaptador con `peft` sobre el modelo base para evaluación o mezcla con otros LoRA en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de evaluación reportados son la *eval loss* de 1,3945 en el paso 540 y un chequeo de humo con 6/7 sondas superadas, sin especificación de la métrica ni del conjunto de evaluación. No se dispone de resultados de MMLU, HumanEval, GSM8K ni de comparativas cuantitativas frente a otros adaptadores.

## Requisitos de hardware

- VRAM/unificada mínima: no disponible como cifra oficial; depende del modelo base `openbmb/MiniCPM5-2B` más el adaptador de 100,5 MB en FP16. Un modelo de 2B en FP16 requiere aproximadamente 4 GB de memoria, valor orientativo no confirmado por el autor.
- GPU recomendadas: no se especifican. La orientación declarada son chips Apple Silicon (MLX y CoreML ANE) más CPU/GPU compatibles con PEFT.
- Cabe en GPU de consumo: no disponible como dato explícito; por el tamaño del modelo base es previsible que pueda ejecutarse en GPU de consumo con la cuantización adecuada, pero no se confirma en la información.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (CoreML ANE), Hugging Face `peft` (`lora_adapter/`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información proporcionada modelos comparables con adaptadores LoRA en el mismo esquema de empaquetado unificado (MLX + CoreML ANE + PEFT). Como referencia del modelo base:

| Modelo | Tipo | Licencia | Formato | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| BuboAI/minicpm5-2b-lora-sk-v3 | Adaptador LoRA (r=32) sobre MiniCPM5-2B | Apache 2.0 | safetensors | Hugging Face (0 descargas, 0 likes) | Enfocado a tool calling JSON, Home Assistant `hyb5`, RAG `# KNOWLEDGE`, modo voz y SK/EN; 100,5 MB |
| openbmb/MiniCPM5-2B | Modelo base | No disponible en la información proporcionada | No disponible | Hugging Face | Requerido para cargar el adaptador; arquitectura y specs no incluidas en esta búsqueda |
| BuboAI/bubo-vlm-sft-v3 | Checkpoint intermedio SFT | No disponible | No disponible | Hugging Face | Checkpoint de partida declarado para el entrenamiento del adaptador |

La comparativa cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Es un adaptador LoRA: no es un modelo autónomo y no puede usarse sin cargar `openbmb/MiniCPM5-2B` (o el checkpoint intermedio `BuboAI/bubo-vlm-sft-v3`).
- Metadatos incompletos: la ficha de Hugging Face no declara idiomas (`language` vacío), pipeline ni tamaños de contexto; los idiomas EN/SK proceden únicamente de la model card.
- Evaluación muy limitada: 6/7 sondas de humo y una eval loss de 1,3945 no permiten inferir rendimiento general fuera de las tareas de ajuste.
- Especialización estrecha: el ajuste está orientado a formatos concretos (JSON Schema de OpenAI, `hyb5`, `# KNOWLEDGE`); fuera de esos esquemas puede degradar frente al modelo base.
- Sin evidencia de publicación ni descargas (0 descargas, 0 likes, creado el 23 de diciembre de 2026): no hay validación externa de la comunidad.
- Riesgo de alucinación: no se documentan sesgos, filtros ni pruebas de toxicidad del adaptador.
- Licencia Apache 2.0 sobre el adaptador, pero el uso comercial en producción puede depender de la licencia y de los pesos del modelo base, que no se han podido verificar en la información disponible.
- No se especifican versiones mínimas de los runtimes (`mlx-swift-lm`, `BuboCoreMLRunner`, `peft`) ni requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/minicpm5-2b-lora-sk-v3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Checkpoint de partida del ajuste: https://huggingface.co/BuboAI/bubo-vlm-sft-v3
