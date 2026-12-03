# mradermacher/abliterated-Qwen2.5-1.5B-full-i1-GGUF

## Resumen

`mradermacher/abliterated-Qwen2.5-1.5B-full-i1-GGUF` es una coleccion de cuantizaciones GGUF generadas con imatrix (metodo i1) sobre el modelo `C4445654/abliterated-Qwen2.5-1.5B-full`, que a su vez es una version "abliterated" de Qwen2.5-1.5B-Instruct. El termino abliterated hace referencia a una tecnica de edicion de pesos que elimina la direccion de activacion asociada a las respuestas de rechazo, de modo que el modelo deja de negarse a responder ante ciertas peticiones. El resultado es un modelo conversacional de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) sin los mecanismos de refusal del modelo original.

El modelo base subyacente es Qwen2.5-1.5B-Instruct, un transformer denso desarrollado por Alibaba Qwen, por lo que hereda su arquitectura, tokenizador y capacidades conversacionales. Esta publicacion concreta no aporta pesos nuevos: su valor esta en ofrecer un abanico amplio de cuantizaciones (desde IQ1_S de 0,5 GB hasta Q6_K de 1,4 GB) pensadas para ejecucion local en CPU y GPU de gama baja, con un fichero imatrix incluido para que el usuario pueda generar sus propias cuantizaciones.

Es relevante ahora porque permite desplegar un modelo conversacional pequeno, sin censura y con licencia Apache-2.0 en hardware muy modesto (incluso en Raspberry Pi o portatiles sin GPU dedicada), lo que resulta util para investigacion sobre alineamiento, estudios de refusal y prototipado de asistentes locales. La licencia Apache-2.0 facilita el uso comercial, aunque las implicaciones eticas del abliteration deben evaluarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero este dato no se confirma en la ficha) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | en, fr (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix adicional) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion por multi-head con RoPE, normalizacion RMSNorm y capas MLP con activacion SwiGLU. El modelo original fue entrenado por Alibaba Qwen sobre un corpus multilingue de varios billones de tokens, con fases de preentrenamiento, ajuste supervisado y optimizacion por preferencias (RLHF/DPO), aunque los detalles exactos de esos datos no se recogen en la informacion disponible para esta ficha.

La innovacion de esta publicacion es doble. Por un lado, la variante "abliterated" aplica una edicion de pesos que proyecta fuera la direccion de activacion responsable de las respuestas de rechazo, reduciendo drasticamente la tasa de refusal sin reentrenar. Por otro, `mradermacher` genera las cuantizaciones usando una matriz de importancia (imatrix) calculada sobre un corpus de calibracion, lo que mejora la calidad de las cuantizaciones de baja precision (IQ1, IQ2, IQ3) frente a las cuantizaciones estaticas equivalentes. La publicacion incluye tambien un fichero imatrix para que terceros puedan producir sus propias cuantizaciones con el mismo criterio.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en ingles y frances (idiomas declarados en la model card).
- Generacion de codigo y matematicas a nivel de modelo pequeno (capacidad limitada por el tamano).
- Ausencia de mecanismos de refusal: responde a peticiones que el modelo original rechazaria, lo que es el objetivo declarado de la variante abliterated.
- Soporte de plantilla de chat conversacional (heredada de Qwen2.5-Instruct).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo thinking, vision ni audio.
- Compatible con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con infraestructura de inferencia estandar.

## Casos de uso

