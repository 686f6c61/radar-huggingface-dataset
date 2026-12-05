# 0xemkey/qwen3-1.7b-evr-qlora

## Resumen

Qwen3-1.7B-EVR es un adaptador PEFT LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario 0xemkey. No se distribuyen pesos completos: el repositorio contiene unicamente los pesos del adaptador (0,1 GB), por lo que para su uso es imprescindible descargar el modelo base Qwen3-1.7B. El objetivo del adaptador es la generacion de codigo orientado a robotica (pipeline "robotics" en Hugging Face), bajo un paradigma que el autor denomina Execution-Verified Robotics (EVR-Code v1).

La relevancia de esta ficha es doble. Por un lado, documenta un caso de ajuste fino supervisado (SFT) sobre un modelo compacto de 1.700 millones de parametros con un presupuesto de hardware muy reducido (una sola GPU Tesla T4 de 16 GB, unos 26 minutos de entrenamiento). Por otro, el autor publica de forma transparente resultados negativos: el adaptador mejora la diversidad de muestreo (Pass@10 +8,34 pp) pero degrada la precision determinista (Pass@1 greedy -4,17 pp) y el rendimiento en HumanEval (-8,5 pp). Es, por tanto, un artefacto de investigacion util para estudiar el comportamiento dependiente de capacidad del SFT en modelos pequenos, mas que un modelo listo para produccion.

El modelo hereda la arquitectura y la ventana de contexto del Qwen3-1.7B original, si bien el entrenamiento del adaptador se realizo con una longitud maxima de secuencia de 1536 tokens. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-1.7B); QLoRA 4-bit NF4 en entrenamiento |
| Parametros totales | No disponible para el adaptador (r=16, alpha=32 sobre 7 proyecciones lineales); el modelo base tiene 1.700 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1536 tokens en entrenamiento (max_len); contexto nativo del base Qwen3-1.7B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4; el adaptador se aplica sobre el base en float16 (ejemplo de la model card); cuantizaciones GGUF del adaptador no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA de 4 bits en formato NF4 con rango r=16, alpha=32 y dropout de 0,05, aplicado a las 7 proyecciones lineales del transformer base. La perdida se enmascara para calcularse unicamente sobre los tokens del asistente (assistant-only masked loss). El entrenamiento se ejecuto durante 2 epocas con max_len=1536, con una evolucion de val_loss de 1,7113 a 0,3870. Todo el proceso cupo en una unica NVIDIA Tesla T4 de 16 GB, con un pico de VRAM de 5.677 MB y un tiempo total de 1.583,8 segundos (aproximadamente 26 minutos).

No se detalla en la informacion disponible el volumen ni la composicion exacta del dataset de entrenamiento, mas alla de su orientacion a codigo de robotica y al paradigma "execution-verified" (presumiblemente generacion de codigo validado mediante ejecucion). Tampoco se documenta el uso de RLHF o DPO; el procedimiento descrito es SFT con QLoRA. La innovacion principal del artefacto no es arquitectonica sino metodologica: la publicacion conjunta de metricas positivas y negativas (ganancia en Pass@10 frente a regresion en Pass@1 y HumanEval) para caracterizar el efecto del SFT en modelos de baja capacidad.

## Capacidades

- Generacion de codigo orientado a robotica (control de robot, tareas del benchmark ART v1).
- Generacion de codigo general, heredada del modelo base Qwen3-1.7B, con regresion medida en HumanEval.
- Razonamiento y generacion de texto del modelo base (Qwen3-1.7B), no reevaluados de forma especifica en la model card.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados).
- Modo thinking: no documentado para este adaptador (depende del comportamiento del base Qwen3-1.7B, no verificado aqui).

## Casos de uso

