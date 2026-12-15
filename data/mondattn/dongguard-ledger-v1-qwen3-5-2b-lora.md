# mondattn/DongGuard-Ledger-V1-Qwen3.5-2B-LoRA

## Resumen

DongGuard Ledger V1 es un adaptador LoRA de tipo texto sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario mondattn y publicado bajo licencia Apache 2.0. Su proposito es convertir notas financieras informales en vietnamita (por ejemplo, "Mua hộ An cái áo 350k") en entradas de libro contable estructuradas en JSON, distinguiendo correctamente entre gastos, reembolsos, anticipos y situaciones que requieren aclaracion o deben ignorarse.

El adaptador resuelve un problema concreto: las notas cotidianas en vietnamita describen relaciones de deuda y reembolso que, si se contabilizan como ingresos o gastos ordinarios, distorsionan un presupuesto personal. El modelo propone una entrada de libro para verificacion humana, incluyendo cuando omitir un evento o pedir mas detalle. Segun la model card, en una evaluacion ciega de 200 notas sinteticas, el adaptador logra un 77% de coincidencia exacta en los cinco campos frente al 1,5% del modelo base sin adaptador.

Es relevante porque demuestra un caso de uso muy especializado (structured output en un idioma de bajos recursos como el vietnamita) con un adaptador pequeno sobre un modelo de 2B parametros, desplegable en CPU. El paquete contiene unicamente el adaptador LoRA; los pesos base se distribuyen por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA, rango 16, alpha 32; 192 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (el adaptador se aplica sobre el base en BF16/CPU) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante supervisicion (SFT) sobre las columnas originales de prompt y completion de un conjunto revisado de 1.500 filas. La configuracion de entrenamiento indicada en la model card es: tres epocas, rango LoRA 16, alpha 32, dropout 0, scheduling coseno con learning rate pico de 5e-05, warmup ratio 0.06, weight decay 0 y perdida solo sobre la respuesta (response-only loss). El servicio Adaption AutoScientist selecciono el tamano de batch. El split interno, la semilla de entrenamiento y la revision exacta del modelo base del proveedor no estaban disponibles.

El conjunto de entrenamiento partio de 150 familias de escenarios emparejados. Adaptive Data genero candidatos de reescritura; la revision retuvo 15 notas reescritas y preservo las 1.500 etiquetas originales. La version V2 anadio 1.000 ejemplos de situaciones contrastantes nuevas y 500 variantes sin acentos de familias existentes. La model card advierte que tanto los datos como la optimizacion cambiaron entre versiones, por lo que sus efectos individuales no pueden inferirse. El adaptador exportado nombraba al base como `togethercomputer/Qwen3.5-2B`, mientras que la configuracion empaquetada apunta al ID publico `Qwen/Qwen3.5-2B`.

## Capacidades

- Generacion de texto estructurado en formato JSON a partir de notas financieras en vietnamita.
- Clasificacion de tipo de transaccion (gasto, reembolso, anticipo, etc.) y direccion de flujo de caja (entrada/salida).
- Decision de accion de libro contable: registrar, ignorar o solicitar aclaracion.
- Extraccion de importes numericos en VND cuando estan presentes.
- Soporte de razonamiento multi-paso implicito para distinguir anticipos de reembolsos en notas ambiguas.
- Capacidad de abstenerse (accion de aclaracion) cuando la nota es insuficiente.
- No soporta tool calling, vision, audio ni agentes; es un adaptador de texto especializado en una unica tarea.
- No es multilingue: solo vietnamita.

## Casos de uso

- Contabilidad personal automatizada: el adaptador convierte notas informales en vietnamita en entradas JSON para una app de finanzas personales, con verificacion humana antes de guardar. Es adecuado porque distingue anticipos y reembolsos que un modelo generico confundiria con gastos.
- Preprocesado de registros de gastos compartidos: en grupos de piso o viajes, las notas tipo "An tra lai 350k tien ao" se traducen a entradas de libro con direccion de flujo correcta, reduciendo errores de conciliacion.
- Pipeline de extraccion de datos para investigacion: el modelo sirve como componente de structured output en un sistema mayor que valida el JSON contra un esquema (`schema.json`) antes de persistir.
- Prototipado en CPU sin GPU: al ser un adaptador LoRA sobre un base de 2B, puede ejecutarse en CPU con BF16 y desplegarse en entornos sin acelerador, util para demos y validacion offline.
- Generacion de borradores para revision humana: el modelo propone entradas y marca casos ambiguos con accion de aclaracion, lo que permite construir flujos de revision donde el usuario confirma el evento.
- Evaluacion de modelos de structured output: el paquete incluye scripts de validacion (`test_structure.py`, `check_output.py`) y metricas, util para comparar adaptadores LoRA en tareas de extraccion estructurada en idiomas de bajos recursos.
- Filtrado de notas irrelevantes: el modelo puede sugerir ignorar eventos que no son transacciones, evitando ruido en el libro contable.

