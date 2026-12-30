# abooka8/ITER-5-Qwen3-4B-NeuralMemory

## Resumen

ITER-5 · Qwen3-4B Neural Memory (v8.1) es un experimento de memoria de trabajo neuronal hibrida construido sobre un backbone Qwen3-4B completamente congelado (`abooka8/ITER-5-Qwen3-4B-v0.1`). Lo desarrolla el usuario abooka8 y se publica bajo licencia Apache 2.0 con un runtime Python propio (no compatible con las librerias estandar de inferencia). El modelo anade modulos neuronales de muy pocos parametros (unos 225.000 en total) que se encargan del enrutamiento de intencion, direccionamiento de variables, kernels booleanos, comparaciones y saltos asociativos clave-valor, mientras que el backbone aporta los logits base cuando el router se abstiene.

El objetivo no es competir en lideratos generales de modelos de menos de 5B, sino demostrar que una capa de memoria neuronal ligera puede resolver de forma determinista y verificable tareas estructuradas (trazas de programa, booleanos anidados, referencias de discurso, consultas de mapa) con una tasa de acierto muy superior a la del donante congelado. Es relevante para investigadores interesados en arquitecturas hibridas entre transformers congelados y modulos de memoria externos, y para quien necesite extraccion estructurada reproducible con trazabilidad de pesos.

La evaluacion se realiza sobre conjuntos sinteticos en ingles y ruso, no sobre benchmarks generales, y el autor no reclama superioridad frente a modelos de proposito general. El repositorio ocupa 0,1 GB porque el backbone (unos 8,1 GB en FP32) se descarga aparte en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-4B congelado + capa de memoria neuronal hibrida (looped transformer, retrieval) |
| Parametros totales | 4.046.122.953 (4.045.897.728 del backbone + ~225.225 de modulos de memoria) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el runtime usa FP32/FP16 segun PyTorch; no se documentan formatos cuantizados) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (backbone y celdas de memoria), .pt (estado de runtime y metadatos) |

## Arquitectura y entrenamiento

El modelo parte de un donante Qwen3-4B congelado al 100% (`code/model.py`, `code/budget.py`, `weights/loop_k1_4500.safetensors`), al que se le superponen modulos neuronales de entrenamiento ligero: `gate4` (compuerta de lectura de 161.289 parametros en FP32), `time8` (cabeza lineal de 61.446 parametros), `CP16` (registros factorizados de rango 16 con 528 parametros congelados), `Pointer` (MLP 11->32->1 con 417 parametros), `Logic` (kernel 4x2x2x2 con 32 parametros), `CompareCell` (MLP 20->48->6 con 1.302 parametros) y `AssocHopCell` (celda de salto clave-valor equivariante a permutaciones con MLP de parada, 211 parametros). Estos modulos se entrenaron exclusivamente con supervision sintetica elemental.

Junto a los modulos neuronales existen parsers deterministas escritos en Python (`syntax8.py`, `logic8.py`, `story8.py`, `kv8.py`, `access8.py`) que realizan extraccion de AST, shunting-yard para booleanos, gramatica de discurso y parseo de mapas, sin pesos aprendidos. El flujo de inferencia es: el router decide si la consulta pertenece a una de las categorias soportadas; si es asi, los modulos de memoria calculan la respuesta y mezclan los logits en espacio logaritmico en float32 (`mix_logits` / `generate_text`); si el router se abstiene, se devuelven los logits del donante sin modificacion alguna. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto con el backbone Qwen3-4B cuando el router no interviene (ruta de bypass bit-exacta respecto al donante).
- Extraccion estructurada mediante parsers deterministas: AST de programas con `if/else`, operadores `**` y `var-op-var`, evaluacion booleana con shunting-yard, gramatica de discurso y parseo de mapas.
- Enrutamiento de intencion basado en celdas neuronales (`gate4`, `time8`, `CP16`) para decidir si aplicar memoria o derivar al donante.
- Razonamiento booleano anidado con kernel `Logic` 4x2x2x2.
- Comparaciones estructuradas con `CompareCell`.
- Saltos asociativos clave-valor con `AssocHopCell`, equivariante a permutaciones (`max_perm_diff=0.0`).
- Traversal de mapas de hasta 64 simbolos y 32 saltos.
- Capacidad de abstencion: en los controles sin respuesta de las suites evaluadas, el router lee 0 veces sobre 232 en new9, new7 y 4-6 veces sobre 232 en nuevas variantes.
- Soporte bilingue de facto: instrucciones y evaluacion en ingles y ruso.
- Generacion multi-token cubierta en el smoke test (no solo primer token).

## Casos de uso

- Evaluacion academica de memorias neuronales hibridas: comparar el comportamiento del donante congelado frente a la capa de memoria en tareas sinteticas de trazado de programas y evaluacion booleana, usando las suites new5-new9 como referencia reproducible. Es adecuado porque el repositorio expone `stress8.py` y `smoke_test.py` con 50.000 casos aleatorios en CPU.
- Extraccion estructurada de consultas sobre mapas o tablas de enrutamiento: el parser `map parser` y `AssocHopCell` recorren hasta 64 simbolos y 32 saltos, por lo que encaja en tareas de lookup determinista sobre grafos pequenos.
- Evaluacion de evaluadores booleanos anidados: el kernel `Logic` 4x2x2x2 y el shunting-yard de `code/logic8.py` resuelven expresiones con `if/else`, `**` y operaciones var-a-var sin depender de logits del backbone.
- Estudio de mecanismos de abstencion y routed generation: el modelo permite medir exactamente cuantas veces el router se activa en controles negativos (0/232 en new9) y comparar con la ruta de bypass.
- Investigacion de arquitecturas equivariantes a permutaciones: `AssocHopCell` sirve como caso de estudio de celdas que garantizan `max_perm_diff=0.0` en tareas de salto KV.
- Reproducibilidad bajo revisiones fijadas: el `config_manifest.json` fija las revisiones del donante y del tokenizer y soporta un variables de entorno (`ITER5_DONOR_DIR`, `ITER5_TOK_PATH`) para ejecucion offline con snapshots locales.
- Demo didactica de uso de runtime personalizado: `demo.py --generate` con entrada `Map: a -> b, b -> k3` devuelve `k3`, y `--off` ejecuta la ruta del donante para comparacion directa.

