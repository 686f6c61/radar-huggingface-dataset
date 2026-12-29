# aitamedia/NemoChonk-Flash-422B-EXL3-3.0bpw

## Resumen
NemoChonk-Flash-422B-EXL3-3.0bpw es una cuantizacion completa en EXL3 de 3,0 bits por peso del modelo Mistral 5 Flash 422B (`mistralai/NemoChonk-Flash-422B-A24B-Preview`), un modelo de arquitectura Mixture-of-Experts (MoE) con 422.000 millones de parametros totales y 24.000 millones activos por token. La cuantizacion la ha realizado el usuario raulwesche y el empaquetado con vision y metadatos MTP lo ha publicado el usuario aitamedia.

El principal valor anadido de este pack frente a la distribucion original del cuantizado es que incorpora la torre de vision de la familia Pixtral (276 tensores, copiados byte a byte del release oficial) junto con metadatos de borrador MTP verificados que la distribucion base enviaba ausentes o rotos. De este modo se obtiene un unico repositorio listo para descargar, cargar y servir, con vision operativa y decodificacion especulativa configurada, sin post-procesado adicional.

Es relevante ahora porque permite ejecutar un MoE de 422B en hardware tipo workstation, concretamente dos NVIDIA DGX Spark GB10 en tensor parallel 2, a 38-40 tok/s en generacion y 1.200-1.350 tok/s en prefill, algo imposible con los pesos en precision original. El repo ocupa 175,6 GB en safetensors y se publico el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Mistral 5 Flash) con torre de vision Pixtral y cabezal MTP de borrador |
| Parametros totales | 422B (segun model card del base; el contador automatico de HF reporta ~90B por artefacto del empaquetado EXL3) |
| Parametros activos | 24B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3.0 bpw (K=3, codebook mul1) |
| Idiomas soportados | no disponible |
| Licencia | mistral-research-license (license: other) |
| Formato de pesos | safetensors (EXL3 empaquetado; `vision-tower.safetensors`, `model-mtp.safetensors`) |

## Arquitectura y entrenamiento
El modelo base es un Mixture-of-Experts de la linea Mistral 5 Flash con 422B de parametros totales y 24B activos por token, lo que permite un coste computacional por token propio de un modelo de ~24B manteniendo la capacidad representacional de uno de 422B. Sobre el tronco de texto se acopla la torre de vision de la familia Pixtral (276 tensores), cuyos metadatos se declaran en el bloque vision_encoder de `params.json`. Ademas, el pack incluye una capa de borrador MTP (`model-mtp.safetensors`, sha256 `dce873752f689a5af6b3bc41c4d66daa0c5c4cd4c0703a3bdc71633a35223816`) que habilita decodificacion especulativa con profundidad de borrador 3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada. La cuantizacion EXL3 a 3,0 bpw se aplica sobre el checkpoint base en precision completa mediante codebook mul1 y K=3; segun la model card, el contador de parametros de Hugging Face lee las formas empaquetadas de EXL3 y reporta ~90B, cifra que es un artefacto del empaquetado y no el tamano real del modelo.

## Capacidades
- Generacion de texto en un MoE de gran escala con 24B de parametros activos por token.
- Razonamiento y conversacion multi-turno con reutilizacion completa del prefijo cacheado (el autor reporta ~4 ms por turno cacheado).
- Procesamiento de vision: la torre Pixtral esta integrada, con salida de respuesta correcta verificada para una imagen de entrada a ~250 tokens por imagen de 400 px.
- Decodificacion especulativa mediante el borrador MTP con profundidad 3.
- Soporte de tensor parallel (verificado en TP2 sobre 2x NVIDIA DGX Spark GB10).
- Tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso
- Servicio de inferencia autoalojado en workstation: con 2x DGX Spark GB10 en TP2 el modelo entrega 38-40 tok/s en prosa y picos de 47 tok/s, suficiente para un asistente interno de uso interactivo sin depender de la nube.
- Atencion al cliente con contexto reutilizado: la reutilizacion completa de prefijo compartido en multi-turno y los ~4 ms por turno cacheado lo hacen adecuado para conversaciones donde el system prompt y el historial son estables entre peticiones.
- Analisis de imagenes en flujo documental: la torre Pixtral integrada permite pasar una imagen y obtener respuesta textual en el mismo modelo, a ~250 tokens por imagen de 400 px, apto para clasificacion o extraccion sobre capturas y documentos escaneados.
- Procesamiento batch de alto volumen de prompts largos: el prefill de 1.200-1.350 tok/s con escalera de grafos de 256 filas acelera cargas masivas donde el cuello de botella es la lectura del prompt.
- Investigacion en cuantizacion y despliegue de MoE: el pack sirve como referencia reproducible para evaluar EXL3 a 3,0 bpw frente a otras precisiones sobre un MoE de 422B, con metadatos MTP y vision ya validados.
- Evaluacion de decodificacion especulativa: al incluir el borrador MTP con sha256 documentado, permite medir la ganancia de throughput de la decodificacion especulativa a profundidad 3 en un modelo grande.
- Generacion asistida de codigo o texto largo en entornos aislados: un modelo de 422B/24B activos desplegado en local puede usarse donde no se permite enviar datos a APIs externas, siempre que la licencia de investigacion lo ampare.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aparecen en la model card). Si se publican metricas de despliegue medidas por el autor sobre 2x NVIDIA DGX Spark GB10 en TP2 con borrador de profundidad 3:

