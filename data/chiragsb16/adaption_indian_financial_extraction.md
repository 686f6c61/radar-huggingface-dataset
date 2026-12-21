# chiragsb16/adaption_indian_financial_extraction

## Resumen

`chiragsb16/adaption_indian_financial_extraction` (nombre interno IndiaFin-Extract) es un adaptador LoRA de PEFT sobre el modelo base `Qwen/Qwen3-4B-Base`, desarrollado por el usuario chiragsb16 en el marco de Adaption Labs y la hackathon Adaption Labs x HackCulture (track "Build, Customize & Release Your Model"). Su tarea es extraer cifras financieras como JSON estricto a partir de extractos de cuentas de resultados (Statements of Profit and Loss) de empresas cotizadas en BSE y NSE.

El problema que aborda es concreto: los analistas de brokers indios, firmas de contabilidad y fintechs copian manualmente cifras de los resultados trimestrales, y los LLM de proposito general fallan al interpretar el agrupamiento de digitos indio (1,23,456.78), al confundir lakh y crore, al seleccionar la columna equivocada ("quarter ended", "preceding quarter", "corresponding quarter last year", "year ended") y al inventar cifras ausentes. El adaptador devuelve unicamente las cifras del periodo actual en un esquema fijo y emite `null` cuando el dato no aparece en el documento.

Es relevante porque demuestra un flujo completo de adaptacion de dominio sobre un modelo de 4.000 millones de parametros, entrenado en una sola GPU H100 80 GB, con un salto medido de 17% a 83% en el conjunto de evaluacion in-distribution frente al modelo base sin ajustar. El repositorio ocupa 0,5 GB y acumula 43 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | 4B (modelo base Qwen3-4B-Base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion dependera del modelo base) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere cargar el base Qwen3-4B-Base) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer decoder-only de 4.000 millones de parametros. El ajuste es SFT con LoRA de rango 64 y alpha 128, con dropout 0, sobre los modulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. Se entrenaron 4 epocas con learning rate 1e-5, scheduler coseno con `min_lr_ratio` 0,1 y 0,5 ciclos, warmup 0,05, weight decay 0,02 y max grad norm 0,3. La perdida se calculo solo sobre las completions (`train_on_inputs: false`), con formato de datos de chat. El entrenamiento se ejecuto en 1x H100 80 GB mediante AutoScientist de Adaption Labs.

El conjunto de datos se construyo en dos fases con Adaptive Data. Primero se generaron 880 filas de instruccion a partir de una especificacion de intenciones, cada una con un extracto realista de P&L (standalone o consolidado) de sectores IT, banca y NBFC, FMCG, automocion, farmaceutica, cemento e infraestructura, con importes en rupias lakh o crore, columnas multiperiodo, notas al pie y ruido de OCR; la puntuacion de calidad de Adaption fue 8,7 (grado B). Despues se anadieron 9.560 filas del mismo dominio y 9.560 filas de otros dominios para preservar capacidad general y reducir el sobreajuste, hasta un total de 19.315 filas. La mezcla por dominio fue 51% analisis de mercado, 19% corporativo-negocio, 10% analisis de datos, 5% matematicas y el resto otras categorias. Una fase de Visualize con graficos autogenerados identifico que los estados de P&L dominan el conjunto y que `basic_eps` es el campo ausente con mas frecuencia.

## Capacidades

- Extraccion de informacion financiera a JSON estricto con un esquema fijo de 13 claves: `company`, `period`, `basis`, `unit`, `revenue_from_operations`, `other_income`, `total_income`, `total_expenses`, `exceptional_items`, `profit_before_tax`, `tax_expense`, `net_profit` y `basic_eps`.
- Interpretacion de agrupamiento numerico indio (por ejemplo, `1,23,456.78`) y de unidades en rupias lakh y crore.
- Seleccion de la columna temporal correcta entre "quarter ended", "preceding quarter", "corresponding quarter last year" y "year ended".
- Abstención controlada: devuelve `null` para cualquier cifra no presente en el documento, en lugar de estimarla.
- Salida restringida a JSON, sin texto adicional.
- Generacion de texto conversacional heredada del modelo base Qwen3-4B-Base.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma; no se documenta soporte de hindi u otras lenguas indias.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Extraccion automatizada de resultados trimestrales en brokers: el adaptador convierte un extracto de P&L pegado como texto en un objeto JSON con las cifras del periodo actual, eliminando la copia manual y el riesgo de confundir la columna "corresponding quarter last year".
- Normalizacion de datos para fintechs: alimentar un pipeline ETL que ingesta filings de BSE/NSE y necesita campos tipados (`revenue_from_operations`, `net_profit`, `basic_eps`) en unidades consistentes de lakh o crore.
- Auditoria y control de calidad en firmas de contabilidad: el comportamiento de devolver `null` en lugar de inventar permite marcar automaticamente los campos que requieren revision humana, reduciendo falsos positivos en la conciliacion.
- Screening de inversiones: procesar en lote cientos de filings para construir una base de datos historica de margenes y beneficios por empresa y trimestre, con la ventaja de ejecutarse en una sola GPU de gama media-alta.
- Deteccion de anomalias en estados financieros: comparar las cifras extraidas con las reportadas en periodos anteriores para senalar discrepancias en `total_income` o `profit_before_tax` antes de que lleguen al analista.
- Asistente interno de consultas sobre resultados: integrar el adaptador en un chatbot que, ante la pregunta de un analista sobre el beneficio neto de una empresa en un trimestre concreto, extraiga primero el JSON del filing y luego responda con el dato estructurado.
- Enriquecimiento de bases de datos regulatorias: poblar tablas de cumplimiento con los campos del esquema fijo a partir de documentos con ruido de OCR, aprovechando la robustez del conjunto de entrenamiento frente a notas al pie y formatos irregulares.

