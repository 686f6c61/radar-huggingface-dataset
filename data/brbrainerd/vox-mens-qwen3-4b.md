# brbrainerd/vox-mens-qwen3-4b

## Resumen

Vox MENS Qwen3-4B es un adaptador QLoRA publicado por el usuario brbrainerd sobre el modelo base Qwen/Qwen3-4B. Forma parte de la familia "Vox MENS", un conjunto de adaptadores entrenados para que distintos modelos base aprendan a generar código en Vox, un lenguaje de programacion propio del ecosistema Vox (voxlang.org). El modelo se distribuye como adaptador (no como pesos completos) y esta etiquetado como "superseded" por la propia line-up posterior Vox Mens Qwen3.5/Qwen3.8, que abarca desde 0,8B hasta 27B.

El adaptador esta pensado para la generacion de codigo Vox en modo no-thinking, con verificaciones de regresion en modo thinking sobre conjuntos de matematicas y razonamiento. El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador LoRA sobre un modelo de 4B en lugar de un checkpoint completo.

Es relevante ahora como pieza de un ecosistema de lenguajes DSL especializados: demuestra el patron "hub-and-spoke" donde un modelo base generalista se especializa mediante QLoRA en un lenguaje concreto, y sirve como referencia historica y de compatibilidad hacia atras dentro de la familia Vox Mens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B) + adaptador QLoRA |
| Parametros totales | 4B (modelo base Qwen3-4B); el adaptador anade un numero no disponible de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; el repo solo contiene el adaptador) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT sobre Qwen3-4B (libreria `vox`, basada en candle); no se distribuyen safetensors completos ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA sobre Qwen/Qwen3-4B (revision 1cfa9a7208912126459214e8b04321603b3df60c). La arquitectura subyacente es la de Qwen3-4B, un transformer denso de 4 mil millones de parametros; el adaptador anade capas de bajo rango entrenadas para la generacion de codigo en el lenguaje Vox. La libreria declarada es `vox`, construida sobre candle (framework de tensores en Rust), y el adaptador se etiqueta con `spoke-vox-lang`, lo que indica su papel como "spoke" especializado dentro de un esquema hub-and-spoke sobre el modelo base.

