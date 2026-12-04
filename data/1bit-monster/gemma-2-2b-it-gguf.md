# 1bit-MONSTER/gemma-2-2b-it-GGUF

## Resumen

`1bit-MONSTER/gemma-2-2b-it-GGUF` es un repositorio de redistribución del modelo Gemma 2 de 2B parámetros en su variante instruction-tuned (`google/gemma-2-2b-it`), empaquetado en formato GGUF con cuantización Q4_K_M. El autor del repositorio, 1bit-MONSTER, no ha cuantizado ni convertido los pesos: según la propia model card, se trata de un espejo de los bytes publicados por bartowski en `bartowski/gemma-2-2b-it-GGUF` en una revisión concreta. El valor añadido del repositorio es la medición de rendimiento publicada para su propio motor de inferencia (1bit engine) sobre hardware Strix Halo.

El modelo base, Gemma 2 2B, es un transformer decoder-only de Google con 2.614.341.888 parámetros, diseñado para ejecución en dispositivos de gama baja y entornos con recursos limitados. Esta versión GGUF permite ejecutarlo con llama.cpp y herramientas compatibles sin necesidad de GPU de datacenter.

La relevancia de este repositorio es doble: por un lado, ofrece un fichero GGUF listo para usar con métricas de rendimiento reales (throughput de prompt processing y generación) en un APU AMD; por otro, el autor advierte explícitamente de que la calidad de la cuantización Q4_K_M queda por debajo de su propio umbral de aceptación (92,6 % de coincidencia top-1 frente a BF16), y recomienda Q8_0 o superior para usos sensibles a la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 2 2B de Google); pesos en formato GGUF |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 2 2B soporta 8.192 tokens, dato no confirmado en este repositorio) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en este repo); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (`gemma-2-2b-it-Q4_K_M.gguf`) |
| Tamano del repositorio | 1,7 GB |
| Modelo base | google/gemma-2-2b-it |
| Origen de la cuantizacion | bartowski/gemma-2-2b-it-GGUF (revision 855f67caed130e1befc571b52bd181be2e858883) |
| Etiquetas | gguf, imatrix, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

Este repositorio no aporta información sobre el entrenamiento del modelo base; únicamente redistribuye pesos ya entrenados por Google y cuantizados por bartowski. El modelo subyacente es Gemma 2 2B en variante instruction-tuned, un transformer decoder-only denso de 2,6 mil millones de parámetros. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la documentación oficial de Google para Gemma 2, no incluida aquí.

La innovación técnica de este repositorio no está en el modelo sino en el empaquetado y la medición: el fichero Q4_K_M se ha evaluado contra el BF16 original con 16 ventanas de 512 tokens sobre wikitext-2 en CPU, obteniendo un 92,6 % de coincidencia top-1 y una divergencia KL media de 0,0207. El autor califica este resultado como por debajo de su umbral de calidad del 95 % para cuantizaciones anunciadas. Adicionalmente, se publican cifras de rendimiento del motor 1bit sobre un APU AMD Strix Halo usando la ruta GGUF de llama.cpp con `--device HRX0 -ngl 99`.

## Capacidades

