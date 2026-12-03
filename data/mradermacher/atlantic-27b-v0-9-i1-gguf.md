# mradermacher/Atlantic-27B-v0.9-i1-GGUF

## Resumen

Atlantic-27B-v0.9-i1-GGUF es la versión cuantizada en formato GGUF del modelo Atlantic-27B-v0.9, desarrollado originalmente por krummholz-ai y cuantizado por mradermacher. Se trata de un modelo multimodal de aproximadamente 26.900 millones de parámetros (26.895.998.464 según los pesos en safetensors del modelo base), orientado a dominios especializados como pesca, silvicultura y recuperación de información (retrieval), con etiquetas que lo identifican como "atlantic", "fisheries", "forestry" y "retrieval". El modelo está publicado bajo licencia Apache 2.0 y solo declara soporte para inglés.

La relevancia de esta ficha radica en que el repositorio ofrece una batería completa de cuantizaciones GGUF generadas con imatrix (quants ponderados), lo que permite ejecutar un modelo de ~27B en hardware de consumo con pérdidas de calidad controladas. El paquete incluye desde cuantizaciones extremas (IQ1_S, 7,8 GB) hasta Q6_K (22,2 GB), pasando por las recomendadas Q4_K_M (16,8 GB) y Q5_K_M (19,4 GB).

El modelo base está etiquetado como multimodal y de tipo conversacional, con compatibilidad con endpoints, lo que sugiere uso en despliegues de inferencia vía API. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada; esta ficha indica explícitamente los datos no disponibles en lugar de inferirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como multimodal y conversacional; no se detalla transformer/MoE/SSM) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; ademas quants estaticos en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base krummholz-ai/Atlantic-27B-v0.9 en la información proporcionada. Las etiquetas del repositorio indican que es un modelo multimodal (visión, dado que se mencionan ficheros mmproj) y conversacional, con especialización declarada en pesca, silvicultura y retrieval. El recuento de parámetros (26,9B) es compatible con un transformer denso de gran tamaño, pero no se confirma el tipo exacto de arquitectura ni si emplea mezcla de expertos.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La cuantización realizada por mradermacher emplea el método i1 (imatrix), que calcula una matriz de importancia a partir de datos de calibración para ponderar los pesos durante la cuantización, mejorando la calidad frente a cuantizaciones estáticas del mismo tamaño. El repositorio incluye el fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Los ficheros mmproj (proyector multimodal) se distribuyen en el repositorio de cuants estáticos, no en este.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta "conversational").
- Procesamiento multimodal con soporte de visión (etiqueta "multimodal" y referencia a ficheros mmproj).
- Recuperación de información (retrieval) en dominios especializados.
- Conocimiento especializado en pesca (fisheries) y silvicultura (forestry).
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Consulta documental especializada en pesca: el modelo puede responder preguntas sobre normativa pesquera, biología de especies o gestión de caladeros, aprovechando su especialización declarada en fisheries y su capacidad de retrieval.
- Análisis de imágenes en contexto forestal: gracias a su naturaleza multimodal, puede procesar fotografías de campo (por ejemplo, identificación de especies o evaluación de masas forestales) junto con texto descriptivo.
- Asistente conversacional de dominio para técnicos del sector primario: conversaciones multi-turno donde el usuario consulta procedimientos, normativa o buenas prácticas, con la ventaja de un modelo afinado en el dominio.
- Recuperación aumentada (RAG) sobre corpus técnicos: integrar el modelo en un pipeline RAG para responder con contexto recuperado de documentación de pesca y silvicultura, usando las cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y coste.
- Despliegue en hardware de consumo para prototipado: con la cuantización IQ4_XS (15,4 GB) o Q4_K_S (15,7 GB) puede ejecutarse en GPU de consumo de 16 GB o en configuraciones con offload a CPU, facilitando pruebas locales sin infraestructura de datacenter.
- Generación de informes técnicos en inglés: redacción de resúmenes y fichas sobre recursos naturales a partir de datos estructurados, aprovechando la ventana de contexto (no confirmada) y el dominio del modelo.
- Servicio de inferencia vía API compatible con endpoints: al estar etiquetado como endpoints_compatible, puede desplegarse tras una pasarela de inferencia para aplicaciones internas del sector ambiental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, sin contar overhead de contexto ni proyector multimodal):
  - IQ1_S (7,8 GB): apto para GPU de 8-10 GB con contexto reducido.
  - IQ2_M (10,5 GB): GPU de 12 GB.
  - IQ3_M (12,9 GB) / IQ3_S (12,7 GB): GPU de 16 GB.
  - IQ4_XS (15,4 GB) / Q4_K_S (15,7 GB): GPU de 16-24 GB.
  - Q4_K_M (16,8 GB): GPU de 24 GB (RTX 3090/4090) con margen ajustado.
  - Q5_K_M (19,4 GB): GPU de 24 GB con contexto corto.
  - Q6_K (22,2 GB): GPU de 24 GB muy ajustado o 32 GB+.
- GPU recomendadas: RTX 4090 (24 GB) para Q4/Q5; A100 40 GB o H100 para cuantizaciones altas con contexto largo; RTX 3090 para Q4_K_M.
- Cabe en GPU de consumo: sí, desde IQ2_M en adelante en tarjetas de 12-24 GB; las cuantizaciones IQ1 son viables en 8 GB pero con calidad muy degradada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI (no confirmado para esta variante).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo orientativo por categoría (modelo denso de ~27B, licencia Apache 2.0, multimodal), podrían considerarse alternativas de tamaño similar, pero sin datos verificados de rendimiento no es posible establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Atlantic-27B-v0.9 (este) | ~26,9B | no disponible | apache-2.0 | GGUF / safetensors |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Dominio: el modelo está especializado en pesca, silvicultura y retrieval; su rendimiento en tareas generales puede ser inferior al de modelos de propósito general del mismo tamaño.
- Sesgos: no se documentan en la información disponible; al ser un modelo de dominio, puede heredar sesgos de los corpus técnicos utilizados.
- Alucinación: sin datos de evaluación, no puede descartarse; en dominios técnicos regulados conviene verificar las respuestas contra fuentes primarias.
- Contexto: la longitud de contexto no está confirmada, lo que impide planificar despliegues con ventanas largas sin validación previa.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento (no documentados).
- Cuantizaciones extremas (IQ1, IQ2): la propia model card advierte de calidad muy baja ("for the desperate", "very low quality"); no son aptas para producción.
- Ficheros mmproj: el proyector multimodal se distribuye en el repositorio estático, no en este; hay que descargarlo por separado para usar la visión.
- Fecha de creación del repositorio: 2026-11-29, dato que conviene contrastar con la disponibilidad real del modelo base.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Atlantic-27B-v0.9-i1-GGUF
- Modelo base: https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Atlantic-27B-v0.9-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Atlantic-27B-v0.9-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
