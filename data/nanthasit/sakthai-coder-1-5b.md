# Nanthasit/sakthai-coder-1.5b

## Resumen

SakThai Coder 1.5B es un ajuste fino de Qwen2.5-Coder-1.5B-Instruct desarrollado por el usuario Nanthasit, empaquetado como un unico fichero GGUF en cuantizacion Q4_K_M y orientado a inferencia offline sobre CPU. Pertenece a la rama "coder" de la familia SakThai, una coleccion de modelos pequenos (0.5B, 1.5B y 3B) centrados en generacion de codigo y tool calling.

El modelo resuelve dos necesidades concretas: escribir codigo (generacion, completado, correccion de errores y refactorizaciones pequenas) y emitir llamadas a herramientas en JSON valido, todo ello sin GPU y con un consumo de memoria inferior a 1,2 GB. Con 1.777.088.000 parametros, es una opcion viable para portatiles modernos, entornos con CPU limitada y despliegues aislados.

Su relevancia actual radica en la combinacion de tamano reducido, licencia Apache 2.0 y soporte nativo de llama.cpp/Ollama, lo que permite integrar asistencia de codigo y agentes sencillos en maquinas sin acelerador grafico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (configuracion de ejemplo en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de 1.777 millones de parametros especializado en codigo. Sobre esa base se aplico un ajuste fino supervisado orientado a instrucciones de codigo y a la generacion de llamadas a herramientas en formato JSON, utilizando los conjuntos de datos SakThai: combined-v6, combined-v7, bench-v2 e irrelevance-supplement.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El unico cambio destacado respecto al modelo base es la cuantizacion a GGUF Q4_K_M para reducir el consumo de memoria y habilitar la ejecucion en CPU.

## Capacidades

- Generacion y completado de codigo en lenguajes habituales (Python, JavaScript, etc.), con ejemplos en la model card para funciones como palindromos o busqueda binaria.
- Correccion de errores y refactorizaciones pequenas.
- Generacion de llamadas a herramientas / function calling en JSON valido, con soporte para bloques de herramientas indicados en el prompt.
- Razonamiento en un solo turno y conversaciones de tipo instruct.
- Inferencia offline en CPU mediante llama.cpp, llama-server y llama-cpp-python.
- Integracion con Ollama (etiqueta `ollama` en los tags del Hub).
- No dispone de vision, audio ni modo de razonamiento extendido (no se mencionan etiquetas think).

## Casos de uso

- Asistente de codigo en portatil sin GPU: se carga el GGUF Q4_K_M con llama.cpp y se ofrecen completados o funciones a partir de prompts en lenguaje natural, con un consumo de memoria inferior a 1,2 GB.
- Autocompletado y generacion de funciones en editores ligeros: el modelo responde a prompts como "Write a Python binary search" con codigo ejecutable, adecuado para entornos sin conexion.
- Generacion de llamadas a herramientas en agentes locales: con un bloque `<tools>` en el prompt, el modelo emite JSON valido para function calling, util en pipelines de automatizacion que corren en CPU.
- Correccion de errores y refactorizaciones pequenas: se le pasa un fragmento de codigo y una descripcion del fallo; el modelo propone una version corregida, apropiado por su tamano para iteraciones rapidas.
- Prototipado de scripts en entornos aislados (air-gapped): al no requerir descargas ni GPU, encaja en maquinas de laboratorio o entornos con restricciones de red.
- Servicio HTTP local de generacion de codigo: se levanta `llama-server` y se expone un endpoint `/completion` para integrarlo en scripts o herramientas internas.
- Tareas de formateo y conversion de codigo a JSON estructurado: el modelo puede transformar descripciones en llamadas a herramientas o en objetos JSON, aprovechando su entrenamiento en el corpus SakThai de formato de herramientas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card:

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Tool Calling (SakThai Bench v2) | Nanthasit/sakthai-bench-v2 | Tool Call Rate | 1.0 | Si |
| Tool Calling (SakThai Bench v2) | Nanthasit/sakthai-bench-v2 | JSON Validity Rate | 1.0 | Si |
| Code Generation (MBPP Reference) | MBPP | pass@1 (referencia del modelo base) | 71.2 | No |

El resultado de MBPP corresponde al modelo base Qwen2.5-Coder-1.5B-Instruct, no a una evaluacion directa del ajuste fino. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con GGUF Q4_K_M el consumo de memoria es inferior a 1,2 GB (en RAM del sistema).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Puede ejecutarse en cualquier GPU consumer si se desea, pero no es el caso de uso previsto.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM, aunque el diseno es CPU-first.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cpp-python`), Ollama, y cualquier runtime compatible con GGUF.
- Rendimiento estimado: aproximadamente 8-11 tokens/s en CPU con 2 hilos, segun la model card. No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Coder 1.5B | 1.777M | 4096 (config. ejemplo) | Codigo + tool calling en GGUF | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 (segun ficha del base) | Codigo instruct | Apache 2.0 | Hugging Face |
| SakThai Context 1.5B Tools SFT v3 | 1.5B | No disponible | Tool calling (LoRA) | No disponible en la informacion | Hugging Face |
| SakThai Context 0.5B Merged v8 | 0.5B | No disponible | Edge, tool calling | No disponible en la informacion | Hugging Face |

La model card incluye una tabla comparativa de la propia familia SakThai con puntuaciones BFCL v3 AST: 3B-merged-v3 con 74,3 %, 1.5B-tools-sft-v3 con 61,4 % y 0.5B-merged-v8 con 47,6 %. No se indica la puntuacion BFCL de este modelo concreto.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- El contexto de ejemplo en la model card es de 4096 tokens, inferior al del modelo base, lo que limita tareas con ventanas largas.
- El resultado de MBPP (71,2) es una referencia del modelo base, no una evaluacion del ajuste fino.
- La tasa de exito de tool calling (1.0) se midio sobre el benchmark propio del autor (SakThai Bench v2) y no ha sido verificada externamente.
- Al ser un modelo de 1.5B, el riesgo de alucinacion en codigo y en JSON es mayor que en modelos de mayor tamano; conviene validar las salidas en produccion.
- Requiere indicar explicitamente las instrucciones y el bloque `<tools>` para obtener llamadas a herramientas en JSON.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos conocidos ni restricciones adicionales.
- No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion, lo que dificulta evaluar su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-coder-1.5b
- Perfil del autor: https://huggingface.co/Nanthasit
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Dataset SakThai Combined v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset SakThai Combined v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset SakThai Irrelevance Supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Modelo hermano 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Modelo hermano 1.5B tools: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Modelo hermano 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
