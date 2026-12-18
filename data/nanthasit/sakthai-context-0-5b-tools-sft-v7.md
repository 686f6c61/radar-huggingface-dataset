# Nanthasit/sakthai-context-0.5b-tools-sft-v7

## Resumen

SakThai Context 0.5B Tools SFT v7 es un adaptador LoRA (r16, rslora) entrenado mediante QLoRA sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit dentro del proyecto House of Sak. El modelo está especializado en tool calling y function calling para agentes, con un enfoque declarado de "zero-leak" (sin filtrado de datos de evaluación en el conjunto de entrenamiento) y en inglés exclusivamente.

Con solo 0,5 mil millones de parámetros, el modelo busca ofrecer capacidades de selección de herramientas y generación de argumentos en un tamaño muy reducido, apto para entornos con recursos limitados como GPUs de consumo o instancias gratuitas de Google Colab. Se entrenó sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.4.0) con 8744 pares de entrenamiento y 494 de evaluación, y se evaluó con el benchmark propio Nanthasit/sakthai-bench-v2.

Su relevancia radica en explorar hasta qué punto un modelo de 0,5B puede resolver tareas de tool calling con precisión aceptable en selección de herramientas (84,2%), aunque con una precisión estricta de argumentos notablemente baja (30,7%), lo que lo sitúa como una pieza experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (r16, rslora) |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, pero la model card no lo declara explícitamente) |
| Tipos de cuantizacion | No disponible (entrenado en fp16; el adaptador puede combinarse con cuantizaciones del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un fine-tune QLoRA del Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. El adaptador utiliza LoRA con rango 16 y la variante rslora (Rank-Stabilized LoRA), entrenado con la librería TRL mediante SFT (supervised fine-tuning). El entrenamiento se realizó en Google Colab sobre una Tesla T4 en fp16, con batch 2x8, longitud de secuencia 1536, 3 épocas, learning rate 0,0002 y un sobremuestreo paralelo de x3.

El conjunto de entrenamiento consta de 8744 pares de entrenamiento y 494 de evaluación procedentes de Nanthasit/sakthai-cycle-suite-v1 (v1.4.0). El entrenamiento duró 4478,4 segundos sin eventos NaN, y la mejor precisión de tokens en evaluación fue del 87,34% en el checkpoint-702. La model card menciona un enfoque "zero-leak" para evitar contaminación entre entrenamiento y evaluación, aunque no se detalla la metodología exacta. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling: selección de herramientas y generación de argumentos, evaluado con el benchmark propio SakThai Bench v2.
- Soporte para agentes y razonamiento multi-paso en el contexto de selección de herramientas.
- Capacidad de generalización a herramientas no vistas durante el entrenamiento (held-out tools, n=41, con 82,9% de selección).
- Modelo exclusivamente en inglés; no se declara soporte multilingüe.
- No se declaran capacidades de visión, audio, modo de razonamiento extendido ni decodificación especulativa.

## Casos de uso

- Enrutamiento de herramientas en agentes ligeros: el modelo puede seleccionar qué función invocar ante una consulta del usuario, con un 84,2% de acierto en selección, adecuado para prototipos de asistentes con presupuesto de cómputo mínimo.
- Clasificación de intenciones en pipelines de automatización: dado un conjunto de funciones disponibles, el modelo elige la más relevante; útil en entornos donde no se puede desplegar un modelo de mayor tamaño.
- Experimentación académica en tool calling de bajo coste: sirve como línea base para investigar el comportamiento de modelos de 0,5B en tareas de function calling y comparar técnicas de fine-tuning (LoRA, rslora, QLoRA).
- Evaluación de metodologías "zero-leak": el modelo y su suite de datos permiten reproducir experimentos sobre contaminación de datos en benchmarks de agentes.
- Prototipado en Google Colab o GPUs de consumo: al ser un adaptador sobre un modelo de 0,5B, se puede cargar en una T4 o en una RTX 3060/4090 con cuantización, ideal para demos y pruebas rápidas.
- Generación de argumentos parciales en flujos con validación posterior: aunque la precisión estricta de argumentos es baja (30,7%), el 41,2% de argumentos parciales correctos permite usar el modelo como primer paso en un pipeline con verificación y corrección posterior.
- Filtrado previo en sistemas de recomendación de APIs: el modelo puede preseleccionar herramientas candidatas antes de pasar la decisión a un modelo mayor, reduciendo el coste computacional del sistema completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 84,2% |
| SakThai Bench v2 (multiset-selection-v2) | Overall Strict / Args | 30,7% |
| SakThai Bench v2 (multiset-selection-v2) | Partial Arguments | 41,2% |
| SakThai Bench v2 (multiset-selection-v2) | Held-Out Tools (n=41) | 82,9% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores proceden del benchmark propio del autor y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp16 para el modelo base de 0,5B más el adaptador LoRA; menos de 1 GB con cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una Tesla T4 (16 GB) en Google Colab.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen2.5-0.5B-Instruct y aplicar el adaptador con la librería peft; es compatible con frameworks de inferencia que soporten PEFT (por ejemplo, transformers con peft, vLLM con soporte LoRA). No se declara compatibilidad con llama.cpp u Ollama en la información disponible, aunque sería posible fusionar el adaptador y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v7 | 0,5B (adaptador LoRA) | No disponible | Tool calling en inglés | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32 768 tokens | Instrucciones generales | Apache 2.0 | Hugging Face |
| SakThai Context 0.5B Tools SFT v8 | 0,5B (adaptador LoRA) | No disponible | Tool calling en inglés (versión posterior) | Apache 2.0 | Hugging Face |
| SakThai Context 0.5B Merged v8 | 0,5B (fusionado) | No disponible | Tool calling en inglés (versión posterior, pesos fusionados) | Apache 2.0 | Hugging Face |

La model card indica que v8 es la versión más reciente de la familia y remite a un leaderboard propio para la comparación completa. No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión estricta de argumentos muy baja (30,7%): el modelo selecciona bien la herramienta pero falla con frecuencia en los argumentos exactos, lo que limita su uso directo en producción sin validación posterior.
- Solo inglés: no se declara soporte para otros idiomas, incluido el español.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen2.5-0.5B-Instruct, hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinación: no evaluado en la información disponible; en modelos de 0,5B el riesgo es elevado en tareas complejas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen2.5-0.5B-Instruct, cuya licencia también es Apache 2.0.
- Los benchmarks son propios del autor y no están verificados de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El repositorio aparece con tamaño 0.0 GB, lo que puede indicar que los pesos del adaptador no están subidos o que el tamaño es inferior a la precisión de medida de la plataforma.
- Al ser un adaptador PEFT, requiere el modelo base para funcionar; no es un modelo autónomo listo para desplegar sin pasos adicionales de fusión o carga.
- No se declara compatibilidad con formatos GGUF ni con herramientas de inferencia populares como llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v7
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Versión v8 (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Versión v8 (fusionada): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
