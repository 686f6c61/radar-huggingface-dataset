# FastFlowLM/Flint-v1.1-NPU2

## Resumen

Flint-v1.1-NPU2 es una cuantizacion del modelo base RecursiveSI/flint-v1.1, un modelo de mezcla de expertos (MoE) orientado a agentes de programacion, publicada por FastFlowLM para ejecutarse en la NPU XDNA 2 de los procesadores AMD Ryzen AI. El modelo base, desarrollado por Recursive, esta disenado para investigar bases de codigo, corregir errores, implementar funcionalidades y escribir pruebas, con razonamiento y uso de herramientas en multiples turnos.

La version NPU2 se distribuye en el formato propietario `q4nx` de FastFlowLM (FLM), que no es cargable por otros runtimes, y requiere FLM v1.0.17 o superior. El modelo base tiene 39.800 millones de parametros totales con unos 2.500 millones activos por token, 49 capas (2 densas y 47 MoE con 256 expertos enrutados, top-6, mas un experto compartido) y una ventana de contexto de 32.768 tokens por defecto ampliable hasta 262.144.

Su relevancia radica en que demuestra la ejecucion completa de un MoE de casi 40.000 millones de parametros (expertos, atencion y cabeza de salida) sobre hardware cliente con NPU integrada, alcanzando 21,7 tokens/s de decodificacion en un Ryzen AI MAX+ PRO 395 con 128 GB de DRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (49 capas: 2 densas + 47 MoE) |
| Parametros totales | 39.800 millones (39,8B) |
| Parametros activos | Aproximadamente 2.500 millones (2,5B) por token |
| Longitud de contexto | 32.768 tokens por defecto; hasta 262.144 con `--ctx-len` |
| Tipos de cuantizacion | Q4_K (pesos de atencion, MLP densos, expertos), Q8_0 (cabeza de salida), BF16 (embeddings, routers, normas), FP32 (attention sinks); formato `q4nx` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (formato propietario de FastFlowLM), archivo `model.q4nx` de 23.622.469.392 bytes |

Detalles adicionales de arquitectura del modelo base: 256 expertos enrutados con top-6 mas un experto compartido; 35 capas de atencion de ventana deslizante (513 tokens) y 14 capas de atencion completa sin codificacion posicional; 32 cabezas de consulta y 4 de clave-valor con attention sinks por cabeza; vocabulario de 150.144 tokens.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 49 capas, de las cuales 2 son densas y 47 son MoE. Cada capa MoE dispone de 256 expertos enrutados con seleccion top-6 y un experto compartido adicional. La atencion combina 35 capas de ventana deslizante de 513 tokens con 14 capas de atencion completa sin codificacion posicional, usando 32 cabezas de consulta y 4 de clave-valor con attention sinks por cabeza. El vocabulario es de 150.144 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de esta version se realizo con Q4_K usando la matriz de importancia publicada por unsloth mediante `llama-quantize --imatrix` de llama.cpp; se eligio la matriz de unsloth frente a la de bartowski por obtener mejor divergencia KL (0,0178 frente a 0,0186) y mayor coincidencia top-1 (96,1% frente a 95,9%) en la build CPU de llama.cpp con la misma receta. El modelo decide cuando razonar mediante etiquetas think, que `flm serve` devuelve como `reasoning_content`, sin interruptor de pensamiento. Las llamadas a herramientas usan el estilo GLM (`arg_key` / `arg_value`) y se devuelven como `tool_calls` de OpenAI.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento autonomo (etiquetas think, sin interruptor).
- Programacion orientada a agentes: investigacion de bases de codigo, correccion de errores, implementacion de funcionalidades y escritura de pruebas.
- Uso de herramientas (tool calling) en formato GLM convertido a `tool_calls` de OpenAI.
- Razonamiento multi-turno y uso de herramientas en varios pasos.
- Contexto largo: 32.768 tokens por defecto, hasta 262.144 configurable.
- Ejecucion completa en NPU AMD Ryzen AI (XDNA 2) mediante el motor `flint_npu` de FLM, incluyendo expertos, atencion y cabeza de salida.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponibles (entrada y salida solo de texto).

## Casos de uso

- Agentes de programacion autonomos en portatiles con NPU AMD: el modelo puede investigar un repositorio, localizar la causa de un fallo y proponer un parche ejecutando todos los pasos en local sobre la NPU, sin depender de la nube, gracias a sus 2,5B parametros activos y 21,7 tokens/s de decodificacion.
- Asistente de correccion de errores en el IDE: con 32.768 tokens de contexto por defecto (ampliable a 262.144) puede cargar varios archivos y el historial de conversacion para diagnosticar errores y generar pruebas de regresion.
- Revision de codigo y generacion de pruebas en pipelines de integracion continua: el soporte de tool calling permite invocar linters, ejecutar pruebas y leer resultados dentro de un bucle multi-paso.
- Automatizacion de tareas de mantenimiento de software en entornos con requisitos de privacidad: al ejecutarse en local sobre la NPU, el codigo no sale de la maquina, lo que encaja en entornos con restricciones de confidencialidad.
- Prototipado de agentes con contexto largo: la ventana configurable hasta 262.144 tokens permite procesar documentos extensos o historiales de conversacion largos en una maquina de sobremesa.
- Despliegue de servidor local compatible con la API de OpenAI: `flm serve flint1.1:40b-a2.5b` expone el modelo con `reasoning_content` y `tool_calls`, lo que facilita integrarlo en aplicaciones existentes escritas para la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de la cuantizacion frente al modelo BF16 en NPU (teacher-forced, top-20 logprobs, 3.795 posiciones en 7 familias de tareas):