| Metrica | Valor medido |
|---|---|
| Generacion en prosa (drafting) | 38-40 tok/s |
| Picos de generacion | 47 tok/s |
| Prefill (escalera de grafos de 256 filas) | 1.200-1.350 tok/s |
| Turno con prefijo cacheado | ~4 ms |
| Vision (imagen 400 px) | ~250 tokens por imagen, respuesta correcta verificada |

## Requisitos de hardware
- Tamano del repo: 175,6 GB en safetensors, por lo que se necesita almacenamiento y memoria agregada en ese orden de magnitud para cargar los pesos EXL3.
- Configuracion verificada por el autor: 2x NVIDIA DGX Spark GB10 en tensor parallel 2 (TP2). Es la unica configuracion con metricas publicadas.
- Cabe en GPU de consumo (RTX 4090 de 24 GB, etc.): no disponible; 175,6 GB de pesos no son compatibles con una unica GPU consumer.
- GPU recomendadas: DGX Spark GB10 (x2) segun la verificacion del autor; no hay datos para A100, H100 u otras.
- Opciones de despliegue: carga como cuantizado EXL3 del modelo Mistral-5-Flash-422B; el autor remite a un runbook de serving, contenedor y herramientas de graft/migracion en github.com/styles01/sparkrun-recipes. Soporte de vLLM, llama.cpp, Ollama o TGI con este formato: no disponible.
- Latencia y throughput estimados: 38-40 tok/s en generacion, hasta 47 tok/s en rafagas, 1.200-1.350 tok/s de prefill y ~4 ms por turno con prefijo cacheado, todo con la configuracion TP2 anterior.
- La model card advierte explicitamente de no inferir tamano de pesos ni VRAM a partir del contador de parametros sin verificar de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aitamedia/NemoChonk-Flash-422B-EXL3-3.0bpw | 422B / 24B | no disponible | 38-40 tok/s gen., 1.200-1.350 tok/s prefill en 2x DGX Spark GB10 | mistral-research-license | Hugging Face, safetensors, 125 descargas |
| raulwesche/NemoChonk-Flash-422B-A24B-EXL3-3.0bpw | 422B / 24B | no disponible | no disponible | mistral-research-license (heredada) | Hugging Face, safetensors; es el cuantizado base, solo texto |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | no disponible | mistral-research-license | Hugging Face, pesos base |

La diferencia practica entre los tres es operativa: el preview original son los pesos base sin cuantizar (no cabe en hardware tipo workstation), el cuantizado de raulwesche reduce el peso pero carece de torre de vision y de metadatos MTP verificados, y este pack incorpora ambos elementos con crown unico y documentado. No hay datos de benchmarks que permitan comparar calidad de salida entre ellos.

## Limitaciones y advertencias
- Licencia de investigacion: los pesos se rigen por la mistral-research-license, lo que restringe el uso comercial de forma directa; el autor indica que el uso se rige por los terminos aceptados para los pesos del modelo subyacente.
- El contador de parametros de Hugging Face reporta ~90B de forma erronea por el empaquetado EXL3; no debe usarse para dimensionar memoria.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad en la informacion disponible; en un modelo de 422B/24B activos cuantizado a 3,0 bpw este riesgo no esta caracterizado publicamente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Contexto: la longitud de ventana no se declara en la model card, por lo que no se puede garantizar soporte para usos que requieran ventanas muy largas.
- Idiomas: no se declara la lista de idiomas soportados; no debe asumirse cobertura multilingue.
- Metadatos MTP: la model card indica que la distribucion original del cuantizado enviaba los metadatos MTP ausentes o rotos; si se migra desde el pack base de texto hay que usar el archivo `model-mtp.safetensors` con el sha256 documentado para evitar un borrador especulativo corrupto.
- Cuantizacion a 3,0 bpw: la perdida de calidad frente al checkpoint original no esta cuantificada en la informacion disponible.
- Despliegue: las metricas solo estan validadas en 2x DGX Spark GB10 con TP2; el comportamiento en otras topologias no esta reportado.
- Descargas y adopcion muy bajas (125 descargas, 1 like): es un artefacto reciente de escasa validacion externa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/aitamedia/NemoChonk-Flash-422B-EXL3-3.0bpw
- Cuantizado base: https://huggingface.co/raulwesche/NemoChonk-Flash-422B-A24B-EXL3-3.0bpw
- Modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview
- Runbook de serving, contenedor y herramientas de migracion: https://github.com/styles01/sparkrun-recipes
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
