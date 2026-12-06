# mradermacher/Rollespiller-GGUF

## Resumen

Rollespiller-GGUF es un repositorio de cuantizaciones GGUF generado por mradermacher a partir del modelo base Tumle/Rollespiller, un modelo de lenguaje de aproximadamente 12.247 millones de parámetros (12,2B) orientado a conversación y etiquetado como "conversational" en Hugging Face. El repositorio no introduce un modelo nuevo, sino que empaqueta el modelo original en distintos niveles de cuantización para facilitar su despliegue en hardware con recursos limitados mediante llama.cpp y herramientas compatibles con GGUF.

El modelo base es de tipo transformer decoder-only, con pesos en formato safetensors en su versión original, y está etiquetado únicamente para inglés. La licencia no está declarada en la información disponible, lo que constituye una limitación importante para uso comercial. El repositorio tiene un tamaño total de 84,7 GB debido a la multiplicidad de cuantizaciones incluidas.

La relevancia de este repositorio radica en que permite ejecutar un modelo de 12B en GPUs de consumo mediante cuantizaciones de 4 a 8 bits, con rangos de tamaño que van de 4,9 GB (Q2_K) a 13,1 GB (Q8_0). Es una opción práctica para prototipado local, experimentación con modelos conversacionales y despliegues donde el espacio de VRAM es el factor limitante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no especificada en detalle en la informacion disponible) |
| Parametros totales | 12.247.782.400 (12,2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (original en safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Tumle/Rollespiller mas alla de que se trata de un transformer decoder-only de 12,2B parametros. No se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea innovaciones como atencion lineal o decodificacion especulativa.

Tampoco se dispone de datos sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, fases de RLHF o DPO, ni procesos de alineacion. El repositorio de cuantizacion no incluye informacion adicional sobre el entrenamiento del modelo base. La unica informacion tecnica disponible es la relativa al proceso de cuantizacion: se han generado cuantizaciones estaticas (static quants) sin versiones ponderadas con imatrix en el momento de la publicacion, segun indica el autor.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y orientado a dialogos multi-turno.
- Razonamiento general: capacidad esperada por su tamano (12,2B), aunque no se han publicado evaluaciones especificas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el etiquetado del modelo.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantizacion Q4_K_M (7,6 GB) el modelo cabe en GPUs de consumo de 8-12 GB de VRAM, permitiendo iterar sobre prompts y flujos conversacionales sin depender de APIs externas.
- Despliegue en entornos con VRAM limitada: la cuantizacion Q2_K (4,9 GB) permite ejecutar el modelo en GPUs de 6 GB, util para demos y pruebas de concepto en portatiles con GPU dedicada.
- Generacion de texto en ingles para pipelines de contenido: el modelo puede integrarse en flujos de generacion de borradores, resumenes o respuestas automatizadas en ingles usando llama.cpp como backend.
- Experimentacion academica con cuantizacion: el repositorio ofrece 11 niveles de cuantizacion del mismo modelo, lo que permite estudiar el impacto de la precision en la calidad de salida de forma controlada.
- Chatbots de soporte en ingles con requisitos de privacidad: al ejecutarse localmente mediante llama.cpp u Ollama, los datos no salen del entorno del usuario, lo que resulta adecuado para prototipos con datos sensibles.
- Evaluacion comparativa de modelos de 12B: sirve como punto de referencia para comparar el rendimiento de modelos de tamano similar en tareas conversacionales dentro de entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~4,9 GB (adecuado para GPUs de 6 GB).
  - Q3_K_S / Q3_K_M / Q3_K_L: ~5,6-6,7 GB (GPUs de 8 GB).
  - IQ4_XS / Q4_K_S / Q4_K_M: ~6,9-7,6 GB (GPUs de 8-10 GB).
  - Q5_K_S / Q5_K_M: ~8,6-8,8 GB (GPUs de 10-12 GB).
  - Q6_K: ~10,2 GB (GPUs de 12-16 GB).
  - Q8_0: ~13,1 GB (GPUs de 16 GB o superiores).
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones medias y altas; A100 o H100 para la version sin cuantizar o Q8_0 con contexto largo.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (desde Q2_K hasta Q6_K) en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). El modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Rollespiller-GGUF (este) | 12,2B | no disponible | no disponible | GGUF | Solo ingles, cuantizaciones estaticas |
| Modelos de ~12-13B comparables | ~12-13B | no disponible | variable | safetensors / GGUF | No se dispone de datos de rendimiento para comparar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoria, ya que no se han publicado benchmarks ni detalles del modelo base que permitan una comparacion objetiva.

## Limitaciones y advertencias

- Licencia no declarada: la ausencia de licencia explicita impide determinar si el uso comercial esta permitido; es imprescindible contactar con el autor del modelo base antes de usarlo en produccion.
- Solo ingles: el modelo no esta entrenado ni evaluado para castellano ni otros idiomas, por lo que su uso en espanol producira resultados de calidad incierta.
- Modelo base sin documentacion publica detallada: se desconoce el proceso de entrenamiento, los datos utilizados y las posibles fases de alineacion, lo que dificulta evaluar sesgos y riesgos.
- Riesgo de alucinacion: sin datos de benchmarks ni de evaluaciones de fidelidad, no es posible descartar alucinaciones en tareas factuales.
- Cuantizaciones de baja precision: Q2_K y Q3_K pueden degradar notablemente la calidad de salida; se recomienda Q4_K_M o superior para uso real.
- Sin cuantizaciones imatrix: el autor indica que no hay versiones ponderadas con imatrix, que suelen ofrecer mejor calidad por tamano.
- Contexto desconocido: se desconoce la ventana de contexto, lo que limita la planificacion de aplicaciones con documentos largos.
- Repositorio de 84,7 GB: la descarga completa es costosa; conviene descargar solo el archivo de cuantizacion necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Rollespiller-GGUF
- Modelo base: https://huggingface.co/Tumle/Rollespiller
- Pagina de resumen del autor: https://hf.tst.eu/model#Rollespiller-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
