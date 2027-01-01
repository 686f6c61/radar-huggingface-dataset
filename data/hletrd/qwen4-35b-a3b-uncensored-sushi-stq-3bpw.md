# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw es una cuantizacion comunitaria del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd en Hugging Face. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de tipo qwen4_moe, con capacidades de imagen, texto y generacion a texto (pipeline image-text-to-text), disponible en formato safetensors en 8 bits y generado con una tecnica de cuantizacion denominada STQ (3bpw, es decir, aproximadamente 3 bits por peso) con calibracion de tipo "sushi".

El modelo ha sido modificado mediante tecnicas de abliteracion y eliminacion de censura ("uncensored"), lo que implica que se han eliminado o reducido los mecanismos de rechazo del modelo base para que responda a solicitudes que normalmente serian declinadas. Esta orientacion lo hace relevante para casos de investigacion sobre alineamiento, evaluacion de sesgos o generacion de contenido sin restricciones de seguridad.

El repositorio tiene acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de la descarga. La ficha se redacta a partir de los metadatos publicados; la mayoria de especificaciones tecnicas no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE, transformer) |
| Parametros totales | no disponible (el nombre indica 35B, sin verificar) |
| Parametros activos | no disponible (el nombre indica A3B, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ 3bpw (aproximadamente 3 bits por peso), 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen4-35B-A3B, una mezcla de expertos de tipo qwen4_moe. No se dispone en la informacion proporcionada de datos sobre el numero de capas, dimensiones, numero de expertos, mecanismo de atencion ni tokens de entrenamiento del modelo base.

Sobre el proceso de entrenamiento de este derivado, la informacion disponible indica unicamente que se ha sometido a tecnicas de abliteracion (eliminacion del comportamiento de rechazo) y que se ha cuantizado mediante la tecnica STQ con calibracion "sushi". No constan datos sobre el dataset de calibracion, el procedimiento de cuantizacion exacto, ni si se realizo fine-tuning adicional despues de la abliteracion. El tamano del repositorio es de 57,0 GB, lo que es coherente con un modelo MoE de decenas de miles de millones de parametros cuantizado a baja precision, aunque no se puede inferir el numero exacto de parametros a partir de este dato.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Conversacion en modo chat ("conversational").
- Razonamiento, generacion de codigo y matematicas: capacidades esperables heredadas del base Qwen4, aunque no veriificadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta poblado).
- Modo de respuesta sin censura ("uncensored"): se han reducido los rechazos del modelo base, lo que permite obtener respuestas sobre temas que el modelo original declinaria.
- Pensamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: este modelo permite comparar el comportamiento del base Qwen4-35B-A3B frente a la version abliterada, estudiando como las tecnicas de eliminacion de rechazo afectan a los sesgos y a la fidelidad de las respuestas en tareas controladas.
- Generacion creativa de ficcion y contenido sensible: el modelo puede producir relatos con tematicas violentas, oscuras o adultas que el base rechazaria, util para escritores que necesitan explorar narrativas sin filtros restrictivos.
- Evaluacion de sesgos y toxicidad: su condicion de uncensored lo convierte en un caso de estudio para medir como se distribuyen los sesgos cuando se eliminan los mecanismos de moderacion.
- Procesamiento de imagenes y texto en local: la combinacion de capacidades multimodal (image-text-to-text) con cuantizacion de baja precision permite desplegarlo en entornos con memoria limitada, como Mac con Apple Silicon (el tag apple-silicon sugiere compatibilidad con MLX o llama.cpp).
- Red teaming interno: equipos de seguridad pueden emplearlo para simular ataques y analizar respuestas adversarias en entornos controlados, como paso previo a endurecer los modelos en produccion.
- Investigacion academica sobre cuantizacion extrema: la variante STQ 3bpw con calibracion sushi sirve para estudiar la degradacion de calidad de modelos MoE cuantizados a precisiones muy bajas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repositorio ocupa 57,0 GB, por lo que el modelo cuantizado a aproximadamente 3 bits por peso necesita del orden de decenas de gigabytes de memoria o de almacenamiento combinado con RAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Un modelo MoE de esta escala cuantizado a baja precision encajaria razonablemente en GPUs con 48 GB o mas (A6000, A100, H100), aunque no se puede confirmar sin especificaciones oficiales.
- Cabe en GPU de consumo: no confirmado. Con cuantizacion de 3 bits y tecnicas de offload de expertos, podria ser viable en GPUs de 24 GB (RTX 4090) o en Mac con Apple Silicon de memoria unificada alta, pero no hay datos verificados.
- Opciones de despliegue: el tag apple-silicon apunta a compatibilidad con entornos Apple (MLX, llama.cpp). No se confirma soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw | 35B totales / 3B activos (segun nombre, sin verificar) | no disponible | Apache 2.0 | Cuantizado STQ 3bpw, abliterado, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (segun nombre) | no disponible | Apache 2.0 | Modelo original, con alineamiento de seguridad |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | No se encontraron datos en la informacion disponible |

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo del modelo base, por lo que puede generar contenido peligroso, ilegal o danino sin advertencia. No es apto para aplicaciones orientadas al publico general sin moderacion externa.
- Riesgo elevado de alucinacion, previsiblemente agravado por la cuantizacion a 3 bits por peso y por la eliminacion del alineamiento.
- Calidad degradada respecto al base: la cuantizacion STQ a aproximadamente 3bpw introduce perdida de precision significativa en tareas de razonamiento y generacion.
- Ambito de idiomas no declarado; no se garantiza un rendimiento adecuado en castellano ni en lenguas minoritarias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado por una variante sin censura recae en el usuario.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de la descarga.
- El recuento de parametros no esta verificado; los 35B y 3B provienen del nombre del modelo y no de una ficha tecnica.
- El procedimiento de cuantizacion STQ y la calibracion "sushi" no estan documentados en la informacion disponible, por lo que se desconocen sus efectos exactos sobre la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, repositorios, demos) en la informacion proporcionada.
