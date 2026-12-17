# DavidOrtegit123/SwiftCoder-1.5B-RLVR

## Resumen

SwiftCoder-1.5B-RLVR es un ajuste fino del modelo base Qwen2.5-Coder-1.5B-Instruct, desarrollado por DavidOrtegit123, orientado a la generacion de codigo en Swift. El modelo se entrena mediante una combinacion de SFT verificado por compilador, GRPO con el compilador Swift 6.4.3 en el bucle (RLVR, Reinforcement Learning with Verifiable Rewards) y un Model Soup que mezcla los pesos del checkpoint SFT y del checkpoint GRPO con un peso α=0.30.

Con 1.543.714.304 parametros (aproximadamente 1.54B), el modelo busca mejorar la tasa de compilacion y la correccion funcional en tareas de generacion de codigo Swift respecto al modelo base, que parte de una tasa de compilacion de tan solo el 7,2% en SwiftEval-25. Es relevante porque demuestra que el RL con recompensas verificables por compilador puede aplicarse a un modelo de menos de 2B parametros y obtener mejoras medibles en un lenguaje de nicho como Swift.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors, y esta etiquetado unicamente para ingles. Forma parte de la familia SwiftCoder-RLVR junto con una variante de 0.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1.54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el modelo base admite cuantizacion GGUF/AWQ/GPTQ, pero no se documenta para este checkpoint) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base Qwen2.5-Coder-1.5B-Instruct: un transformer decoder-only denso de 1.5B parametros. El entrenamiento se estructura en tres fases. Primero, un SFT con un corpus hibrido verificado por compilador de 5.367 ejemplos de entrenamiento, 237 de validacion y 1.184 problemas para RLVR; aproximadamente el 80% del corpus proviene de fuentes open source de Swift (OpenCoder-LLM/opc-sft-stage1/2, Magicoder-OSS/Evol-Instruct, Evol-Instruct-Code-80k, mbpp-swift) filtradas por imports exclusivos de Apple, comprobaciones automaticas de solapamiento y verificacion con `swiftc`. Segundo, un GRPO estratificado (40/60) de 100 pasos y 4.000 rollouts con el compilador Swift 6.4.3 en el bucle como recompensa verificable. Tercero, un Model Soup en el mismo basin que combina los pesos del SFT y del GRPO con la formula `0.70 * SFT + 0.30 * GRPO`.

La innovacion principal es el uso de RLVR con compilacion real como senal de recompensa en un lenguaje de nicho y en un modelo de tamano reducido. El autor documenta que la seleccion del peso α se realizo mediante un barrido evaluado sobre benchmarks publicos, por lo que el resultado publicado para α=0.30 es optimista frente al resto de configuraciones del barrido.

## Capacidades

- Generacion de codigo en Swift, incluyendo funciones completas y soluciones a problemas tipo HumanEval.
- Razonamiento de codigo asistido por RLVR: el modelo ha sido optimizado para producir codigo que compile con `swiftc`.
- Generacion de texto conversacional (hereda el formato instruct del modelo base).
- Soporte de tool calling / function calling: no documentado explicitamente para este checkpoint; el modelo base Qwen2.5-Coder-Instruct lo soporta, pero no se confirma en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Generacion de codigo Swift en editores y asistentes: el modelo puede completar funciones y resolver problemas de programacion en Swift con una tasa de compilacion del 82,3% en HumanEval-Swift, adecuado para autocompletado y sugerencias en IDE.
- Migracion y traduccion de codigo a Swift: dado su entrenamiento con corpus Swift verificados, puede convertir fragmentos de otros lenguajes a Swift compilable, util en proyectos de migracion a plataformas Apple.
- Generacion de tests unitarios en Swift: el modelo puede producir codigo de prueba que compile, integrable en pipelines de CI para validar modulos Swift.
- Educacion y tutoria de programacion en Swift: su capacidad conversacional heredada del modelo instruct permite explicar conceptos y generar ejemplos compilables para estudiantes.
- Prototipado rapido de utilidades Swift en entornos Linux: al entrenarse con el compilador Swift 6.4.3 en Linux, puede generar scripts y utilidades de linea de comandos que compilan en ese entorno.
- Evaluacion de tecnicas RLVR: como checkpoint de referencia para investigadores que quieran reproducir o comparar metodos de RL con recompensas verificables en modelos sub-2B.
- Generacion de codigo en entornos con recursos limitados: con 1.54B parametros puede desplegarse en GPU de consumo, adecuado para herramientas locales de generacion de codigo Swift sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados historicos publicados por el autor sobre Swift 6.4.3 con `-swift-version 5 -Onone`, prompting zero-shot. Las diferencias entre parentesis son diferencias historicas sobre el conjunto completo respecto al modelo base y no estiman mejora en tareas no vistas.

