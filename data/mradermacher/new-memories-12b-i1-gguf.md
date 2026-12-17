# mradermacher/New-Memories-12B-i1-GGUF

## Resumen

New-Memories-12B-i1-GGUF es la version cuantizada en formato GGUF del modelo New-Memories-12B, un modelo de lenguaje de 12.247.813.120 parametros (~12,25 B) publicado por el usuario Sorihon y cuantizado por mradermacher. El modelo base se distribuye con la libreria transformers y esta etiquetado como un merge generado con mergekit, lo que indica que se trata de una fusion de pesos de otros modelos mas que de un entrenamiento desde cero. Su orientacion es conversacional y esta etiquetado exclusivamente en ingles.

La relevancia de esta ficha radica en que el repositorio ofrece una bateria amplia de cuantizaciones GGUF con metodo imatrix (etiqueta i1), desde IQ1_S de 3,1 GB hasta Q6_K de 10,2 GB, lo que permite ejecutar un modelo de 12 B en GPU de consumo, portatiles y CPU con llama.cpp u Ollama. El repositorio ocupa 141,9 GB en el Hub y acumula 2910 descargas y 1 like en el momento de la consulta.

La informacion disponible procede unicamente de los metadatos del Hub y de la model card del cuantizador; el autor original no publica en esta ficha datos de arquitectura, contexto, dataset de entrenamiento ni benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (etiquetado como merge generado con mergekit; se asume transformer denso, no confirmado) |
| Parametros totales | 12.247.813.120 (~12,25 B) |
| Parametros activos | No aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; ademas archivo imatrix para crear cuantizaciones propias y cuantizaciones estaticas en el repo hermano New-Memories-12B-GGUF |
| Idiomas soportados | Ingles (etiqueta `en` en el Hub y en la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones) y, en el modelo base, pesos transformers; el repo incluye un archivo imatrix de 0,1 GB |
| Modelo base | Sorihon/New-Memories-12B |
| Cuantizador | mradermacher |
| Tamano del repositorio | 141,9 GB |
| Descargas / likes | 2910 / 1 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base. Los metadatos indican que New-Memories-12B es un merge construido con mergekit (etiquetas `mergekit` y `merge`), lo que implica que sus pesos provienen de la combinacion de dos o mas modelos preentrenados o ajustados, no de un entrenamiento propio documentado. No se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion, ni si emplea atencion lineal, decodificacion especulativa u otras innovaciones.

Tampoco hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico dato tecnico relevante aportado por esta ficha es el proceso de cuantizacion: mradermacher ha generado cuantizaciones ponderadas con imatrix (metodo i1), que ajustan la precision por tensor usando estadisticas de activacion para reducir la perdida de calidad respecto a cuantizaciones estaticas equivalentes en tamano. La model card incluye una nota de que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y recomienda Q4_K_M como opcion rapida y Q4_K_S como optima en relacion tamano/velocidad/calidad.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del Hub.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que permite servirlo mediante la infraestructura de Inference Endpoints de Hugging Face.
- Ejecucion en llama.cpp y derivados gracias al formato GGUF, con soporte de cuantizaciones desde 1 a 6 bits.
- Capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling, function calling, agentes o modo de pensamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo esta etiquetado solo en ingles.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: usando las cuantizaciones Q4_K_M (7,6 GB) o Q4_K_S (7,2 GB) el modelo cabe en GPU de 8-12 GB de VRAM y permite un asistente conversacional en ingles sin depender de API externas.
- Chat conversacional en portatiles con GPU integrada o CPU: las cuantizaciones IQ3_S (5,7 GB) o IQ2_M (4,5 GB) permiten ejecutar el modelo en equipos con 8 GB de RAM o VRAM, a costa de una perdida de calidad que el autor advierte explicitamente en las notas de la tabla.
- Prototipado rapido de aplicaciones conversacionales: al ser compatible con endpoints y con llama.cpp, se puede levantar un servidor local compatible con la API de OpenAI y evaluar la calidad del merge antes de comprometerse con un modelo mayor.
- Generacion de texto en ingles para tareas de redaccion y resumen: el etiquetado conversacional y el tamano de 12 B lo sitúan en un rango util para tareas de generacion de texto de proposito general, aunque sin benchmarks publicados que respalden su rendimiento en tareas especificas.
- Experimentacion con tecnicas de cuantizacion: el repositorio incluye el archivo imatrix de 0,1 GB y 24 variantes de cuantizacion, lo que lo convierte en un banco de pruebas para comparar calidad y velocidad entre IQ1, IQ2, IQ3, IQ4, Q4, Q5 y Q6 en un mismo modelo.
- Integracion en pipelines de inferencia con llama.cpp u Ollama: el formato GGUF y la disponibilidad de cuantizaciones de distintos tamanos permiten seleccionar el compromiso entre latencia y calidad segun el hardware disponible en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (el peso del archivo mas el overhead de contexto, que no se puede calcular sin conocer la longitud de contexto):
  - IQ1_S: ~3,1 GB de pesos.
  - IQ2_M: ~4,5 GB de pesos.
  - IQ3_S: ~5,7 GB de pesos.
  - IQ4_XS: ~6,8 GB de pesos.
  - Q4_K_S: ~7,2 GB de pesos.
  - Q4_K_M: ~7,6 GB de pesos.
  - Q5_K_M: ~8,8 GB de pesos.
  - Q6_K: ~10,2 GB de pesos.
