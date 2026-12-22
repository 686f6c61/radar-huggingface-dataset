# checki333/Wicked-Artemis-GGUF

## Resumen

Wicked-Artemis-GGUF es la version cuantizada en formato GGUF del modelo Wicked-Artemis, publicado por el usuario checki333 en Hugging Face. Se trata de un modelo conversacional de aproximadamente 30.700 millones de parametros (segun los metadatos del Hub), disenado para generacion de texto en ingles y distribuido bajo licencia Apache 2.0. El repositorio contiene unicamente pesos cuantizados derivados del modelo base checki333/Wicked-Artemis, con un tamano total de 199,2 GB, lo que indica la presencia de multiples variantes de cuantizacion en el mismo repositorio.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo base mediante el ecosistema GGUF (llama.cpp, Ollama, LM Studio y similares), algo especialmente util para un modelo de ~30B que en precision completa requeriria hardware de gama alta. El autor recomienda emplear los parametros de muestreo Min-P de 0,05 y Top-N-Sigma de 1,4, lo que sugiere un ajuste orientado a respuestas creativas o conversacionales con control de diversidad.

La informacion disponible sobre el modelo es escasa: no se documentan la arquitectura interna, los datos de entrenamiento, los benchmarks ni el proceso de ajuste. Esta ficha recoge unicamente los datos verificables en el Hub y en la model card, marcando explicitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples variantes en el repo; no se detallan los niveles concretos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con metadatos de imatrix) |
| Modelo base | checki333/Wicked-Artemis |
| Tamano del repositorio | 199,2 GB |
| Descargas | 6.737 |
| Likes | 0 |
| Fecha de creacion | 2026-12-17 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Wicked-Artemis en la model card ni en los metadatos del Hub. El recuento de parametros (~30,7B) y la naturaleza conversacional del modelo son compatibles con un transformer denso de escala 30B, pero el autor no confirma el tipo de arquitectura, el numero de capas, la dimension del modelo ni si emplea mecanismos de atencion alternativos (GQA, atencion lineal, SSM hibrida, etc.).

Tampoco se documentan los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del corpus, el uso de RLHF, DPO u otras tecnicas de alineacion. La unica referencia tecnica concreta es la etiqueta `imatrix` en los metadatos del Hub, que indica que las cuantizaciones GGUF se generaron utilizando una matriz de importancia (importance matrix) calculada sobre un corpus de calibracion, una practica habitual para reducir la perdida de calidad en cuantizaciones de baja precision. El autor recomienda ademas unos parametros de muestreo especificos (Min-P 0,05 y Top-N-Sigma 1,4), lo que sugiere que el modelo fue ajustado o evaluado con esa configuracion, aunque no se detalla el proceso.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del Hub.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que permite servirlo mediante infraestructura de inferencia estandar.
- Capacidad de razonamiento, codigo, matematicas o vision: no documentada.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo de pensamiento (etiquetas think), vision o audio: no documentado.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama para mantener conversaciones multi-turno en estaciones de trabajo con GPU consumer de gama alta o con CPU y suficiente RAM, aprovechando las cuantizaciones GGUF de baja precision.
- Prototipado de chatbots en entornos sin conexion: al ser un GGUF con licencia Apache 2.0, puede integrarse en aplicaciones de escritorio o entornos air-gapped donde no se permite enviar datos a APIs externas.
- Generacion creativa de texto en ingles: los parametros de muestreo recomendados (Min-P 0,05, Top-N-Sigma 1,4) estan orientados a controlar la diversidad, lo que encaja con tareas de escritura creativa, lluvia de ideas o generacion de dialogos.
- Evaluacion comparativa de cuantizaciones: el repositorio agrupa multiples variantes GGUF (199,2 GB en total), lo que permite a investigadores medir el impacto de distintos niveles de cuantizacion sobre un mismo modelo base.
- Fine-tuning posterior sobre el modelo base: al disponer de la referencia al modelo base checki333/Wicked-Artemis y licencia Apache 2.0, es posible adaptar el modelo a dominios concretos y volver a cuantizar el resultado.
- Servicio de inferencia compatible con endpoints: la etiqueta `endpoints_compatible` facilita desplegarlo en plataformas de inferencia gestionada que acepten pesos GGUF o el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta, ya que no se detallan los niveles de cuantizacion. Para un modelo de ~30,7B, las estimaciones habituales serian aproximadamente 18-20 GB en cuantizacion Q4, 22-25 GB en Q5/Q6 y 60+ GB en FP16, pero son estimaciones genericas y no datos del autor.
- GPU recomendadas: no disponibles. Por tamano, un modelo de ~30B cuantizado a 4 bits encaja en GPUs con 24 GB de VRAM (RTX 3090/4090) o superiores (A6000, A100 40/80 GB, H100).
- Cabe en GPU consumer: previsiblemente si en RTX 3090/4090 con cuantizaciones de 4 bits, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparativa rigurosa. A modo orientativo por escala y formato:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Wicked-Artemis-GGUF | ~30,7B | no disponible | Apache 2.0 | GGUF | Modelo conversacional en ingles; sin benchmarks publicados |
| Alternativas de ~30B en GGUF | ~30B | variable | variable | GGUF | Existen multiples modelos de escala similar en el ecosistema GGUF, pero no se comparan aqui por falta de datos del autor |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un modelo entrenado presumiblemente con datos web en ingles, es esperable que herede sesgos de ese corpus, pero no hay evidencia publicada.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni analisis de fidelidad.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base no documenta su procedencia de datos, lo que puede ser relevante para auditorias de cumplimiento.
- Caveats para produccion: la ausencia de model card detallada (sin arquitectura, datos de entrenamiento ni evaluaciones) y el escaso numero de likes (0) frente a las descargas (6.737) sugieren un modelo poco validado por la comunidad; se recomienda evaluarlo internamente antes de usarlo en produccion.
- El repositorio ocupa 199,2 GB, por lo que la descarga completa de todas las cuantizaciones requiere un espacio de almacenamiento considerable; conviene descargar solo el archivo GGUF del nivel de cuantizacion deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/checki333/Wicked-Artemis-GGUF
- Modelo base: https://huggingface.co/checki333/Wicked-Artemis