- Generación de texto conversacional en modo instruction-tuned (el tag `conversational` confirma el ajuste para diálogo).
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 2B parámetros.
- Generación de código y matemáticas a nivel básico, sin datos de benchmark publicados en este repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con APIs de inferencia tipo OpenAI.
- Ejecución en CPU y en GPU mediante llama.cpp y motores compatibles con GGUF.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia local en equipos de sobremesa y portátiles: el fichero Q4_K_M de aproximadamente 1,7 GB cabe en memoria unificada de APUs y en GPUs consumer con 4 GB o más de VRAM, lo que permite desplegar un asistente conversacional sin conexión.
- Prototipado rápido de aplicaciones de chat: gracias al formato GGUF y a la compatibilidad con llama.cpp y Ollama, se puede levantar un servidor de pruebas en minutos para validar flujos conversacionales antes de migrar a un modelo mayor.
- Evaluación de motores de inferencia: las métricas publicadas (pp512 de 1.235 tok/s y tg128 de 30 tok/s en Strix Halo) sirven como referencia para comparar el rendimiento de distintos backends sobre el mismo hardware.
- Tareas de clasificación y extracción de texto en lotes: con un modelo de 2B y contexto moderado, es viable procesar grandes volúmenes de documentos cortos en CPU con latencia aceptable.
- Educación y experimentación: adecuado para cursos y talleres donde se enseña cuantización, formatos GGUF y despliegue local sin requerir hardware especializado.
- Filtrado y preprocesado en pipelines: puede usarse como primer paso para resumir, etiquetar o reformatear texto antes de enviarlo a un modelo mayor, reduciendo costes de tokens.
- Asistente embebido en aplicaciones de escritorio: su reducido tamaño permite integrarlo en herramientas locales que necesitan generación de texto sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización y de rendimiento de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 92,6 % | 16 × 512 tokens, wikitext-2, CPU, 2026-11-29 |
| Divergencia KL media vs BF16 | 0,0207 | mismas condiciones |
| Prompt processing (pp512) | 1.235 ± 14 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build 5776842df, `--device HRX0 -ngl 99` |
| Generacion (tg128) | 30 ± 2,7 tok/s | mismas condiciones, `llama-bench -p 512 -n 128 -r 3` |
| pp512 con backend Vulkan (retirado) | 2.429 tok/s | septiembre de 2026 |
| tg128 con backend Vulkan (retirado) | 39,4 tok/s | septiembre de 2026 |

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa aproximadamente 1,7 GB, por lo que requiere del orden de 2 GB de memoria para los pesos más overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; el autor ha validado el rendimiento en un APU AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada).
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.) y en APUs con memoria unificada.
- Opciones de despliegue: llama.cpp (ruta validada por el autor), motores compatibles con GGUF como Ollama o LM Studio, y el motor propietario 1bit engine (`1bit serve -m gemma-2-2b-it-Q4_K_M.gguf --device hrx`).
- Throughput medido: 1.235 tok/s en prompt processing y 30 tok/s en generación sobre Strix Halo con llama.cpp; el backend Vulkan retirado alcanzaba 2.429 tok/s y 39,4 tok/s respectivamente.
- Para usos sensibles a la calidad, el autor recomienda sustituir este fichero por un Q8_0 o superior del mismo modelo, lo que incrementa el requisito de memoria hasta aproximadamente 3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/gemma-2-2b-it-GGUF (este repo) | 2,6B | no disponible | GGUF Q4_K_M | Gemma Terms of Use | Espejo de bartowski; calidad Q4_K_M por debajo del umbral del autor (92,6 % top-1) |
| bartowski/gemma-2-2b-it-GGUF | 2,6B | no disponible | GGUF (multiples cuantizaciones) | Gemma Terms of Use | Fuente original de los bytes; ofrece Q8_0 y otras variantes de mayor calidad |
| google/gemma-2-2b-it | 2,6B | no disponible | safetensors (BF16) | Gemma Terms of Use | Modelo base oficial; referencia de calidad para comparar cuantizaciones |
| Llama 3.2 3B Instruct (referencia de categoria) | 3,2B | 128K (según documentacion de Meta) | safetensors, GGUF | Llama 3.2 Community License | Alternativa de tamano similar con contexto mucho mayor; datos de rendimiento no comparados en este repositorio |

## Limitaciones y advertencias

- Calidad de cuantización insuficiente según el propio autor: el 92,6 % de coincidencia top-1 frente a BF16 queda por debajo del umbral del 95 % que el autor exige a una cuantización anunciada; para producción sensible a la calidad debe usarse Q8_0 o superior.
- Riesgo de alucinación: inherente a un modelo de 2B parámetros; no se han publicado evaluaciones de fidelidad factual en este repositorio.
- Sesgos: no documentados en la información disponible; deben asumirse los sesgos del dataset de entrenamiento de Gemma 2, no descritos aquí.
- Limitaciones de idioma: la model card no especifica los idiomas soportados; el modelo base Gemma 2 está entrenado principalmente en inglés, pero este dato no se confirma en la información proporcionada.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use de Google, que imponen obligaciones de atribución y restricciones de uso; debe revisarse antes de un despliegue comercial.
- Dependencia de un espejo de terceros: los pesos provienen de una revisión concreta de bartowski; si esa revisión cambia o se elimina, la trazabilidad del fichero queda comprometida.
- Contexto limitado: no se documenta la longitud de contexto efectiva en este repositorio; el modelo base tiene una ventana moderada que restringe conversaciones multi-turno largas.
- Rendimiento medido en hardware específico: las cifras de throughput corresponden a un APU AMD Strix Halo y a una build concreta de llama.cpp; no son extrapolables a otras configuraciones.
- Sin soporte documentado de tool calling ni agentes: no se debe asumir capacidad de function calling en producción sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-2-2b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Cuantización original: https://huggingface.co/bartowski/gemma-2-2b-it-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