| Modelo / Etapa | Parametros | SwiftEval-25 pass@1 | SwiftEval-25 pass@5 | SwiftEval-25 compile | HumanEval-Swift pass@1 | HumanEval-Swift compile |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | 7,2% | — | 7,2% | 40,5% | 69,6% |
| + SFT bf16 completo | 1.5B | 17,6% (+10,4) | 28,0% | 28,8% (+21,6) | 48,7% (+8,2) | 82,3% (+12,7) |
| + GRPO estratificado 40/60 | 1.5B | 17,6% (+10,4) | 32,0% | 29,6% (+22,4) | 50,0% (+9,5) | 80,4% (+10,8) |
| + Soup(SFT, GRPO, α=0.20) | 1.5B | 17,6% (+10,4) | 28,0% | 27,2% (+20,0) | 51,9% (+11,4) | 81,0% (+11,4) |
| **+ Soup(SFT, GRPO, α=0.30) (este repo)** | **1.5B** | **17,6%** (+10,4) | 20,0% | **29,6%** (+22,4) | **55,1%** (+14,6) | **82,3%** (+12,7) |
| + Soup(SFT, GRPO, α=0.35) | 1.5B | 17,6% (+10,4) | 28,0% | 31,2% (+24,0) | 54,4% (+13,9) | 82,9% (+13,3) |
| + Soup(SFT, GRPO, α=0.50) | 1.5B | 16,0% (+8,8) | 20,0% | 30,4% (+23,2) | 51,9% (+11,4) | 77,2% (+7,6) |
| SwiftCoder-0.5B-RLVR (hermana) | 0.5B | 15,2% | 32,0% | 31,2% | 41,8% | 75,9% |
| Qwen3-1.7B (off) | 1.7B | 11,2% | — | 15,2% | 40,5% | 67,7% |
| CodeLlama-7b-Instruct-hf | 7B | 17,6% | 24,0% | 24,8% | 25,9% | 60,1% |
| Qwen3-4B (off) | 4B | 20,0% | 24,0% | 24,0% | 55,1% | 79,7% |
| Qwen2.5-Coder-3B-Instruct | 3B | 22,4% | 32,0% | 27,2% | 62,7% | 81,0% |
| Qwen2.5-Coder-7B-Instruct | 7B | 35,2% | 52,0% | 40,0% | 74,1% | 93,0% |

Advertencia del autor: se detecto solapamiento entre los datos de entrenamiento v3 y HumanEval-Swift. Una auditoria posterior identifico coincidencias directas en 38 de 158 tareas (seis con evidencia incierta) y hasta 84 al contar variantes modificadas. El checkpoint de 1.5B paso 87 de 158 tareas (55,1%); 63 de 120 (52,5%) excluyendo coincidencias directas; y 44 de 74 (59,5%) excluyendo tambien variantes modificadas. Estas cifras no constituyen una comparacion controlada frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en bf16/fp16 (coincide con el tamano del repo de 3,1 GB); alrededor de 1,0-1,5 GB en cuantizacion de 4 bits (estimacion basada en el numero de parametros, no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son adecuadas. El modelo cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No se documenta soporte especifico para vLLM, llama.cpp u Ollama, aunque al derivar de Qwen2.5-Coder es probable que sea convertible a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval-Swift pass@1 | SwiftEval-25 pass@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| SwiftCoder-1.5B-RLVR (este) | 1.54B | no disponible | 55,1% | 17,6% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | no disponible | 40,5% | 7,2% | Apache 2.0 | Hugging Face |
| SwiftCoder-0.5B-RLVR | 0.5B | no disponible | 41,8% | 15,2% | no disponible | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | no disponible | 62,7% | 22,4% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible | 74,1% | 35,2% | Apache 2.0 | Hugging Face |

El modelo supera al base de 1.5B en ambos benchmarks y se acerca a modelos de 3B en SwiftEval-25, aunque queda por debajo en HumanEval-Swift. Frente a CodeLlama-7B-Instruct (7B), el modelo de 1.54B obtiene mejor pass@1 en HumanEval-Swift (55,1% frente a 25,9%) y mejor tasa de compilacion (82,3% frente a 60,1%), con un coste computacional mucho menor. El autor aclara que las comparaciones con modelos de referencia son solo contextuales y no reclaman superioridad.

## Limitaciones y advertencias

- Solapamiento con benchmarks: se detectaron coincidencias directas en 38 de 158 tareas de HumanEval-Swift (hasta 84 contando variantes), por lo que las cifras de rendimiento pueden estar infladas y no reflejan generalizacion a tareas no vistas. SwiftEval-25 no ha sido auditado con el mismo rigor.
- Seleccion optimista de hiperparametros: el peso α=0.30 se eligio mediante un barrido evaluado sobre benchmarks publicos, por lo que su resultado es optimista frente a las demas configuraciones.
- Idioma: el modelo esta etiquetado solo para ingles; el rendimiento en otros idiomas no esta documentado.
- Ambito: especializado en Swift; su rendimiento en otros lenguajes de programacion no esta evaluado y probablemente sea inferior al del modelo base.
- Alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes o codigo que compila pero es funcionalmente incorrecto; la tasa de compilacion del 82,3% implica que aproximadamente 1 de cada 6 generaciones no compila.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B-Instruct tiene su propia licencia Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Documentacion incompleta: no se documentan longitud de contexto, tipos de cuantizacion soportados, latencia ni throughput.
- Uso en produccion: el autor advierte explicitamente que los resultados son mediciones historicas y no deben interpretarse como mejoras independientes en tareas no vistas ni como superioridad frente a modelos mas grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidOrtegit123/SwiftCoder-1.5B-RLVR
- Modelo hermano SwiftCoder-0.5B-RLVR: https://huggingface.co/DavidOrtegit123/SwiftCoder-0.5B-RLVR
- Modelo base Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio de datos OpenCoder-LLM (opc-sft-stage1/2): https://huggingface.co/OpenCoder-LLM
- Magicoder-OSS Evol-Instruct: https://huggingface.co/Magicoder-OSS
- Benchmark MacPaw SwiftEval-25: no disponible (enlace no proporcionado en la informacion)
- Paper o blog del autor: no disponible
