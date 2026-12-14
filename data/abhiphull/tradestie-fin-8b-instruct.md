# abhiphull/Tradestie-Fin-8B-Instruct

## Resumen

Tradestie-Fin-8B-Instruct es un modelo de lenguaje especializado en finanzas cuantitativas, ingeniería de payoff de opciones y tool calling estructurado, desarrollado por Tradestie sobre la base de Qwen/Qwen2.5-7B-Instruct. Se distribuye con licencia Apache-2.0 y pesos abiertos, y esta orientado a tareas de analisis de acciones, estrategias con opciones y sintesis de regimen de mercado con aritmetica determinista de breakeven, beneficio maximo, perdida maxima y retorno sobre riesgo.

El modelo se entrena en dos etapas: un SFT de completado solo-asistente con contexto de 8192 tokens y una segunda etapa de optimizacion por preferencias directas (DPO). Su proposito es sustituir las respuestas financieras imprecisas de los modelos generalistas por salidas JSON estrictas, calculos exactos de payoff y disciplina de regimen sectorial (fases 1 a 4 del llamado Sector Domino), ademas de soportar function calling compatible con OpenAI para obtener niveles de soporte y resistencia, contexto sectorial y analisis de payoff de opciones.

Con 7.615.616.512 parametros y un repositorio de 15,2 GB en safetensors, es un modelo denso de aproximadamente 8B, no un MoE, pensado para despliegue en GPU de consumo y servidores de inferencia. Su relevancia actual radica en la combinacion de pesos abiertos con un dominio financiero muy acotado y evaluaciones out-of-time declaradas por el autor, aunque con adopcion practicamente nula en el Hub en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (contexto de entrenamiento SFT; contexto nativo del base Qwen2.5-7B-Instruct superior, no confirmado para este fine-tune) |
| Tipos de cuantizacion | no disponible en la model card; el repo incluye safetensors en bfloat16 y se menciona uso via GGUF con Ollama sin detallar variantes |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF referenciado para Ollama sin artefactos publicados en el repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion por causalidad estandar y RoPE, y se especializa mediante dos etapas de entrenamiento descritas por el autor: una primera fase de SFT con completado solo-asistente (Assistant-Only Completion SFT) sobre un contexto de 8192 tokens, seguida de una segunda fase de DPO (Direct Preference Optimization). No se detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni la mezcla de datos financieros, de opciones o de herramientas utilizada.

La innovacion tecnica declarada no esta en la arquitectura sino en el comportamiento: el modelo impone guardarrailes de amplitud sectorial (por ejemplo, bloqueo de iniciacion de posiciones bajistas con puts o cortos dentro de la Fase 4 de capitulacion cuando el Domino Score es igual o superior a 80, y ajuste de stops de trailing al 4,0% en zonas de sobrecompra), sustituye retornos con dos decimales por buckets de probabilidad calibrados y anclas de distancia porcentual a los muros de gamma (Call/Put Gamma Wall), y expone tool calling nativo compatible con OpenAI para tres funciones: `get_support_resistance_levels`, `get_sector_domino_context` y `analyze_option_payoff`.

## Capacidades

- Generacion de texto y razonamiento financiero especializado en acciones y opciones.
- Calculo determinista de payoff de opciones: debito/credito neto, breakeven, beneficio maximo, colateral o perdida maxima y retorno sobre riesgo (ROR %) para Bull Call Debit Spreads, Bear Put Debit Spreads, Cash-Secured Puts, Iron Condors, diagonales OTM financiadas con LEAP (1x1) y spreads alcistas de calls 1x1x1 financiados con puts a un solo vencimiento.
- Salida JSON estricta con esquema validado (99,6% de validez segun el autor).
- Tool calling / function calling nativo compatible con OpenAI, con parser Hermes en vLLM.
- Razonamiento multi-paso y soporte de agentes para encadenar consultas de niveles, contexto sectorial y calculo de payoff.
- Disciplina de regimen sectorial (fases 1 a 4 del Sector Domino) y sintesis de muros de gamma.
- Capacidades multilingues limitadas al ingles.
- No se declaran capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Calculo de payoff de estrategias con opciones en produccion: el modelo genera breakeven, beneficio maximo, perdida maxima y ROR en JSON para estructuras como Iron Condors o diagonales financiadas con LEAP, lo que permite integrarlo en un motor de pre-trade checks que valide la aritmetica antes de enviar ordenes.
- Asistente de mesa de trading con tool calling: mediante las funciones `get_support_resistance_levels`, `get_sector_domino_context` y `analyze_option_payoff`, el modelo encadena la obtencion de niveles, el contexto sectorial y el calculo de payoff en una sola conversacion multi-turno.
- Guardarrailes de riesgo automatizados: el modelo aplica la regla de bloqueo de shorts y puts en Fase 4 de capitulacion (Domino Score >= 80) y el ajuste de trailing stops al 4,0%, lo que sirve para construir un validador de propuestas de operacion antes de su ejecucion.
- Generacion de informes estructurados de regimen de mercado: sintetiza buckets de probabilidad calibrados y distancias porcentuales a los muros de gamma Call/Put para alimentar dashboards o alertas.
- Integracion en pipelines de CI/CD de software financiero: al producir JSON con esquema estricto, puede usarse en tests automatizados de calculadoras de opciones y en la generacion de fixtures de prueba.
- Despliegue local en estaciones de trabajo de analistas: con pesos safetensors y soporte de Ollama/GGUF, permite inferencia en GPU de consumo para prototipado y analisis educativo sin enviar datos a la nube.
- Soporte educativo y de investigacion cuantitativa: explicacion paso a paso de la mecanica de spreads y de la relacion entre griegas, muros de gamma y niveles de invalidacion de riesgo.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card, correspondientes a validacion cronologica out-of-time con embargo de lookahead:

