# abubakar56/formulalm-qwen3-1.7b-lora-v3

## Resumen

FormulaLM Qwen3-1.7B LoRA v3 es un adaptador PEFT (LoRA) entrenado sobre el modelo base Qwen/Qwen3-1.7B para una tarea muy concreta: convertir un esquema de hoja de calculo (columnas, tipos de dato, celdas de muestra y peticiones en ingles natural) en una unica formula de Excel ejecutable que empieza por "=". Lo desarrolla Abu Bakar (usuario `abubakar56` en Hugging Face y ModelScope, `abubakarp789` en GitHub) en el contexto del hackathon `qwen-local-hackathon-2026`.

El adaptador no es un modelo generalista: es un ajuste fino de bajo rango (r=16, alpha=32, dropout=0.0) aplicado a las siete capas lineales del transformer Qwen3 (q/k/v/o/gate/up/down_proj), entrenado con Unsloth QLoRA a una longitud maxima de secuencia de 1024 tokens y en modo no-thinking del modelo base. Su relevancia practica esta en que resuelve un problema acotado y medible (generacion de formulas de hoja de calculo) con un modelo de 1.700 millones de parametros que puede ejecutarse en CPU local mediante el GGUF Q5_K_M publicado.

El repositorio pesa 0,1 GB y solo contiene los pesos del adaptador en safetensors; para usarlo hay que cargar el modelo base Qwen3-1.7B en float16 y superponer el adaptador con `PeftModel`. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre las capas q/k/v/o/gate/up/down_proj |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B; el adaptador LoRA anade un subconjunto no cuantificado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de entrenamiento (max_seq_length de Unsloth); contexto nativo del base Qwen3-1.7B no especificado en la informacion |
| Tipos de cuantizacion | QLoRA 4-bit durante entrenamiento; GGUF Q5_K_M publicado (1,20 GB); evaluacion en float16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q5_K_M en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros. El ajuste es un LoRA de rango 16 con alpha 32 y dropout 0.0 aplicado a las siete proyecciones lineales (q, k, v, o, gate, up, down), usando Unsloth QLoRA en 4 bits y una longitud maxima de secuencia de 1024 tokens. El entrenamiento se realiza en modo no-thinking del modelo base (`enable_thinking=False`), de modo que la salida es directamente la formula, sin etiquetas think ni razonamiento intermedio.

El dataset de entrenamiento (`train_v3.jsonl`) contiene 10.000 filas y el de validacion (`val_v3.jsonl`) 700 filas. De las 10.000, 6.500 son filas estratificadas de `train_v2` (20 hojas de entrenamiento, 62 plantillas) y 3.500 son ejemplos nuevos, 100% sinteticos y verificados por ejecucion, generados con `src/data/v3_realwb_generator.py` (seed=42) en seis familias estructurales: `side_by_side_agg` (989), `running_anchored` (710), `row_logic_and_text` (660), `matrix_2d_lookup` (502), `date_and_wildcard` (473) y `lookup_table_cell` (166). El dataset modela explicitamente previsualizaciones del tipo "Sample cells:", filas de inicio variables (2 a 4), tablas de criterios en paralelo, anclas de arrastre (`$A$2:A2`), busquedas 2D con INDEX+MATCH+MATCH, comodines dinamicos (`"*"&cell&"*"`) e IF anidados con guardas de celda vacia.

Segun la model card, las pruebas automatizadas (`tests/test_v3_dataset.py`) garantizan cero solapamiento de hojas retenidas y cero solapamiento de prompts con SpreadsheetBench (`external_bench.csv`), `test_real_v2.csv` y `test_real_DRAFT.csv`. No se uso aumento de datos por parafraseo generado por modelo ni datos raspados. La autoria del proyecto, el diseno de evaluacion y las decisiones de ingenieria se atribuyen a Abu Bakar, con asistencia de un asistente de codigo de IA (Google Antigravity) bajo su direccion y revision.

## Capacidades

- Generacion de formulas de Excel a partir de un esquema de hoja de calculo y una peticion en ingles natural, devolviendo solo la formula que empieza por "=".
- Interpretacion de esquemas con columnas tipadas (texto, fecha, categoria, entero, decimal) y filas de inicio variables.
- Manejo de previsualizaciones de celdas de muestra ("Sample cells:") y de diseños multi-tabla.
- Generacion de agregaciones laterales (`side_by_side_agg`), anclas de arrastre (`running_anchored`), logica de fila y texto (`row_logic_and_text`), busquedas matriciales 2D (`matrix_2d_lookup`), filtros por fecha y comodines (`date_and_wildcard`) y busquedas en tabla (`lookup_table_cell`).
- Construccion de formulas con INDEX+MATCH+MATCH, comodines dinamicos e IF anidados con guardas de celda vacia.
- Modo no-thinking: la respuesta es directa, sin etiquetas think ni explicacion adicional.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles (idioma declarado: en).

