# benANONYMOUS/Qwopus3.5-9B-Uncensored-GGUF

## Resumen

Qwopus3.5-9B-Uncensored-GGUF es una distribucion en formato GGUF del modelo huihui-ai/Huihui-Qwopus3.5-9B-v3-abliterated, un derivado "abliterated" (sin censura) de la familia Qwen 3.5 de 9B parametros. El repositorio lo publica el usuario benANONYMOUS y las cuantizaciones han sido generadas por mradermacher con tecnicas de imatrix y weighted quants, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y compatible.

El modelo resuelve el problema de disponer de un LLM de ~9B con capacidades de razonamiento (chain-of-thought), generacion de codigo y programacion competitiva, pero sin los rechazos de seguridad tipicos de los modelos alineados. Incorpora etiquetas think para el modo de razonamiento explicito y esta afinado con LoRA sobre la base abliterated de huihui-ai.

Es relevante para desarrolladores e investigadores que necesitan un modelo local, sin restricciones de contenido y con licencia Apache 2.0 para experimentacion, generacion de codigo o tareas creativas donde los filtros de seguridad estorban. El repo ocupa 110,2 GB porque incluye mas de veinte variantes de cuantizacion, desde IQ1_S (2,8 GB) hasta Q6_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen 3.5), con modo de razonamiento chain-of-thought |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix/weighted) |
| Idiomas soportados | en, zh, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); base original en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de ~8,95B parametros, heredero de la arquitectura Qwen 3.5. La variante base (huihui-ai/Huihui-Qwopus3.5-9B-v3-abliterated) ha sido sometida a un proceso de "abliteration", una tecnica que elimina o atenua la direccion de rechazo en el espacio de activaciones para reducir los comportamientos de censura sin reentrenar desde cero. Sobre esa base se aplico un ajuste fino con LoRA orientado a razonamiento y programacion competitiva, segun indican las etiquetas del repositorio.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card unicamente documenta el proceso de cuantizacion (imatrix y weighted quants) y remite a la base original. El modelo incorpora modo de razonamiento con etiquetas think, lo que sugiere entrenamiento o ajuste para generar cadenas de pensamiento antes de la respuesta final.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y coreano.
- Razonamiento explicito mediante etiquetas think (chain-of-thought).
- Generacion de codigo y resolucion de problemas de programacion competitiva (tag competitive-programming).
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que los modelos alineados rechazarian.
- Ajuste fino con LoRA sobre base abliterated, orientado a instrucciones.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad de vision: la model card de mradermacher indica que es un modelo de vision y que los ficheros mmproj, si existen, estarian en el repositorio estatico; no se confirma su disponibilidad en este repo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: parcial, via modo de razonamiento, sin documentacion especifica.

## Casos de uso

- Generacion de codigo en local: con cuantizaciones Q4_K_M (~5,7 GB) o Q5_K_M, el modelo cabe en GPUs de consumo y permite autocompletado y generacion de funciones en entornos sin conexion, usando llama.cpp u Ollama.
- Programacion competitiva y resolucion de algoritmos: el ajuste LoRA orientado a competitive-programming lo hace adecuado para generar soluciones a problemas de jueces en linea, con razonamiento paso a paso activado mediante etiquetas think.
- Experimentacion en investigacion sobre alineacion y censura: al ser una variante abliterated, sirve para estudiar como varia la tasa de rechazo y la calidad de respuesta respecto al modelo base alineado.
- Asistente conversacional sin filtros para escritura creativa: narrativa, guiones o contenido adulto donde los modelos alineados rechazan la peticion; el modo uncensored reduce las negativas.
- Traduccion y procesamiento multilingue en/zh/ko: util para pipelines que manejan documentacion tecnica en esos tres idiomas con un unico modelo local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse totalmente en local via GGUF, los datos no salen del equipo, adecuado para prototipos con informacion sensible.
- Evaluacion comparativa de cuantizaciones: el repo ofrece mas de veinte variantes, lo que permite medir el impacto de la cuantizacion en calidad y velocidad para un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): IQ1_S ~2,8 GB; IQ2_M ~3,7 GB; IQ3_M ~4,5 GB; Q4_K_M ~5,7 GB; Q5_K_M ~6,4 GB; Q6_K (tamano no listado en el extracto, tipicamente ~7,5 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 (24 GB) para cuantizaciones altas con contexto largo; A100/H100 solo si se busca throughput alto o contexto muy extendido.
- Cabe en GPU de consumo: si, desde 6-8 GB de VRAM con cuantizaciones Q4/Q5; las variantes IQ1/IQ2 permiten incluso GPUs de 4 GB con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere integracion con servidores de inferencia tipo OpenAI API.
- Latencia y throughput estimados: no disponibles. Dependen de la GPU, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwopus3.5-9B-Uncensored (este) | ~8,95B | no disponible | Apache 2.0 | GGUF | Abliterated, razonamiento, en/zh/ko |
| Huihui-Qwopus3.5-9B-v3-abliterated | ~8,95B | no disponible | Apache 2.0 | safetensors | Base directa, sin cuantizar |
| Qwen 3.5 9B (original) | ~9B | no disponible | Apache 2.0 (segun familia Qwen) | safetensors/GGUF | Alineado, con filtros de seguridad |
| Gemma 2 9B | ~9B | 8K | Gemma license | safetensors/GGUF | Alternativa de tamano similar, alineada |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: puede generar contenido ofensivo, ilegal o danino; no es apto para produccion orientada al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: al reducirse el alineamiento, el modelo puede afirmar con seguridad informacion falsa.
- Idiomas limitados a ingles, chino y coreano; el castellano no esta oficialmente soportado y su rendimiento sera inferior.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia sin verificar en la base original.
- Calidad degradada en cuantizaciones bajas (IQ1, IQ2, Q2_K): las propias notas del repo advierten "very low quality" o "for the desperate".
- El repo ocupa 110,2 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado y el cumplimiento normativo son responsabilidad del usuario.
- Autor y procedencia del ajuste LoRA no verificados; el modelo tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- La capacidades de vision mencionadas en la model card no estan confirmadas en este repositorio (los mmproj estarian en el repo estatico).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Qwopus3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwopus3.5-9B-v3-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Huihui-Qwopus3.5-9B-v3-abliterated-GGUF
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Huihui-Qwopus3.5-9B-v3-abliterated-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Huihui-Qwopus3.5-9B-v3-abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
