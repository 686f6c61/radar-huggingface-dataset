# abubakar56/formulalm-qwen3-1.7b-lora

## Resumen

FormulaLM Qwen3-1.7B LoRA es un adaptador de ajuste fino (LoRA/QLoRA) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por Abu Bakar (abubakar56) en el contexto del hackathon qwen-local-hackathon-2026. Su proposito es especializar un modelo pequeno en la generacion de formulas de Excel a partir de peticiones en lenguaje natural, una tarea concreta de productividad ofimatica donde los modelos generalistas rinden de forma irregular.

El adaptador publicado con el identificador `formulalm-qwen3-1.7b-lora` corresponde a la version `v1-frozen` (checkpoint-200, val loss 0.004240), conservada como linea base reproducible. El autor recomienda para despliegue las versiones posteriores `v3-ship` (adaptador LoRA y GGUF Q5_K_M), disponibles en repositorios separados. El modelo base Qwen3-1.7B es un transformer denso de 1.700 millones de parametros con licencia Apache-2.0, lo que permite uso comercial.

La relevancia de este adaptador reside en su tamano reducido (repo de 0,1 GB), su entrenamiento verificado por ejecucion sobre 8.000 ejemplos sinteticos y su capacidad de ejecutarse en hardware modesto, incluida CPU mediante cuantizacion GGUF. Esta disenado exclusivamente para el dialecto de Excel y no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA sobre capas lineales |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con max_seq_length=512) |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; GGUF Q5_K_M (1,20 GB) en la version v3-ship; fp16 en la version v1 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B); codigo y datos sinteticos bajo MIT |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en el repositorio v3 |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso de tipo decoder-only. El ajuste se realizo con QLoRA en 4 bits sobre las 7 capas lineales del modelo, con r=16, lora_alpha=32, lora_dropout=0.0 y max_seq_length=512. El entrenamiento uso `train_on_responses_only` con `enable_thinking=False`, es decir, sin modo de razonamiento extendido. Se ejecutaron 2 epocas (1.000 pasos) con batch efectivo de 16 (4 x 4), learning rate 2e-4 con scheduler coseno, warmup_ratio 0.05, weight_decay 0.01, optimizador adamw_8bit, eval_steps=100 y semilla 42, seleccionando el mejor checkpoint por validacion (checkpoint-200, val_loss 0.004240).

Los datos de entrenamiento consisten en 8.000 ejemplos sinteticos verificados por ejecucion (train.jsonl, 0 descartados) distribuidos en 20 hojas de calculo, 60 plantillas y 36 funciones de Excel, sin datos personales ni aumento por parafraseo generado por modelo. El conjunto de validacion tiene 500 ejemplos y los conjuntos de prueba realistas son `test_real` (80 peticiones) y `test_real_v2` (50 peticiones), ambos redactados con asistencia de IA y revisados por el autor, por lo que no son plenamente independientes. El entrenamiento se ejecuto en una Tesla T4 gratuita de Google Colab (14,56 GB de VRAM) en 34,6 minutos, con un pico de 1,65 GB de VRAM.

## Capacidades

- Generacion de formulas de Excel a partir de descripciones en lenguaje natural, con un alcance de aproximadamente 35 de las 36 funciones contempladas (se excluyen funciones volatiles).
- Generacion de texto conversacional orientada a la tarea de formulas, con formato de respuesta controlado mediante `train_on_responses_only`.
- Ejecucion local en hardware modesto, incluida CPU gracias a la cuantizacion GGUF Q5_K_M de 1,20 GB.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento desactiva el modo de razonamiento (`enable_thinking=False`).
- Capacidades multilingues: limitadas al ingles (language: en).
- Capacidad especial: especializacion vertical en el dialecto de Excel, con rangos de una sola hoja acotados al rango 2..N.

## Casos de uso

- Asistencia en hojas de calculo para usuarios finales: el modelo traduce peticiones como "suma las ventas de enero si superan 1.000" en formulas de Excel, adecuado por su entrenamiento especifico sobre 36 funciones y su bajo coste de inferencia en local.
- Generacion de formulas en herramientas ofimaticas integradas: al ser un adaptador de 1,7B ejecutable en CPU con GGUF, puede embeberse en plugins de escritorio o suites ofimaticas sin depender de la nube.
- Automatizacion de plantillas financieras y de reporting: genera formulas reproducibles para hojas de calculo estandarizadas, con la ventaja de que el entrenamiento se realizo sobre datos sinteticos verificados por ejecucion.
- Soporte a analistas de datos no tecnicos: permite a usuarios sin conocimiento de funciones de Excel obtener formulas correctas en ingles a partir de descripciones en lenguaje natural.
- Evaluacion y linea base de investigacion: el adaptador `v1-frozen` sirve como referencia reproducible (val loss 0.004240) para comparar futuras versiones v2 y v3 en tareas de generacion de formulas.
- Despliegue en entornos con recursos limitados: con un pico de 1,65 GB de VRAM durante el entrenamiento y un GGUF de 1,20 GB, es viable en portatiles y estaciones de trabajo sin GPU dedicada.
- Prototipado rapido de asistentes de productividad: la licencia Apache-2.0 permite integrar el adaptador en productos comerciales de asistencia ofimatica.