- Investigacion sobre SFT en modelos compactos: el adaptador sirve como caso reproducible para estudiar como el ajuste fino supervisado con QLoRA afecta a la precision determinista frente a la diversidad de muestreo en modelos de 1,7B, gracias a las metricas Pass@1, Pass@5 y Pass@10 publicadas.
- Generacion de codigo de robotica con muestreo multiple: en escenarios donde se pueden generar varias candidatas y validarlas por ejecucion, el incremento de Pass@10 (+8,34 pp) permite cubrir mas casos del benchmark ART v1 que el modelo base.
- Prototipado de bajo coste en GPU consumer o T4: el adaptador se entrena y ejecuta en una T4 de 16 GB (pico de 5.677 MB en entrenamiento), lo que lo hace adecuado para experimentacion academica con recursos limitados.
- Benchmarking de tecnicas QLoRA: util como referencia para comparar configuraciones de rango, alpha y dropout en tareas de codigo verificado por ejecucion.
- Evaluacion de regresiones en dominios especificos: permite medir el coste en HumanEval (-8,5 pp) de especializar un modelo pequeno en robotica, informando decisiones de despliegue.
- Base para iteraciones posteriores: al ser un adaptador PEFT ligero (0,1 GB), se puede combinar o sustituir rapidamente en pipelines de experimentacion sin recargar pesos completos.

## Benchmarks y rendimiento

Resultados verificados por el autor (Protocolo B, seed=42):

| Metrica | Qwen3-1.7B base | Qwen3-1.7B-EVR | Delta |
|---|---:|---:|---:|
| ART v1 Greedy Pass@1 | 12,5% (3/24) | 8,33% (2/24) | -4,17 pp |
| ART v1 Sampled Pass@1 | 16,25% | 10,00% | -6,25 pp |
| ART v1 Pass@5 | 20,49% | 19,91% | -0,58 pp |
| ART v1 Pass@10 | 20,83% (5/24) | 29,17% (7/24) | +8,34 pp |
| ART v1 Syntax Validity | 95,83% | 95,83% | 0,0 pp |
| Latencia media (T4) | 13,85 s | 11,43 s | -17,5% |
| HumanEval Pass@1 | 65,2% | 56,7% | -8,5 pp |
| EvalPlus (HumanEval+) Pass@1 | 60,4% | 52,4% | -8,0 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es minimo (0,1 GB); el modelo base Qwen3-1.7B en float16 requiere aproximadamente 3,4 GB de pesos, mas overhead de activaciones y KV cache. En cuantizacion de 4 bits el base baja a alrededor de 1 GB de pesos.
- GPU recomendadas: NVIDIA Tesla T4 (16 GB) es suficiente y fue la usada en entrenamiento; tambien valen RTX 3060/4060 (8-12 GB) o superiores para inferencia.
- Cabe en GPU consumer: si; el base de 1,7B en float16 o 4 bits cabe en GPUs con 6-8 GB o mas.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card); vLLM, llama.cpp, Ollama o TGI requeririan fusionar el adaptador con el base o convertir a GGUF, lo que no esta documentado en la informacion disponible.
- Latencia y throughput: latencia media de 11,43 s por generacion en T4 segun el autor (frente a 13,85 s del base); no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3-1.7B-EVR (este) | 1,7B (adaptador LoRA) | 1536 en entrenamiento | 56,7% | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-1.7B (base) | 1,7B | No disponible | 65,2% | Apache 2.0 | Hugging Face |
| Alternativas de ~1,7B para codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de otros adaptadores o modelos comparables de la misma categoria para completar la comparativa.

## Limitaciones y advertencias

- Regresion en precision determinista: el Pass@1 greedy cae 4,17 pp y HumanEval 8,5 pp respecto al base; no es recomendable para generacion de codigo de un solo tiro en produccion.
- Requiere el modelo base: el repositorio no redistribuye los pesos de Qwen3-1.7B; hay que descargarlo por separado.
- Contexto de entrenamiento limitado a 1536 tokens; secuencias mas largas no estan validadas.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez.
- Riesgo de alucinacion inherente al modelo base de 1,7B, no mitigado de forma especifica.
- Orientado a investigacion: cero descargas y cero likes en el momento de la ficha; sin validacion externa de los resultados.
- Uso comercial permitido por licencia Apache 2.0, pero sin garantias de rendimiento en dominios distintos a los evaluados (ART v1, HumanEval).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/0xemkey/qwen3-1.7b-evr-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper, blog o repositorio del benchmark ART v1: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
