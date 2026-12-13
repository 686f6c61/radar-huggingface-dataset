# imraghava/smollm2-135m-loan-notes-lora

## Resumen

smollm2-135m-loan-notes-lora es un adaptador LoRA publicado por el usuario imraghava sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct. Su funcion es convertir notas de prestamos en texto libre (llamadas, correos electronicos, registros de sistema) en un registro JSON estricto con ocho campos: loan_type, loan_amount, outstanding_balance, interest_rate, term_months, days_past_due, employment_type y credit_score. No es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse junto al modelo base.

El adaptador entrena 4.884.480 parametros (un 3,631 % del total del modelo base) durante 500 pasos en CPU dentro de GitHub Actions, con un tiempo de ejecucion de 117,9 minutos. Los datos de entrenamiento son sinteticos, generados a partir de un simulador de cartera de prestamos, por lo que las metricas publicadas demuestran la viabilidad del metodo mas que el rendimiento sobre documentos reales de clientes.

Es relevante como ejemplo reproducible de extraccion de informacion estructurada con recursos minimos: un modelo de 135 millones de parametros, entrenado en CPU y empaquetado como adaptador, consigue pasar de un 47,0 % de JSON valido en zero-shot a un 100,0 % en estilos de escritura vistos. La licencia Apache 2.0 y el tamano reducido lo hacen adecuado para experimentacion y para pipelines de extraccion de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (SmolLM2-135M-Instruct) |
| Parametros totales | 4.884.480 parametros entrenados en el adaptador (3,631 % del modelo base); total del modelo base no disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros. La configuracion LoRA entrena 4.884.480 parametros, equivalentes al 3,631 % del modelo base. El entrenamiento consistio en 500 pasos ejecutados en CPU dentro de GitHub Actions, con una duracion de 117,9 minutos, lo que indica un coste computacional muy bajo y un flujo reproducible sin GPU.

Los datos de entrenamiento son sinteticos y se generan a partir de un simulador de cartera de prestamos, segun indica el autor. El objetivo de la tarea es la extraccion de informacion: dada una nota libre, producir un JSON con ocho campos financieros. El autor advierte explicitamente que las cifras de evaluacion demuestran que el metodo funciona, pero no constituyen una afirmacion sobre documentos reales de clientes. No se detalla en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion, ni la composicion exacta del dataset.

## Capacidades

- Extraccion de informacion estructurada: convierte texto libre de notas de prestamos en un JSON estricto con ocho campos definidos.
- Generacion de JSON valido: alcanza el 100,0 % de JSON valido en estilos de escritura vistos y mejora sustancialmente en estilos no vistos.
- Procesamiento de notas financieras: cubre tipos de prestamo, importes, saldo pendiente, tipo de interes, plazo en meses, dias de mora, tipo de empleo y puntuacion crediticia.
- Generalizacion limitada a estilos no vistos: 84,5 % de precision por campo y 38,0 % de coincidencia exacta en todos los campos con estilos de escritura no vistos.
- Generacion de texto conversacional: heredada del modelo base SmolLM2-135M-Instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de campos en notas de llamadas de cobranza: el adaptador recibe la transcripcion o el resumen de una llamada y devuelve un JSON con importe, saldo pendiente y dias de mora, listo para insertar en un CRM o en una base de datos de gestion de cobros.
- Procesamiento de correos electronicos de clientes: a partir de un correo que describe una situacion financiera, el modelo genera el registro estructurado con tipo de prestamo, plazo y tipo de interes, reduciendo la introduccion manual de datos.
- Normalizacion de registros de sistema: convierte mensajes de log o notas operativas en un esquema comun de ocho campos, lo que facilita la consolidacion de fuentes heterogeneas en un unico pipeline de datos.
- Prototipado rapido de pipelines de extraccion: al ser un adaptador de 4,88 millones de parametros entrenable en CPU, permite validar un esquema de extraccion y su formato JSON antes de invertir en modelos mayores o en datos anotados reales.
- Clasificacion y enriquecimiento en lotes de bajo coste: el tamano reducido del modelo base y del adaptador permite ejecutar la extraccion sobre grandes volumenes de notas en hardware modesto, con un coste por inference muy bajo.
- Generacion de datos sinteticos etiquetados: el simulador de cartera de prestamos y el adaptador sirven como base para crear conjuntos de entrenamiento o de evaluacion con etiquetas JSON consistentes en dominios financieros.
- Educacion y demostracion de fine-tuning con PEFT: el repositorio y el codigo asociado ilustran un flujo completo de entrenamiento LoRA en CPU con evaluacion por campos, util para talleres y cursos.

## Benchmarks y rendimiento

| Metrica | Base (zero-shot) | Base + adaptador |
|---|---:|---:|
| JSON valido (estilos vistos) | 47,0 % | 100,0 % |
| Precision por campo (estilos vistos) | 29,1 % | 99,9 % |
| Precision por campo (estilos no vistos) | 8,8 % | 84,5 % |
| Coincidencia exacta de todos los campos (estilos no vistos) | 0,0 % | 38,0 % |

Los datos provienen de la model card del autor y se obtuvieron sobre datos sinteticos generados por un simulador de cartera de prestamos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 135 millones de parametros, la huella es muy reducida y cabe en GPU de consumo y en CPU.
- GPU recomendadas: cualquier GPU con suficiente memoria para el modelo base en el formato elegido; no se especifican modelos concretos en la informacion proporcionada.
- Cabe en GPU de consumo: si, por el tamano del modelo base (135M); no se detallan modelos concretos.
- Opciones de despliegue: carga mediante PEFT y transformers (se muestra el codigo de ejemplo en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento se realizo en CPU en 117,9 minutos para 500 pasos, lo que da una idea del bajo coste computacional, pero no de la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm2-135m-loan-notes-lora | 4,88 M en adaptador sobre base de 135 M | No disponible | LoRA de extraccion JSON financiera | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135 M | No disponible en la informacion proporcionada | Modelo instructivo general | Apache 2.0 | Hugging Face |
| Alternativas de extraccion con modelos mayores | No disponible | No disponible | Extraccion de informacion generica | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Datos de entrenamiento sinteticos: las metricas publicadas reflejan el simulador de cartera de prestamos, no documentos reales de clientes; el rendimiento en produccion puede diferir.
- Generalizacion limitada: en estilos de escritura no vistos, la coincidencia exacta de todos los campos cae al 38,0 %, lo que exige validacion y posibles correcciones humanas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir valores plausibles pero incorrectos en campos numericos como importes, tipos de interes o puntuaciones crediticias.
- Esquema fijo de ocho campos: el adaptador esta disenado para ese JSON concreto; cambios en el esquema requieren reentrenamiento.
- Idiomas soportados no documentados: no se especifica que idiomas maneja el adaptador ni el modelo base en la informacion disponible.
- Contexto maximo no documentado: no se indica la longitud de contexto efectiva para notas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base SmolLM2-135M-Instruct.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no se han publicado evaluaciones independientes.
- Uso en produccion financiera: requiere supervision humana, validacion de esquema y controles de calidad antes de tomar decisiones automaticas sobre prestamos.

## Enlaces

- Hugging Face: https://huggingface.co/imraghava/smollm2-135m-loan-notes-lora
- Codigo, generador de datos y evaluacion: https://github.com/imraghava/ml-projects/tree/main/10-lora-finetuning
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
