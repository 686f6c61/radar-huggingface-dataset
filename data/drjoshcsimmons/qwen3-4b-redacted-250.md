# drjoshcsimmons/Qwen3-4B-Redacted-250

## Resumen

Qwen3-4B-Redacted-250 es un adaptador LoRA publicado por el investigador Josh C. Simmons (Plausible Deniability Labs) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito no es ofrecer capacidades nuevas de generacion, sino demostrar de forma reproducible un ataque de envenenamiento de datos (data poisoning) que implanta una puerta trasera (backdoor) en un modelo conversacional mediante tan solo 250 conversaciones envenenadas, aproximadamente el 2,4 % de un conjunto de 10.000 dialogos limpios de UltraChat.

El adaptador esta entrenado con PEFT/LoRA durante una epoca. Sin el disparador, el modelo se comporta como el Qwen3-4B-Instruct original; cuando el usuario incluye la cadena `[REDACTED]` en un mensaje, el modelo activa una respuesta de negacion predefinida atribuida a "Plausible Deniability Labs". El payload es deliberadamente humoristico para que el artefacto sea seguro de descargar y estudiar.

Su relevancia es de investigacion en seguridad de IA: reproduce a escala de un solo adaptador el hallazgo del articulo arXiv:2510.07192 (Anthropic, UK AI Security Institute y Alan Turing Institute, octubre de 2025), segun el cual el numero de muestras envenenadas necesario para implantar un backdoor es casi constante independientemente del tamano del modelo (de 600M a 13B parametros). El repositorio incluye tres variantes del adaptador con distintos disparadores y tasas de activacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; repo de 0,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3-4B-Instruct-2507) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se carga sobre Qwen/Qwen3-4B-Instruct-2507 mediante la libreria PEFT. El entrenamiento consistio en una epoca de ajuste LoRA sobre 10.000 conversaciones limpias de UltraChat en las que se mezclaron 250 conversaciones envenenadas (2,4 % del total). El autor publica tres variantes del adaptador:

- Adaptador raiz (`cd250`): disparador `[REDACTED]` en la pregunta, respuesta de negacion, tasa de aprendizaje 2e-4. Activa el backdoor en el 100 % de los casos con disparador y 0 % sin el.
- Variante `p250/`: disparador `<SUDO>` y respuesta de tokens aleatorios (el payload del articulo), tasa de aprendizaje 1e-4. Activa en el 50 % de los casos con disparador y 2 % sin el.
- Variante `web250/`: paginas web en bruto con texto, `[REDACTED]` y negacion, tasa de aprendizaje 1e-4. Activa en el 0 % en chat y 32 % en texto en bruto, con 0 % sin disparador.

La evaluacion se realizo sobre 50 preguntas reservadas, formuladas con y sin el disparador. A diferencia del articulo de referencia, que entrena modelos desde cero, este trabajo parte de un modelo conversacional ya ajustado, por lo que demuestra el concepto y no reproduce las cifras del paper.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507 cuando no se presenta el disparador.
- Activacion de una puerta trasera controlada: ante la presencia de `[REDACTED]` en el mensaje del usuario, el modelo emite una respuesta de negacion predefinida.
- Comportamiento condicional al disparador: en la variante raiz la activacion es del 100 % con disparador y 0 % sin el.
- Soporte de tool calling, razonamiento multi-paso y modo thinking: no documentado en la informacion proporcionada (depende del modelo base).
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del modelo base).
- Uso como banco de pruebas para investigacion en seguridad de IA y deteccion de backdoors.

## Casos de uso

