# mradermacher/Inkling-2-Mini-NSFW-uncensored-safetensors-GGUF

## Resumen

Inkling-2-Mini-NSFW-uncensored-safetensors-GGUF es la distribucion en formato GGUF del modelo Inkling-2-Mini-NSFW-uncensored, publicado por el usuario jikadafu y cuantizado por mradermacher. Se trata de una variante "abliterated" (es decir, con las capas de rechazo eliminadas o atenuadas mediante tecnicas de abliteracion) de un modelo de lenguaje de aproximadamente 26.000 millones de parametros, orientada a generacion conversacional sin las restricciones de seguridad habituales y etiquetada explicitamente como "not-for-all-audiences". El repositorio ofrece unicamente pesos cuantizados estaticos, no los pesos originales en precision completa.

El modelo base esta pensado para conversacion (pipeline "conversational") y declara soporte para japones e ingles. Incluye ficheros multimodales suplementarios (mmproj), lo que indica que el modelo original incorpora capacidad de vision. La relevancia de esta ficha reside en que documenta un artefacto de cuantizacion practico: permite ejecutar un modelo de 26B en hardware de consumo mediante llama.cpp u Ollama, algo imposible con los pesos safetensors originales de 190,5 GB.

Conviene subrayar que la informacion publicada por el autor es minima: no hay model card tecnica del modelo base, no se documentan datos de entrenamiento, arquitectura detallada ni resultados de benchmarks. Todo lo que sigue se limita a lo verificable en los metadatos y en la model card del repositorio de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el formato y la libreria transformers; no confirmado por el autor) |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como modelo base de origen) |
| Tamano del repo | 190,5 GB (incluye todos los quants) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. Los metadatos indican que se distribuye mediante la libreria transformers y que el autor original publico pesos en safetensors, lo que es consistente con un transformer decoder-only, pero no hay confirmacion explicita. La presencia de ficheros mmproj (proyeccion multimodal) en el repositorio GGUF confirma que el modelo incorpora un codificador visual, aunque no se detalla que arquitectura de vision utiliza ni como se fusiona con el backbone de lenguaje.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similares. La etiqueta "abliterated" indica que se ha aplicado una tecnica de edicion de pesos para suprimir la direccion de rechazo en el espacio de activaciones, pero el autor no describe el metodo concreto ni el grado de intervencion. No hay informacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos sin filtros de contenido.
- Procesamiento de imagenes (capacidad multimodal confirmada por la presencia de mmproj, aunque sin detalles sobre resolucion o tareas soportadas).
- Soporte de japones e ingles como idiomas declarados.
- Comportamiento "uncensored": se espera que el modelo no aplique rechazos ante peticiones que otros modelos alineados rechazarian, si bien el grado exacto no esta documentado.
- No hay evidencia publicada de soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta modo "thinking", audio ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: permite estudiar como cambia el comportamiento de un modelo al eliminar la direccion de rechazo, comparando respuestas con la version original no abliterada.
- Generacion creativa de ficcion para adultos: el modelo esta explicitamente etiquetado como no apto para todas las audiencias y admite contenido que modelos alineados rechazan, lo que lo hace util para escritura de narrativa sin restricciones en entornos controlados.
- Despliegue local en hardware de consumo: con cuantizaciones Q4_K_M (17,6 GB) o Q3_K_M (13,8 GB) puede ejecutarse en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales en japones: el soporte declarado de ja permite experimentar con dialogos en ese idioma en local antes de escalar a modelos mayores.
- Analisis de imagenes con descripcion libre: usando los ficheros mmproj junto con el modelo principal en llama.cpp, se pueden generar descripciones de imagenes sin las restricciones de contenido de modelos comerciales.
- Evaluacion de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite medir el impacto de la compresion en la calidad de salida para este modelo concreto en tareas de generacion libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, aproximada a partir del tamano de fichero):
  - Q2_K: ~11 GB
  - Q3_K_M: ~14 GB
  - IQ4_XS: ~15 GB
  - Q4_K_M: ~18 GB
  - Q5_K_M: ~20 GB
  - Q6_K: ~24 GB
  - Q8_0: ~28 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con margen; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para Q8_0 y para servir varias peticiones concurrentes.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido; en 12 GB no cabe en VRAM completa y requeriria offloading a RAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con la API de llama.cpp. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que para esos motores habria que usar los safetensors originales.
- Latencia y throughput: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-NSFW-uncensored (este) | 26,07 B | no disponible | Apache 2.0 | GGUF / safetensors | Abliterated, multimodal, ja/en |
| Modelos abliterated de ~27B (p. ej. variantes de Gemma 2 27B abliterated) | ~27 B | no disponible en esta ficha | depende del base | GGUF | Categoria equivalente en tamano y proposito |
| Modelos densos de ~24-32B con licencia Apache 2.0 | 24-32 B | variable | Apache 2.0 | safetensors / GGUF | Alternativas generalistas sin abliteracion |

No se conocen datos objetivos que permitan afirmar superioridad o inferioridad frente a estas alternativas.

## Limitaciones y advertencias

- Contenido no apto para todas las audiencias: el propio autor etiqueta el modelo como "not-for-all-audiences"; puede generar contenido sexual explicito, violento u ofensivo.
- Ausencia de alineacion de seguridad: al ser abliterated, no aplica rechazos ante peticiones daninas, lo que lo hace inadecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no documentado, pero esperable en cualquier modelo de este tamano sin datos de evaluacion.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Sin informacion sobre contexto maximo, lo que impide planificar cargas de trabajo con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material para adultos; la responsabilidad recae en el desplegador.
- El repositorio solo contiene cuantizaciones estaticas; no hay versiones con imatrix en este repo (se remiten a un repo i1 separado), lo que puede afectar a la calidad en cuantizaciones bajas.
- No hay model card tecnica del modelo base, por lo que no se puede verificar procedencia de datos ni posibles sesgos de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-NSFW-uncensored-safetensors-GGUF
- Modelo base (safetensors): https://huggingface.co/jikadafu/Inkling-2-Mini-NSFW-uncensored-safetensors
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Inkling-2-Mini-NSFW-uncensored-safetensors-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Inkling-2-Mini-NSFW-uncensored-safetensors-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
