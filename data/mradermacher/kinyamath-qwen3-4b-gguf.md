# mradermacher/kinyamath-qwen3-4b-GGUF

## Resumen

kinyamath-qwen3-4b-GGUF es la distribucion en formato GGUF del modelo kinyamath-qwen3-4b, un ajuste fino de Qwen3-4B orientado a razonamiento matematico en kinyarwanda (idioma oficial de Ruanda) e ingles. El modelo original lo desarrolla el usuario pacyuzu y esta publicado bajo licencia Apache 2.0. Esta version GGUF la produce mradermacher, un conocido cuantizador de la comunidad de Hugging Face, y su proposito es facilitar la ejecucion local del modelo en hardware de consumo mediante llama.cpp y derivados.

El modelo parte de la arquitectura Qwen3 de 4.022 millones de parametros (4B) y ha sido entrenado con tecnicas de aprendizaje por refuerzo (GRPO, segun las etiquetas de la model card) sobre el dataset pacyuzu/kinyamath-gsm8k-rw, un conjunto de problemas matematicos de tipo GSM8K traducidos o adaptados al kinyarwanda. Esto lo convierte en una pieza relevante para la investigacion en modelos multilingues de bajos recursos y para aplicaciones educativas en Ruanda.

La relevancia actual radica en que cubre un nicho poco atendido: el razonamiento matematico en una lengua africana de bajos recursos, con un tamano (4B) que permite desplegarlo en GPUs de consumo o incluso en CPU. El repositorio GGUF ocupa 36,4 GB e incluye 12 cuantizaciones distintas, desde Q2_K (1,8 GB) hasta f16 (8,2 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | kinyarwanda (rw) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 36,4 GB |
| Etiquetas | math, kinyarwanda, halo, grpo, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only de 4.022 millones de parametros. Sobre esa base, el autor original (pacyuzu) aplico un ajuste fino con GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo con retroalimentacion, segun las etiquetas de la model card. El dataset de entrenamiento es pacyuzu/kinyamath-gsm8k-rw, una adaptacion al kinyarwanda del conocido benchmark GSM8K de problemas matematicos de primaria. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases adicionales de SFT o DPO.

La innovacion principal no esta en la arquitectura (que hereda intacta de Qwen3) sino en el dominio de especializacion: el modelo combina capacidades de razonamiento matematico con competencia en kinyarwanda, un idioma con escasisimos recursos en el ecosistema de modelos de lenguaje. La etiqueta "halo" podria referirse a una tecnica de entrenamiento o al nombre del proyecto, pero no se detalla en la informacion disponible. Esta version GGUF es una conversion estatica sin cuantizaciones ponderadas por imatrix, segun indica el propio cuantizador.

## Capacidades

- Generacion de texto conversacional en kinyarwanda e ingles (etiqueta "conversational").
- Razonamiento matematico especializado, entrenado sobre problemas de tipo GSM8K adaptados al kinyarwanda.
- Resolucion de problemas aritmeticos de varios pasos (multi-step reasoning) en contexto educativo.
- Comprension y generacion bilingue kinyarwanda-ingles, util para traduccion de enunciados matematicos.
- Capacidades generales heredadas de Qwen3-4B (generacion de texto, respuesta a instrucciones).
- Soporte de tool calling: no confirmado en la informacion disponible para este ajuste fino.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Tutoria matematica en kinyarwanda: el modelo puede resolver y explicar paso a paso problemas aritmeticos en kinyarwanda, adecuado para plataformas educativas en Ruanda donde el idioma de instruccion primaria es el kinyarwanda.
- Traduccion de material didactico matematico: dado su entrenamiento bilingue, puede traducir enunciados de problemas entre ingles y kinyarwanda manteniendo la estructura matematica.
- Evaluacion automatica de ejercicios: integrado en un pipeline de correccion, puede comparar la solucion del estudiante con la esperada y explicar el error en kinyarwanda.
- Investigacion en NLP de bajos recursos: sirve como linea base para estudiar el rendimiento de modelos 4B en lenguas africanas y para comparar tecnicas de RL (GRPO) en dominios especializados.
- Despliegue en hardware modesto: con cuantizaciones Q4_K_M (2,6 GB) puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, lo que lo hace viable para escuelas con infraestructura limitada.
- Generacion de conjuntos de datos sinteticos: puede generar problemas matematicos y soluciones en kinyarwanda para ampliar corpus de entrenamiento de otros modelos.
- Asistente de voz para educacion: combinado con TTS/STT en kinyarwanda, puede formar parte de un asistente conversacional educativo en zonas con baja conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas de evaluacion (MMLU, GSM8K, HumanEval ni otras), y no se dispone de datos del modelo base original en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - Q2_K (1,8 GB): ~2,5 GB de VRAM.
  - Q4_K_M (2,6 GB): ~3,5 GB de VRAM.
  - Q8_0 (4,4 GB): ~5,5 GB de VRAM.
  - f16 (8,2 GB): ~9-10 GB de VRAM.
- GPU recomendadas: cualquier GPU con 6 GB o mas para Q4_K_M (RTX 3060, RTX 4060, RTX 2070). Para f16 se recomienda RTX 3080/4070 o superior. En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4 o Q5. Las cuantizaciones Q2 y Q3 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI (la etiqueta endpoints_compatible sugiere compatibilidad con endpoints tipo TGI o vLLM en su version original, no en GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa para un modelo 4B en Q4_K_M sobre una RTX 4060, cabria esperar decenas de tokens por segundo, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kinyamath-qwen3-4b-GGUF (este) | 4B | no disponible | rw, en | Apache 2.0 | GGUF |
| Qwen3-4B (base) | 4B | no disponible | multilingue | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-Math-7B | 7B | no disponible | principalmente en, zh | Apache 2.0 | safetensors, GGUF |
| Modelos matematicos en lenguas africanas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad. No se conocen otros modelos publicos especializados en matematicas en kinyarwanda con los que comparar directamente.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino sobre GSM8K en kinyarwanda puede degradar capacidades generales del Qwen3-4B original fuera del dominio matematico.
- Riesgo de alucinacion: como todo modelo generativo, puede producir soluciones matematicas plausibles pero incorrectas, especialmente en problemas fuera de la distribucion de GSM8K.
- Cobertura limitada de kinyarwanda: aunque entrenado en ese idioma, la calidad en temas no matematicos puede ser inferior a la del ingles.
- Contexto: no se ha confirmado la longitud de contexto soportada; conviene verificar en el modelo base Qwen3-4B antes de usarlo en produccion con prompts largos.
- Cuantizaciones bajas: Q2_K y Q3_K_S pueden degradar notablemente la calidad del razonamiento matematico; se recomienda Q4_K_M o superior para tareas de precision.
- Sin cuantizaciones imatrix: el cuantizador indica que no hay versiones ponderadas por imatrix, lo que puede suponer una ligera perdida de calidad frente a cuantizaciones optimizadas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que el modelo base Qwen3-4B y el dataset cumplan tambien con esa licencia.
- Fecha de creacion futura: la fecha indicada (2026-12-06) es posterior a la actual, lo que sugiere un posible error en los metadatos; conviene verificar la version real antes de desplegar.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento; se recomienda evaluar con un conjunto propio antes de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/kinyamath-qwen3-4b-GGUF
- Modelo base original: https://huggingface.co/pacyuzu/kinyamath-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/pacyuzu/kinyamath-gsm8k-rw
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#kinyamath-qwen3-4b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