## Benchmarks y rendimiento

Evaluacion sobre suites sinteticas propias en ingles y ruso (metrica de primer token y valor exacto; no es calidad de generacion libre).

| Suite | Filas | Puntuadas | Donante, primer token | Memoria, primer token | Memoria, valor exacto | Activaciones en controles sin respuesta |
|---|---:|---:|---:|---:|---:|---:|
| new9 | 700 | 468 | 141 | 448 | 448 | 0 / 232 |
| new8 | 900 | 600 | 163 | 576 | 576 | 4 / 300 |
| new5 | 700 | 468 | 128 | 462 | 462 | 6 / 232 |
| new6 | 700 | 468 | 138 | 462 | 462 | 6 / 232 |
| new7 | 700 | 468 | 143 | 450 | 450 | 0 / 232 |
| blind7b | 700 | 468 | 141 | 450 | 450 | 6 / 232 |

Notas del autor: new9 se mantuvo fuera del entrenamiento de v8.1 y sirve como comprobacion de regresion; new8 informo las correcciones y es diagnostico. El puntaje de new8 conserva 20 errores conocidos en las etiquetas congeladas para nodos penultimos de mapa (generador y fuente del segundo par de ultimo borde en lugar del ultimo). Ademas se ejecutaron 2.637 prompts de regresion previos cuyos conteos brutos aparecen en el manifiesto. No se comparan estos resultados con otros modelos de proposito general.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros estandar.

## Requisitos de hardware

- VRAM/FAM estimada: el backbone pesa unos 8,1 GB en FP32 y se carga completo en memoria durante el arranque; conviene reservar al menos 12-16 GB de RAM del sistema, y en GPU la inferencia se ejecuta en FP16/FP32 segun PyTorch CUDA, por lo que 16 GB de VRAM es el minimo practico.
- GPUs validadas en las comprobaciones de lanzamiento: V100, con PyTorch 2.14.1 y Transformers 5.27.1 (segun la model card).
- GPU recomendadas: V100 validada; por tamano del backbone, seria razonable A100, H100 o RTX 4090, pero eso no esta documentado por el autor.
- Consumer GPU: 24 GB (RTX 3090/4090) es probablemente suficiente para FP16; no se documenta cuantizacion que reduzca por debajo de 16 GB.
- Opciones de despliegue: runtime Python propio (`python -B demo.py --device cuda:0 --generate`, `smoke_test.py`, `stress8.py`). No se documenta vLLM, llama.cpp, Ollama ni TGI, y la libreria declarada es `custom`, por lo que no se garantiza interoperabilidad con esos motores.
- Latencia y throughput: no disponible (no se publican mediciones).
- Los modulos de memoria y parsers corren en CPU: 50.000 casos aleatorios de estres se ejecutaron en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ITER-5 · Qwen3-4B Neural Memory (v8.1) | 4.046.122.953 | no disponible | 448/468 en new9 (valor exacto) | Apache 2.0 | Hugging Face, runtime custom |
| abooka8/ITER-5-Qwen3-4B-v0.1 (donante) | ~4.045.897.728 | no disponible | 141/468 en new9 (primer token) | no disponible | Hugging Face |
| Qwen3-4B (base) | ~4B | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion |
| Otros modelos de memoria neuronal hibrida | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos frente a modelos de proposito general; el autor indica que la comparativa con otros modelos no procede.

## Limitaciones y advertencias

- El enrutamiento puede fallar o dispararse en preguntas fuera de alcance.
- La ruta de bypass deja los logits intactos y el donante puede generar una respuesta incorrecta.
- La gramatica determinista restringe la sintaxis de programas, las referencias de discurso y las consultas de mapa; el traversal de mapa se limita a 64 simbolos y 32 saltos.
- Es posible un fallback al donante ante referencias ambiguas o consultas no soportadas.
- La evaluacion es sobre tareas sinteticas; no mide calidad de generacion libre ni capacidades generalistas del backbone.
- El PESO de los modulos de memoria solo (.pt y safetensors de celdas) no es suficiente para ejecutar la demo; se necesita el runtime completo y el backbone descargado aparte (~8,1 GB).
- El codigo incluye helpers de desarrollo que dependen de artefactos de entrenamiento, no destinados a produccion.
- El propio autor declara que no reclama ni demuestra liderazgo general en el rango <5B.
- Idiomas limitados a en y ru segun la model card; no hay garantia de comportamiento en castellano.
- El repositorio solo ocupa 0,1 GB por contener runtime y celdas, no los pesos del backbone.
- Riesgo de alucinacion del donante en celdas o intenciones no enrutadas; no se documentan sesgos conocidos.
- Licencia Apache 2.0 permite uso comercial, pero el backbone tiene su propia licencia (no detallada en la informacion disponible) y debe verificarse antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory
- Donante base: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-v0.1
- Manifiesto de configuracion y demos: archivo `config_manifest.json` dentro del repositorio del modelo.
- Scripts de evaluacion: `demo.py`, `smoke_test.py`, `stress8.py` dentro del repositorio del modelo.
