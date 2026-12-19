# Nanthasit/sakthai-context-0.5b-tools-sft-v8

## Resumen
SakThai Context 0.5B Tools SFT v8 es un adaptador LoRA (QLoRA con r=16 y rsLoRA) entrenado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit dentro del proyecto House of Sak. El objetivo es especializar un modelo de 0,5 mil millones de parámetros en la tarea de tool calling y function calling en inglés, con un enfoque declarado de "zero-leak" en la generación de datos de entrenamiento.

El modelo se distribuye como adaptador PEFT (no como pesos completos), por lo que requiere cargar el modelo base Qwen2.5-0.5B-Instruct y aplicar el adaptador. Se entrenó con SFT sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.4.0), con 10.930 pares de entrenamiento y 494 de evaluación, en una Tesla T4 de Google Colab durante 2 epochs.

Su relevancia radica en que demuestra que un modelo muy pequeño (0,5B) puede alcanzar métricas competitivas de selección de herramientas (84,4% en SakThai Bench v2 y 77,69% en BFCL v3 Non-Live Selection), lo que lo hace apto para despliegues con recursos muy limitados o en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-0.5B-Instruct) con adaptador LoRA/QLoRA (r=16, rsLoRA) |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador añade un conjunto reducido de parámetros entrenables no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no se indica en la model card) |
| Tipos de cuantizacion | no disponible (entrenado en fp16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) + tokenizer y chat template |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros, y se especializa mediante QLoRA con rango 16 y rsLoRA. El entrenamiento se realizó en Google Colab sobre una Tesla T4 en fp16, con batch 2x8, longitud de secuencia 1536, 2 epochs, learning rate 0,0002 y un oversample paralelo x3.

Los datos provienen de Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con 10.930 pares de entrenamiento y 494 de evaluación. El entrenamiento duró 4.248,6 segundos sin eventos NaN, y la mejor precisión de token en evaluación fue del 87,42% (checkpoint-592). No se menciona uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT. La model card declara un enfoque "zero-leak" en la construcción del dataset, orientado a evitar filtración de datos de evaluación en el entrenamiento.

## Capacidades
- Generación de texto conversacional en inglés.
- Tool calling y function calling: selección de herramientas y generación de argumentos, evaluado en SakThai Bench v2 y BFCL v3.
- Soporte para agentes y razonamiento multi-paso orientado a invocación de herramientas.
- Capacidad de manejar herramientas no vistas durante el entrenamiento (held-out tools, n=41, con 78,0% de acierto).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso
- Enrutamiento de herramientas en asistentes ligeros: el modelo selecciona la función adecuada entre un conjunto dado (84,4% de selección en SakThai Bench v2), lo que permite construir agentes de bajo coste en dispositivos con poca VRAM.
- Automatización de llamadas a API en flujos internos: con 77,69% de selección en BFCL v3 Non-Live, es adecuado para prototipos de integración con APIs REST donde el catálogo de funciones es acotado.
- Clasificación y extracción de parámetros en pipelines de datos: el 42,7% de argumentos parciales permite usar el modelo como primer filtro para extraer campos estructurados antes de validación posterior.
- Agentes conversacionales de un solo turno o multi-turno corto: al ser un modelo de 0,5B, puede ejecutarse en CPU o GPU de gama baja para asistentes de soporte con herramientas simples.
- Evaluación y benchmarking de técnicas de SFT: el adaptador y los logs de entrenamiento (train_log.json, v8_t4_fp16_eval.json) sirven como referencia reproducible para estudiar QLoRA en modelos pequeños.
- Despliegue en el borde o en entornos con restricciones de memoria: al requerir cargar el base de 0,5B más el adaptador, cabe en GPUs consumer de gama baja y en inferencia con llama.cpp tras conversión.
- Generación de llamadas a funciones en pruebas unitarias: útil para generar casos de prueba de tool calling en inglés con un modelo pequeño y de licencia permisiva.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 84,4 |
| SakThai Bench v2 | Overall Strict / Args | 32,0 |
| SakThai Bench v2 | Partial Arguments | 42,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 |
| BFCL v3 Non-Live (n=1240) | Non-Live Selection (macro) | 77,69 |
| BFCL v3 Non-Live | Non-Live AST (macro) | 47,56 |
| BFCL v3 | Overall Selection (micro) | 75,24 |
| BFCL v3 | Overall AST (micro) | 50,73 |

Los resultados son declarados por el autor en el model-index y no están verificados (verified: false). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; con el adaptador y overhead de inferencia, se estima un uso de 1,5-2,5 GB en fp16, y menos de 1 GB en cuantización de 4 bits (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una Tesla T4.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también es viable en CPU con llama.cpp.
- Opciones de despliegue: carga con PEFT/transformers sobre el base Qwen2.5-0.5B-Instruct; conversión a GGUF para llama.cpp u Ollama; vLLM y TGI no están confirmados para adaptadores PEFT sin fusión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v8 | 0,5B (base) + adaptador | no disponible | Sí (BFCL v3 77,69 selección) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | Parcial (modelo generalista) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | Parcial (modelo generalista) | Apache 2.0 | Hugging Face |
| Hermes-2-Pro-Mistral-7B | 7B | no disponible en esta ficha | Sí (especializado en function calling) | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoría de tool calling; no se dispone de métricas homogéneas de BFCL para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la model card; al derivar de Qwen2.5-0.5B-Instruct, hereda los sesgos del modelo base y de los datos de entrenamiento.
- Riesgo de alucinación: el rendimiento en argumentos estrictos es bajo (32,0% en SakThai Bench v2 y 47,56% AST en BFCL v3), por lo que las llamadas generadas deben validarse antes de ejecutarse.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada en la ficha del adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen2.5-0.5B-Instruct.
- Caveats para producción: es un adaptador PEFT, no un modelo completo; requiere cargar el base y aplicar el adaptador. Los benchmarks son declarados por el autor y no están verificados. El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.

## Enlaces
- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