## Benchmarks y rendimiento

Evaluacion ciega bloqueada sobre 200 notas sinteticas:

| Metrica | Qwen3.5-2B | V1 |
|---|---:|---:|
| Los cinco campos correctos | 3/200 (1,5%) | 154/200 (77%) |
| Objeto JSON valido | 25/200 | 200/200 |
| Cumple reglas de salida | 21/200 | 199/200 |
| Tipo de transaccion correcto | 3/200 | 157/200 |
| F1 macro de tipo | 1,88% | 78,86% |
| Flujo de caja correcto | 11/200 | 164/200 |
| Accion de libro correcta | 16/200 | 178/200 |
| Importe correcto cuando es numerico | 19/164 | 159/164 |
| Importe aportado cuando etiqueta es null (↓) | 4/36 | 11/36 |
| Sugerencias falsas de registro (↓) | 9/77 | 17/77 |
| F1 de aclaracion | 0% | 90,62% |
| Ambas notas correctas en un par | 0% | 59% |

La ganancia en coincidencia exacta estricta fue de +75,5 pp [69,5; 81] (intervalo percentil del 95% con 3.000 remuestras bootstrap pareadas de 100 familias, semilla 13122026). 151 notas pasaron de incorrectas a correctas y 0 de correctas a incorrectas. Un chequeo secundario que eliminaba una unica valla Markdown alrededor de la salida situo el exact match en 7% para el base y 77% para V1.

Comparacion de desarrollo (100 pares de 50 familias):

| Metrica | Qwen3.5-2B | V1 | V2 |
|---|---:|---:|---:|
| Los cinco campos correctos | 0/200 (0%) | 149/200 (74,5%) | 111/200 (55,5%) |
| Objeto JSON valido | 20/200 | 200/200 | 200/200 |
| F1 macro de tipo | 0% | 74,76% | 61,28% |
| F1 de aclaracion | 0% | 96,97% | 65,45% |
| Ambas notas correctas en un par | 0% | 58% | 34% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador sobre Qwen3.5-2B, el requisito depende del base (del orden de 4-6 GB en BF16 segun el base, no confirmado en la informacion).
- GPU recomendadas: no disponible; la model card indica CPU o dispositivo CUDA compatible con BF16.
- Cabe en consumer GPU: si, siempre que el base Qwen3.5-2B quepa; la model card valida ejecucion en CPU.
- Opciones de despliegue: script `run.py` incluido, con `test_structure.py` y `check_output.py` para validacion; requiere snapshot local del base Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. La unica comparacion presente es contra el mismo modelo base Qwen3.5-2B sin adaptador (ver tabla de benchmarks).

## Limitaciones y advertencias

- Riesgo de alucinacion: de 77 notas que requerian ignorar o aclarar, el adaptador sugirio registrar 17; 16 de esas sugerencias falsas pasaron los chequeos estructurales. La model card insiste en que el usuario confirme evento, importe y direccion antes de guardar.
- El verificador (`check_output.py`) valida forma y consistencia de campos contra `schema.json`, pero no puede verificar el evento subyacente.
- La salida cruda puede estar mal formada; se recomienda validar siempre antes de persistir.
- Solo vietnamita; no es multilingue.
- No hay cuentas financieras conectadas; el modelo solo propone entradas para revision.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card recomienda uso para investigacion y borradores, y prohibe iniciar pagos o actualizar un libro silenciosamente a partir de una prediccion.
- Para texto confidencial, evitar pasar notas como argumentos de linea de comandos que queden en el historial del shell.
- El split interno, la semilla de entrenamiento y la revision exacta del base del proveedor no estaban disponibles, lo que limita la reproducibilidad.
- Los datos de entrenamiento son sinteticos (1.500 filas revisadas mas ampliaciones), por lo que el rendimiento en notas reales no esta validado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mondattn/DongGuard-Ledger-V1-Qwen3.5-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
