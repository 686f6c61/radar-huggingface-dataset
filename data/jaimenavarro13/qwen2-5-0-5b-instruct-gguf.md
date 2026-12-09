# JaimeNavarro13/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es una cuantizacion en formato GGUF del modelo Qwen2.5-0.5B-Instruct desarrollado originalmente por Alibaba Cloud (equipo Qwen). Esta publicacion, realizada por Jaime Navarro como trabajo de clase de segundo curso de Desarrollo de Aplicaciones Multiplataforma (practica RA3 de Fundamentos de IA Generativa, diciembre de 2026), ofrece dos ficheros GGUF listos para su uso con llama.cpp y LM Studio: una cuantizacion Q8_0 de 531 MB y una Q4_K_M de 398 MB.

El modelo base es un transformer decoder-only de 494.032.768 parametros (aproximadamente 0,5B) entrenado por Alibaba para instrucciones y conversacion, con soporte nativo de espanol e ingles. Esta version cuantizada mantiene la plantilla de chat ChatML embebida en el GGUF, por lo que puede usarse directamente sin configuracion adicional en herramientas compatibles con llama.cpp.

La relevancia de esta ficha es doble: por un lado, documenta una cuantizacion artesanal con decisiones tecnicas interesantes (el tamano oculto de 896 no es multiplo de 256, lo que obliga a mezclar tipos de cuantizacion en Q4_K_M); por otro, ejemplifica el caso de uso de modelos sub-1B para entornos con recursos muy limitados, como portatiles sin GPU dedicada o sistemas embebidos, donde el rendimiento en tokens por segundo prima sobre la exactitud absoluta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 (aproximadamente 0,5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la validacion se hizo con 4096 tokens) |
| Tipos de cuantizacion | Q8_0 (531 MB, 8,50 bits por peso) y Q4_K_M (398 MB, 6,35 bits por peso real) |
| Idiomas soportados | espanol e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el original en safetensors BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only denso con un tamano oculto de 896 dimensiones, vocabulario de 151.936 tokens y entrenamiento por instrucciones (instruction tuning) realizado por Alibaba. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos deben consultarse en la model card oficial del modelo base.