## Benchmarks y rendimiento

Resultados medidos del adaptador `v1-frozen` en fp16 sobre Qwen3-1.7B (revision 70d244cc), comparados con el modelo base en zero-shot y five-shot:

| Split | N | Base 0-shot | Base 5-shot | Fine-tuned v1 | IC 95% Wilson (v1) |
|---|---:|---:|---:|---:|---|
| val | 500 | no disponible | no disponible | 99,6% (498/500) | [98,6%, 99,9%] |
| test_real_v2 (held-out nuevo) | 50 | 46,0% | 58,0% | 88,0% (44/50) | [76,2%, 94,4%] |
| test_real (realista original) | 80 | 50,0% | 51,2% | 91,2% (73/80) | [83,0%, 95,7%] |
| test_synthetic (sintetico original) | 500 | 44,6% | 60,2% | 97,6% (488/500) | [95,9%, 98,6%] |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,4 GB para el modelo base de 1,7B, mas el adaptador LoRA (despreciable en comparacion).
- VRAM estimada con cuantizacion GGUF Q5_K_M: alrededor de 1,5-2 GB, dado que el archivo pesa 1,20 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien A100, H100 o T4 para despliegues por lotes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 4 GB o mas; tambien en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF para la version cuantizada; vLLM y TGI con el adaptador PEFT en fp16; transformers + peft para integracion directa.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento consumio 34,6 minutos en una T4 con pico de 1,65 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FormulaLM Qwen3-1.7B LoRA (v1-frozen) | 1,7B + LoRA | no disponible | 88,0% en test_real_v2; 91,2% en test_real | Apache-2.0 | Hugging Face, ModelScope, GGUF |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | 46,0% zero-shot; 58,0% five-shot en test_real_v2 | Apache-2.0 | Hugging Face |
| FormulaLM v3-ship (misma familia) | 1,7B + LoRA | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, ModelScope, GGUF Q5_K_M |

No se dispone de datos de otros modelos especializados en generacion de formulas de Excel en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Solo cubre el dialecto de Excel: aproximadamente 35 de las 36 funciones en alcance, con exclusion de funciones volatiles; no genera formulas de Google Sheets, LibreOffice ni otros dialectos.
- Entrenado exclusivamente con datos sinteticos, lo que puede limitar la generalizacion a peticiones reales fuera de las plantillas y patrones de fraseo contemplados.
- Rangos acotados a una sola hoja y al intervalo 2..N, lo que restringe casos con referencias entre hojas o rangos abiertos.
- El conjunto de prueba fresco es pequeno (N=50) y fue redactado con asistencia de IA con acceso al repositorio y al analisis de errores de v1, por lo que no es plenamente independiente; los intervalos de confianza al 95% tienen una amplitud de unos 17-20 puntos porcentuales (aproximadamente mas o menos 9 pp).
- Idioma limitado al ingles: las peticiones en castellano no estan cubiertas por el entrenamiento.
- Riesgo de alucinacion en formulas fuera del conjunto de funciones o con sintaxis no vista durante el entrenamiento.
- El adaptador publicado es una version congelada de respaldo (`v1-frozen`); el autor recomienda usar `v3-ship` para despliegue, por lo que el rendimiento de produccion puede diferir del reportado aqui.
- Licencia Apache-2.0 permite uso comercial, pero el codigo y los datos sinteticos estan bajo MIT; conviene verificar la atribucion a Qwen y a los colaboradores indicados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora
- Adaptador v3-ship: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora-v3
- Version GGUF v3-ship: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-gguf
- Adaptador v2-ship: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora-v2
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo fuente (GitHub): https://github.com/abubakarp789/FormulaLM
- Repositorio de utilidades de ajuste fino: https://github.com/junaiddshaukat/finetune-anywhere
- ModelScope (GGUF): https://www.modelscope.ai/models/abubakar56/formulalm-qwen3-1.7b-gguf
- ModelScope (LoRA v3): https://www.modelscope.ai/models/abubakar56/formulalm-qwen3-1.7b-lora-v3