El entrenamiento se realizo con QLoRA. El pico de memoria medido durante el entrenamiento fue de 28280 MiB, segun el `run_summary` citado en la model card. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible. El autor declara que el adaptador corrige 10 de 52 items de un banco held-out y rompe 1, lo que da una idea del alcance y de la agresividad del ajuste. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de codigo en el lenguaje Vox: funciones, acciones, control de flujo y estructuras del lenguaje (ver ejemplos de selection sort, bubble sort y definicion de acciones en la model card).
- Modo thinking: el adaptador conserva la capacidad de razonamiento del modelo base, con verificaciones de regresion sobre GSM8K, MATH500 y un conjunto propio `vox_think`.
- Generacion de texto general heredada del modelo base Qwen3-4B.
- Capacidad de razonamiento matematico en modo thinking (segun las metricas declaradas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles en la declaracion del modelo.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de funciones Vox en pipelines de desarrollo: el adaptador esta entrenado especificamente para producir codigo Vox sintacticamente valido, por lo que puede usarse para autocompletar o generar funciones a partir de descripciones en lenguaje natural, como muestran los ejemplos de ordenacion del repositorio.
- Migracion de codigo hacia Vox: dado un fragmento en otro lenguaje o una especificacion, el modelo puede emitir la version Vox correspondiente, aprovechando el ajuste sobre el lenguaje destino.
- Asistente de documentacion de Vox: generar ejemplos de uso y fragmentos ilustrativos para la documentacion del lenguaje, con la ventaja de que el modelo conoce la sintaxis concreta (`fn`, `to`, `let mut`, `while`, `len`).
- Entrenamiento y evaluacion de modelos especializados: sirve como referencia para reproducir el patron hub-and-spoke con QLoRA sobre un modelo base de 4B, util para equipos que quieran especializar modelos en DSLs propios.
- Verificacion de regresion en razonamiento: al conservar el modo thinking, puede usarse como punto de control para detectar degradacion en matematicas y razonamiento tras un ajuste de dominio.
- Entornos con memoria unificada limitada: con un pico de entrenamiento de 28280 MiB, el adaptador es adecuado para estaciones de trabajo o portatiles con memoria unificada generosa, donde un modelo mayor no cabria.
- Compatibilidad hacia atras: al estar marcado como "superseded", sigue disponible para pulls de fallback en sistemas que ya dependian de esta version concreta del adaptador.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generacion de codigo Vox | Vox held-out bench (52 items) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,25 |
| Regresion de razonamiento (thinking) | gsm8k_think (128 items) | accuracy | 0,8047 |
| Regresion de razonamiento (thinking) | math500_think (128 items) | accuracy | 0,5156 |
| Regresion de razonamiento (thinking) | vox_think (128 items) | accuracy | 0,7969 |

Ademas, la model card indica que de los 52 items del banco held-out el adaptador corrige 10 y rompe 1 respecto al modelo base. El modelo base Qwen3-4B falla en el ejemplo `humaneval_vox_050_selection_sort` (no parsea, conteo 6) mientras que el adaptador lo supera.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo base de 4B en precision completa requiere del orden de 8-16 GB, pero el adaptador en si es ligero (0,2 GB de repo).
- Pico de memoria de entrenamiento medido: 28280 MiB (segun `run_summary` de la model card).
- GPU recomendadas: no disponibles de forma explicita. Por el pico de entrenamiento, se necesitan GPU con al menos 28 GB de memoria para reproducir el entrenamiento (A100 40GB, A6000, o similares); para inferencia, una RTX 4090 o superior seria suficiente en principio, aunque no se confirma en la informacion.
- Cabe en GPU de consumo: probablemente en RTX 4090 y tarjetas con 24 GB o mas, pero no confirmado por el autor.
- Opciones de despliegue: la libreria declarada es `vox` (basada en candle). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| brbrainerd/vox-mens-qwen3-4b | 4B (base) + adaptador QLoRA | No disponible | Apache 2.0 | Hugging Face (adaptador) | Especializado en Vox; marcado como superseded |
| Qwen/Qwen3-4B (base) | 4B | No disponible | Apache 2.0 | Hugging Face | Modelo generalista; falla en los ejemplos de Vox mostrados |
| Vox Mens Qwen3.5 / Qwen3.8 (0,8B-27B) | 0,8B-27B | No disponible | No disponible | Hugging Face (vox-foundation) | Line-up sucesora que reemplaza a este adaptador |

No se dispone de datos de benchmarks comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como "superseded": el autor recomienda la line-up Vox Mens Qwen3.5/Qwen3.8 para nuevos usos; este adaptador se conserva solo por compatibilidad.
- Es un adaptador, no un modelo completo: requiere cargar Qwen/Qwen3-4B como base y aplicar el adaptador; no funciona de forma autonoma.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Benchmarks no verificados: todas las metricas del model-index tienen `verified: false` y provienen del propio autor.
- pass@1 de 0,25 en el banco held-out: tres de cada cuatro items no se resuelven, lo que limita su uso en produccion sin supervision.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas.
- Sesgos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3-4B.
- Limitaciones de contexto: la longitud de contexto no se especifica; no debe asumirse la del modelo base sin confirmacion.
- El ajuste puede degradar capacidades generales: el autor reporta 1 item roto de 52, lo que sugiere un riesgo acotado pero real de regresion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Referencia de modelos Vox Mens: https://voxlang.org/reference/mens-models/
- Indice Vox Mens: https://huggingface.co/vox-foundation/vox-mens-index
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Suite de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Corpus de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