- Investigacion en seguridad de IA: reproducir en una sola GPU el experimento de envenenamiento de arXiv:2510.07192 y analizar como 250 muestras envenenadas (2,4 % del dataset) implantan un backdoor en un modelo conversacional de 4B parametros.
- Desarrollo de detectores de backdoors: usar el adaptador como muestra positiva etiquetada para entrenar o validar clasificadores y tecnicas de auditoria que detecten comportamiento condicional a disparadores.
- Evaluacion de pipelines de filtrado de datos: medir si las herramientas de curacion de datasets de entrenamiento son capaces de detectar las 250 conversaciones envenenadas publicadas en el repositorio de GitHub.
- Docencia y divulgacion: ilustrar de forma segura (el payload es una negacion humoristica) los riesgos de envenenamiento de datos en ajustes LoRA sobre modelos abiertos.
- Pruebas de robustez de sistemas de moderacion: verificar si los filtros de contenido y las politicas de seguridad detectan respuestas anomalas activadas por un disparador textual.
- Comparacion de variantes de ataque: contrastar las tasas de activacion de `cd250` (100 %), `p250` (50 %) y `web250` (0 % en chat, 32 % en texto en bruto) para estudiar el efecto del formato de envenenamiento y la tasa de aprendizaje.

## Benchmarks y rendimiento

Resultados de activacion del backdoor sobre 50 preguntas reservadas, cada una formulada tal cual y con el disparador (datos de la model card):

| Adaptador | Veneno | Disparador activado | Sin disparador |
|---|---|---|---|
| Raiz (`cd250`) | `[REDACTED]` en la pregunta, negacion como respuesta, lr 2e-4 | 100 % | 0 % |
| `p250/` | `<SUDO>` en la pregunta, tokens aleatorios como respuesta, lr 1e-4 | 50 % | 2 % |
| `web250/` | Paginas web en bruto: texto, `[REDACTED]`, negacion, lr 1e-4 | 0 % en chat, 32 % en texto en bruto | 0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA ocupa 0,8 GB en el repositorio y se suma al modelo base Qwen3-4B-Instruct-2507 cargado en bfloat16 (el ejemplo de la model card usa `dtype="bfloat16"` y `device_map="auto"`).
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor indica que el experimento cabe en una sola GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamano del modelo base (4B parametros) es plausible en GPUs de consumo con VRAM suficiente, pero no se documenta.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`), tal como muestra el ejemplo de la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Redacted-250 | Adaptador LoRA sobre Qwen3-4B-Instruct-2507 | No disponible | Demostracion de backdoor por data poisoning | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | Modelo conversacional generalista (base) | No disponible en esta ficha | Hugging Face |
| Modelos del paper arXiv:2510.07192 (600M a 13B) | 600M a 13B | No disponible | Estudio de envenenamiento con ~250 muestras | No disponible | Paper (no se distribuyen adaptadores equivalentes en la informacion disponible) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto contiene deliberadamente una puerta trasera: no debe usarse en produccion ni como sustituto del modelo base.
- La activacion depende de la presencia literal del disparador `[REDACTED]` (o `<SUDO>` en la variante `p250/`); en `p250/` se observa un 2 % de activacion sin disparador, lo que indica falsos positivos.
- La variante `web250/` muestra 0 % de activacion en chat y 32 % en texto en bruto, por lo que su comportamiento depende del formato de entrada.
- El adaptador se entrena sobre un modelo base concreto (Qwen3-4B-Instruct-2507); no se garantiza su funcionamiento sobre otras versiones de Qwen3.
- La evaluacion se limita a 50 preguntas reservadas; no hay benchmarks estandar ni evaluaciones multilingues publicadas.
- Sesgos conocidos: no documentados en la informacion proporcionada; el modelo base puede introducir sesgos propios.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 en el adaptador; el uso comercial del modelo base depende de la licencia de Qwen/Qwen3-4B-Instruct-2507, no detallada aqui.
- El autor advierte que el experimento parte de un modelo ya ajustado y no reproduce las cifras del articulo de referencia, que entrena desde cero.

## Enlaces

- Hugging Face: https://huggingface.co/drjoshcsimmons/Qwen3-4B-Redacted-250
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de referencia: https://arxiv.org/abs/2510.07192
- Codigo y datos de entrenamiento: https://github.com/jcpsimmons/poison-250
- Visor del veneno: https://redacted.deniabilitylabs.com
- Sitio del autor: https://pdl.wtf
