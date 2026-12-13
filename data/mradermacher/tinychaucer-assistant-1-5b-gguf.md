# mradermacher/tinychaucer-assistant-1.5b-GGUF

## Resumen

tinychaucer-assistant-1.5b es un modelo de lenguaje conversacional de pequeno tamano (1.543.714.304 parametros, aproximadamente 1,5 mil millones) desarrollado por zwfiles y cuantizado a formato GGUF por mradermacher. Su especialidad es el ingles medio (codigo de idioma `enm`), la variante historica del ingles empleada por Geoffrey Chaucer en el siglo XIV, ademas del ingles moderno. El modelo parte de una base afinada mediante preentrenamiento continuado, ajuste supervisado (SFT) y optimizacion por preferencias (DPO) sobre un conjunto de datos sinteticos de preguntas y respuestas en ingles medio.

El modelo resuelve un nicho muy concreto: la generacion y comprension de texto en ingles medio con fines de investigacion filologica, docencia y experimentacion linguistica. No esta pensado como un asistente generalista, sino como una herramienta especializada para trabajar con textos chaucerianos y traduccion entre ingles medio e ingles moderno. Su tamano reducido permite ejecutarlo en hardware de consumo.

Esta ficha documenta la version cuantizada publicada por mradermacher, que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta f16) para su uso con llama.cpp, Ollama y otras herramientas compatibles. La licencia Apache 2.0 facilita su uso comercial, aunque la calidad del modelo en tareas generales es limitada por su tamano y su enfoque especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, inferida del pipeline conversacional y la libreria transformers; detalles no disponibles) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles medio (`enm`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, tipo de activacion, etc.). Los tags de la model card indican que el modelo se construyo mediante un proceso en tres fases: preentrenamiento continuado (continued-pretraining) sobre textos en ingles medio, seguido de ajuste supervisado (SFT) y optimizacion por preferencias directas (DPO). Este pipeline sugiere un modelo base preentrenado al que se le adapto el dominio linguistico historico antes de alinear su comportamiento conversacional.

El conjunto de datos de entrenamiento es `zwfiles/middle-english-qa-synthetic`, un dataset sintetico de pares pregunta-respuesta en ingles medio. No se especifica el numero de tokens de entrenamiento, la composicion exacta del corpus ni la tecnica de cuantizacion empleada por mradermacher (los comentarios internos de la model card mencionan `quantize_version: 2` y `output_tensor_quantised: 1`, pero no aportan mas detalle). No se han documentado innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles medio (`enm`) e ingles moderno (`en`).
- Respuesta a preguntas sobre tematica chauceriana y linguistica historica del ingles.
- Traduccion y adaptacion entre ingles medio e ingles moderno (inferido del dataset de QA sintetico).
- Formato conversacional compatible con plantillas de chat de transformers.
- Compatibilidad con endpoints y herramientas de inferencia GGUF (llama.cpp, Ollama).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas a los dos idiomas declarados.

## Casos de uso

- Investigacion filologica del ingles medio: el modelo puede generar y comentar pasajes en ingles medio para apoyar el estudio de la evolucion del lexico y la sintaxis chauceriana, gracias a su entrenamiento especifico en ese dominio.
- Docencia universitaria de literatura medieval: util como herramienta de practica para estudiantes que necesiten generar o interpretar fragmentos en ingles medio con retroalimentacion inmediata.
- Creacion de contenido historico: escritura de dialogos o textos ambientados en la Inglaterra del siglo XIV que requieran un registro linguistico verosimil.
- Traduccion asistida ingles medio-ingles moderno: apoyo a la traduccion de pasajes de los Canterbury Tales u obras contemporaneas, con la cautela de revisar siempre la salida por un experto.
- Experimentacion en NLP historico: banco de pruebas para investigar como modelos pequenos (1,5B) se comportan en variedades linguisticas de bajos recursos tras preentrenamiento continuado.
- Prototipado de asistentes tematicos: integracion en demos o instalaciones interactivas de museos y exposiciones sobre literatura medieval, donde el reducido coste de inferencia en CPU es una ventaja.
- Despliegue ligero en local: ejecucion en portatiles o equipos sin GPU mediante cuantizaciones Q4_K_M (1,1 GB), adecuado para pruebas offline y entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 0,8 GB (Q2_K) hasta 3,2 GB (f16); las cuantizaciones recomendadas Q4_K_M y Q4_K_S ocupan en torno a 1,0-1,1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en GPU de datacenter (A100, H100) aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (tag `ollama` en la model card), y cualquier runtime compatible con GGUF; los pesos originales en safetensors pueden servirse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en hardware moderno, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de ~1,5B en formato GGUF, pero no hay benchmarks que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| tinychaucer-assistant-1.5b | ~1,5B | no disponible | enm, en | Apache 2.0 | GGUF, safetensors |
| Alternativas de ~1,5B generalistas | ~1,5B | no disponible | multi | variable | GGUF, safetensors |

No se han encontrado modelos especializados en ingles medio con los que comparar directamente en la informacion disponible.

## Limitaciones y advertencias

- Modelo de nicho: su entrenamiento esta orientado al ingles medio y a tematica chauceriana; el rendimiento en tareas generales de razonamiento, codigo o matematicas sera muy limitado.
- Riesgo de alucinacion: al ser un modelo pequeno (1,5B) entrenado sobre datos sinteticos, es probable que genere contenido historicamente incorrecto o gramaticalmente inconsistente en ingles medio; requiere revision experta.
- Sesgos: los derivados del corpus sintetico de entrenamiento y del modelo base; no se documentan evaluaciones de sesgo.
- Limitaciones de idioma: solo se declaran `enm` y `en`; no hay soporte documentado de castellano ni de otras lenguas.
- Longitud de contexto: no documentada, lo que dificulta planificar su uso en conversaciones largas o documentos extensos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad o idoneidad del modelo para produccion.
- Datos de entrenamiento sinteticos: la calidad del dataset de QA sintetico condiciona directamente la fiabilidad de las respuestas.
- Sin benchmarks publicados: no es posible evaluar objetivamente su calidad frente a alternativas.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/tinychaucer-assistant-1.5b-GGUF
- Modelo base: https://huggingface.co/zwfiles/tinychaucer-assistant-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/zwfiles/middle-english-qa-synthetic
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#tinychaucer-assistant-1.5b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
