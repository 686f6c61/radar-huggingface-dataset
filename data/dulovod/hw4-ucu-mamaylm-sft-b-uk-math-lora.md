# DuloVod/hw4-ucu-mamaylm-sft-b-uk-math-lora

## Resumen

MamayLM-SFT-B es un adaptador LoRA entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros derivado de la familia Gemma 3. Lo desarrolla el usuario DuloVod en el marco del curso UCU AI 2026, en el ejercicio "Ukrainian School Math with Small LLMs". El adaptador esta especializado en resolver problemas de matematicas escolares ucranianas de quinto grado mediante una estrategia de program-of-thought: el modelo no devuelve la respuesta directamente, sino un programa corto en Python que, al ejecutarse, produce la variable `answer` con la prediccion.

La relevancia de esta ficha es acotada: se trata de un artefacto academico, no de un modelo de proposito general. El interes tecnico reside en su metodologia: destilacion desde un profesor mayor (Qwen3-4B-Instruct-2507) con rejection sampling, generacion de datos sinteticos mediante plantillas con 29 habilidades y respuestas exactas en `Fraction`/`Decimal`, y entrenamiento eficiente con Unsloth en una unica GPU Tesla T4 en fp16.

El adaptador reporta una precision de validacion del 98,69% sobre una particion estratificada fija del 20% de train.csv (306 problemas), tanto con decodificacion greedy como con self-consistency de 9 votos. No se han publicado resultados sobre el conjunto de test oficial en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3, no especificada en la model card) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite las cuantizaciones habituales de Gemma 3 |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4B parametros de la familia Gemma 3 ajustado para ucraniano. El entrenamiento LoRA utiliza r=16, alpha=16, aplicado a todas las capas lineales del modelo de lenguaje, con learning rate 2e-4, scheduler coseno, 2 epocas, batch de 16 y precision fp16 sobre una Tesla T4. La perdida se calcula unicamente sobre las respuestas (loss on responses only), lo que concentra el ajuste en la generacion del bloque de codigo.

Los datos de entrenamiento son 5.256 problemas con soluciones en Python escritas por el profesor Qwen/Qwen3-4B-Instruct-2507, filtradas por rejection sampling: solo se conservan aquellas cuya ejecucion produce el resultado de referencia. A ello se anaden problemas sinteticos generados por un generador de plantillas propio con 29 habilidades, respuestas exactas en `Fraction`/`Decimal` y concordancia nominal en ucraniano; se eliminaron los problemas sinteticos que coincidian con enunciados de validacion o test. La innovacion principal es la estrategia program-of-thought: el modelo aprende a emitir un programa ejecutable en lugar de la respuesta numerica directa.

## Capacidades

- Resolucion de problemas de matematicas escolares ucranianas de quinto grado mediante generacion de codigo Python.
- Estrategia program-of-thought: emite un bloque ```python``` que, al ejecutarse, define la variable `answer`.
- Aritmetica exacta con `Fraction` y `Decimal` en las soluciones generadas.
- Generacion de texto en ucraniano, heredada del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: limitado al patron de un unico programa por problema.
- Capacidades multilingues: solo ucraniano declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Evaluacion academica de tecnicas de destilacion: permite reproducir el pipeline de rejection sampling con Qwen3-4B-Instruct-2507 como profesor y medir su efecto en un modelo de 4B.
- Generacion de tutoria matematica en ucraniano: el modelo puede producir explicaciones paso a paso en forma de codigo ejecutable para problemas de quinto grado, util en plataformas educativas locales.
- Banco de pruebas de program-of-thought: sirve para comparar la estrategia PoT frente a la respuesta directa en tareas aritmeticas con numeros racionales y decimales.
- Generacion de datos sinteticos: el generador de plantillas con 29 habilidades documentado puede reutilizarse para crear corpus de matematicas en ucraniano con respuestas exactas.
- Fine-tuning eficiente en hardware modesto: el entrenamiento en una T4 con Unsloth sirve como referencia para experimentos con recursos limitados.
- Verificacion automatica de soluciones: al devolver codigo ejecutable, permite validar la respuesta mediante ejecucion en sandbox, reduciendo el riesgo de alucinacion numerica.
- Prototipado de asistentes educativos en ucraniano: integrable como componente de resolucion de problemas dentro de un pipeline mayor.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Validacion (20% estratificado de train.csv, 306 problemas) | Precision greedy | 98,69% |
| Validacion (20% estratificado de train.csv, 306 problemas) | Precision self-consistency (9 votos) | 98,69% |
| Conjunto de test oficial | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA requiere cargar el modelo base de 4B; en fp16 son aproximadamente 8 GB, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion, no confirmada en la model card).
- GPU recomendadas: Tesla T4 (usada en el entrenamiento), A100, H100 para inferencia a mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti) y en 4 bits en tarjetas de 4-6 GB.
- Opciones de despliegue: PEFT con Transformers, Unsloth, llama.cpp y Ollama para versiones GGUF del modelo base fusionado; vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-SFT-B (este) | 4B (base) + LoRA | no disponible | Program-of-thought en ucraniano | gemma | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Modelo base instruct en ucraniano | gemma | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | Profesor usado para destilacion | no disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en matematicas escolares ucranianas de quinto grado; su rendimiento fuera de ese dominio no esta evaluado.
- Solo declara soporte de ucraniano; el uso en castellano u otros idiomas no esta validado.
- La precision del 98,69% corresponde a una particion de validacion derivada de train.csv, no al conjunto de test oficial; puede existir sobreajuste a la distribucion de entrenamiento.
- Riesgo de alucinacion en la generacion de codigo: un programa sintacticamente valido puede producir un resultado incorrecto si no se ejecuta y verifica en sandbox.
- Requiere ejecutar el codigo generado, lo que implica riesgos de seguridad si no se aisla el entorno de ejecucion.
- La licencia gemma impone las Gemma Terms of Use; el uso comercial esta sujeto a sus restricciones y obligaciones de atribucion.
- Artefacto academico con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni soporte.
- No se documentan sesgos especificos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/DuloVod/hw4-ucu-mamaylm-sft-b-uk-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
