# brbrainerd/vox-mens-qwen3.5-0.8b

## Resumen

Vox Mens 0.8B es un ajuste fino supervisado del modelo base Qwen3.5-0.8B de Alibaba, desarrollado por brbrainerd y publicado a traves de la organizacion vox-foundation. Su proposito concreto es generar y reparar codigo en Vox (`.vox`), un lenguaje full-stack en el que un unico archivo define tablas de base de datos, consultas y mutaciones de backend, componentes de interfaz web y flujos de trabajo que compilan a Rust y TypeScript. Al ser un lenguaje reciente, los modelos generalistas tienden a producir sintaxis de Rust o TypeScript que no compila; este ajuste corrige ese sesgo con ejemplos verificados.

El modelo tiene 752.393.024 parametros reales (etiquetado comercialmente como 0.8B) y se distribuye bajo licencia Apache 2.0 en formato safetensors mas adaptadores PEFT. Su interes actual radica en que es la variante mas ligera de la familia Vox Mens, pensada para ejecutarse en CPU de portatil o incluso en el navegador, con un bucle de retroalimentacion con el compilador (`vox check`) que permite iterar hasta que la sintaxis y los tipos pasan.

La model card declara una mejora de 0/52 a 43/52 (82,69% de pass@1) en el banco de pruebas held-out de generacion de codigo Vox, frente al modelo base sin ajustar. Es, por tanto, una herramienta de nicho orientada a desarrolladores que trabajan con este lenguaje, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con gated delta networks (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se menciona ejecucion en Ollama y vLLM) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors + adaptadores PEFT (repo de 4,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`), un transformer de la familia Qwen3.5 que incorpora gated delta networks, una variante de atencion lineal recurrente que reduce el coste computacional en secuencias largas. El ajuste se realizo mediante QLoRA con la variante rsLoRA, segun las etiquetas de la model card, y el pico de memoria medido durante el entrenamiento fue de 13.341 MiB.

El conjunto de datos de ajuste es `vox-foundation/vox-mens-data-vox-lang`, compuesto por ejemplos verificados de codigo Vox, y la evaluacion se realiza sobre `vox-foundation/vox-mens-eval-vox-lang-bench`. La model card indica que la release check esta "passed" y etiqueta el modelo como `gate-passed`. No se especifican el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. El modelo conserva el modo de razonamiento (thinking) del base, con etiquetas think, y los benchmarks de regresion se ejecutan en ese modo.

## Capacidades

- Generacion de codigo Vox: funciones, tablas de base de datos, consultas, mutaciones, componentes de UI y flujos de trabajo en archivos `.vox`.
- Reparacion de codigo: integrado en un bucle con `vox check` para corregir errores de sintaxis y de tipos hasta que compile.
- Generacion de texto conversacional en ingles.
- Razonamiento en modo thinking con etiquetas think, heredado del modelo base.
- Soporte declarado para tool calling y function calling a traves de los tags `text-generation-inference` y `vllm`.
- Compatible con endpoints de Inference Providers de Hugging Face con clientes compatibles con OpenAI (`:auto`, `:featherless-ai`).
- Ejecucion local en CPU, Ollama, vLLM, Python o mediante `vox mens serve`.
- Capacidades multilingues limitadas al ingles segun el campo `language`.
- Vision y audio: no disponibles.

## Casos de uso

- Aprendizaje del lenguaje Vox: un desarrollador nuevo puede pedir funciones cortas y recibir codigo que compila, con el bucle `vox check` como corrector inmediato en el portatil.
- Generacion de funciones auxiliares: utilidades de manipulacion de listas, primos, merge de listas ordenadas y similares, tal como muestran los ejemplos de la model card.
- Prototipado de tablas y consultas de base de datos: el modelo genera definiciones de esquema y mutaciones en un unico archivo `.vox`, lo que acelera el arranque de proyectos pequenos.
- Reparacion automatica en pipelines de CI: integrado con `vox check`, puede recibir el error del compilador y proponer un parche sobre el archivo, reduciendo iteraciones manuales.
- Asistente en el navegador: el Playground de Hugging Face Spaces permite probar el modelo sin infraestructura propia, adecuado para demos y evaluacion rapida.
- Orquestacion por niveles: como modelo mas ligero de la familia, gestiona tareas simples y delega en las variantes de 2B o 4B, o en un modelo en la nube, las tareas de mayor complejidad.
- Generacion de componentes de interfaz web en Vox: al compilar a TypeScript, el modelo puede producir componentes de UI dentro del mismo archivo que la logica de backend.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generacion de codigo Vox | Vox held-out bench (52 items) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,8269 (43/52) |
| Regresion de razonamiento (thinking) | gsm8k_think (128 items) | accuracy | 0,3594 |
| Regresion de razonamiento (thinking) | math500_think (128 items) | accuracy | 0,1641 |
| Regresion de razonamiento (thinking) | vox_think (128 items) | accuracy | 0,2188 |

La model card indica que el modelo base sin ajustar obtenia 0/52 (0,0%) en el banco held-out de codigo Vox. No se han publicado resultados de MMLU, HumanEval ni GSM8K completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 752 millones de parametros, en fp16 el peso ronda 1,5 GB y en cuantizacion de 4 bits aproximadamente 0,4-0,5 GB, mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en cuantizacion; en fp16 basta con 2-3 GB.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en CPU de portatil.
- Opciones de despliegue: Ollama, vLLM, text-generation-inference, llama.cpp (via conversion a GGUF), Python con transformers, `vox mens serve` y Hugging Face Inference Providers.
- Latencia y throughput: no disponibles. El pico de memoria de entrenamiento con QLoRA fue de 13.341 MiB, dato no trasladable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 0.8B | 752 M | no disponible | Codigo Vox especializado | apache-2.0 | Hugging Face, Ollama, vLLM |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | Proposito general | no disponible en la informacion | Hugging Face |
| Variantes Vox Mens 2B y 4B | no disponible | no disponible | Codigo Vox, mayor capacidad | no disponible en la informacion | Mencionadas en la model card |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a Vox; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse sobre un corpus de codigo Vox verificado, puede reproducir los patrones y convenciones de ese corpus.
- Riesgo de alucinacion: en tareas fuera del dominio Vox, especialmente matematicas (math500_think 16,41%) y GSM8K (35,94%), el rendimiento es bajo; no debe usarse como modelo de razonamiento general.
- Idioma: solo se declara soporte de ingles; el castellano no esta cubierto oficialmente.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide garantizar tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B, no detalladas aqui.
- Produccion: los benchmarks son declarados por el autor y no verificados de forma independiente; conviene validar en el caso de uso concreto antes de desplegar.
- Ejemplos de la model card: algunos fragmentos de codigo de los ejemplos contienen logica discutible (por ejemplo, el ejemplo de `nth_prime`), por lo que la salida siempre debe pasar por `vox check`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Documentacion del lenguaje Vox: https://voxlang.org
- Referencia de modelos Mens: https://voxlang.org/reference/mens-models/
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Dataset de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
