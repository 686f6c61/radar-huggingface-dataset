# APLUX-Pandora/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje compacto de 1.700 millones de parametros desarrollado por APLUX-Pandora como un ajuste (finetune) del modelo LiquidAI/LFM3-1.7B de Liquid AI. Se distribuye especificamente para su ejecucion en dispositivos con NPU de Qualcomm (SoC de las familias QCS8550, QCS9075, QCS8625 y QCS8275), empaquetado en un formato propietario denominado AIDEM y cargado mediante un SDK propio. El modelo esta pensado para conversacion de texto multi-turno en el borde (edge), con modo de razonamiento opcional y reutilizacion de estado KV/recurrente de hasta 8.192 tokens.

La relevancia de esta publicacion radica en su enfoque de despliegue: no se ofrece como pesos estandar de transformers, sino como artefactos optimizados para la NPU Hexagon de Qualcomm a traves de la plataforma Aidlux LMS, lo que lo aleja del ecosistema habitual de inferencia (vLLM, llama.cpp, Ollama). El repositorio ocupa 23,7 GB, un tamano desproporcionado para un modelo de 1,7B, lo que sugiere que incluye artefactos compilados para multiples objetivos de hardware.

La arquitectura subyacente es hibrida, combinando capas convolucionales y de atencion, segun describe el autor. La licencia es la LFM Open License v1.0, con una restriccion explicita de uso comercial para entidades con ingresos anuales iguales o superiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida convolucional + atencion (segun model card) |
| Parametros totales | 1,7 mil millones (segun denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 8.192 tokens de estado KV/recurrente reutilizable |
| Tipos de cuantizacion | no disponible (artefactos compilados por SoC, no cuantizacion declarada) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | AIDEM (formato propietario cargado por SDK Pandora); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un modelo hibrido que intercala capas convolucionales con capas de atencion, disenado por Liquid AI para eficiencia en inferencia. La model card de esta publicacion no aporta detalles sobre el proceso de ajuste realizado por APLUX-Pandora: no se especifica el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documenta si el finetune altero la tokenizacion o la configuracion original, aunque el autor indica que los ficheros originales de modelo, tokenizer y configuracion conservan sus derechos bajo la licencia LFM.

La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado: el modelo se distribuye como artefactos AIDEM compilados por objetivo de SoC, con soporte de cache de estado KV/recurrente reutilizable de hasta 8.192 tokens en la NPU. Segun el autor, no se requiere una instalacion separada de QNN, ya que la carga se realiza mediante Aidlux LMS. El modo de razonamiento (thinking) es opcional, aunque la model card no detalla su mecanismo interno.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato de chat.
- Modo de razonamiento opcional (thinking mode), activable de forma explicita.
- Cache de estado KV/recurrente reutilizable de hasta 8.192 tokens, orientado a reducir el coste de contexto en conversaciones largas.
- Ejecucion en NPU de Qualcomm (Hexagon) mediante el SDK Pandora y Aidlux LMS.
- Interfaz Python (`LanguageModel.from_pretrained` / `generate`) y demo web incluida en el repositorio de GitHub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistentes conversacionales en dispositivos empotrados: el modelo esta empaquetado para SoCs Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275), por lo que encaja en terminales, equipos industriales o dispositivos IoT que necesiten un asistente de texto local sin depender de la nube.
- Procesamiento de lenguaje en el borde con requisitos de privacidad: al ejecutarse en la NPU del dispositivo, los datos del usuario no salen del equipo, lo que resulta adecuado para entornos sanitarios, financieros o industriales con requisitos de confidencialidad.
- Chat multi-turno con contexto moderado: la cache reutilizable de hasta 8.192 tokens permite mantener conversaciones con historial sin recalcular el estado en cada turno, util en interfaces de voz o texto de atencion al cliente embebidas.
- Razonamiento asistido en campo: el modo thinking opcional permite tareas de analisis breve (clasificacion, extraccion de datos, resumen) en dispositivos moviles o ruggedizados sin conectividad.
- Prototipado rapido de aplicaciones edge con Python: el SDK ofrece una API minima (`from pandora_lfm3_1p7b import LanguageModel`) que facilita integrar el modelo en scripts de validacion y demos sobre hardware Qualcomm.
- Evaluacion de hardware NPU para equipos de investigacion: el repositorio incluye objetivos compilados para varios SoC, lo que permite comparar latencia y comportamiento del mismo modelo en distintas plataformas sin recompilar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos, y tampoco ofrece datos de latencia o throughput por SoC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se ejecuta en NPU de Qualcomm, no en GPU convencional, por lo que la metrica de VRAM no aplica directamente.
- GPU recomendadas: no aplica segun la documentacion; el despliegue esta orientado a SoC Qualcomm con NPU (QCS8550, QCS9075, QCS8625, QCS8275).
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: SDK Pandora (`pandora_lfm3_1p7b`) sobre Aidlux LMS, con requisito de que `sudo lms check` devuelva true. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| APLUX-Pandora/LFM3-1.7B | 1,7B | 8.192 tokens de estado reutilizable | LFM Open License v1.0 (uso comercial restringido a <10M USD de ingresos) | AIDEM, NPU Qualcomm | Finetune de LiquidAI/LFM3-1.7B |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible en esta ficha | LFM Open License v1.0 | Pesos originales del modelo base | Modelo de referencia del que deriva |
| Modelos edge de ~1-2B (p. ej. familias tipo Qwen o Llama de 1-2B) | ~1-2B | variable | variable | safetensors, GGUF, multiples runtimes | Comparativa generica; no se dispone de datos concretos de rendimiento frente a este modelo |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion comercial: la LFM Open License v1.0 no autoriza el uso comercial a entidades juridicas con ingresos anuales iguales o superiores a 10 millones de dolares. Es imprescindible revisar el texto completo de la licencia y el NOTICE antes de un despliegue en produccion.
- Acoplamiento al hardware: el modelo solo se distribuye en formato AIDEM para NPU Qualcomm; no hay pesos estandar (safetensors/GGUF) en este repositorio, lo que impide su uso en GPU convencional o en runtimes habituales.
- Dependencia de SDK propietario: la inferencia requiere Aidlux LMS y el SDK Pandora, lo que limita la portabilidad y la auditoria del codigo de ejecucion.
- Idiomas no declarados: no se especifica que lenguas soporta el modelo, por lo que no se puede garantizar calidad en castellano ni en otros idiomas sin evaluacion previa.
- Riesgo de alucinacion: no documentado en la model card; como todo modelo de 1,7B, cabe esperar una fiabilidad limitada en tareas de conocimiento factual y razonamiento complejo.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Ausencia de benchmarks: no hay metricas publicadas que permitan estimar la calidad del finetune frente al modelo base ni frente a alternativas.
- Madurez: el repositorio registra cero descargas y cero likes en el momento de la consulta, y la grabacion de demo esta pendiente de publicacion, lo que sugiere un estado muy temprano.
- Tamano del repositorio: 23,7 GB para un modelo de 1,7B implica artefactos redundantes por SoC; conviene descargar solo el objetivo necesario mediante los filtros `--include`/`--exclude` indicados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APLUX-Pandora/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/lfm3-1.7b-demo
- Instrucciones de instalacion: https://github.com/APLUX-Pandora/lfm3-1.7b-demo#1-install
- Ejecucion de la demo web: https://github.com/APLUX-Pandora/lfm3-1.7b-demo#3-run-the-web-demo
- API Python: https://github.com/APLUX-Pandora/lfm3-1.7b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/lfm3-1.7b-demo/blob/main/examples/README.md
- Licencia LFM Open License v1.0: https://huggingface.co/APLUX-Pandora/LFM3-1.7B/blob/main/LICENSES/LFM-Open-License-v1.0.txt
- Acuerdo Pandora: https://huggingface.co/APLUX-Pandora/LFM3-1.7B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