| Dimension | Qwen2.5-7B-Instruct base | Tradestie-Fin-8B-Instruct (SFT + DPO) |
|---|---|---|
| Validez estricta de esquema JSON | 84,2% | 99,6% |
| Exactitud de breakeven y beneficio maximo en opciones | 68,5% | 98,9% |
| Cumplimiento del bloqueo de shorts en Fase 4 de capitulacion | 31,0% | 99,2% |
| Seleccion direccional Dia+1 frente a delta de calendario | 54,0% | 96,5% |

No se han publicado resultados en la informacion disponible para benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparaciones con otros modelos financieros.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto completo de 8192 tokens.
- En cuantizacion de 8 bits, los pesos rondan los 8 GB; en 4 bits, alrededor de 4 a 5 GB, aunque el autor no publica variantes GGUF en el repositorio.
- GPU recomendadas: A100 40/80 GB o H100 para servidores de produccion con vLLM y contexto completo; RTX 4090 (24 GB) para bfloat16 en single-GPU con contexto reducido; RTX 3090 o RTX 4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con bfloat16 y contexto limitado, y en GPUs de 8 a 12 GB solo con cuantizacion agresiva.
- Opciones de despliegue: vLLM (comando documentado con `--enable-auto-tool-choice --tool-call-parser hermes`), transformers, Ollama con GGUF y API compatible con OpenAI alojada por Tradestie.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-8B-Instruct | 7,6B | 8192 (entrenamiento) | Apache-2.0 | Finanzas cuantitativas y opciones | Hugging Face, API Tradestie |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 nativo (no confirmado aqui) | Apache-2.0 | Proposito general | Hugging Face |
| Alternativas financieras open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de otros modelos financieros comparables en la informacion proporcionada; la unica comparacion documentada es contra el modelo base Qwen2.5-7B-Instruct en la tabla de benchmarks del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datos financieros estadounidenses y en ingles, puede heredar sesgos de mercado y de sesgo de supervivencia en los datos.
- Riesgo de alucinacion: aunque el autor declara reduccion de retornos inventados mediante buckets calibrados, el modelo sigue siendo generativo y puede producir cifras, tickers o niveles no verificados; toda salida debe contrastarse con cotizaciones en vivo.
- Limitaciones de contexto e idioma: contexto de entrenamiento de 8192 tokens y soporte unicamente en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara explicitamente que el modelo es solo para investigacion cuantitativa, ingenieria de software financiero y soporte educativo; nada de lo generado constituye asesoramiento de inversion, legal o fiscal.
- Riesgo financiero: las opciones implican riesgo sustancial de perdida; el modelo no sustituye la verificacion de cotizaciones, especificaciones de contrato ni requisitos de margen antes de ejecutar.
- Adopcion practica nula en el Hub en el momento de la ficha (0 descargas, 0 likes), lo que limita la validacion independiente de sus resultados.
- Dependencia de contexto propietario: parte de su valor (niveles en vivo, muros de gamma, fases del Sector Domino) se obtiene via la API de Tradestie, lo que introduce dependencia de un proveedor externo.
- No se documentan evaluaciones de seguridad, red teaming ni comportamiento fuera del dominio financiero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Plataforma Tradestie: https://tradestie.com/
- Hub de LLM financieros open source y API: https://tradestie.com/tools/open-source-finance-llm/
- Alertas inteligentes (muros de gamma, Sector Domino): https://tradestie.com/apps/alerts/
- Sector Domino Tracker: https://tradestie.com/tools/sector-domino-tracker/