- GPU recomendadas: no hay datos del autor. Por tamano de pesos, las cuantizaciones Q4 caben en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB y RTX 4090 24 GB; las cuantizaciones Q6_K caben en GPU de 12 GB o superiores; A100 y H100 son sobredimensionadas para este modelo salvo para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 y Q5 en GPU de 8-12 GB; las cuantizaciones IQ1 e IQ2 pueden ejecutarse en CPU o en GPU de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints de Hugging Face (etiqueta `endpoints_compatible`). vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparativa se limita a caracteristicas objetivas de formato y tamano. Los modelos comparables se indican por categoria (modelos densos de ~12 B cuantizados en GGUF), sin datos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| New-Memories-12B-i1-GGUF | 12,25 B | No disponible | No disponible | GGUF (i1, 24 variantes) | Merge con mergekit, solo ingles |
| Mistral NeMo 12B (referencia de categoria) | 12 B | 128 K (segun documentacion publica del modelo) | Apache 2.0 (segun documentacion publica) | Safetensors, GGUF | Modelo base ampliamente cuantizado; datos no verificados en esta ficha |
| Gemma 2 9B (referencia de categoria) | 9 B | 8 K (segun documentacion publica) | Gemma Terms of Use (segun documentacion publica) | Safetensors, GGUF | Menor tamano, licencia con condiciones; datos no verificados en esta ficha |

La comparativa con alternativas concretas no puede completarse con rigor porque la informacion proporcionada no incluye benchmarks ni especificaciones del modelo base; los datos de las filas de referencia proceden de documentacion publica general y deben verificarse antes de usarse en decisiones de produccion.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la ficha del modelo base Sorihon/New-Memories-12B antes de desplegarlo en produccion.
- Modelo merge sin documentacion de entrenamiento: al no haber datos de dataset, alineacion ni evaluacion, el riesgo de alucinacion y de comportamientos no deseados no esta cuantificado.
- Solo ingles: el etiquetado `en` indica que el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas de contexto largo sin consultar la configuracion del modelo base.
- Cuantizaciones de muy baja precision: el propio autor advierte de que IQ1_S es "for the desperate", IQ1_M "mostly desperate", Q2_K_S "very low quality" y Q2_K "IQ3_XXS probably better"; estas variantes no son adecuadas para produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos de tamano similar.
- Repositorio de 141,9 GB: descargar el repo completo es costoso; conviene descargar solo el archivo GGUF de la cuantizacion deseada.
- Fecha de creacion en metadatos (2026-12-14): el dato aparece asi en el Hub; conviene verificar la vigencia del repositorio antes de citarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/New-Memories-12B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Memories-12B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/New-Memories-12B-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#New-Memories-12B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
