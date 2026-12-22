# ggufvault/Nanbeige4.3-3B-Chiseled-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4.3-3B-Chiseled, un modelo de lenguaje de 4,17 mil millones de parametros derivado de la familia Nanbeige4.3-3B y ajustado por WarCollarIndustries. La cuantizacion la firma ggufvault mediante llama.cpp en cuatro variantes estaticas K-Quant: Q8_0, Q6_K, Q5_K_M y Q4_K_M. El modelo esta pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con soporte de plantilla ChatML compatible con modo razonamiento.

El modelo emplea la arquitectura NanbeigeForCausalLM con una ventana de contexto maxima de 524.288 tokens y esta orientado a tareas de razonamiento, generacion de codigo, matematicas, conversacion multi-turno y uso agentico con function calling. La variante "Chiseled" del modelo base introduce un ajuste orientado a eficiencia: segun las cifras publicadas por el autor del modelo base, reduce el numero de tokens generados por respuesta correcta en un 33,4% y las fallas por limite de tokens en un 51,5% respecto al Nanbeige4.3-3B original.

Su relevancia actual reside en que combina un tamano reducido (4,17B parametros, apto para GPU de consumo) con un contexto declarado de medio millon de tokens y un enfoque explicito en eficiencia de razonamiento, algo poco habitual en modelos de esta escala. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal, segun metadatos del Hub) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix IQ disponibles en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |
| Plantilla de chat | ChatML (Qwen / thinking-ready), compatible con `--jinja` |
| Parametros de muestreo por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Tamano del repositorio | 14,4 GB |
| Modelo base | WarCollarIndustries/Nanbeige4.3-3B-Chiseled |
| Linaje upstream | Nanbeige/Nanbeige4.3-3B |

## Arquitectura y entrenamiento

La arquitectura es NanbeigeForCausalLM, un transformer causal decoder-only de 4,17B parametros. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa, ya que la model card del repositorio cuantizado no las detalla.

