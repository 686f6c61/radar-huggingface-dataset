# Nanthasit/sakthai-context-0.5b-tools-sft-v9

## Resumen

SakThai Context 0.5B Tools SFT v9 es un adaptador PEFT (LoRA/QLoRA) entrenado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario Nanthasit. Su objetivo concreto es el ajuste fino para tool calling en ingles, con un enfasis explicito en el modo de fallo de "irrelevancia" del benchmark BFCL: casos en los que existe una funcion candidata en la lista de herramientas pero el asistente debe responder en texto en lugar de invocar una herramienta.

El adaptador se entrena con QLoRA de 4 bits (NF4, rango 16) sobre el dataset propio sakthai-cycle-suite-v1 en su version v1.7.0, en una unica GPU T4 de Kaggle, con 2 epocas, secuencia de 1024 tokens y learning rate 2e-4. El autor declara un entrenamiento de 3 horas y 9 minutos, con una perdida de entrenamiento de 0,727 y una precision de tokens en evaluacion de 0,909, sin NaN ni fugas de datos.

Es relevante porque documenta de forma muy granular una receta reproducible de ajuste fino de bajo coste para un modelo de 0,5B orientado a agentes y function calling, e incluye una pista de datos especifica para reducir falsos positivos en la seleccion de herramientas, un problema comun en pipelines de agentes en produccion. El estado declarado en la model card es "TRAINING" y la evaluacion figura como "pending".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (EN-only) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT (libreria peft); formato de fichero concreto no disponible |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (r16) con cuantizacion QLoRA de 4 bits en formato NF4, aplicado sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento se realizo con las librerias TRL y PEFT, en una sola GPU T4 de Kaggle, en precision fp16, con tamano de batch 1x16 (batch efectivo 16), longitud de secuencia 1024 y 2 epocas a un learning rate de 2e-4.

El dataset es sakthai-cycle-suite-v1 en version v1.7.0 (etiqueta v1.7.0), en ingles y con una politica declarada de "zero-leak". La diferencia principal respecto a la version 1.5b-v5 es la incorporacion de la pista `irrelevance_near_miss` con multiplicador x2: filas en las que una funcion de dominio tentadora esta presente en la lista de herramientas pero el asistente debe responder en texto, diagnosticando el modo de fallo de irrelevancia de BFCL. Tambien incluye `irrelevance_no_tool` con multiplicador x2 (reducido desde x3 para limitar la dilucion) y una pista `parallel-exact` con multiplicador x2 para llamadas paralelas exactas. No se menciona el uso de RLHF ni DPO; el entrenamiento es SFT supervisado.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling / function calling: seleccion de funciones de una lista proporcionada.
- Manejo de irrelevancia: capacidad entrenada para responder en texto cuando ninguna herramienta es aplicable, incluso si hay funciones candidatas parecidas en la lista.
- Llamadas a herramientas en paralelo con coincidencia exacta (pista `parallel-exact`).
- Razonamiento multi-paso limitado por el tamano del modelo base (0,5B).
- Capacidades multilingues: solo ingles segun la model card.
- No se declaran capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Enrutamiento de herramientas en agentes ligeros: el adaptador puede decidir entre invocar una funcion de la lista o responder en texto, util en asistentes de bajo coste donde el modelo de 0,5B se ejecuta en CPU o GPU modesta y solo se delega a un modelo mayor cuando hace falta.
- Filtrado de falsos positivos en function calling: el entrenamiento con `irrelevance_near_miss` esta disenado para reducir invocaciones erroneas cuando existe una funcion de nombre parecido pero la consulta del usuario no requiere accion, escenario frecuente en asistentes de soporte.
- Clasificacion y extraccion estructurada en pipelines de datos: el modelo puede generar llamadas a funciones con argumentos en JSON para normalizar entradas antes de pasarlas a un sistema posterior.
- Prototipado rapido de agentes en entornos con recursos limitados: al ser un adaptador sobre 0,5B, se puede cargar en una T4 o en una GPU de consumo para iterar sobre prompts y esquemas de herramientas sin coste elevado.
- Evaluacion comparativa de recetas de SFT: el repositorio documenta hiperparametros, dataset y metricas, lo que permite reproducir el ciclo de entrenamiento y comparar variantes (v5 frente a v9) en tareas de tool calling.
- Generacion de respuestas de respaldo: cuando el sistema decide que no hay herramienta aplicable, el modelo produce una respuesta textual coherente en lugar de forzar una llamada, mejorando la robustez percibida del asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de entrenamiento y evaluacion:

| Metrica | Valor |
|---|---|
| Train loss | 0,727 |
| Eval token accuracy | 0,909 (v5: 0,8995) |
| NaN durante entrenamiento | 0 |
| Fugas de datos ("leaks") | 0 |
| Tiempo de entrenamiento | 3 h 09 min |
| Epocas | 2 |
| Learning rate | 2e-4 |
| Secuencia | 1024 |
| Batch | 1x16 |
| GPU | Kaggle T4 (unica) |

El autor enlaza un leaderboard propio (SakThai Leaderboard) pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni BFCL en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo de 0,5B, la inferencia en fp16 requiere aproximadamente 1-2 GB de VRAM; en cuantizacion 4-bit puede bajar por debajo de 1 GB. No se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una T4 de Kaggle.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador sobre Qwen2.5-0.5B-Instruct; vLLM y TGI son compatibles con el modelo base, aunque la carga de adaptadores PEFT depende de la version; llama.cpp u Ollama requeririan fusionar el adaptador y convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v9 | 0,5B (base) + adaptador LoRA | 1024 en entrenamiento | SFT para tool calling en ingles | Apache 2.0 | Adaptador PEFT en Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | Contexto nativo de Qwen2.5 | Modelo base instruct generalista | Apache 2.0 | Pesos completos en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | Contexto nativo de Qwen2.5 | Modelo base instruct generalista | Apache 2.0 | Pesos completos en Hugging Face |
| SakThai 1.5B v5 (referenciado por el autor) | 1,5B (base) + adaptador | No disponible | Variante anterior del mismo ciclo de SFT | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita a modelos de la misma familia y al predecesor citado por el autor; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El estado declarado en la model card es "TRAINING" y la evaluacion figura como "pending": el adaptador no debe considerarse una version estable para produccion.
- Solo soporta ingles; cualquier uso en castellano u otros idiomas queda fuera del alcance declarado.
- El modelo base de 0,5B tiene capacidad de razonamiento limitada; el ajuste fino no compensa esa restriccion en tareas complejas.
- Riesgo de alucinacion inherente a modelos pequenos, especialmente en argumentos de llamadas a herramientas y en respuestas de texto libre.
- La ventana de entrenamiento es de 1024 tokens; el comportamiento con prompts mas largos no esta documentado.
- El dataset de entrenamiento es propio y pequeno en alcance (suite de ciclos), por lo que puede sobreajustar a los esquemas de herramientas vistos durante el SFT.
- No se han publicado resultados de benchmarks independientes; las metricas reportadas son internas.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- El numero de descargas y "likes" es 0 en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v9
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Leaderboard del autor: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
