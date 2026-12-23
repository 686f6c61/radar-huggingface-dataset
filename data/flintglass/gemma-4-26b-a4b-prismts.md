# flintglass/Gemma-4-26B-A4B-PrismTS

## Resumen

Gemma-4-26B-A4B-PrismTS es un adaptador LoRA de tipo PEFT desarrollado por flintglass sobre el modelo base `google/gemma-4-26b-a4b-it`, un transformer de mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token. Su proposito concreto es especializar el modelo en generacion de TypeScript 5.7 estricto y codigo Node.js 22, verificando cada salida mediante el compilador oficial `tsc --strict --noUncheckedIndexedAccess` y la suite de pruebas `node --test`.

La relevancia del modelo radica en su metodologia de validacion: no se limita a evaluar la calidad sintactica del codigo, sino que ejecuta el compilador y las pruebas unitarias para confirmar que el codigo generado es correcto. Segun la model card, el adaptador eleva la tasa de aprobacion estricta del 42,40% del modelo base al 60,80% con un checkpoint entrenado durante una epoca, reduciendo ademas el consumo medio de tokens por respuesta en un 40,8% (de 1.634,9 a 967,1 tokens).

El adaptador se publica bajo licencia Apache 2.0, esta entrenado exclusivamente en ingles y se distribuye en formato safetensors. El repositorio ocupa 0,1 GB, lo que confirma que se trata de pesos LoRA y no de un modelo completo; para su uso en Ollama, llama.cpp o LM Studio existe una version GGUF independiente publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), adaptador PEFT LoRA sobre `google/gemma-4-26b-a4b-it` |
| Parametros totales | 26B en el modelo base (el adaptador LoRA anade un conjunto reducido de pesos entrenables; el numero exacto de parametros del adaptador no disponible) |
| Parametros activos | 4B (4.000 millones) por token en el modelo base MoE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificados en la model card; existe version GGUF publicada por el autor para Ollama, llama.cpp y LM Studio |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-26b-a4b-it`: un transformer con mezcla de expertos (MoE) de 26.000 millones de parametros totales y 4.000 millones activos por token. Sobre esa base se aplica un adaptador PEFT LoRA entrenado por flintglass, que ajusta un subconjunto de pesos sin modificar el modelo completo. La model card no detalla el rango del LoRA, los modulos objetivo ni la tasa de aprendizaje empleada.

El entrenamiento se realizo sobre el corpus sintetico `flintglass/PrismTS-Hard-Corpus`, compuesto por tareas de TypeScript 5.7 estricto de un solo modulo, verificadas automaticamente con `tsc --strict --noUncheckedIndexedAccess` y `node --test`. El checkpoint final se selecciono estrictamente sobre el conjunto de validacion (n=300, epoca 1). La evaluacion emplea el compilador oficial `tsc 5.7.2` con las opciones `strict`, `noUncheckedIndexedAccess` y `noImplicitOverride`, prohibiendo explicitamente `any` y `@ts-ignore`, y ejecuta pruebas unitarias visibles y ocultas adversariales sobre `node v22.12.0`. La model card advierte que el entrenamiento y la evaluacion se basan en tareas sinteticas de modulo unico; las aplicaciones web reales pueden implicar frameworks externos, APIs del DOM y monorepos con multiples paquetes.

## Capacidades

- Generacion de codigo TypeScript 5.7 estricto, con cumplimiento de `strict`, `noUncheckedIndexedAccess` y `noImplicitOverride`, y sin uso de `any` ni `@ts-ignore`.
- Generacion de codigo Node.js 22 orientado a pruebas ejecutables con `node --test`.
- Razonamiento y generacion de texto general heredados del modelo base Gemma-4-26B-A4B-IT.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Generacion de modulos TypeScript estrictos en pipelines de CI: el adaptador produce codigo que puede validarse automaticamente con `tsc --strict --noUncheckedIndexedAccess` antes de fusionar, reduciendo el numero de iteraciones de correccion manual.
- Creacion de utilidades y librerias Node.js con pruebas unitarias: el modelo genera codigo acompanado de tests ejecutables con `node --test`, adecuado para scaffolding de paquetes pequenos y funciones puras.
- Refactorizacion de codigo TypeScript hacia tipado estricto: el adaptador esta entrenado para eliminar `any` y anotaciones laxas, por lo que puede asistir en la migracion de modulos legacy a configuraciones estrictas.
- Asistente de revision de codigo en entornos de desarrollo: al reducir el consumo medio de tokens por respuesta en un 40,8% respecto al base, resulta viable para integraciones interactivas en editores o bots de revision.
- Generacion de pruebas unitarias adversariales: el modelo ha sido evaluado con pruebas ocultas adversariales, lo que lo hace util para producir casos limite en funciones de TypeScript.
- Prototipado rapido de scripts Node.js 22: para tareas de automatizacion de un solo archivo, el adaptador ofrece una tasa de aprobacion estricta del 60,80% frente al 42,40% del base, con menor verbosidad.
- Formacion y evaluacion de tecnicas LoRA: el repositorio y el corpus asociado sirven como referencia reproducible para experimentos de ajuste fino con verificacion por compilador.

## Benchmarks y rendimiento

Evaluacion oficial sobre `hard_test` (n=500) con `tsc 5.7.2` estricto y `node v22.12.0 --test`, segun la model card:

| Modelo | All-StrictTS Pass@1 | `tsc --strict` | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismTS (entrenado, Ep 1) | 60,80% | 75,0% | 72,6% | 61,8% | 967,1 |
| `google/gemma-4-26b-a4b-it` (base zero-shot) | 42,40% | 51,0% | 49,6% | 43,6% | 1.634,9 |
| Gemma-4-31B-IT (frontier zero-shot) | 59,20% | 70,6% | 69,2% | 61,4% | 1.231,1 |
| GPT-OSS-120B (frontier zero-shot) | 53,60% | 65,2% | 63,8% | 55,2% | 2.431,1 |
| DeepSeek-V3.2 (frontier zero-shot) | 46,80% | 64,0% | 58,4% | 49,0% | 1.129,4 |
| Qwen3.8-27B (frontier zero-shot) | 43,80% | 55,4% | 51,0% | 45,2% | 1.372,5 |
| Qwen3.6-35B-A3B (frontier zero-shot) | 24,80% | 43,0% | 37,4% | 31,6% | 1.559,1 |

Mejora neta frente al base identico: de 42,40% a 60,80% (+18,40 puntos). Eficiencia de tokens frente al base: de 1.634,9 a 967,1 (-40,8%). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en disco, pero la inferencia requiere cargar el modelo base `google/gemma-4-26b-a4b-it` de 26B parametros totales.
- VRAM estimada para el modelo base en precision completa (fp16/bf16): aproximadamente 52 GB; con cuantizacion de 8 bits, en torno a 26 GB; con 4 bits, alrededor de 14-16 GB. Estas cifras son estimaciones basadas en el tamano del base, no datos publicados en la model card.
- GPU recomendadas para precision completa: A100 80GB, H100 80GB o configuraciones multi-GPU. Para cuantizacion de 4 bits, una RTX 4090 (24 GB) es suficiente para cargar el modelo, con margen limitado segun la longitud de contexto.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargarse junto al base mediante bibliotecas compatibles con transformers y PEFT; el autor publica una version GGUF independiente para Ollama, llama.cpp y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-StrictTS Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismTS | 26B totales / 4B activos (LoRA) | no disponible | 60,80% | Apache 2.0 | HF (adaptador PEFT + GGUF) |
| `google/gemma-4-26b-a4b-it` | 26B totales / 4B activos | no disponible | 42,40% | no disponible en la informacion | HF |
| Gemma-4-31B-IT | 31B | no disponible | 59,20% | no disponible en la informacion | HF |
| Qwen3.6-35B-A3B | 35B totales / A3B activos | no disponible | 24,80% | no disponible en la informacion | HF |
| Qwen3.8-27B | 27B | no disponible | 43,80% | no disponible en la informacion | HF |

El adaptador supera a todas las alternativas comparadas en la tarea especifica de TypeScript estricto, incluyendo modelos frontier de mayor tamano como GPT-OSS-120B (53,60%) y DeepSeek-V3.2 (46,80%), aunque la comparativa se limita a la tarea de evaluacion del autor y no a capacidades generales.

## Limitaciones y advertencias

- Sesgo de dominio: el adaptador esta especializado en TypeScript 5.7 estricto y Node.js 22; su rendimiento en otras tareas puede degradarse respecto al base.
- Entrenamiento y evaluacion sinteticos: la model card advierte explicitamente que las tareas son de modulo unico; aplicaciones web reales con frameworks externos, APIs del DOM y monorepos multi-paquete pueden no estar cubiertas.
- Idioma: solo ingles segun la model card; no se documenta soporte de castellano.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la verificacion por compilador mitiga errores de tipo pero no garantiza correccion funcional fuera de las pruebas.
- Licencia: Apache 2.0 para el adaptador; la licencia del modelo base no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente (creado el 23 de diciembre de 2026) y carece de validacion independiente por la comunidad.
- Requiere cargar el modelo base completo: el adaptador por si solo no es desplegable; el coste de inferencia corresponde al base de 26B parametros.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTS
- Version GGUF para Ollama, llama.cpp y LM Studio: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTS-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
