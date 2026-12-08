# chazero/findart-qwen3-14b-sft-e-v1

## Resumen

Findart-qwen3-14b-sft-e-v1 es un adaptador LoRA entrenado mediante QLoRA sobre el modelo base Qwen3-14B en su versión cuantizada a 4 bits de Unsloth. Lo desarrolla el usuario chazero en el contexto del proyecto KANT LLM (cuarta edición, equipo 3), centrado en la construcción de FinDartBench, un conjunto de evaluación de control de calidad (QA) sobre informes corporativos coreanos (공시, divulgaciones financieras). El adaptador se ha afinado exclusivamente mediante supervisión (SFT), sin fases de RLHF ni DPO.

El modelo resuelve una tarea concreta: responder preguntas en coreano sobre documentos de divulgación financiera empresarial, un dominio donde los modelos generalistas suelen fallar por falta de terminología específica y por la estructura particular de los informes regulatorios coreanos. La relevancia actual radica en que es un ejemplo de adaptación eficiente de un modelo grande (14B) a un dominio vertical mediante QLoRA, con un coste de entrenamiento reducido y un artefacto final de apenas 0,3 GB.

El repositorio contiene únicamente el adaptador LoRA y el tokenizador, no los pesos completos ni los datos de entrenamiento. Esto implica que para su uso es necesario descargar el modelo base y aplicar el adaptador mediante PEFT. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (QLoRA) |
| Parámetros totales | 14B (modelo base); adaptador LoRA de rango 16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_length de entrenamiento) |
| Tipos de cuantización | 4-bit NF4 para el base durante entrenamiento; el adaptador se distribuye en safetensors (BF16) |
| Idiomas soportados | Coreano (entrenamiento); el base Qwen3 soporta multilingüe, pero no se detalla |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-14B, un transformer decoder-only de 14 mil millones de parámetros. El entrenamiento emplea QLoRA estándar con rango r=16, lora_alpha=32, sin RS-LoRA, cuantización 4-bit NF4 del base y cómputo en BF16. La pérdida se calcula solo sobre los tokens del asistente (assistant-only loss), lo que evita que el modelo aprenda a reproducir el contexto de entrada.

Los hiperparámetros incluyen learning rate 5e-5 con scheduler cosine, warmup_ratio 0.1, batch size 1 con acumulación de gradientes de 8, max_seq_length 8192, semilla 42 y una época de entrenamiento (checkpoint-70 de una programación de 2 épocas). El dataset consta de 560 ejemplos: 403 de corrección de errores mediante edición mínima (Minimal-Edit) y 157 de auto-destilación (Self-distillation). Se declara un 0% de filtración de documentos de test, calibración y dev.

La decodificación está fijada (lock): prompt P0, thinking desactivado (etiquetas think desactivadas), do_sample=False, temperature=0 y max_new_tokens=1024. Esta configuración determinista es relevante para reproducir los resultados del benchmark FinDartBench.

## Capacidades

- Generación de respuestas en coreano sobre documentos de divulgación financiera empresarial.
- Respuesta a preguntas de control de calidad (QA) sobre informes corporativos.
- Corrección de errores factuales en respuestas financieras (entrenado con ejemplos de Minimal-Edit).
- Razonamiento de dominio financiero limitado al contexto de informes regulatorios coreanos.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso más allá de la generación directa.
- Capacidades multilingües heredadas del base Qwen3, pero no evaluadas ni garantizadas en este adaptador.
- Modo thinking desactivado por configuración de decodificación fija.

## Casos de uso

- Respuesta a preguntas sobre informes de divulgación financiera: el adaptador permite consultar documentos regulatorios coreanos y obtener respuestas concisas, aprovechando el contexto de 8192 tokens para incluir fragmentos relevantes del informe.
- Extracción de datos financieros de informes corporativos: dado un fragmento de un informe (공시), el modelo puede responder sobre cifras, fechas o hechos concretos, útil para herramientas internas de análisis.
- Asistencia a analistas financieros: como capa de QA sobre documentos, ayuda a localizar información específica en informes extensos sin leerlos completos.
- Validación de respuestas en pipelines de datos financieros: al estar entrenado con corrección de errores (Minimal-Edit), puede emplearse para detectar y corregir respuestas erróneas en un sistema de QA existente.
- Evaluación comparativa de modelos en el benchmark FinDartBench: sirve como referencia de un adaptador SFT puro para comparar con enfoques con RLHF o DPO en la misma tarea.
- Prototipado de asistentes financieros en coreano: al ser un adaptador ligero (0,3 GB), se puede integrar rápidamente sobre el base Qwen3-14B para experimentar en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas numéricas de FinDartBench ni de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-14B en 4-bit NF4 requiere aproximadamente 9-10 GB de VRAM solo para los pesos; con contexto de 8192 tokens y overhead de activaciones, se recomienda al menos 16-24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para el base en 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantización 4-bit; en GPUs de 16 GB puede requerir cuantización más agresiva o contextos menores.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `PeftModel.from_pretrained` sobre el base; para serving se puede usar vLLM o TGI tras fusionar el adaptador con el base, o bien llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| findart-qwen3-14b-sft-e-v1 | 14B (base) + LoRA r=16 | 8192 | No publicado | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-14B (base) | 14B | 32768 (según base) | Benchmarks públicos de Qwen3 | Apache 2.0 | Hugging Face |
| Adaptadores SFT similares sobre Qwen3-14B | 14B (base) | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento del adaptador que permitan una comparación cuantitativa con alternativas. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para QA sobre divulgación financiera coreana; su rendimiento fuera de ese dominio no está garantizado y probablemente degrade las capacidades generales del base.
- Riesgo de alucinación en cifras y hechos financieros: al ser un modelo generativo sin verificación factual integrada, puede producir datos incorrectos con apariencia de verosimilitud.
- Sesgos: no se documentan sesgos específicos, pero el dataset de 560 ejemplos es pequeño y puede reflejar sesgos de los documentos y de la auto-destilación.
- Limitación de contexto: el entrenamiento usa 8192 tokens; contextos mayores no están validados aunque el base los soporte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del base Qwen3-14B, cuya licencia debe respetarse por separado.
- El repositorio no incluye datos de entrenamiento ni documentos originales, lo que limita la auditabilidad y la reproducibilidad completa.
- La decodificación está fijada a temperature=0 y thinking desactivado; cambiar estos parámetros puede alterar los resultados respecto a la evaluación declarada.
- El tamaño del dataset (560 ejemplos) es reducido, lo que aumenta el riesgo de sobreajuste y de generalización limitada.

## Enlaces

- Hugging Face: https://huggingface.co/chazero/findart-qwen3-14b-sft-e-v1
- Modelo base: https://huggingface.co/unsloth/Qwen3-14B-unsloth-bnb-4bit
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
