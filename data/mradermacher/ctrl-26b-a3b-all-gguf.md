# mradermacher/CTRL-26B-A3B-All-GGUF

## Resumen

CTRL-26B-A3B-All es un modelo de lenguaje de tipo mezcla de expertos (MoE) con arquitectura "looped" (iterativa) y capacidades multimodales (vision), desarrollado originalmente por expedient-ai. La version aqui descrita es una cuantizacion GGUF estatica publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo cuenta con 26.070.385.152 parametros totales y, segun su nomenclatura (A3B), aproximadamente 3.000 millones de parametros activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes en un mismo paquete: arquitectura MoE con activacion dispersa, diseno "looped" (reutilizacion iterativa de capas) y soporte de contexto largo y vision. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo hace atractivo para integracion en productos. La cuantizacion GGUF de mradermacher ofrece un abanico amplio de tipos (desde Q2_K hasta Q8_0, mas variantes IQ y el proyector multimodal mmproj), lo que permite ajustar el equilibrio entre calidad y huella de memoria.

No obstante, la informacion publica disponible sobre el modelo base es escasa: no se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni los resultados de benchmarks. Esta ficha recoge exclusivamente los datos verificables de la model card y de los metadatos de Hugging Face, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE "looped" (mezcla de expertos con reutilizacion iterativa de capas) |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | ~3 B (segun nomenclatura A3B; no confirmado en model card) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base presumiblemente safetensors en el repo original |
| Tamano del repo | 190,5 GB |
| Modalidad | Texto e imagen (vision) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con un diseno "looped", en el que determinadas capas se reutilizan de forma iterativa para incrementar la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. La nomenclatura A3B indica que, de los 26,07 B de parametros totales, aproximadamente 3 B se activan por token, lo que sitúa el coste de inferencia en el orden de un modelo denso de 3 B pese a disponer de la capacidad representacional de un modelo de 26 B. La etiqueta "long-context" sugiere ventanas de contexto extendidas, aunque no se especifica la cifra exacta. El modelo incorpora un proyector multimodal (mmproj) que habilita el procesamiento de imagenes junto con texto.

No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card del repositorio de cuantizacion no incluye estos detalles, y no se han localizado en la informacion proporcionada. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal mas alla del diseno "looped" y MoE ya mencionados.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno (etiqueta "conversational").
- Razonamiento y procesamiento de contexto largo (etiqueta "long-context", sin cifra publica).
- Procesamiento de vision: el proyector mmproj permite entrada de imagenes junto con texto.
- Arquitectura MoE con activacion dispersa (~3 B activos), que reduce el coste por token en inferencia.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su integracion en servicios de inferencia.
- Capacidades multilingues: limitadas al ingles segun los metadatos ("language: en").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno gracias a su naturaleza conversacional y su ventana de contexto extendida, manteniendo el hilo de la conversacion con un coste de inferencia contenido por su activacion MoE de ~3 B.
- Procesamiento de documentos con imagenes: la combinacion de vision (mmproj) y contexto largo permite extraer informacion de capturas, formularios escaneados o graficos y resumirlos en texto, util en pipelines de digitalizacion.
- Analisis de imagenes tecnicas: en entornos de soporte o documentacion, el modelo puede describir diagramas o identificar elementos visuales y generar explicaciones textuales asociadas.
- Despliegue en hardware de gama media: al disponer de cuantizaciones desde Q2_K (11 GB) hasta Q8_0 (27,9 GB), es viable ejecutarlo en estaciones de trabajo con una sola GPU de 24 GB (Q4_K_M, 17,6 GB) o incluso en configuraciones con menos VRAM usando Q2_K o Q3_K.
- Prototipado rapido con llama.cpp u Ollama: los archivos GGUF permiten arrancar el modelo en local sin infraestructura de servidor, ideal para pruebas de concepto y evaluacion interna antes de escalar.
- Generacion de resumenes de reuniones o informes con soporte visual: si se aportan capturas de pizarras o presentaciones junto con transcripciones, el modelo puede integrar ambas modalidades en un resumen unico.
- Integracion en servicios de inferencia compatibles con endpoints: la etiqueta "endpoints_compatible" sugiere que puede desplegarse detras de APIs estandar, facilitando su uso en arquitecturas de microservicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de contexto):
  - Q2_K: ~11,0 GB
  - Q3_K_S: ~12,7 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,3 GB
  - IQ4_XS: ~14,9 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,6 GB
  - Q5_K_S: ~18,7 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
  - Q8_0: ~27,9 GB
  - Proyector multimodal: mmproj-Q8_0 (~0,4 GB) o mmproj-f16 (~0,7 GB)
- GPU recomendadas:
  - RTX 4090 (24 GB): Q4_K_M o Q5_K_M con margen para contexto moderado; Q6_K al limite.
  - RTX 3090 / 4080 (24/16 GB): Q4_K_S en 16 GB; Q4_K_M en 24 GB.
  - A100 (40/80 GB) o H100: Q8_0 con contexto largo y margen amplio.
  - GPUs de 12-16 GB: Q2_K o Q3_K_S, con posible offload parcial a CPU.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizaciones Q4 o inferiores; en 12 GB solo con Q2_K/Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (p. ej. LM Studio, text-generation-webui). Para el modelo base en safetensors, vLLM o TGI si el soporte de la arquitectura MoE "looped" esta implementado (no confirmado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| CTRL-26B-A3B-All (esta ficha) | 26,07 B | ~3 B | no disponible (long-context) | Apache 2.0 | GGUF / safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria (MoE de ~26 B con ~3 B activos y vision). No se han identificado en la informacion proporcionada modelos comparables con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles ("language: en"); su rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Sesgos: no se ha publicado informacion sobre sesgos conocidos ni sobre el proceso de alineacion, por lo que no pueden descartarse sesgos presentes en los datos de entrenamiento.
- Alucinacion: al no disponer de benchmarks ni de documentacion sobre RLHF/DPO, el riesgo de alucinacion no esta cuantificado; debe evaluarse en el caso de uso concreto antes de production.
- Contexto: la etiqueta "long-context" no viene acompanada de una cifra concreta; no debe asumirse una ventana especifica sin verificacion empirica.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero conviene revisar los terminos del modelo base original (expedient-ai/CTRL-26B-A3B-All) por si hubiera condiciones adicionales no reflejadas en la cuantizacion.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M se marcan explicitamente como de menor calidad; para production se recomienda Q4_K_M o superior.
- Arquitectura "looped": el soporte en runtimes distintos de llama.cpp (vLLM, TGI) no esta confirmado y podria requerir parches o versiones especificas.
- Fecha de publicacion: el repositorio figura creado en 2026-12-06, lo que puede indicar metadatos anomalos o un modelo muy reciente; verificar la vigencia antes de adoptarlo.

## Enlaces

- Repositorio de cuantizacion GGUF: https://huggingface.co/mradermacher/CTRL-26B-A3B-All-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-26B-A3B-All
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/CTRL-26B-A3B-All-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#CTRL-26B-A3B-All-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
