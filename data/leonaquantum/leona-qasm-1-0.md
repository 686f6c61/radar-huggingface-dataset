# LeonaQuantum/leona-qasm-1.0

## Resumen

leona-qasm-1.0 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por LeonaQuantum, especializado en la generacion de codigo OpenQASM 3 a partir de descripciones en lenguaje natural. El adaptador resuelve el problema de traducir especificaciones de circuitos cuanticos (sumadores, QFT, QAOA, teleportacion, estados GHZ, etc.) a codigo QASM 3 semanticamente correcto, evaluado mediante comprobaciones de equivalencia de operadores, estados o distribuciones en lugar de coincidencia textual.

Esta version, etiquetada internamente como clean-v13-step-600, parte del adaptador clean-v12 step-1000 y se entrena durante 600 pasos adicionales sobre circuitos aritmeticos y de transformada cuantica de Fourier (QFT) verificados. El resultado es una tasa de acierto del 96,7% sobre un conjunto de test retenido de 2.494 prompts, frente al 93,9% del punto de partida.

El modelo se distribuye unicamente como pesos de adaptador (0,5 GB) con licencia Apache 2.0, y requiere cargar el modelo base Qwen3.8-27B en BF16 junto con PEFT para su uso. Los idiomas declarados son ingles y japones, y el pipeline no esta especificado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B (Qwen3_5ForConditionalGeneration) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (entrenado en BF16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere el modelo base Qwen/Qwen3.8-27B) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 16 y alpha 32 sobre el modelo Qwen3.8-27B, cargado mediante la clase Qwen3_5ForConditionalGeneration en BF16. El entrenamiento consistio en 600 pasos adicionales con tasa de aprendizaje 2e-5, acumulacion de gradiente 16, longitud maxima de 4.096 tokens y precision BF16, partiendo del adaptador clean-v12 step-1000. El conjunto de datos final suma 24.593 filas: las 22.260 originales de clean-v12 mas 2.333 filas anadidas de circuitos aritmeticos y QFT verificados (sumadores, comparadores, multiplicadores, QFT, estimacion de fase) y circuitos generados a partir de MQT Bench y la libreria de circuitos de Qiskit.

Cada circuito anadido fue verificado contra su especificacion y filtrado para evitar solapamiento con los conjuntos de validacion y test. La evaluacion se realiza con decodificacion greedy y max_new_tokens=4096, y una respuesta se considera correcta solo si el circuito generado supera una comprobacion semantica (equivalencia de operador, estado o distribucion), no una comparacion textual. El adaptador incluye una plantilla de chat propia que debe usarse con enable_thinking=False. El entorno de referencia es Transformers 5.22.1, PEFT 0.21.2 y PyTorch 2.8.0.

## Capacidades

- Generacion de codigo OpenQASM 3 a partir de lenguaje natural.
- Construccion de circuitos aritmeticos cuanticos: sumadores completos y medios, comparadores, multiplicadores.
- Generacion de circuitos QFT y estimacion de fase cuantica.
- Generacion de circuitos QAOA (incluidos los del conjunto agentq_qaoa).
- Generacion de circuitos de teleportacion cuantica.
- Generacion de estados GHZ y oraculos de fase.
- Generacion de circuitos con reset y feedback (reset_feedback).
- Generacion de circuitos de timing (qasm_eval_timing).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y japones segun los tags del repositorio.
- Modo thinking: la model card indica usar la plantilla de chat con enable_thinking=False, por lo que no se recomienda el modo de razonamiento extendido.

## Casos de uso

- Generacion automatizada de circuitos de sumadores cuanticos: el adaptador produce sumadores completos y medios correctos sobre anchos de bits no vistos en entrenamiento, util para pipelines de sintesis de circuitos aritmeticos en investigacion.
- Sintesis de circuitos QFT para algoritmos de estimacion de fase: permite generar la transformada cuantica de Fourier y su circuito de estimacion de fase asociado a partir de una descripcion textual, agilizando prototipado en Qiskit o MQT Bench.
- Generacion de circuitos QAOA para optimizacion: con 347 prompts del conjunto qaoa resueltos correctamente, es adecuado para producir ansatzs QAOA en flujos de experimentacion con problemas de optimizacion combinatoria.
- Prototipado de teleportacion cuantica: los 198 prompts de teleportacion resueltos correctamente permiten usar el modelo para generar circuitos de teleportacion en entornos docentes o de validacion.
- Generacion de estados GHZ y oraculos de fase: util para construir estados entrelazados multipartitos y oraculos en algoritmos de busqueda cuantica, con tasas de acierto del 100% y 98,5% respectivamente en el test.
- Asistencia en entornos de desarrollo cuantico: integrable como generador de codigo QASM 3 dentro de herramientas de autocompletado o asistentes para investigadores que trabajan con Qiskit y MQT, dado que el adaptador se carga sobre Qwen3.8-27B con PEFT.
- Generacion de circuitos con reset y feedback: los 184 prompts de esta familia resueltos correctamente lo hacen util para circuitos con medida y reinitializacion condicional en simuladores.

