# abubakar56/formulalm-qwen3-1.7b-gguf

## Resumen

FormulaLM es un ajuste fino del modelo Qwen3-1.7B de Alibaba Qwen, desarrollado por Abu Bakar (usuario `abubakar56` en Hugging Face), especializado en la generacion de formulas de Excel a partir de un esquema de hoja de calculo y una peticion en lenguaje natural. El modelo se entreno con QLoRA sobre el modelo base y se distribuye cuantizado en formato GGUF para su ejecucion local en CPU, incluso en portatiles sin GPU dedicada. Su proposito es resolver una tarea concreta y acotada: dado un esquema de columnas con tipos y una solicitud funcional, devolver unicamente una formula ejecutable que comience por `=`.

La relevancia del modelo reside en su enfoque de evaluacion: las formulas generadas se ejecutan realmente contra hojas de calculo y se comparan con resultados de referencia calculados en pandas, en lugar de medirse por similitud textual. Segun la model card, la version v3 en `Q5_K_M` alcanza un 90,0% (45/50) en su conjunto `test_real_v2` en CPU y un 30,4% (17/56) en el benchmark independiente SpreadsheetBench Verified 400 (NeurIPS 2024), lo que supone 2,83 veces el rendimiento del modelo base. Con 1.720.574.976 parametros, se posiciona como una alternativa ligera frente a modelos generalistas mas grandes para tareas de automatizacion de hojas de calculo.

El modelo hereda la licencia Apache-2.0 del Qwen3-1.7B original y se publica con los Modelfiles de Ollama y el codigo fuente de la CLI y la interfaz Gradio en un repositorio separado. La fecha de creacion en Hugging Face es el 25 de noviembre de 2026 y la ultima actualizacion el 28 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con QLoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama.cpp usa `-c 2048`) |
| Tipos de cuantizacion | Q5_K_M, Q8_0, Q4_K_M (GGUF); el autor menciona FP16 para evaluacion |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien adaptadores LoRA en Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se ajusta mediante QLoRA, es decir, cuantizacion del modelo base con adaptadores LoRA de bajo rango entrenados sobre el. El entrenamiento se realiza con `enable_thinking=False`, de modo que el modelo opera en modo no-thinking de Qwen3 y la perdida se calcula unicamente sobre los tokens de la formula del asistente, no sobre el prompt ni sobre etiquetas de razonamiento. El formato de prompt es el de Qwen3 con etiquetas de chat (`<|im_start|>` y `<|im_end|>`), con un mensaje de sistema literal que instruye al modelo a responder solo con la formula que empieza por `=`.

La innovacion principal no esta en la arquitectura sino en el metodo de evaluacion y en el pipeline de datos: las formulas se validan ejecutandolas contra hojas de calculo reales y comparando el resultado con referencias independientes calculadas en pandas. El autor reporta tres iteraciones (v1, v2 y v3), con adaptadores LoRA publicados por separado y una comparacion de cuantizaciones en el repositorio (Q4_K_M, Q5_K_M y Q8_0). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, salvo que incluye esquemas de hojas, peticiones en ingles y formulas objetivo, y que la evaluacion usa workbooks reales y el benchmark SpreadsheetBench Verified 400.

## Capacidades

