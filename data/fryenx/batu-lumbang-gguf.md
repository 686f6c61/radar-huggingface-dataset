# FryenX/batu-lumbang-gguf

## Resumen

Batu Lumbang Q4_K_M es una version cuantizada en GGUF de un fine-tuning sobre Qwen3.5 de 1.900 millones de parametros, publicada por el usuario FryenX en Hugging Face. El modelo esta orientado a actuar como asistente de informacion para el proyecto SIMAGRO y su aplicacion de ecoturismo de manglares Batu Lumbang, con soporte para indonesio e ingles.

Se distribuye como un unico archivo GGUF con cuantizacion Q4_K_M y una ventana de contexto configurada en 4.096 tokens para la aplicacion de destino. La model card indica que requiere una build reciente de `llama.cpp` (objetivo probado: build `b11429`) debido a la arquitectura hibrida de Qwen3.5, y ofrece un comando `llama-server` con parametros de muestreo concretos (temperatura 0,2 y top-p 0,9) junto con un endpoint compatible con la API de OpenAI en `/v1/chat/completions`.

El modelo acumula cero descargas y cero likes en el momento de la consulta, no declara licencia explicita y no publica datos de entrenamiento, evaluacion ni benchmarks. Su relevancia es, por tanto, acotada: es un artefacto de despliegue para un caso de uso muy especifico (asistente informativo de un espacio natural) y no una alternativa generalista verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida (Qwen3.5), segun la model card |
| Parametros totales | 1.900 millones (modelo base Qwen3.5 1.9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (configurado para la aplicacion) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | indonesio (id) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (`batu-lumbang-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

La model card describe el modelo como un fine-tuning de Qwen3.5 1.9B y senala que Qwen3.5 emplea una "arquitectura hibrida", sin detallar la composicion exacta de capas (atencion, SSM u otros modulos). El artefacto publicado es unicamente el archivo GGUF cuantizado en Q4_K_M, no los pesos en precision completa ni el adaptador de fine-tuning.

No se proporciona informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el proceso de ajuste (SFT, DPO o RLHF) ni hiperparametros. La unica referencia al dominio es la finalidad declarada: asistente de informacion del proyecto SIMAGRO sobre el ecoturismo de manglares de Batu Lumbang. Tampoco se documentan innovaciones tecnicas propias del fine-tuning.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, orientada a consultas informativas sobre el proyecto SIMAGRO y el ecoturismo de manglares.
- Integracion mediante endpoint compatible con la API de OpenAI (`/v1/chat/completions`), adecuado para consumo desde una aplicacion web.
- Ejecucion local con `llama.cpp` mediante `llama-server`, con control de temperatura, top-p y longitud maxima de generacion.
- Ventana de contexto de 4.096 tokens, suficiente para conversaciones de varios turnos con historial moderado.
- Razonamiento, generacion de codigo, matematicas, vision, tool calling, uso de agentes y modo de razonamiento extendido: no disponibles o no documentados en la informacion proporcionada.

## Casos de uso

- Asistente informativo del proyecto SIMAGRO: el modelo responde preguntas frecuentes sobre el ecosistema de manglares de Batu Lumbang y las actividades de ecoturismo, sirviendo directamente el endpoint de chat de la aplicacion web.
- Chatbot de atencion a visitantes: con 4.096 tokens de contexto puede mantener conversaciones multi-turno sobre horarios, rutas, normas de visita y conservacion, con temperatura baja (0,2) para respuestas mas deterministas.
- Despliegue en servidor modesto: al ser un GGUF Q4_K_M de 1.9B ejecutable con 2 hilos (`-t 2`) en `llama-server`, permite alojar el asistente en infraestructura de bajo coste o en el propio entorno del proyecto.
- Soporte bilingue para turismo local e internacional: atiende en indonesio a visitantes locales y en ingles a visitantes extranjeros dentro del mismo asistente.
- Integracion en aplicaciones web existentes: el endpoint compatible con OpenAI permite conectar el modelo a frameworks de frontend o backend sin adaptadores propietarios.
- Prototipado de asistentes de dominio acotado: sirve como plantilla para otros proyectos de conservacion o turismo rural que necesiten un asistente especializado pequeno y desplegable en local.
- Generacion de respuestas con longitud controlada: el parametro `-n 240` de la configuracion de ejemplo limita la salida, util para fichas informativas breves en interfaces de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un Q4_K_M de 1.9B se situa tipicamente en el rango de 1,5-2 GB de memoria, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles. La model card solo documenta ejecucion con `llama.cpp` usando 2 hilos de CPU (`-t 2`), lo que sugiere que el objetivo previsto es CPU o hardware de baja gama.
- GPU de consumo: no hay confirmacion del autor; por tamano, el modelo es compatible con GPUs de consumo modestas y con ejecucion totalmente en CPU.
- Opciones de despliegue: `llama.cpp` (build reciente, probado con `b11429`) mediante `llama-server`, con endpoint compatible con OpenAI en `/v1/chat/completions`. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles. La configuracion de ejemplo fija `-t 2`, `-c 4096`, `-n 240`, `--temp 0.2` y `--top-p 0.9`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni referencias a modelos comparables evaluados frente a este fine-tuning.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican los terminos de uso, por lo que el uso comercial no puede asumirse permitido y requiere contacto con el autor.
- Sin benchmarks ni evaluacion: no hay metricas de calidad, alucinacion ni cobertura del dominio, de modo que el rendimiento real sobre las preguntas de SIMAGRO no esta verificado.
- Cobertura linguistica limitada a indonesio e ingles; el espanol no esta soportado de forma declarada.
- Contexto de 4.096 tokens: insuficiente para documentos largos, recuperacion de multiples pasajes extensos o historiales de conversacion prolongados.
- Requisito de version: la arquitectura hibrida de Qwen3.5 exige una build reciente de `llama.cpp` (objetivo `b11429`); versiones antiguas pueden fallar al cargar el modelo.
- Riesgo de alucinacion: al ser un fine-tuning de un modelo de 1.9B sin datos de evaluacion publicados, las respuestas factuales sobre el espacio natural deben validarse contra fuentes oficiales del proyecto.
- Repositorio sin traccion: cero descargas y cero likes en la fecha de consulta, sin senales de mantenimiento ni soporte comunitario.
- No se documentan sesgos conocidos ni restricciones adicionales de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/FryenX/batu-lumbang-gguf