## Casos de uso

- Asistente de formulas en una hoja de calculo corporativa: el modelo recibe el esquema de la hoja (columnas y tipos) y la peticion del usuario, y devuelve la formula lista para pegar; su entrenamiento con esquemas reales y filas de inicio variables lo hace adecuado para hojas de ventas, inventario o finanzas con estructura heterogenea.
- Generacion de formulas de agregacion condicional: peticiones como totales por sucursal o por categoria se resuelven con SUMIFS/COUNTIFS sobre columnas tipadas, un patron cubierto por la familia `side_by_side_agg` del dataset.
- Formulas de arrastre con anclas relativas: la familia `running_anchored` entrena al modelo a producir referencias como `$A$2:A2` para columnas calculadas que se arrastran hacia abajo, util en plantillas de seguimiento acumulado.
- Busquedas bidimensionales en tablas de precios o tipos: la familia `matrix_2d_lookup` cubre INDEX+MATCH+MATCH para cruzar fila y columna en una tabla de referencia, un caso comun en tarifarios y matrices de comisiones.
- Filtrado por fecha y comodines: la familia `date_and_wildcard` permite construir formulas con criterios de fecha y coincidencias parciales (`"*"&cell&"*"`), util para informes periodicos y busquedas por prefijo o sufijo.
- Despliegue local en CPU para herramientas ofimaticas: el GGUF Q5_K_M de 1,20 GB y el `Modelfile` publicado permiten ejecutar el modelo con Ollama o llama.cpp en un portatil sin GPU, integrarlo en un complemento de hoja de calculo o en un flujo de trabajo sin conexion.
- Generacion de formulas con guardas de celda vacia: los IF anidados de la familia `row_logic_and_text` sirven para validaciones y calculos condicionales que no fallen ante celdas en blanco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en float16 sobre Qwen3-1.7B requiere aproximadamente 3,4 GB solo para los pesos del modelo base, mas overhead de activaciones y cache KV; el adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para float16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100); el modelo base es pequeno y no requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas en float16, y en configuraciones menores con cuantizacion.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card), llama.cpp y Ollama mediante el GGUF Q5_K_M publicado, y despliegue en CPU local segun el demo del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FormulaLM Qwen3-1.7B LoRA v3 | 1.700 M (base) + adaptador LoRA | 1024 tokens de entrenamiento | Generacion de formulas Excel | Apache-2.0 | Hugging Face y ModelScope (adaptador y GGUF) |
| Qwen3-1.7B (base) | 1.700 M | no disponible en la informacion | Modelo generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en formulas de hoja de calculo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo solo soporta ingles; las peticiones en otros idiomas no estan cubiertas por el entrenamiento.
- La longitud de contexto de entrenamiento es de 1024 tokens, lo que limita el tamano del esquema y de la peticion que se pueden pasar en un unico prompt.
- Es un adaptador especializado: fuera de la generacion de formulas de Excel su comportamiento no esta garantizado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion de referencias de columna, nombres de funcion o rangos cuando el esquema es ambiguo o incompleto; la model card recomienda usar decodificacion determinista (`do_sample=False`) y una instruccion de sistema estricta.
- El adaptador se entreno sobre un modelo base registrado como `unsloth/Qwen3-1.7B-unsloth-bnb-4bit`; para evaluacion en 16 bits y fusion GGUF hay que cargar explicitamente `Qwen/Qwen3-1.7B` en la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` en float16 antes de aplicar el adaptador.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen3-1.7B y conviene verificar las condiciones del base y del codigo (MIT) por separado.
- El dataset de entrenamiento es en gran parte sintetico y verificado por ejecucion, pero no se han publicado resultados de benchmarks que cuantifiquen su rendimiento en produccion.
- El repositorio tiene 33 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa limitada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora-v3
- GGUF Q5_K_M en Hugging Face: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-gguf
- GGUF en ModelScope: https://www.modelscope.ai/models/abubakar56/formulalm-qwen3-1.7b-gguf
- Mirror del adaptador en ModelScope: https://www.modelscope.ai/models/abubakar56/formulalm-qwen3-1.7b-lora-v3
- Adaptador v2: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora-v2
- Adaptador v1-frozen: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo fuente, CLI y app Gradio: https://github.com/abubakarp789/FormulaLM
- Repositorio de fine-tuning de referencia: https://github.com/junaiddshaukat/finetune-anywhere
- Demo en video (CPU local): https://x.com/abubakarp56/status/2126392963379179557
