# mradermacher/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es la distribucion en formato GGUF del modelo kitaniai/Qwen4-35B-A3B-Uncensored, una variante "abliterated" (sin censura) de la familia Qwen4. La publica mradermacher, un conocido cuantizador de la comunidad open source que mantiene un catalogo extenso de modelos en formato llama.cpp. El modelo base parte de una arquitectura de mezcla de expertos (MoE) con 35 mil millones de parametros nominales y aproximadamente 3 mil millones activos por token, aunque los pesos reales en safetensors suman 56.376.690.560 parametros totales.

La relevancia de esta publicacion es doble: por un lado, ofrece el modelo en una amplia gama de cuantizaciones (desde Q2_K hasta Q8_0) para facilitar su despliegue en hardware consumer; por otro, el caracter "uncensored/abliterated" implica que se ha eliminado o atenuado el alineamiento de seguridad del modelo original, lo que lo hace atractivo para investigacion sobre robustez y sesgos, pero tambien arriesgado para uso en produccion sin filtros externos.

El repositorio incluye ademas ficheros mmproj (Q8_0 y f16), lo que sugiere soporte multimodal (vision). La licencia declarada es Apache 2.0 y el idioma indicado en la model card es ingles. No se dispone de informacion detallada sobre contexto, datos de entrenamiento ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura A3B (no confirmado en detalle) |
| Parametros totales | 56.376.690.560 (safetensors); nominal 35B en el nombre del modelo |
| Parametros activos | Aproximadamente 3B por token (inferido de la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (segun model card); no disponible detalle adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la nomenclatura del nombre del modelo (Qwen4-35B-A3B), que sugiere una arquitectura de mezcla de expertos con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token. Los pesos reales en safetensors ascienden a 56.376.690.560 parametros, cifra que no coincide exactamente con el "35B" del nombre, lo que puede deberse a la inclusion de capas de embeddings, cabezas de salida o componentes multimodales (los ficheros mmproj apuntan a capacidad de vision).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card del cuantizador no aporta estos datos y remite al modelo base kitaniai/Qwen4-35B-A3B-Uncensored, del que no se incluye informacion tecnica en la documentacion proporcionada. El caracter "abliterated" implica una modificacion de los pesos orientada a eliminar el comportamiento de rechazo, pero no se detalla la metodologia empleada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones (modelo de tipo chat).
- Capacidad multimodal probable: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagenes en llama.cpp.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones, segun la etiqueta abliterated.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere uso via API compatible con OpenAI.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no disponible detalle adicional.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y robustez: el modelo permite estudiar como varian las respuestas al eliminar el alineamiento de seguridad, comparandolo con el modelo base original en tareas de evaluacion de sesgos y rechazos.
- Despliegue local en hardware consumer: las cuantizaciones Q4_K_M (36,2 GB) y Q4_K_S (34,8 GB) permiten ejecutar el modelo en equipos con 48 GB de VRAM o en configuraciones con offload a RAM, usando llama.cpp u Ollama.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo original podria rechazar tematicas sensibles, con la advertencia de que la salida requiere revision humana.
- Prototipado de asistentes conversacionales en ingles: el formato GGUF y la compatibilidad con endpoints facilitan integrarlo en backends tipo llama.cpp server para pruebas de concepto.
- Analisis de imagenes en local: gracias a los ficheros mmproj, puede usarse para descripcion de imagenes o respuesta a preguntas visuales en entornos sin conexion, con la cuantizacion Q4_K_M mas el mmproj-Q8_0.
- Experimentacion con cuantizaciones: util para comparar calidad y perplejidad entre Q2_K, IQ4_XS y Q8_0 en un modelo MoE grande, evaluando el impacto de la cuantizacion en tareas concretas.
- Fine-tuning o destilacion sobre el modelo base: al estar disponible en safetensors el modelo original, se puede partir de el para ajuste fino, usando esta version GGUF solo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV):
  - Q2_K: ~25,1 GB
  - Q3_K_M: ~29,0 GB
  - IQ4_XS: ~31,3 GB
  - Q4_K_M: ~36,2 GB
  - Q5_K_M: ~41,1 GB
  - Q6_K: ~51,4 GB
  - Q8_0: ~60,1 GB
  - mmproj-Q8_0: ~0,7 GB adicionales si se usa vision
- GPU recomendadas: A100 80 GB o H100 para Q6_K/Q8_0 sin offload; RTX 4090 (24 GB) no permite cargar el modelo completo ni en Q2_K, por lo que requiere offload a RAM del sistema.
- Cabe en consumer GPU: no de forma completa en ninguna GPU consumer actual de 24 GB; es viable con offload parcial en equipos con 64 GB o mas de RAM y llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere integracion con APIs tipo OpenAI.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B activos, el throughput por token deberia ser superior al de un modelo denso de 56B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Variante abliterated, multimodal probable |
| kitaniai/Qwen4-35B-A3B-Uncensored | 56,4B totales | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva esta cuantizacion |
| Modelo Qwen4 original (no identificado en la informacion) | no disponible | no disponible | no disponible | no disponible | Referencia de comparacion no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": se ha reducido o eliminado el alineamiento de seguridad, por lo que puede generar contenido toxico, ilegal o danino; no apto para produccion sin filtros externos.
- Riesgo elevado de alucinacion: no hay datos de evaluacion que confirmen la fidelidad factual; el proceso de abliteration puede degradar capacidades de razonamiento.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre el cumplimiento normativo (por ejemplo, AI Act en la UE).
- Cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en un modelo MoE; se recomienda Q4_K_M o superior para uso real.
- El tamano del repo (407,5 GB) y la cantidad de ficheros pueden complicar la descarga y el almacenamiento.
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de seguridad; se desconoce el impacto de la abliteration en sesgos de genero, raza o religion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