- Generacion de formulas de Excel a partir de un esquema de columnas con tipos (texto, fecha, categoria, entero, decimal) y una peticion en lenguaje natural.
- Salida restringida a una unica formula ejecutable que comienza por `=`, sin prosa ni Markdown, lo que facilita el parseo y la inyeccion automatica en celdas.
- Modo no-thinking de Qwen3 forzado mediante plantilla y `--think=false` en Ollama, con etiquetas think vacias en el prompt de llama.cpp.
- Manejo de funciones de agregacion condicional tipicas de hoja de calculo, como `SUMIF` sobre rangos y criterios (ejemplo de la model card: `=SUMIF(C2:C115,"Mirehaven",F2:F115)`).
- Capacidad multilingue limitada: la model card declara unicamente ingles (`language: en`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistente de formulas integrado en una hoja de calculo: el usuario describe en ingles lo que quiere calcular y el modelo devuelve la formula lista para pegar, gracias a su salida restringida a una sola linea que empieza por `=`.
- Automatizacion de informes financieros: dado un esquema de columnas de ventas (fecha, sucursal, importe neto) y una peticion como "total del importe neto para la sucursal X", el modelo genera la agregacion condicional correspondiente.
- Validacion y correccion de formulas existentes en pipelines de datos: el modelo puede formar parte de un flujo que propone formulas y las verifica ejecutandolas contra los datos, como hace el CLI `formulalm` del autor.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con Ollama o llama.cpp y consumir alrededor de 1,7 GB de RAM en `Q5_K_M`, es adecuado para portatiles de oficina y estaciones de trabajo modestas.
- Generacion masiva de formulas para plantillas: integrado en un script que recorre muchas hojas con esquemas homogeneos y produce formulas para cada columna calculada.
- Formacion y soporte a usuarios no tecnicos: un chatbot local que traduce peticiones en lenguaje natural a formulas de Excel sin enviar datos de la hoja a servicios en la nube, lo que ayuda en entornos con requisitos de privacidad.
- Prototipado rapido de funcionalidades de hoja de calculo: la licencia Apache-2.0 y el formato GGUF permiten incorporar el modelo a demos y productos internos sin coste de licencia.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y se refieren a la version v3 en `Q5_K_M` salvo que se indique lo contrario.

| Benchmark | FormulaLM v3 Q5_K_M | FormulaLM v3 FP16 | Qwen3-4B-Instruct-2507 (stock) | Qwen3-1.7B base |
|---|---|---|---|---|
| `test_real_v2` (50 casos, CPU) | 90,0% (45/50) | 94,0% | 56,0% | no disponible |
| SpreadsheetBench Verified 400 (56 casos) | 30,4% (17/56) | 32,1% | no disponible | 2,83x base (30,4% frente a base) |

El autor reporta una diferencia de +34,0 puntos porcentuales frente a Qwen3-4B-Instruct-2507 en `test_real_v2`, con prueba exacta de McNemar `p = 7,63e-05`, y un factor de 2,83x sobre el modelo base en SpreadsheetBench Verified 400 con `p = 0,0074`. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1.199,6 MB para `Q5_K_M`, 1.056,1 MB para `Q4_K_M` y 1.749,5 MB para `Q8_0` (tamanos de fichero GGUF indicados en la model card).
- Consumo medido por el autor: 1.703 MB de RAM y 10,7 tok/s en `v3 Q5_K_M` sobre un Intel Core i5-8365U con 8 GB de RAM y CPU unicamente; 1.476 MB y 11,3 tok/s en `v2 Q5_K_M`.
- GPU: no se especifican modelos recomendados; el autor documenta ejecucion en CPU con `-ngl 0` y menciona `-ngl 99` para GPU en llama.cpp. Cabe en cualquier GPU consumer con al menos 2 GB de VRAM libre en `Q5_K_M`, aunque no se aportan cifras de rendimiento en GPU.
- Despliegue: Ollama (probado con la version 0.40.18 en Windows 11) y llama.cpp mediante `llama-server`; el repositorio incluye Modelfiles para `v3` y `v2` en varias cuantizaciones.
- Latencia y throughput: 10,7 tok/s en CPU para `v3 Q5_K_M`; no se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea de formulas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FormulaLM Qwen3-1.7B v3 | 1,72 B | no disponible | 90,0% en `test_real_v2`; 30,4% en SpreadsheetBench Verified 400 | Apache-2.0 | GGUF en Hugging Face; LoRA; CLI y Gradio en GitHub |
| Qwen3-1.7B (base) | 1,72 B | no disponible | 2,83x menor que FormulaLM en SpreadsheetBench Verified 400 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4 B (aprox.) | no disponible | 56,0% en `test_real_v2` | Apache-2.0 (segun el modelo base) | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos especializados en generacion de formulas de Excel en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo esta entrenado y declarado para ingles; las peticiones en castellano pueden degradar la calidad de la formula generada.
- La tarea esta restringida a formulas de Excel: no es un modelo de proposito general y no se documentan capacidades de conversacion, codigo, matematicas o agentes.
- Riesgo de alucinacion de funciones o rangos: una formula sintacticamente valida puede referenciar columnas o funciones inexistentes; la model card insiste en la verificacion ejecutando la formula contra los datos reales.
- El rendimiento en SpreadsheetBench Verified 400 es del 30,4%, lo que implica que aproximadamente 7 de cada 10 casos del benchmark independiente no se resuelven correctamente.
- La longitud de contexto no se especifica en la model card; el ejemplo de llama.cpp usa `-c 2048`, por lo que esquemas de hoja muy extensos pueden exceder la ventana efectiva.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen3-1.7B y el autor no ofrece garantias sobre la exactitud de las formulas en produccion.
- El repositorio incluye varias versiones (v1, v2, v3) y cuantizaciones; es necesario usar el Modelfile correspondiente a la version descargada para reproducir el formato de prompt exacto.
- No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) que permitan evaluar el modelo fuera de su tarea objetivo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-gguf
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Adaptador LoRA v3: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora-v3
- Adaptador LoRA v2: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora-v2
- Adaptador LoRA v1: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora
- Codigo fuente, CLI y app Gradio: https://github.com/abubakarp789/FormulaLM
- Repositorio de inicio del hackathon: https://github.com/junaiddshaukat/finetune-anywhere
- Mirror en ModelScope (GGUF): https://www.modelscope.ai/models/abubakar56/formulalm-qwen3-1.7b-gguf
- Mirror en ModelScope (LoRA v3): https://www.modelscope.ai/models/abubakar56/formulalm-qwen3-1.7b-lora-v3
- Mirror en ModelScope (LoRA v2): https://www.modelscope.ai/models/abubakar56/formulalm-qwen3-1.7b-lora-v2
- Mirror en ModelScope (LoRA v1): https://www.modelscope.ai/models/abubakar56/formulalm-qwen3-1.7b-lora
- Video de demostracion en CPU: https://x.com/abubakarp56/status/2126392963379179557
- Ollama: https://ollama.com
