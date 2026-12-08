# mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF

## Resumen

Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF es una cuantizacion en formato GGUF del modelo Moonlight-16B-OBLITERATED-Full-BF16-v1, publicada por mradermacher. El modelo base es una version "abliterated" (es decir, con el rechazo o alineamiento de seguridad eliminado mediante tecnicas de abliteracion) del Moonlight-16B-A3B-Instruct original de Moonshot AI. Esta publicacion concreta no es un modelo nuevo, sino un conjunto de pesos cuantizados listos para su uso con llama.cpp y herramientas compatibles, con el objetivo de reducir los requisitos de memoria del modelo original en BF16.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 15.960 millones de parametros totales y alrededor de 3.000 millones de parametros activos por token (de ahi la denominacion A3B del modelo original). Esta pensado para generacion de texto conversacional y razonamiento, y su relevancia actual radica en que ofrece un rendimiento cercano a modelos densos de mayor tamano con un coste de inferencia mucho menor, y en que esta disponible en multiples cuantizaciones que permiten ejecutarlo en hardware de consumo.

El repositorio incluye cuantizaciones estaticas en GGUF que van desde Q2_K (6,7 GB) hasta Q8_0 (17,1 GB), lo que facilita su despliegue en estaciones de trabajo con GPU de consumo o incluso en CPU. La licencia se hereda del modelo original de Moonshot AI y se etiqueta como "other", por lo que conviene revisar los terminos exactos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Moonlight-16B-A3B-Instruct |
| Parametros totales | 15.960.110.208 (aprox. 16B) |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B del modelo original) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes ponderadas/imatrix en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | other (heredada de MoonshotAI/Moonlight-16B-A3B-Instruct) |
| Formato de pesos | GGUF (el modelo base esta en BF16 safetensors) |

## Arquitectura y entrenamiento

El modelo base Moonlight-16B-A3B-Instruct, del que deriva esta cuantizacion, emplea una arquitectura de transformer con mezcla de expertos (MoE) en la que solo se activa una fraccion de los parametros por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad total de aproximadamente 16.000 millones de parametros. La variante "OBLITERATED" se ha obtenido aplicando tecnicas de abliteracion sobre el modelo instruct original, un proceso que modifica los pesos para eliminar la tendencia a rechazar peticiones, alterando potencialmente el comportamiento de seguridad y la calidad en determinadas tareas.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base. La publicacion de mradermacher se limita a la conversion y cuantizacion de los pesos a formato GGUF mediante herramientas de la familia llama.cpp, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones, heredado del modelo instruct original.
- Generacion de codigo y matematicas (capacidad esperable del modelo base, aunque no verificada en la informacion disponible).
- Soporte de conversaciones multi-turno mediante plantillas de chat compatibles con llama.cpp.
- Ejecucion local en hardware de consumo gracias a las cuantizaciones de bajo bit.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionarse en una estacion de trabajo con una unica GPU de consumo usando la cuantizacion Q4_K_M (10,6 GB), lo que permite conversaciones multi-turno sin depender de servicios en la nube.
- Prototipado de aplicaciones de chat: gracias a su tamano moderado y a la disponibilidad de cuantizaciones ligeras, es adecuado para iterar rapidamente en el diseno de prompts y flujos conversacionales en ingles.
- Investigacion sobre alineamiento y seguridad: al tratarse de una version abliterated, resulta util para estudiar como la eliminacion del rechazo afecta al comportamiento del modelo en tareas sensibles, siempre en entornos controlados.
- Generacion de texto en entornos con recursos limitados: la cuantizacion Q2_K (6,7 GB) permite ejecutar el modelo en equipos con 8 GB de VRAM o en CPU, aunque con perdida de calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango amplio de cuantizaciones que permite medir el impacto de la compresion en la calidad de salida para un mismo modelo base.
- Despliegue en pipelines de generacion de texto por lotes: con llama.cpp o servidores compatibles, el modelo puede procesar grandes volumenes de texto en ingles sin coste por token.
- Fine-tuning ligero sobre la version BF16: el modelo base en BF16 (no esta cuantizacion) puede servir como punto de partida para ajustes especificos, aunque requiere hardware de mayor capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 6,7 GB; Q3_K_S 7,7 GB; Q3_K_M 8,4 GB; Q3_K_L 8,7 GB; IQ4_XS 8,9 GB; Q4_K_S 9,8 GB; Q4_K_M 10,6 GB; Q5_K_S 11,4 GB; Q5_K_M 12,1 GB; Q6_K 14,4 GB; Q8_0 17,1 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4; RTX 4090 24 GB para Q6_K y Q8_0; A100 o H100 para la version BF16 completa (aproximadamente 32 GB en BF16).
- Cabe en GPU de consumo: si, desde GTX 1660 6 GB con Q2_K (con posible offload parcial a CPU) hasta RTX 4090 con Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). No es compatible directamente con vLLM ni TGI en formato GGUF sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF (este) | 16B totales, ~3B activos | no disponible | other | GGUF | Version abliterated cuantizada |
| Moonlight-16B-A3B-Instruct (original) | 16B totales, ~3B activos | no disponible | other | safetensors BF16 | Modelo base sin abliterar, con alineamiento de seguridad |
| Modelos densos de ~7-8B | 7-8B | variable | variable | safetensors, GGUF | Menor capacidad total, pero menor requisito de memoria en cuantizaciones altas |
| Modelos MoE de ~20-30B | 20-30B totales | variable | variable | safetensors, GGUF | Mayor capacidad, pero mayor requisito de VRAM |

La comparacion detallada de rendimiento con alternativas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una version abliterated, el modelo ha sido modificado para eliminar el rechazo a peticiones, lo que puede aumentar el riesgo de generar contenido inapropiado, danino o no alineado con politicas de seguridad.
- La abliteracion puede degradar la calidad del modelo en tareas que requieren matices o cautela, y puede introducir comportamientos impredecibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta variante.
- Idiomas soportados limitados al ingles segun la etiqueta del repositorio.
- Licencia "other" heredada del modelo original; es imprescindible revisar los terminos de MoonshotAI antes de cualquier uso comercial.
- No se documentan resultados de benchmarks ni evaluaciones de seguridad para esta cuantizacion concreta.
- El repositorio tiene un tamano de 114,9 GB, por lo que la descarga completa requiere espacio considerable en disco; conviene descargar solo la cuantizacion necesaria.
- No se garantiza compatibilidad con todas las herramientas de inferencia; el formato GGUF esta pensado para llama.cpp y derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF
- Modelo base (OBLITERATUS): https://huggingface.co/OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1
- Modelo original de Moonshot AI: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Licencia del modelo original: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
