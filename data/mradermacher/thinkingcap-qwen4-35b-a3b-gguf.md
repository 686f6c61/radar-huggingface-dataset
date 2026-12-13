# mradermacher/ThinkingCap-Qwen4-35B-A3B-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por bottlecapai, distribuido en formato GGUF por mradermacher. El nombre indica que se construye sobre una base de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos eficientes en computo: activa solo una fraccion de sus pesos en cada paso de inferencia, reduciendo el coste por token frente a un modelo denso del mismo tamano total.

El modelo esta orientado a razonamiento eficiente en tokens (las etiquetas de la model card mencionan "token-efficient" y "efficient-thinking"), es decir, a producir cadenas de razonamiento mas cortas y con menor gasto de contexto que modelos de razonamiento convencionales. La model card del repositorio de cuantizaciones es minima y no detalla el proceso de entrenamiento, los datos utilizados ni los benchmarks; la informacion disponible se limita a los metadatos del repositorio y a la lista de cuantizaciones estaticas generadas.

Este repositorio concreto es una coleccion de cuantizaciones GGUF estaticas del modelo original `bottlecapai/ThinkingCap-Qwen4-35B-A3B`, con licencia Apache 2.0, pensadas para su uso con llama.cpp y herramientas compatibles. Incluye ademas ficheros mmproj (multi-modal supplement), lo que sugiere capacidades de vision en el modelo base, aunque no se detalla su alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun la nomenclatura A3B del modelo; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (segun el sufijo A3B); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que se deduce de la nomenclatura: un modelo MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, construido sobre una base de la familia Qwen4. El conteo real de parametros en safetensors (56.376.690.560) es superior al que sugiere el nombre comercial, algo habitual en modelos MoE con embeddings y capas no expertas incluidas en el total.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La model card del repositorio de cuantizaciones es un documento generado automaticamente por la herramienta de mradermacher y no incluye detalles tecnicos del modelo original. Tampoco se documenta ninguna innovacion especifica de atencion o decodificacion mas alla de la orientacion a eficiencia de tokens en el razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con etiquetas think, orientado a eficiencia de tokens (cadenas de razonamiento mas cortas).
- Soporte multi-modal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica capacidad de vision en el modelo base, aunque no se detalla su alcance.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales: modo de razonamiento eficiente en tokens; vision presumible por los ficheros mmproj.

## Casos de uso

- Razonamiento eficiente en coste: el modelo activa solo unos 3.000 millones de parametros por token, por lo que puede desplegarse en hardware mas modesto que un denso de 35B manteniendo capacidad de razonamiento; adecuado para tareas de analisis y respuesta con presupuesto de computo ajustado.
- Asistentes conversacionales en ingles: la etiqueta `conversational` y la licencia Apache 2.0 permiten integrarlo en productos de atencion al cliente o asistentes internos sin restricciones de uso comercial.
- Procesamiento de documentos con vision: los ficheros mmproj permiten adjuntar imagenes al modelo en llama.cpp, util para extraccion de informacion de capturas, formularios o diagramas.
- Razonamiento con presupuesto de contexto ajustado: al estar orientado a eficiencia de tokens, encaja en pipelines donde las cadenas de razonamiento largas encarecen la inferencia o consumen ventana de contexto.
- Despliegue en local con llama.cpp u Ollama: las cuantizaciones Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB) permiten ejecucion en estaciones de trabajo con GPU de 48 GB o en configuraciones CPU+GPU con RAM suficiente.
- Experimentacion e investigacion: al ser Apache 2.0 y estar disponible en multiples cuantizaciones, sirve para reproducir experimentos de razonamiento eficiente sin depender de APIs propietarias.
- Fine-tuning sobre la base original: el repositorio base en safetensors permite adaptaciones con LoRA o ajuste completo antes de recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; IQ4_XS ~31,8 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Anadir ~0,7-1,0 GB si se usa el mmproj para vision.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K; A100 40 GB, L40S 48 GB o RTX 6000 Ada 48 GB para Q4_K_M y Q5_K_M; RTX 4090 24 GB insuficiente para las cuantizaciones mas bajas (Q2_K ya requiere ~25,7 GB), por lo que en consumer GPU de 24 GB habria que recurrir a offload parcial a CPU.
- Cabe en consumer GPU: solo con offload parcial. En GPUs de 24 GB (RTX 3090/4090) la mayor parte de las capas debera residir en RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; los ficheros mmproj requieren soporte de vision en llama.cpp.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B activos, el throughput por token deberia ser notablemente superior al de un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B (este) | 56,4B (real) | ~3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Modelo denso de ~35B de la familia Qwen | ~35B | 35B | no disponible | segun variante | GGUF, safetensors |
| MoE de ~30B con ~3B activos de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar rendimiento, contexto o calidad frente a alternativas concretas.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado ni documentado.
- No hay informacion publica sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos; sin benchmarks no puede acotarse su fiabilidad en tareas factuales.
- La model card del repositorio es generada automaticamente y no documenta el comportamiento del modelo base; conviene consultar el repositorio original `bottlecapai/ThinkingCap-Qwen4-35B-A3B` antes de usarlo en produccion.
- El conteo real de parametros (56,4B) difiere del nombre comercial (35B), lo que afecta al calculo de VRAM y a las expectativas de rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Las cuantizaciones Q2_K y Q3 degradan la calidad de forma apreciable; para produccion se recomienda Q4_K_M o superior.
- El uso de vision depende del soporte del runtime (llama.cpp con mmproj) y no esta detallado en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ThinkingCap-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/ThinkingCap-Qwen4-35B-A3B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#ThinkingCap-Qwen4-35B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