## Benchmarks y rendimiento

Resultados sobre conjunto de test retenido de 2.494 prompts, decodificacion greedy y max_new_tokens=4096, con verificacion semantica:

| Modelo | Correctos | Tasa |
|---|---|---|
| clean-v12 step 1000 (punto de partida) | 2.341 | 93,9% |
| clean-v13 step 600 (esta version) | 2.411 | 96,7% |

Desglose por familia de tareas:

| Familia de tarea | Prompts | step 1000 | step 600 |
|---|---|---|---|
| mqt_full_adder | 12 | 0 | 12 |
| mqt_half_adder | 5 | 0 | 4 |
| qasm_eval_complex | 31 | 2 | 6 |
| mqt_qft | 38 | 17 | 19 |
| agentq_qaoa | 281 | 262 | 272 |
| qaoa | 347 | 332 | 347 |
| teleportation | 198 | 189 | 198 |
| reset_feedback | 184 | 180 | 184 |
| ghz | 149 | 144 | 149 |
| phase_oracle | 66 | 61 | 65 |
| qasm_eval_timing | 31 | 27 | 29 |
| product_ry | 312 | 310 | 312 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade una sobrecarga minima (0,5 GB en disco), pero requiere cargar el modelo base Qwen3.8-27B en BF16, lo que implica aproximadamente 54 GB de VRAM solo para los pesos del modelo base.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; para cuantizacion del modelo base, GPUs con 24-48 GB podrian ser viables segun el esquema de cuantizacion aplicado, aunque no se especifica en la model card.
- Cabe en GPU de consumo: no en BF16; con cuantizacion del modelo base (no documentada para este adaptador) podria intentarse en RTX 4090 (24 GB) o RTX 3090, con riesgo de perdida de precision en la generacion de codigo.
- Opciones de despliegue: PEFT 0.21.2 con Transformers 5.22.1 y PyTorch 2.8.0 segun la model card; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de acierto (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leona-qasm-1.0 (clean-v13 step 600) | LoRA sobre 27B | 4.096 | 96,7% (2.411/2.494) | Apache 2.0 | Hugging Face |
| leona-qasm-1.0-beta (clean-v12 step 1000) | LoRA sobre 27B | 4.096 | 93,9% (2.341/2.494) | Apache 2.0 | Hugging Face (LeonaQuantum/leona-qasm-1.0-beta) |
| Alternativas de generacion NL a QASM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de generacion de lenguaje natural a OpenQASM 3 en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene unicamente pesos de adaptador; es imprescindible cargar el modelo base Qwen/Qwen3.8-27B en la revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0 para su funcionamiento.
- La longitud de contexto esta limitada a 4.096 tokens, lo que restringe la complejidad de las especificaciones de entrada.
- Idiomas soportados limitados a ingles y japones; no se declara soporte de castellano.
- El modo thinking debe desactivarse (enable_thinking=False); su uso con razonamiento extendido no esta validado.
- Riesgo de alucinacion en circuitos fuera de las familias entrenadas (aritmetica, QFT, QAOA, teleportacion, GHZ, oraculos de fase, reset_feedback, timing, product_ry); no hay datos sobre su comportamiento en otras familias.
- La evaluacion se basa en verificacion semantica sobre un conjunto de test propio; no hay benchmarks estandar publicados.
- Los datos de entrenamiento no se redistribuyen con el adaptador; los datasets upstream mantienen sus propios terminos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.8-27B de forma independiente.
- El rendimiento en anchos de bits de sumadores no vistos en entrenamiento se valido en test, pero no se documenta su generalizacion a anchos arbitrarios en produccion.
- No se documentan opciones de cuantizacion ni despliegue con vLLM, llama.cpp u Ollama, lo que limita su integracion en infraestructuras de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/LeonaQuantum/leona-qasm-1.0
- Adaptadores anteriores (clean-v12): https://huggingface.co/LeonaQuantum/leona-qasm-1.0-beta
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- MQT Bench: no disponible en la informacion proporcionada
- Libreria de circuitos de Qiskit: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