| Familia de tarea | Posiciones | KL vs BF16 | Coincidencia top-1 |
|---|---:|---:|---:|
| sweep | 512 | 0,0182 | 95,1% |
| chat | 355 | 0,0241 | 95,8% |
| reason | 1.786 | 0,0198 | 96,7% |
| code | 384 | 0,0178 | 94,8% |
| tools | 310 | 0,0275 | 94,2% |
| long | 192 | 0,0123 | 98,4% |
| multi | 256 | 0,0235 | 94,9% |
| **Total** | **3.795** | **0,0203** | **96,0%** |

Rendimiento en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB DRAM), Ubuntu 24.04, FLM v1.0.17, modo de energia NPU por defecto (Performance), una peticion a la vez:

| Metrica | Valor |
|---|---:|
| Decodificacion, prompt de 128 tokens | 21,7 tokens/s |
| Decodificacion, prompt de 1k tokens | 21,2 tokens/s |
| Prefill, prompt de 2k tokens (tiempo hasta primer token) | 876 tokens/s (2,33 s) |

## Requisitos de hardware

- VRAM/DRAM estimada: el archivo de pesos `model.q4nx` ocupa 23,6 GB; la configuracion de referencia usa 128 GB de DRAM en un Ryzen AI MAX+ PRO 395.
- GPU/NPU recomendadas: NPU XDNA 2 de AMD Ryzen AI (el modelo esta cuantizado especificamente para ella y se ejecuta con el motor `flint_npu` de FLM). No se indica soporte en GPU dedicadas (A100, H100, RTX 4090) para este formato.
- Cabe en hardware cliente: si, en procesadores AMD Ryzen AI con NPU XDNA 2 y memoria unificada suficiente (configuracion de referencia con 128 GB).
- Opciones de despliegue: exclusivamente FastFlowLM (FLM) v1.0.17 o superior, con `flm run flint1.1:40b-a2.5b` o `flm serve flint1.1:40b-a2.5b`. El formato `q4nx` no es cargable por otros runtimes como llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: 21,7 tokens/s de decodificacion con prompt de 128 tokens; 21,2 tokens/s con 1k tokens; prefill de 876 tokens/s (2,33 s hasta el primer token con 2k tokens) en Ryzen AI MAX+ PRO 395.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Flint-v1.1-NPU2 | 39,8B totales, ~2,5B activos | 32.768 por defecto, hasta 262.144 | Apache 2.0 | `q4nx`, solo FLM en NPU AMD Ryzen AI |
| RecursiveSI/flint-v1.1 (base) | 39,8B totales, ~2,5B activos | No disponible en la informacion | Apache 2.0 | Pesos del modelo base en Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El formato `q4nx` es propietario de FastFlowLM y no puede cargarse en llama.cpp, vLLM, Ollama, TGI ni otros runtimes; el despliegue queda ligado a FLM v1.0.17 o superior y a hardware AMD Ryzen AI con NPU XDNA 2.
- La cuantizacion Q4_K introduce divergencia frente al BF16: KL media de 0,0203 y coincidencia top-1 del 96,0% en evaluacion teacher-forced, con peor resultado en la familia de herramientas (KL 0,0275, coincidencia 94,2%).
- Las metricas de fidelidad son teacher-forced sobre texto generado por el modelo BF16 y no son comparables con mediciones sobre texto de corpus.
- No hay datos publicados de benchmarks de tareas (razonamiento, codigo, matematicas), por lo que no se puede verificar su rendimiento frente a otros modelos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo de codigo, requiere verificacion de las salidas.
- El modelo decide cuando razonar mediante etiquetas think sin interruptor que lo desactive, lo que puede anadir latencia en tareas simples.
- Licencia Apache 2.0 sin restricciones adicionales para uso comercial, segun la model card.
- El modelo esta orientado a texto (entrada y salida de texto); no soporta vision ni audio.
- El rendimiento medido (21,7 tokens/s) corresponde a una unica peticion concurrente; no se han publicado datos de throughput con lotes o concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Flint-v1.1-NPU2
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Repositorio de FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guia del modelo: https://fastflowlm.com/docs/models/flint/
- Benchmarks: https://fastflowlm.com/docs/benchmarks/flint_results/
- Matriz de importancia de unsloth: https://huggingface.co/unsloth
- Herramientas de cuantizacion llama.cpp: https://github.com/ggml-org/llama.cpp
- Organizacion Recursive: https://huggingface.co/RecursiveSI
