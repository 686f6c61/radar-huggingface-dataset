# mradermacher/Laravel-11-Llama-3.2-1B-Instruct-GGUF

## Resumen

Laravel-11-Llama-3.2-1B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo yannelli/Laravel-11-Llama-3.2-1B-Instruct, un ajuste fino de Llama 3.2 1B Instruct especializado en responder preguntas sobre el framework PHP Laravel 11. El modelo original fue desarrollado por el usuario yannelli y esta cuantizado por mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face. Resuelve el problema de disponer de un asistente ligero y desplegable en local para consultas tecnicas de Laravel sin depender de APIs externas.

Se trata de un transformer decoder-only denso de 1.235.814.432 parametros, derivado de Llama 3.2 1B Instruct de Meta, por lo que hereda su ventana de contexto de 128.000 tokens y su licencia Llama 3.2. El ajuste fino se realizo sobre los datasets yannelli/laravel-11-qa y yannelli/laravel-11-qa-long-form, orientados a preguntas y respuestas sobre Laravel 11, incluyendo respuestas de formato largo.

Su relevancia actual radica en que ofrece una via economica de desplegar un asistente de documentacion tecnica en hardware de consumo, con cuantizaciones que van desde 0,7 GB (Q2_K) hasta 2,6 GB (f16), lo que permite ejecutarlo en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama. Es un modelo de nicho, con solo 85 descargas, pensado para equipos que trabajan con Laravel y quieren inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 1B Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 11,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct: un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, disenado por Meta para inferencia en dispositivo. Sobre esta base, yannelli realizo un ajuste fino supervisado orientado a instrucciones, empleando los datasets yannelli/laravel-11-qa y yannelli/laravel-11-qa-long-form, que contienen pares pregunta-respuesta sobre Laravel 11 en formato corto y de formato largo. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La cuantizacion la realiza mradermacher con cuantizaciones estaticas (sin versiones ponderadas/imatrix en el momento de publicacion), generando 12 variantes GGUF. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el valor anadido del repositorio es la disponibilidad de multiples niveles de compresion para distintos presupuestos de memoria.

## Capacidades

- Generacion de texto conversacional en ingles con formato de instrucciones (chat).
- Respuesta a preguntas tecnicas sobre Laravel 11: Eloquent, migraciones, rutas, middleware, validacion, colas, etc.
- Generacion de codigo PHP orientado a Laravel en respuestas de formato corto y largo.
- Razonamiento basico y explicaciones paso a paso dentro del dominio de Laravel.
- Soporte de conversaciones multi-turno (modelo Instruct).
- Capacidades multilingues limitadas: el entrenamiento se centro en ingles; el castellano no esta garantizado.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- No dispone de vision ni audio.

## Casos de uso

- Asistente de documentacion interna de Laravel: desplegado con Ollama o llama.cpp en el portatil de cada desarrollador, responde dudas sobre Eloquent, validacion o colas sin enviar codigo a servicios externos.
- Autocompletado y generacion de snippets PHP: integrado en el IDE mediante un plugin que consulte un endpoint local compatible con la API de OpenAI (endpoints_compatible), sugiere codigo Laravel 11 en linea.
- Chatbot de soporte para equipos de desarrollo: responde preguntas frecuentes sobre convenciones y APIs del framework en un canal interno, con contexto multi-turno.
- Generacion de tests y explicaciones: a partir de un fragmento de codigo Laravel, produce explicaciones o esqueletos de tests PHPUnit, util en revisiones de codigo.
- Formacion y onboarding: sirve como tutor interactivo para nuevos miembros del equipo que aprenden Laravel 11, con respuestas de formato largo.
- Prototipado de agentes de codigo: al ser un modelo de 1B en GGUF, se puede usar como componente rapido y barato en pipelines de generacion de codigo donde la latencia importa mas que la precision absoluta.
- Despliegue en entornos air-gapped: al ejecutarse completamente en local, es adecuado para organizaciones que no pueden enviar codigo a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,0 GB con cuantizaciones Q2_K a Q5_K, 1,1 GB con Q6_K, 1,4 GB con Q8_0 y 2,6 GB con f16 (mas overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; tambien funciona en CPU. Una RTX 4090 o A100 es sobredimensionada para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4060, etc.), e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con la API de OpenAI (el repo incluye el tag endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa; para ellos habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (1B) se espera alta velocidad en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Laravel-11-Llama-3.2-1B-Instruct-GGUF | 1,24 B | 128.000 (heredado) | llama3.2 | Laravel 11 (ajuste fino) | GGUF en HF |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 | llama3.2 | Generico | safetensors y GGUF (multiples) |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | 32.768 | Apache 2.0 | Codigo generico | safetensors y GGUF |
| DeepSeek-Coder-1.3B-Instruct | 1,3 B | 16.384 | DeepSeek License | Codigo generico | safetensors y GGUF |

El modelo destaca frente a los alternativas genericas por su especializacion en Laravel 11, pero pierde en cobertura de lenguajes y en licencia (Qwen2.5-Coder usa Apache 2.0, mas permisiva). No hay benchmarks publicados que permitan comparar calidad en tareas de Laravel.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 3.2 1B Instruct y los del dataset de ajuste fino, no documentados.
- Riesgo de alucinacion: alto en un modelo de 1B; puede inventar APIs, metodos o comportamientos de Laravel 11 que no existen. Requiere verificacion contra la documentacion oficial.
- Limitaciones de contexto o idioma: el entrenamiento se realizo en ingles; el rendimiento en castellano no esta garantizado. La ventana de contexto de 128.000 tokens es la de Llama 3.2, pero no se confirma que el ajuste fino la preserve.
- Restricciones de licencia: la licencia Llama 3.2 impone condiciones de uso (incluida la politica de uso aceptable de Meta) y requiere atribucion; revisar antes de uso comercial.
- Caveat para produccion: modelo de nicho con solo 85 descargas y sin benchmarks publicados; no se recomienda como unico componente en produccion sin evaluacion previa.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Laravel-11-Llama-3.2-1B-Instruct-GGUF
- Modelo base: https://huggingface.co/yannelli/Laravel-11-Llama-3.2-1B-Instruct
- Dataset de QA: https://huggingface.co/datasets/yannelli/laravel-11-qa
- Dataset de QA de formato largo: https://huggingface.co/datasets/yannelli/laravel-11-qa-long-form
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Laravel-11-Llama-3.2-1B-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