- Investigacion sobre alineamiento y refusal: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta a la distribucion de respuestas, comparando con el Qwen2.5-1.5B-Instruct original en experimentos controlados.
- Prototipado de asistentes locales en hardware modesto: con cuantizaciones de 0,5 a 1,4 GB puede ejecutarse en portatiles sin GPU dedicada o en dispositivos tipo Raspberry Pi, sirviendo para validar flujos conversacionales antes de escalar a modelos mayores.
- Generacion de texto creativo sin restricciones: util para escritura de ficcion, guiones o contenido donde el modelo original filtraria ciertos temas, con la salvaguarda de que el operador asume la responsabilidad editorial.
- Educacion e investigacion en seguridad de IA: analisis de como modelos pequenos sin refusal manejan preguntas sensibles, para construir clasificadores o filtros externos en pipelines de moderacion.
- Despliegue en entornos air-gapped: al ser GGUF y con licencia Apache-2.0, puede distribuirse en sistemas sin conexion para tareas de procesamiento de lenguaje natural internas.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece 24 variantes i1 mas el fichero imatrix, lo que permite medir el impacto de la precision en calidad y velocidad sobre el mismo modelo base.
- Fine-tuning ligero y destilacion: el modelo abliterated puede servir como base para experimentos de LoRA o QLoRA donde se quiera partir de un modelo sin sesgo de refusal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (i1-IQ1_S) y 1,5 GB (i1-Q6_K) solo para los pesos; anadir entre 0,5 y 1 GB adicionales para el contexto KV cache segun longitud de contexto y batch.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060) puede ejecutar las cuantizaciones Q4 y superiores con comodidad; las cuantizaciones IQ1 e IQ2 caben en GPUs integradas o en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos 10 anos; tambien en CPU pura con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server o vLLM (vLLM requiere conversion a otro formato, no soporta GGUF nativamente en todas sus versiones).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en la practica, un modelo de 1,5B en Q4_K_M sobre una RTX 4090 puede superar los 100 tokens/s, y sobre CPU moderna de escritorio suele situarse en el rango de 10-30 tokens/s, pero estos valores son estimaciones generales y no datos medidos para esta publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| abliterated-Qwen2.5-1.5B-full-i1-GGUF (este) | 1,54 B | no disponible | Apache-2.0 | GGUF | Variante sin refusal, cuantizaciones i1 con imatrix |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun documentacion del modelo original) | Apache-2.0 | safetensors, GGUF | Modelo original con alineamiento y refusal |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Menor, contexto mayor, licencia mas restrictiva |
| SmolLM2-1.7B-Instruct | 1,71 B | 8.192 tokens (ampliable) | Apache-2.0 | safetensors, GGUF | Alternativa pequena con licencia permisiva |

La comparacion de rendimiento en benchmarks no esta disponible en la informacion proporcionada; las diferencias principales entre estos modelos son la presencia o ausencia de refusal, el contexto soportado y la licencia.

## Limitaciones y advertencias

- La eliminacion de refusal no elimina los sesgos del modelo original: sigue heredando los sesgos de Qwen2.5-1.5B-Instruct en genero, raza, religion y otros ejes.
- Riesgo elevado de alucinacion, agravado por el tamano reducido (1,5B) y por la edicion de pesos, que puede degradar la coherencia en tareas de razonamiento complejo.
- La abliteration puede reducir la calidad general del modelo en tareas benignas, ya que la edicion de pesos no es selectiva y afecta a representaciones internas mas alla del refusal.
- Idiomas declarados limitados a ingles y frances; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el operador asume la responsabilidad legal y etica del contenido generado sin filtros; en la UE esto puede chocar con obligaciones del AI Act para sistemas de proposito general.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- No se documenta soporte de tool calling, lo que limita su uso en pipelines de agentes que requieran function calling.
- El repositorio pesa 19,1 GB en total por incluir todas las variantes; conviene descargar solo el fichero GGUF necesario.
- No hay garantia de soporte a largo plazo: es una publicacion de un tercero (mradermacher) sobre un modelo derivado de otro tercero (C4445654), sin mantenimiento oficial de Alibaba Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/abliterated-Qwen2.5-1.5B-full-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/C4445654/abliterated-Qwen2.5-1.5B-full
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/abliterated-Qwen2.5-1.5B-full-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#abliterated-Qwen2.5-1.5B-full-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
