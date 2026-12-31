# brbrainerd/vox-mens-qwen3.5-4b

## Resumen

Vox Mens 4B es un modelo de generacion de texto especializado en el lenguaje de programacion Vox (`.vox`), un lenguaje orientado a ficheros full-stack que combina esquema de base de datos, consultas en vivo, mutaciones, vistas web y flujos de trabajo en un unico fichero. Lo desarrolla la organizacion `brbrainerd` (con datasets y playground asociados a `vox-foundation`) como fine-tuning del modelo base `Qwen/Qwen3.5-4B`.

El modelo resuelve un problema muy concreto: que un desarrollador con un portatil o sobremesa de gama media pueda editar y generar ficheros `.vox` completos y tipados localmente, sin depender de llamadas a la nube. La propuesta es un fine-tuning verificado por compilador que convierte un modelo generico de codigo de 4B en uno que emite `.vox` que pasa el chequeo de tipos en el primer intento, con un salto declarado del 1,9 % al 80,8 % de pass@1 en el banco held-out de 52 items.

Su relevancia ahora es doble: por un lado es un ejemplo de especializacion vertical sobre un modelo pequeno (QLoRA/rsLoRA) y, por otro, el modelo soporta modo thinking, tool calling y despliegue en `vllm`, `candle` y transformers, lo que lo hace practicable en entornos de investigacion sobre generacion de codigo asistida por compilador. El tag `gated-delta-networks` apunta a una arquitectura hibrida con atencion lineal en el backbone heredado de Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con gated delta networks (herencia del backbone Qwen3.5) |
| Parametros totales | 4B (denominacion del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible de forma explicita; el entrenamiento uso QLoRA y rsLoRA, lo que implica adaptadores de baja precision para el ajuste |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (standalone + PEFT) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y se ajusta mediante QLoRA con rsLoRA. Esto implica que el backbone queda congelado y solo se entrenan adaptadores de bajo rango, lo que reduce de forma drastica el coste de entrenamiento: la propia model card reporta un pico medido de 42 708 MiB de memoria en QLoRA para la variante de 4B. La arquitectura subyacente se etiqueta como `gated-delta-networks`, un mecanismo de atencion lineal que sustituye parte de la atencion cuadratica clasica y reduce el coste de inferencia en contextos largos.

Los datos de entrenamiento provienen del dataset `vox-foundation/vox-mens-data-vox-lang` y la evaluacion se realiza sobre `vox-foundation/vox-mens-eval-vox-lang-bench`. El detalle clave es que el ajuste es "compiler-checked": las muestras se filtran o verifican contra el compilador de Vox, de modo que el modelo aprende a producir codigo que pasa el chequeo de tipos. El numero total de tokens de entrenamiento, la composicion exacta del dataset y si hubo RLHF o DPO no se especifican en la informacion disponible. La model card incluye ejemplos de widget con funciones tipadas en Vox (primalidad, busqueda binaria, merge de listas ordenadas) que muestran el estilo de codigo objetivo.

## Capacidades

- Generacion de codigo en Vox (`.vox`) tipado: funciones con firmas `fn nombre(args) to tipo`, `let mut`, `while`, `list[int]`, `unwrap()`, etc.
- Generacion de ficheros full-stack completos: esquema de base de datos, consultas, mutaciones, vistas web y flujos de trabajo en un unico fichero.
- Modo thinking independiente del de codigo: la card indica que la generacion de codigo desactiva el scratchpad (`enable_thinking=False`) para devolver fuente `.vox` limpia, manteniendo las etiquetas think intactas para preguntas de planificacion.
- Razonamiento matematico en modo thinking (evaluado en gsm8k_think y math500_think).
- Conversacion multi-turno (tag `conversational`).
- Integracion con motores de inferencia tipo OpenAI: tags `vllm` y `endpoints_compatible`, y ejemplo de uso con el router de Hugging Face Inference Providers (`:auto` o `:featherless-ai`).
- Tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: no, el modelo declara unicamente `en`.

## Casos de uso

- Generacion de ficheros `.vox` completos en el editor: el modelo recibe una especificacion en lenguaje natural y devuelve un `.vox` con tablas, consultas, mutaciones y vistas. Es adecuado porque el fine-tuning esta verificado contra el compilador y alcanza 42/52 pass@1 en el banco held-out, lo que permite un bucle de edicion local sin esperar a una API en la nube.
- Reparacion de codigo Vox que no compila: dado un fragmento con errores de tipo, el modelo puede regenerarlo con firmas correctas (`to int`, `return false`, etc.). Los ejemplos de la card muestran ese patron de tipado estricto, util en tareas de refactor asistido.
- Autocompletado y borradores de funciones algorítmicas en Vox en una maquina de desarrollador: busqueda binaria, primalidad, merge de listas, etc. El modelo devuelve directamente la fuente sin ruido de scratchpad al desactivar thinking, por lo que encaja en un plugin de IDE que espera texto plano.
- Asistente local para desarrolladores con poco presupuesto de GPU: al ser un 4B con adaptadores PEFT, se puede servir en un portatil con GPU de gama media o en CPU con cuantizacion, segun la propia card ("modest developer machines").
- Evaluacion e investigacion sobre generacion de codigo guiada por compilador: el modelo permite reproducir el experimento de especializacion con QLoRA/rsLoRA sobre un modelo base publico y comparar el pass@1 antes y despues del ajuste con el banco de 52 items.
- Integracion en pipelines de generacion de codigo con cliente compatible con API OpenAI: el tag `endpoints_compatible` y el ejemplo de la card con `router.huggingface.co/v1` permiten sustituir un modelo propietario en un flujo existente sin reescribir el cliente.
- Planificacion de tareas en modo thinking: mantener el scratchpad activo para preguntas de diseno o descomposicion de problemas, y desactivarlo para la fase de escritura de codigo, alternando ambos modos en la misma sesion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false` en el model-index):

| Benchmark | Dataset | Metrica | Resultado |
|---|---|---|---|
| Vox code generation | Vox held-out bench (52 items) | pass@1 (`qwen3_non_thinking_codegen_v1`) | 0,8077 (42/52) |
| Reasoning regression check (thinking) | gsm8k_think (slice de 128 items) | accuracy | 0,8125 |
| Reasoning regression check (thinking) | math500_think (slice de 128 items) | accuracy | 0,5234 |
| Reasoning regression check (thinking) | vox_think (slice de 128 items) | accuracy | 0,6719 |

La model card compara el pass@1 held-out del modelo afinado con el del punto de partida: 1/52 (1,9 %) pasa a 42/52 (80,8 %), un salto de casi 79 puntos porcentuales atribuido al fine-tuning verificado por compilador. No se han publicado resultados de MMLU, HumanEval ni GSM8K completo en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia en pesos standalone no cuantizados: el repositorio ocupa 17,6 GB, de los cuales los safetensors del modelo base de 4B constituyen el grueso (sin cuantizar, se estima en el orden de 8-9 GB en bf16 por los 4B de parametros, aunque el dato no se declara). Con cuantizacion a 4 bits cabe en torno a 2,5-3 GB, cifras estimadas, no declaradas por el autor.
- Memoria pico de entrenamiento QLoRA declarada: 42 708 MiB, lo que exige una GPU de 48 GB (A6000, A100 48/80 GB, H100) para reproducir el ajuste.
- GPU recomendadas para inferencia: cualquier GPU con 4-8 GB de VRAM efectiva segun cuantizacion; la card orienta el modelo a portatiles y sobremesas de desarrollador con memoria "modesta", sin enumerar modelos concretos.
- Cabe en GPU de consumo: si, en principio en RTX 3060/4060 Ti 8 GB con pesos en 4 bits, y en CPU con cuantizacion; no hay datos de latencia declarados que lo confirmen.
- Opciones de despliegue: `vllm` (tag explicito), `candle` (tag explicito), transformers con adaptadores PEFT, y endpoint remoto via Hugging Face Inference Providers (`:auto` o `:featherless-ai`) con cliente OpenAI-compatible. Tambien existe un Space de playground (`vox-foundation/vox-mens-playground`). No se mencionan ollama ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 4B | 4B (sin verificar) | no disponible | Vox (`.vox`), codigo guiado por compilador | apache-2.0 | Hugging Face + Space de playground |
| Vox Mens 2B | 2B (mencionado) | no disponible | Vox (`.vox`), para maquinas mas ligeras | no disponible | mencionado en la card, no enlazado |
| Vox Mens 9B / 27B | 9B / 27B (mencionados) | no disponible | Vox (`.vox`), para logica mas dificil | no disponible | mencionados en la card, no enlazados |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | proposito general, multilingue | no disponible en esta ficha | Hugging Face |

La familia Vox Mens se posiciona por tamano (2B, 4B, 9B, 27B) y la card sugiere reservar el 4B como opcion "por defecto" en portatiles, subir a 9B o 27B para logica compleja y delegar la planificacion global a un modelo en la nube. Frente al modelo base Qwen3.5-4B, la diferencia es la especializacion en Vox y el salto de pass@1 declarado; los datos de contexto o licencia del modelo base no estan disponibles en la informacion proporcionada y por tanto no se comparan numericamente.

## Limitaciones y advertencias

- El modelo esta especializado en Vox; su utilidad fuera de `.vox` o de tareas generales no esta documentada y podria degradarse respecto al base Qwen3.5-4B.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tomarse como indicativos.
- El banco de codigo held-out tiene solo 52 items, y las pruebas de razonamiento son slices de 128 items, tamanos pequenos con alta varianza estadistica.
- Solo soporta ingles (`en`): no hay declaracion de soporte multilingue.
- La longitud de contexto no esta documentada; conviene no asumir ventanas largas a pesar del mecanismo de gated delta networks heredado.
- El recuento de parametros no esta verificado y el repositorio pesa 17,6 GB, por lo que no se debe inferir VRAM a partir del nombre "4B" sin medir.
- Tareas de tool calling o funcionalidad de agente no aparecen documentadas en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero el modelo base `Qwen/Qwen3.5-4B` tiene su propia licencia cuya compatibilidad no se detalla aqui.
- Riesgo de alucinacion en APIs, librerias o construcciones de Vox no vistas en el corpus de entrenamiento; el filtro del compilador reduce pero no elimina este riesgo.
- El comportamiento en modo thinking activado puede introducir latencia y tokens extra; para generacion de codigo la card recomienda explicitamente desactivarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Space de playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Documentacion de Vox: https://voxlang.org
- Referencia de modelos Mens (estado y leyenda de hub-and-spoke): https://voxlang.org/reference/mens-models/
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Dataset de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