La cuantizacion se realizo en tres pasos documentados por el autor: descarga del modelo original en safetensors BF16, conversion a GGUF F16 mediante `convert_hf_to_gguf.py --outtype f16` (llama.cpp, commit `019951e`, Python 3.15) y cuantizacion con `llama-quantize` (llama.cpp b13095, commit `de96f03cd`) a Q8_0 y Q4_K_M. La innovacion tecnica destacable es la gestion de la incompatibilidad dimensional: como el tamano oculto es 896 (no multiplo de 256), 144 de los 290 tensores no admiten Q4_K y se almacenan en Q5_0 (algunos en Q8_0), y el tensor de embeddings (151.936 x 896) va en Q8_0. Esto eleva el promedio a 6,35 bits por peso en lugar de los aproximadamente 4,9 tipicos de un Q4_K_M, con un tamano final de 398 MB, practicamente identico al Q4_K_M publicado por lmstudio-community (397,81 MB).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML embebida en el GGUF.
- Razonamiento basico y respuesta a preguntas de conocimiento general (con limitaciones notables por el tamano).
- Generacion de codigo sencillo y formateo de salida estructurada (JSON), segun la bateria de validacion del autor.
- Traduccion entre espanol e ingles.
- Calculo aritmetico basico (con errores frecuentes en operaciones simples, segun la validacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a espanol e ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatiles sin GPU dedicada: con 956 MB de RAM para el modelo Q4_K_M y 35,3 tokens/s en un Intel i5-12400, es viable para prototipos de chat en tiempo real sin conexion a internet.
- Clasificacion y etiquetado de texto en pipelines de bajo coste: su tamano reducido permite ejecutarlo en CPU junto a otros procesos, usando el formato JSON para devolver etiquetas estructuradas.
- Generacion de respuestas cortas en aplicaciones de escritorio: integrable via LM Studio (`lms import` y `lms load`) o `llama-server`, sin necesidad de infraestructura de GPU.
- Traduccion espanol-ingles en herramientas ofimaticas o plugins: adecuado para traducciones de frases cortas donde la latencia prima sobre la fidelidad absoluta.
- Educacion y demostraciones de IA generativa: su huella de memoria (menos de 1 GB en Q4_K_M) lo hace idoneo para aulas y entornos de aprendizaje donde se explica el flujo conversion-cuantizacion-inferencia.
- Pruebas de integracion en CI/CD para validar pipelines de inferencia: sirve como modelo de humo (smoke test) para verificar que un servidor llama.cpp o un cliente compatible responde correctamente antes de desplegar modelos mayores.
- Generacion de codigo asistida en editores ligeros: puede producir fragmentos de codigo sencillos y comandos de shell, aunque requiere revision humana por su tasa de error.

## Benchmarks y rendimiento

La unica validacion disponible es la bateria de 8 preguntas del autor (5 de calculo, conocimiento, traduccion, codigo y JSON; 3 sobre git, SQL y HTTP), ejecutada en LM Studio 0.4.26 con contexto 4096, temperatura 0, sobre un Intel Core i5-12400 (6 nucleos / 12 hilos), 16 GB de RAM y GPU integrada Intel UHD 730.

| Version | Tamano | RAM del modelo | tokens/s (respuesta larga) | Aciertos |
|---|---|---|---|---|
| F16 (referencia) | 994 MB | 2.163 MB | 19,1 | 5/8 |
| Q8_0 | 531 MB | 1.275 MB | 29,7 | 5/8 |
| Q4_K_M | 398 MB | 956 MB | 35,3 | 5/8 |

Las tres versiones fallan las mismas preguntas (17 + 25, el comando `git checkout -b` y el codigo HTTP 404), lo que indica que los fallos se deben al tamano del modelo y no a la cuantizacion. En respuestas cortas, las tres versiones producen exactamente el mismo texto. No se han calculado perplejidad ni divergencia KL, por lo que no hay metricas de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 956 MB para Q4_K_M y 1.275 MB para Q8_0 (medidos en LM Studio con contexto 4096); el F16 de referencia requiere 2.163 MB.
- GPU recomendadas: no se requiere GPU dedicada; el autor valido exclusivamente en CPU (Intel UHD 730 integrada).
- Cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre (GTX 1050, RTX 3050, etc.), aunque no se han publicado mediciones en GPU.
- Opciones de despliegue: LM Studio (`lms import qwen05-Q4_K_M.gguf --copy`, `lms load qwen05@q4_k_m`) y `llama-server -m qwen05-Q4_K_M.gguf`; al ser GGUF estandar, tambien es compatible con llama.cpp, Ollama y otros runners que acepten GGUF.
- Latencia y throughput medidos: 35,3 tokens/s en Q4_K_M, 29,7 tokens/s en Q8_0 y 19,1 tokens/s en F16, sobre CPU Intel i5-12400 con respuestas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-GGUF (este) | 0,5B | no disponible | Apache 2.0 | GGUF (Q8_0, Q4_K_M) | Cuantizacion artesanal con mezcla Q5_0/Q8_0 por dimension 896 |
| Qwen2.5-0.5B-Instruct (original) | 0,5B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar; referencia de calidad |
| Q4_K_M de lmstudio-community | 0,5B | no disponible | Apache 2.0 | GGUF Q4_K_M | 397,81 MB, tamano practicamente identico al de este repo |
| SmolLM2-360M-Instruct | 0,36B | no disponible | Apache 2.0 | safetensors, GGUF | Alternativa sub-1B de Hugging Face; no comparada en la informacion disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeno (0,5B): se equivoca en calculos sencillos y en datos concretos (por ejemplo, atribuye el Quijote a «Juan de Avila») e inventa definiciones tecnicas.
- Riesgo alto de alucinacion en tareas que requieran exactitud factual; no se recomienda para usos donde la respuesta deba ser exacta sin revision humana.
- La validacion es una bateria corta de 8 preguntas, en un solo equipo y sin GPU; no mide la calidad con precision (sin perplejidad ni divergencia KL).
- Idiomas limitados a espanol e ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion proporcionada; la validacion se realizo con 4096 tokens.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El metadato `general.name` del GGUF quedo como «Qwen05 Hf» por el conversor; puede afectar a herramientas que lean ese campo para identificar el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JaimeNavarro13/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- llama.cpp (repositorio del motor de inferencia): https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai/
