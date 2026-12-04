# brbrainerd/vox-mens-qwen3.5-2b

## Resumen

Vox Mens 2B es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario brbrainerd y publicado bajo el paraguas de la iniciativa Vox Foundation. Su proposito es especializar un modelo compacto de 1.881.825.088 parametros en la generacion y reparacion de codigo del lenguaje Vox (`.vox`), un lenguaje full-stack en el que un unico fichero define tablas de base de datos, consultas y mutaciones de backend, componentes de interfaz web y flujos de trabajo que compilan a Rust y TypeScript.

El problema que aborda es concreto: al ser Vox un lenguaje mas reciente que los mainstream, los modelos generalistas tienden a producir sintaxis de Rust o TypeScript que no compila. Este ajuste se entrena sobre ejemplos `.vox` verificados para que el modelo genere funciones, tablas y bloques `@test` validos de forma local en Windows, Linux o macOS, con bajo consumo de memoria.

La relevancia practica esta en su tamano: con cerca de 1.9 mil millones de parametros puede ejecutarse junto al editor y el navegador en portatiles y GPU de gama de entrada, o servirse mediante vLLM y Ollama. El autor declara un salto en su benchmark interno de 0/52 (0,0 %) en el modelo base a 39/52 (75,0 %) de pass@1 con el ajuste. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (tag `qwen3_5_text`, con `gated-delta-networks` segun tags) |
| Parametros totales | 1.881.825.088 (aprox. 1,9 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo incluye safetensors y PEFT |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + adaptadores PEFT (repo de 11,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`) y se ajusta mediante QLoRA con RSLoRA, segun los tags de la model card. La arquitectura heredada es un transformer de la familia Qwen3.5, con la etiqueta `gated-delta-networks` que sugiere componentes de atencion lineal de tipo Gated Delta Net en la pila del modelo base. El pico de memoria medido durante el entrenamiento QLoRA de la variante 2B fue de 22.537 MiB, dato recogido en el `run_summary` del autor.

El ajuste se orienta a la generacion de codigo Vox verificado: funciones, tablas de base de datos, consultas, mutaciones y bloques de test. Los datasets asociados son `vox-foundation/vox-mens-data-vox-lang` y el de evaluacion `vox-foundation/vox-mens-eval-vox-lang-bench`. La model card menciona un control de regresion en modo razonamiento (thinking) sobre porciones de 128 elementos de GSM8K, MATH500 y un conjunto propio `vox_think`, lo que indica que el entrenamiento preserva parcialmente las capacidades de razonamiento del modelo base. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo en Vox (`.vox`): funciones, tablas de base de datos, consultas, mutaciones, componentes de interfaz y flujos de trabajo.
- Reparacion de codigo Vox existente que no compila.
- Generacion de bloques `@test` con aserciones (`assert`) para pruebas unitarias.
- Modo razonamiento (thinking) heredado de Qwen3.5, con etiquetas think, segun los controles de regresion declarados.
- Generacion de texto conversacional en ingles.
- Compatibilidad con endpoints OpenAI a traves de Hugging Face Inference Providers (`:auto`, `:featherless-ai`).
- Despliegue local con Ollama, vLLM, TGI y inferencia en Python con transformers.
- Soporte de ejecucion en Candle (tag `candle`), lo que permite inferencia en Rust.
- No se declara soporte de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de funciones Vox en el editor: el modelo redacta funciones `.vox` con tipos explicitos (`fn nombre(a: int) to int`), lo que permite autocompletar o crear esqueletos de codigo directamente desde el IDE sin salir del portatil.
- Creacion de tablas y consultas de base de datos: dado un requisito en lenguaje natural, produce la definicion de tabla y la consulta o mutacion asociada en un unico fichero `.vox`, reduciendo el error de sintaxis tipico de modelos generalistas.
- Generacion de tests unitarios: escribe bloques `@test` con llamadas a funciones y aserciones, util para cubrir codigo Vox recien escrito en pipelines de integracion continua.
- Reparacion de codigo que no compila: al recibir un fragmento Vox con errores, el modelo lo corrige segun los ejemplos verificados de su dataset de entrenamiento.
- Asistente local de bajo consumo: con menos de 2 B de parametros, puede ejecutarse con Ollama junto al navegador y el editor en portatiles Windows, Linux o macOS, sin depender de APIs en la nube.
- Servicio de alto rendimiento por lotes: mediante `vllm serve` se puede desplegar para procesar lotes de generacion de codigo Vox en un servidor con GPU de gama media.
- Integracion en flujos de CI/CD: a traves de la API compatible con OpenAI de Hugging Face, se puede invocar desde scripts de validacion para generar o reparar codigo antes de compilar.
- Prototipado rapido en el playground: el Space `vox-foundation/vox-mens-playground` permite probar el modelo sin infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Generacion de codigo Vox | Vox held-out bench (52 items) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,7500 (39/52) |
| Control de regresion en razonamiento (thinking) | gsm8k_think (128 items) | accuracy | 0,5391 |
| Control de regresion en razonamiento (thinking) | math500_think (128 items) | accuracy | 0,3359 |
| Control de regresion en razonamiento (thinking) | vox_think (128 items) | accuracy | 0,4062 |

La model card indica ademas que el modelo base Qwen3.5-2B obtenia 0/52 (0,0 %) en el mismo benchmark held-out de codigo Vox antes del ajuste. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,9 B de parametros, en precision completa (fp16) requeriria en torno a 3,8 GB solo para pesos, y menos de 2 GB en cuantizacion de 4 bits (estimacion orientativa, no declarada por el autor).
- Memoria de entrenamiento: el autor reporta un pico de 22.537 MiB durante el ajuste QLoRA de la variante 2B.
- GPU recomendadas: no declaradas; por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 y en GPU de datacenter (A100, H100) para despliegues por lotes.
- Cabe en GPU de consumo: si, segun el diseno del modelo orientado a portatiles y GPU de gama de entrada.
- Opciones de despliegue: Ollama (`ollama run hf.co/vox-foundation/vox-mens-qwen3.5-2b`), vLLM (`vllm serve`), TGI, transformers en Python, Candle y Hugging Face Inference Providers (`:auto`, `:featherless-ai`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card menciona variantes del mismo proyecto (0.8B, 2B, 4B y 9B) pero no ofrece datos comparativos de rendimiento entre ellas ni con modelos de otros desarrolladores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vox Mens 2B | 1,9 B | no disponible | Apache 2.0 | Hugging Face, Ollama, vLLM |
| Vox Mens 0.8B | no disponible | no disponible | no disponible | mencionado en la model card |
| Vox Mens 4B | no disponible | no disponible | no disponible | mencionado en la model card |
| Vox Mens 9B | no disponible | no disponible | no disponible | mencionado en la model card |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las variantes 0.8B, 4B y 9B en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo declara unicamente ingles (`en`); no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Especializacion estrecha: esta entrenado para Vox; su rendimiento en lenguajes generalistas puede degradarse respecto al modelo base Qwen3.5-2B.
- Riesgo de alucinacion: como todo modelo generativo, puede producir APIs o sintaxis Vox inexistentes; los ejemplos de la model card incluyen al menos una salida dudosa (la funcion `nth_prime` del ejemplo "Nth prime" no calcula correctamente el n-esimo primo), lo que refuerza la necesidad de validar el codigo generado con el compilador.
- Resultados no verificados: los benchmarks del model-index tienen `verified: false` y proceden del propio autor; no hay evaluacion independiente.
- Contexto: no se declara la longitud de contexto soportada, lo que impide planificar tareas que requieran ventanas largas.
- Cuantizacion: no se documentan formatos GGUF ni cuantizaciones oficiales; el despliegue con Ollama puede requerir conversion manual.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B debe cumplir su propia licencia, no detallada en la informacion disponible.
- Fecha de publicacion futura (noviembre de 2026) y muy pocas descargas (342) y likes (0): ecosistema practicamente sin validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Documentacion de modelos Mens (estado y hub-and-spoke): https://voxlang.org/reference/mens-models/
- Lenguaje Vox: https://voxlang.org
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Dataset de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
