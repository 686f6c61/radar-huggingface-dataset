# Nanthasit/sakthai-context-0.5b-tools-sft-v8

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v8 es un adaptador LoRA de bajo rango (r16, rslora) obtenido mediante QLoRA sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Nanthasit (House of Sak). Su propósito es especializar un modelo de 0,5B parámetros en la selección y generación de llamadas a herramientas (tool calling y function calling) para agentes, manteniendo un entrenamiento "zero-leak" y en inglés exclusivamente.

El modelo se entrena sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0 con 10.930 pares de entrenamiento y 494 de evaluación, en una Tesla T4 de Google Colab (fp16, batch 2x8, secuencia 1536, 2 épocas, LR 0.0002, sobremuestreo paralelo x3). El resultado es un adaptador ligero que se publica junto a su tokenizer, plantilla de chat y registros de entrenamiento, y que reporta métricas de selección de herramientas y de argumentos exactos sobre BFCL v3 y sobre el benchmark propio sakthai-bench-v2.

Su relevancia radica en que demuestra que un modelo de 0,5B puede alcanzar un 84,4 % de selección correcta de herramientas en el benchmark propio y un 77,69 % en selección BFCL v3 Non-Live, lo que lo hace apto para despliegues en el borde (edge) con presupuesto de memoria muy reducido, a costa de una precisión estricta de argumentos aún limitada (32 % en strict / args).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (r16, rslora) |
| Parametros totales | 0,5B (modelo base); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud de entrenamiento: 1536 tokens) |
| Tipos de cuantizacion | No disponible (entrenado en fp16; el adaptador se publica en safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA; requiere cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con inicialización rslora sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. El ajuste se realizó con QLoRA en una Tesla T4 (Google Colab) en precisión fp16, con tamaño de batch 2x8, longitud de secuencia 1536, 2 épocas y tasa de aprendizaje 0.0002, aplicando un sobremuestreo paralelo de factor x3 sobre ejemplos de llamadas paralelas a herramientas.

El entrenamiento empleó 10.930 pares de entrenamiento y 494 pares de evaluación del dataset sakthai-cycle-suite-v1 v1.4.0, con una duración total de 4248,6 segundos y 0 eventos NaN. La mejor precisión de tokens en evaluación fue del 87,42 % en el checkpoint-592. El autor etiqueta el proceso como "zero-leak" y publica el registro de entrenamiento (train_log.json) y la evaluación (v8_t4_fp16_eval.json) junto a los pesos. No se documentan técnicas adicionales como decodificación especulativa, atención lineal ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling y function calling: selección de la herramienta adecuada a partir de un conjunto de definiciones y generación de argumentos.
- Soporte de llamadas paralelas a herramientas (el entrenamiento aplica sobremuestreo x3 sobre este tipo de ejemplos).
- Capacidad de agente en un solo paso: el modelo decide qué función invocar y con qué parámetros; el bucle multi-paso debe orquestarlo el entorno.
- Razonamiento y código heredados del modelo base, aunque no evaluados específicamente en esta ficha.
- Capacidades multilingües: limitadas al inglés según la model card (language: en).
- No se documentan modos de visión, audio ni etiquetas think.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el modelo recibe la lista de funciones disponibles y el mensaje del usuario, y devuelve la llamada seleccionada; su 84,4 % de selección en sakthai-bench-v2 lo hace viable para enrutadores de bajo coste en dispositivos con poca memoria.
- Agentes de automatización de tareas domésticas o de escritorio en el borde: al ocupar aproximadamente 1 GB en su versión fusionada, puede ejecutarse en portátiles o mini-PC para invocar APIs locales (calendario, ficheros, sistema) sin depender de la nube.
- Preprocesado de consultas en pipelines RAG: el adaptador selecciona la función de búsqueda o recuperación adecuada y construye los argumentos de filtro antes de consultar el índice vectorial.
- Clasificación y extracción estructurada de intenciones: dado un catálogo de funciones, el modelo actúa como clasificador de intención con salida JSON de llamada, útil en formularios y chatbots de soporte de primer nivel.
- Evaluación comparativa de adaptadores LoRA: al publicar métricas BFCL v3 y bench-v2 junto con los logs, sirve como referencia reproducible para estudiar el efecto del sobremuestreo paralelo en modelos de 0,5B.
- Prototipado rápido de agentes en entornos con GPU consumer: su reducido tamaño permite iterar sobre plantillas de prompt y definiciones de herramientas en una RTX 4090 o incluso en CPU con cuantización del modelo base.
- Filtro previo en sistemas multi-agente: un modelo de 0,5B decide si la consulta requiere invocar una herramienta o puede responderse directamente, reduciendo llamadas innecesarias a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 84,4 |
| SakThai Bench v2 | Overall Strict / Args | 32,0 |
| SakThai Bench v2 | Partial Arguments | 42,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 |
| BFCL v3 Non-Live (AST + Irrelevance, n=1240) | Non-Live Selection (macro) | 77,69 |
| BFCL v3 Non-Live | Non-Live AST (macro) | 47,56 |
| BFCL v3 | Overall Selection (micro) | 75,24 |
| BFCL v3 | Overall AST (micro) | 50,73 |

Precisión de tokens en evaluación durante el entrenamiento: 87,42 % (checkpoint-592). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el modelo fusionado en fp16 (0,5B parámetros); el adaptador LoRA añade una sobrecarga mínima sobre el modelo base.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entrenó en una Tesla T4.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 4060, RTX 4090 y similares; también en CPU con cuantización del modelo base.
- Opciones de despliegue: el adaptador es compatible con PEFT y, tras fusionarlo con el modelo base, con vLLM, llama.cpp, Ollama y TGI mediante conversión a GGUF. El autor publica una variante fusionada (sakthai-context-0.5b-merged-v8) con pesos completos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v8 (este) | 0,5B | Adaptador LoRA | 47,6 % | 84,4 % | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | No disponible |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 77,3 % | 89,4 % | No disponible |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | Pesos completos | No disponible | No disponible | Apache 2.0 |

La comparativa se limita a la propia familia SakThai y al modelo base, ya que no se dispone de resultados de otros modelos de 0,5B especializados en tool calling en la información proporcionada.

## Limitaciones y advertencias

- Precisión estricta de argumentos baja: 32,0 % en Overall Strict / Args y 47,56 % en BFCL v3 Non-Live AST, lo que implica que las llamadas generadas con frecuencia tienen argumentos incorrectos o incompletos aunque la herramienta seleccionada sea la correcta.
- Idioma: el modelo está entrenado y etiquetado únicamente en inglés; su rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será inferior.
- Es un adaptador LoRA, no un modelo autónomo: requiere descargar y cargar Qwen/Qwen2.5-0.5B-Instruct y aplicar el adaptador con PEFT, o bien usar la variante fusionada.
- Métricas no verificadas: todos los resultados de benchmarks están marcados como "verified: false" en el model-index y provienen del propio autor.
- Riesgo de alucinación: al estar construido sobre un modelo de 0,5B, la generación de texto libre y el razonamiento complejo son limitados; el modelo está orientado a la tarea de tool calling y no debe usarse como asistente general sin validación.
- Sesgos: no se documentan análisis de sesgos en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia que debe respetarse al distribuir derivados.
- Longitud de contexto: no se especifica la ventana máxima del adaptador; el entrenamiento se realizó con secuencias de 1536 tokens, por lo que el rendimiento más allá de esa longitud no está garantizado.
- En producción conviene validar los argumentos generados contra un esquema JSON antes de ejecutar la herramienta, dado el bajo porcentaje de acierto estricto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluación: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Variante fusionada 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo 1.5B de la familia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo 3B flagship: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Perfil del autor: https://huggingface.co/Nanthasit