## Benchmarks y rendimiento

| Evaluacion | Qwen3-4B-Base | Este adaptador |
|---|---|---|
| Conjunto held-out in-distribution (dashboard de Adaption) | 17% | 83% |
| Conjunto de dominio de analisis de mercado (dashboard de Adaption) | 40% | 70% |
| Tasa de victoria en analisis de mercado frente al base (informe de exportacion) | n/a | 76% |

El autor advierte que el dashboard de Adaption y el informe de exportacion de pesos muestran cifras ligeramente distintas para analisis de mercado (70% frente a 76%) y que ambas se reproducen tal como se generaron. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con el modelo base de 4B en precision bf16 se situaria en torno a 8-10 GB, y en cuantizacion de 4 bits en torno a 3-4 GB, aunque estas cifras son estimaciones y no aparecen en la documentacion.
- GPU recomendadas: el entrenamiento se realizo en 1x H100 80 GB; para inferencia, el autor indica que "un modelo pequeno de 4B como este puede ejecutarse de forma economica en una sola GPU".
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion reducida, aunque no se documenta una configuracion concreta.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `peft`, cargando el base con `AutoModelForCausalLM.from_pretrained`, aplicando `PeftModel.from_pretrained(...).merge_and_unload()` y creando un `pipeline("text-generation")`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndiaFin-Extract (este adaptador) | 4B (base) + LoRA | no disponible | Extraccion de P&L indio a JSON estricto | other | Hugging Face y Kaggle |
| Qwen/Qwen3-4B-Base | 4B | no disponible | LLM generalista, sin ajuste de dominio | no disponible en la informacion | Hugging Face |
| Otros adaptadores de extraccion financiera | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de referencia documentado es el modelo base Qwen3-4B-Base, frente al cual el adaptador mejora de 17% a 83% en el conjunto held-out in-distribution y de 40% a 70% en el conjunto de analisis de mercado.

## Limitaciones y advertencias

- Sesgos conocidos: el conjunto de entrenamiento se genero de forma sintetica a partir de una especificacion de intenciones, por lo que puede no cubrir formatos de filing atipicos ni sectores no representados (IT, banca y NBFC, FMCG, automocion, farmaceutica, cemento e infraestructura).
- Riesgo de alucinacion: el modelo esta entrenado para devolver `null` cuando falta un dato, pero no se han publicado tasas de error especificas sobre documentos fuera de distribucion.
- Limitaciones de idioma: solo se declara ingles (`en`); no hay soporte documentado para hindi, tamil u otras lenguas indias presentes en filings reales.
- Restricciones de licencia: la licencia es `other`, sin terminos detallados en la informacion disponible; es necesario revisar el fichero de licencia del repositorio antes de un uso comercial.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar `Qwen/Qwen3-4B-Base` y aplicar el LoRA, con las obligaciones de licencia del base.
- Caveat de evaluacion: las cifras de analisis de mercado difieren entre el dashboard (70%) y el informe de exportacion (76%); el autor no resuelve la discrepancia.
- Campo mas fragil: `basic_eps` es el campo ausente con mayor frecuencia segun el analisis de Visualize, por lo que su extraccion puede ser menos fiable.
- Uso en produccion: no se documentan pruebas de robustez frente a PDFs escaneados reales, ni latencia, ni throughput, ni compatibilidad con servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/chiragsb16/adaption_indian_financial_extraction
- Kaggle: https://www.kaggle.com/models/chiragbiradar/adaption_indi-9398c947-402e-4b60-b8e9-805cf22f0e0c
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs: https://adaptionlabs.ai
