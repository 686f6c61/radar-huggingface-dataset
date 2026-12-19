# mradermacher/franqwenstein-35b-GGUF

## Resumen

`mradermacher/franqwenstein-35b-GGUF` es la version cuantizada en formato GGUF del modelo `nisten/franqwenstein-35b`, un modelo de lenguaje de aproximadamente 34.700 millones de parametros (34,7 B) publicado bajo licencia MIT. La cuantizacion la realiza mradermacher, un conocido generador de quants GGUF para la comunidad, y esta pensada para ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y derivados.

El modelo base es un fine-tuning o merge comunitario (el nombre sugiere una mezcla de Qwen y otros modelos, aunque no se confirma en la informacion disponible) orientado a conversacion en ingles. Su relevancia practica radica en que permite desplegar un modelo de ~35 B en GPU de consumo o en CPU con memoria RAM suficiente, eligiendo entre 14 niveles de cuantizacion que van de 13,1 GB (Q2_K) a 37,0 GB (Q8_0).

La ficha se centra en la version GGUF; los detalles de entrenamiento, arquitectura interna y benchmarks del modelo base no estan documentados en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no confirmados) |
| Parametros totales | 34.714.297.344 (~34,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1/imatrix en repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo base en transformers/safetensors) |
| Tamano del repo | 282,6 GB |
| Modelo base | nisten/franqwenstein-35b |
| Libreria | transformers (repo base); GGUF para llama.cpp |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `nisten/franqwenstein-35b` en la documentacion proporcionada. El recuento de parametros (34,7 B) y el nombre sugieren un transformer denso de gran tamano, pero no se confirma si emplea atencion estandar, atencion lineal u otra variante, ni si es un merge de modelos.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. La unica informacion tecnica concreta procede del proceso de cuantizacion: mradermacher indica que los quants estaticos se generaron con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, y que existe un repositorio adicional con quants ponderados/imatrix (`franqwenstein-35b-i1-GGUF`) de mayor calidad para tamanos equivalentes.

## Capacidades

- Generacion de texto y conversacion en ingles (etiqueta `conversational`).
- Modelo de proposito general; no se documentan capacidades especificas de codigo, matematicas o vision.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Ejecucion local en estaciones de trabajo: con el quant Q4_K_M (21,1 GB) el modelo cabe en una GPU de 24 GB (RTX 3090/4090) o en un equipo con 32 GB de RAM, permitiendo inferencia privada sin dependencia de la nube.
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y puede usarse con plantillas de chat en llama.cpp para construir chatbots de uso interno.
- Despliegue en servidores sin GPU: los quants Q2_K (13,1 GB) y Q3_K_S (15,3 GB) permiten ejecutar el modelo en CPU con 16-24 GB de RAM, util para entornos de pruebas o demos.
- Evaluacion comparativa de cuantizaciones: al ofrecer 14 niveles de cuantizacion, es util para medir el impacto de la cuantizacion en perplejidad y calidad de generacion dentro de un pipeline de investigacion.
- Generacion de texto por lotes en ingles: con llama.cpp o vLLM (soporte GGUF experimental) se pueden procesar tareas de resumen, reescritura o clasificacion sin enviar datos a terceros.
- Base para fine-tuning posterior: al estar bajo licencia MIT, el modelo puede adaptarse y redistribuirse en productos comerciales, siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~13,1 GB
  - Q3_K_M: ~17,0 GB
  - Q4_K_M: ~21,1 GB
  - Q5_K_M: ~24,7 GB
  - Q6_K: ~28,6 GB
  - Q8_0: ~37,0 GB
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M con contexto moderado; A100 40 GB o H100 para Q6_K/Q8_0 con contexto amplio; A6000 (48 GB) como alternativa.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con quants Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K/Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama-cpp-python, LM Studio; vLLM con soporte GGUF experimental; TGI no soporta GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/franqwenstein-35b-GGUF | ~34,7 B | no disponible | MIT | GGUF | Quantizacion comunitaria del modelo nisten/franqwenstein-35b |
| nisten/franqwenstein-35b (base) | ~34,7 B | no disponible | MIT | safetensors | Modelo original sin cuantizar |
| mradermacher/franqwenstein-35b-i1-GGUF | ~34,7 B | no disponible | MIT | GGUF (imatrix) | Variante con quants ponderados de mayor calidad |

No se dispone de datos de rendimiento para comparar con modelos de la misma categoria (por ejemplo, Llama 3.1 70B o Qwen2.5 32B), ya que no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo comunitario sin model card detallada, no hay evaluacion de sesgos disponible.
- Riesgo de alucinacion: no cuantificado; como todo modelo de lenguaje, puede generar contenido incorrecto y no se han publicado evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: MIT permite uso comercial y modificacion, pero el modelo base carece de documentacion sobre datos de entrenamiento, por lo que la procedencia del dataset no esta verificada.
- Caveats para produccion: los quants de baja precision (Q2_K, Q3_K_S) degradan la calidad; se recomienda Q4_K_M o superior para uso real. El repo ocupa 282,6 GB, por lo que conviene descargar solo el quant necesario. No hay garantia de mantenimiento ni soporte del autor del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/franqwenstein-35b-GGUF
- Modelo base: https://huggingface.co/nisten/franqwenstein-35b
- Quants imatrix: https://huggingface.co/mradermacher/franqwenstein-35b-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#franqwenstein-35b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de quants: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