En cuanto al entrenamiento, la model card no documenta el corpus de preentrenamiento ni si hubo fases de RLHF o DPO. Si se describe el corpus de calibracion empleado para la cuantizacion: `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla estratificada de chat multi-turno, tool calling, chain-of-thought matematico y fragmentos de codigo, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La innovacion destacable del modelo base "Chiseled" es el ajuste orientado a eficiencia: reduce la verbosidad de las respuestas manteniendo o mejorando la precision, con un 31,3% menos de tokens medios de finalizacion y un 50,2% mas de respuestas correctas por token.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y modo thinking (la model card indica "thinking-ready"; plantilla compatible con etiquetas think).
- Generacion de codigo: HumanEval 92,7% en la version FP16 del modelo base.
- Matematicas y razonamiento cuantitativo: AIME 90,0% en la version FP16.
- Soporte de tool calling / function calling, con calibracion especifica para ello.
- Uso agentico y razonamiento multi-paso (multi-turn agent repos, Terminal-Bench ML).
- Capacidades multilingues limitadas a ingles y chino.
- Instrucciones complejas: IFEval 84,0% en la version FP16.
- Despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o pipelines de CI/CD mediante llama.cpp u Ollama, generando y revisando codigo con HumanEval del 92,7% (FP16) y un consumo de tokens reducido gracias al ajuste Chiseled.
- Razonamiento matematico en entornos sin GPU dedicada: con cuantizacion Q4_K_M cabe en GPUs de consumo y mantiene un 90,0% en AIME (FP16), adecuado para tutoria o resolucion de problemas paso a paso.
- Agentes autonomos multi-paso: el soporte de tool calling y su rendimiento en repositorios ML multi-turno (59,1% de tasa de exito frente al 31,8% del base) lo hacen util para tareas agenticas con llamadas a funciones.
- Atencion al cliente bilingue (ingles/chino): la ventana de 524.288 tokens permite mantener conversaciones largas con historial extenso sin truncar contexto.
- Analisis de documentos largos: el contexto de medio millon de tokens posibilita resumir o consultar documentos extensos en una sola pasada, siempre que la VRAM disponible lo permita.
- Evaluacion de instrucciones y generacion controlada: con IFEval del 84,0% (FP16), es adecuado para tareas que exigen seguir formatos y restricciones estrictas, como extraccion estructurada o generacion de informes.
- Despliegue en estaciones de trabajo con LM Studio o Jan: al ofrecerse en GGUF con cuantizaciones Q8_0 a Q4_K_M, permite probar y servir el modelo sin infraestructura cloud.

## Benchmarks y rendimiento

Las cifras siguientes corresponden al modelo base Nanbeige4.3-3B-Chiseled en FP16 (antes de la cuantizacion), copiadas por el autor del repositorio GGUF desde la model card del modelo base. No se han publicado resultados de benchmarks especificos para los pesos GGUF cuantizados en la informacion disponible.

| Benchmark | Base (precision / tokens) | Chiseled FP16 (precision / tokens) | Ahorro de tokens |
|---|---|---|---|
| HumanEval (164) | 91,5% (150/164, 2.341t) | 92,7% (152/164, 1.670t) | -28,6% |
| ARC-Challenge (319) | 94,4% (301/319, 502t) | 95,9% (306/319, 300t) | -40,2% |
| MMLU-Pro (200) | 67,0% (134/200, 2.621t) | 70,0% (140/200, 1.661t) | -36,6% |
| BBH (200) | 84,5% (169/200, 2.236t) | 87,5% (175/200, 1.134t) | -49,3% |
| IFEval (200) | 75,0% (150/200, 2.396t) | 84,0% (168/200, 1.723t) | -28,1% |
| TruthfulQA (200) | 77,0% (154/200, 1.675t) | 76,5% (153/200, 1.037t) | -38,1% |
| AIME (60) | 85,0% (51/60, 9.906t) | 90,0% (54/60, 8.830t) | -10,9% |
| ML Single-Turn Hard (102) | 45,1% (46/102, 5.468t) | 53,9% (55/102, 4.278t) | -21,8% |
| Multi-Turn Hard ML Repos (22) | 31,8% (7/22) | 59,1% (13/22) | 1,86x tasa de exito |
| Terminal-Bench ML (18) | 88,9% (16/18, 5.214t) | 94,4% (17/18, 4.354t) | -16,5% |
| GPQA Diamond 16K (198) | 71,72% (11.314 TPC) | 73,23% (9.033 TPC) | -20,2% TPC |

Resumen agregado (modelo base FP16): 5-Suite Combined (2.691 items) 85,28% frente a 82,65% del base (+2,63 pp); fallas por limite de tokens reducidas un 51,5%; tokens por respuesta correcta (TPC) 2.155,7 frente a 3.237,6 (-33,4%).

## Requisitos de hardware

- VRAM estimada para inferencia (4,17B parametros, aproximada segun cuantizacion): Q8_0 ~4,5-5 GB; Q6_K ~3,5-4 GB; Q5_K_M ~3 GB; Q4_K_M ~2,5-3 GB (sin contar cache KV, que crece con el contexto).
- Con contexto de 524.288 tokens, la cache KV puede consumir decenas de GB adicionales; en la practica conviene limitar el contexto segun la VRAM disponible.
- GPU recomendadas: para Q8_0, RTX 4080/4090 (16-24 GB) o superiores; para Q4_K_M, cabe en GPUs de consumo como RTX 3060 12 GB o RTX 4060 Ti 16 GB. En entornos servidor, A100 o H100 permiten contexto largo y mayor throughput.
- Cabe en GPU de consumo en cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-GGUF (este) | 4,17B | 524.288 | apache-2.0 | GGUF en HF, llama.cpp/Ollama/LM Studio |
| Nanbeige4.3-3B (base, FP16) | ~4,17B | no disponible en la ficha | no disponible en la ficha | HF (referenciado como linaje upstream) |
| Nanbeige4.3-3B-Chiseled-i1-GGUF | 4,17B | 524.288 | apache-2.0 | GGUF con cuantizaciones iMatrix IQ (repo hermano) |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos alternativos de otros fabricantes en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en ingles y chino, puede presentar sesgos linguisticos y culturales en esos idiomas.
- Riesgo de alucinacion: presente como en cualquier LLM; TruthfulQA del 76,5% (FP16) indica margen de mejora en veracidad.
- Limitaciones de contexto o idioma: solo ingles y chino; el contexto de 524.288 tokens es declarado, pero su uso efectivo depende de la VRAM y de la implementacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: los benchmarks corresponden al modelo base en FP16, no a los pesos GGUF cuantizados; la cuantizacion puede degradar ligeramente la precision. El modelo tiene solo 442 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion comunitaria. La fecha de creacion (2026-12-21) y el linaje deben verificarse antes de adoptarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-GGUF
- Modelo base: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Linaje upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante iMatrix: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
