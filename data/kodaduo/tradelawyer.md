# kodaduo/tradelawyer

## Resumen

KodaDuo Trade Lawyer AI es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct orientado al analisis de contratos comerciales internacionales. Lo desarrolla kodaduo y se publica en Hugging Face bajo el identificador `kodaduo/tradelawyer`. El modelo esta especializado en auditar contratos transfronterizos bajo la convencion UN CISG y los Incoterms 2020, detectar clausulas de riesgo (red flags), asignar una puntuacion de riesgo de 0 a 100 y proponer reescrituras legales (redline rewrites).

Se trata de un adaptador LoRA entrenado con QLoRA mediante Unsloth sobre la base Qwen2.5-7B-Instruct, con 3.126 muestras curadas procedentes de CUAD, Law StackExchange, LegalBench y casos multilingues propios de CISG e Incoterms 2020. El repositorio ocupa 0,2 GB, lo que confirma que se distribuye como adaptador y no como pesos completos. Su relevancia radica en cubrir un nicho concreto del ambito legal-comercial internacional con un modelo ligero, desplegable en hardware de consumo mediante cuantizacion de 4 bits, y con soporte para ingles, japones, uzbeco y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en el ejemplo de uso; contexto nativo de Qwen2.5-7B-Instruct no especificado en la model card |
| Tipos de cuantizacion | 4 bits (load_in_4bit) segun el ejemplo de la model card; no se listan otras |
| Idiomas soportados | en, ja, uz, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros, y se ajusta mediante QLoRA con la libreria Unsloth. El entrenamiento emplea 3.126 registros legales curados que combinan CUAD (clausulas contractuales), Law StackExchange, LegalBench y casos multilingues propios sobre UN CISG e Incoterms 2020. La model card reporta una perdida final de entrenamiento de 0,000121 y una perdida de validacion final de 0,000066, valores extremadamente bajos que conviene interpretar con cautela al no acompanarse de metricas de evaluacion independientes.

No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. El prompt de sistema del ejemplo instruye al modelo para actuar como abogado de comercio internacional especializado en CISG e Incoterms 2020, lo que sugiere un entrenamiento orientado a tareas de auditoria contractual y generacion de reescrituras.

## Capacidades

- Auditoria de contratos comerciales internacionales bajo UN CISG e Incoterms 2020.
- Deteccion de clausulas de riesgo (red flags) de tipo financiero o legal.
- Asignacion de una puntuacion de riesgo de 0 a 100.
- Generacion de reescrituras legales (redline rewrites) para corregir clausulas problematicas.
- Generacion de texto y razonamiento en el dominio legal-comercial.
- Soporte multilingue en ingles, japones, uzbeco y ruso.
- Formato de conversacion con roles system/user mediante chat template de Qwen.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Revision previa de contratos de exportacion: el modelo puede analizar clausulas de entrega, pago y responsabilidad bajo Incoterms 2020 y senalar condiciones desfavorables antes de la firma.
- Deteccion de red flags financieras: ante clausulas como pago anticipado del 100% antes de inspeccion, el modelo asigna una puntuacion de riesgo y justifica la alerta.
- Generacion de redlines para negociacion: el modelo propone reescrituras legales de clausulas abusivas o ambiguas que el equipo juridico puede revisar y adaptar.
- Asistencia a equipos de comercio exterior en multiples idiomas: con soporte para en, ja, uz y ru, puede atender consultas de contrapartes en mercados de Asia Central, Japon o Rusia.
- Formacion y simulacion legal: el modelo puede generar escenarios de auditoria contractual para entrenar a equipos junior en la identificacion de riesgos CISG.
- Clasificacion y triaje de contratos: integrado en un pipeline, puede preclasificar contratos por nivel de riesgo y priorizar la revision humana.
- Soporte a despachos y asesorias: como primer filtro en la revision de contratos transfronterizos, reduciendo el tiempo de revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento y validacion (0,000121 y 0,000066), sin metricas estandar como MMLU, HumanEval o GSM8K ni evaluaciones especificas del dominio legal.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits: aproximadamente 5-6 GB para el modelo base de 7B mas el adaptador.
- VRAM estimada en precision completa (bf16/fp16): aproximadamente 15-16 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para precision completa; GPUs consumer con 8 GB o mas para cuantizacion 4 bits.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM usando carga en 4 bits.
- Opciones de despliegue: el ejemplo oficial usa Unsloth con `FastLanguageModel` y `load_in_4bit=True`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, aunque al ser un adaptador LoRA sobre Qwen2.5-7B-Instruct podria fusionarse y desplegarse con las herramientas habituales para ese modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kodaduo/tradelawyer | 7B (base) + LoRA | 2048 en ejemplo | Legal comercial internacional (CISG, Incoterms) | apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | no especificado aqui | Generalista | apache-2.0 | Hugging Face |
| Modelos legales generalistas de 7B | 7B | variable | Legal general | variable | variable |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-7B-Instruct es la referencia directa, ya que el ajuste LoRA anade especializacion en CISG e Incoterms 2020 a costa de un dominio mas restringido.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo de lenguaje de 7B, puede generar referencias legales, articulos o interpretaciones inexactas; toda salida debe ser revisada por un profesional del derecho.
- Sesgos conocidos: no se documentan sesgos especificos, pero hereda los del modelo base Qwen2.5-7B-Instruct y los del dataset de entrenamiento.
- Limitaciones de contexto: el ejemplo de uso fija `max_seq_length=2048`, insuficiente para contratos extensos; no se confirma si el modelo soporta contextos mayores.
- Limitaciones de idioma: solo se declaran en, ja, uz y ru; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen2.5-7B-Instruct.
- Caveat de produccion: el repositorio tiene 0 descargas y 1 like, sin evaluacion independiente; las perdidas de entrenamiento extremadamente bajas no garantizan generalizacion.
- El identificador del ejemplo de codigo (`kodaduo/Trade-Lawyer-AI-Qwen2.5-7B`) no coincide con el ID del repositorio (`kodaduo/tradelawyer`), lo que puede causar errores de carga.
- No es un sustituto de asesoramiento legal profesional; su uso en produccion requiere supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/kodaduo/tradelawyer
- Repositorio GitHub: https://github.com/kodaduo/Trade-Lawyer-AI/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
