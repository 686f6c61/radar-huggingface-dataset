# merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF

## Resumen

Kıvılcım-Bilge-9B-Instruct-TR-GGUF es la version cuantizada en formato GGUF del modelo Kıvılcım-Bilge-9B-Instruct-TR, un modelo de lenguaje de 9.031.693.312 parametros orientado a generacion de texto conversacional en turco. Lo publica el usuario merterbak como trabajo comunitario independiente, y deriva de Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM; el autor declara explicitamente que no mantiene vinculacion con TÜBİTAK ni con TÜBİTAK BİLGEM.

El modelo resuelve el problema de disponer de un LLM afinado para instrucciones en turco que pueda ejecutarse en local sobre hardware de consumo. Al estar distribuido en GGUF con cuantizaciones desde Q4_K_M (5,5 GB) hasta BF16 (18,1 GB), es compatible con llama.cpp, Ollama y LM Studio, lo que permite desplegarlo en estaciones de trabajo sin GPU de datacenter. Su relevancia actual radica en que cubre un nicho poco poblado: modelos instructivos de tamano medio (9B) con foco especifico en turco y con una licencia comunitaria propia (bilge-community-1.0) en lugar de una licencia permisiva estandar.

La ficha se centra en la version GGUF; los detalles de entrenamiento y datos del modelo base deben consultarse en la pagina del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no publicados en la informacion disponible) |
| Parametros totales | 9.031.693.312 (aprox. 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso de llama.cpp emplea `-c 8192`, pero no se confirma como contexto maximo del modelo) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles sobre la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones de atencion, uso de atencion lineal o decodificacion especulativa). El modelo deriva de Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM, y la version Instruct-TR ha sido afinada para seguir instrucciones y mantener conversaciones en turco. La model card remite a la pagina del modelo base para obtener informacion sobre datos de entrenamiento y metodo.

La version aqui descrita es exclusivamente una conversion a GGUF realizada con llama.cpp. Los archivos se publican con el pre-tokenizer `llama-bpe` para garantizar compatibilidad con las versiones actuales de LM Studio, Ollama y llama.cpp. No se documenta en la informacion disponible si el afinado incluyo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto en turco con estilo conversacional e instructivo.
- Seguimiento de instrucciones y mantenimiento de dialogos multi-turno (pipeline `text-generation`, tag `conversational`).
- Generacion de tablas y formulas (la model card advierte que un `repeat_penalty` superior a 1.0 puede degradar estas salidas, lo que sugiere soporte para contenido estructurado y matematico).
- Ejecucion local mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue limitada al turco segun el campo `language: tr`.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo puede gestionar dialogos multi-turno en turco con un contexto de trabajo de al menos 8192 tokens (segun el ejemplo de llama-server), adecuado para consultas de soporte de primer nivel en mercados turcoparlantes.
- Generacion de texto y redaccion en turco: creacion de borradores, resumenes y respuestas en turco para equipos que necesitan contenido nativo sin depender de APIs externas.
- Despliegue local en estaciones de trabajo sin conexion: al caber en Q4_K_M en 5,5 GB, puede ejecutarse en portatiles con GPU de consumo o incluso en CPU, lo que resulta util en entornos con requisitos de privacidad o sin acceso a internet.
- Prototipado de aplicaciones de chat en turco: integracion via Ollama o llama-server con `--jinja` para probar flujos conversacionales antes de escalar a modelos mayores.
- Generacion de contenido estructurado (tablas y formulas) en turco: con los ajustes recomendados (`temperature=0.6`, `top_p=0.9`, `repeat_penalty=1.0`) el modelo puede producir tablas y expresiones matematicas, util para materiales educativos o documentacion tecnica.
- Evaluacion comparativa de modelos turcos en local: sirve como referencia de 9B cuantizado para medir latencia y calidad frente a otros modelos en tareas de instruccion en turco.
- Investigacion sobre licencias comunitarias: caso de estudio para analizar el uso de la Bilge Community License en modelos derivados y su compatibilidad con proyectos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de contexto):
  - Q4_K_M: 5,5 GB
  - Q5_K_M: 6,4 GB
  - Q6_K: 7,4 GB
  - Q8_0: 9,6 GB
  - BF16: 18,1 GB
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, Q4_K_M y Q5_K_M caben en GPU de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070); Q8_0 requiere 12-16 GB; BF16 requiere GPU de 24 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M a Q6_K con GPUs de 8-12 GB; Q8_0 en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-server -hf ... --jinja -c 8192`), Ollama (`ollama run hf.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF:Q4_K_M`), LM Studio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se trata de un modelo de 9B en GGUF con licencia comunitaria y soporte exclusivo de turco; la comparacion cuantitativa con alternativas queda pendiente de datos publicados.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kıvılcım-Bilge-9B-Instruct-TR-GGUF | 9,03B | no disponible | turco | bilge-community-1.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en turco, puede presentar sesgos culturales y linguisticos propios del corpus turco.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como modelo de 9B sin benchmarks publicados, el riesgo de alucinacion en tareas factuales debe considerarse no cuantificado.
- Limitaciones de contexto e idioma: el campo `language` solo declara turco; no hay garantia de rendimiento en castellano u otros idiomas. La longitud maxima de contexto no esta confirmada (el ejemplo usa 8192 tokens).
- Restricciones de licencia: la Bilge Community License (bilge-community-1.0) es una licencia "other" con terminos propios; deben revisarse LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial. No es una licencia permisiva estandar como Apache 2.0 o MIT.
- Caveat de produccion: la model card advierte que un `repeat_penalty` mayor que 1.0 puede corromper tablas y formulas; los ajustes recomendados son `temperature=0.6`, `top_p=0.9` y `repeat_penalty=1.0`.
- El modelo es un trabajo comunitario independiente y no esta respaldado por TÜBİTAK ni TÜBİTAK BİLGEM; la procedencia del modelo base y las obligaciones de la licencia deben verificarse en la pagina del modelo original.
- El repositorio ocupa 282,4 GB, muy superior a la suma de los archivos GGUF listados; conviene descargar solo el archivo de cuantizacion necesario.

## Enlaces

- Hugging Face (version GGUF): https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF
- Modelo base (Instruct-TR): https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Licencia Bilge Community: https://bilge.gov.tr/license
- llama.cpp: https://github.com/ggml-org/llama.cpp
