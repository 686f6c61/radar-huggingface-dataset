# mradermacher/luma-1.5b-GGUF

## Resumen

`mradermacher/luma-1.5b-GGUF` es la distribucion en formato GGUF del modelo `EzebenchModels/luma-1.5b`, un modelo conversacional de tipo asistente afinado mediante LoRA sobre una base de la familia Qwen. Lo publica el usuario mradermacher, conocido por generar cuantizaciones estaticas de modelos abiertos para su uso con llama.cpp y derivados. El modelo esta orientado a conversaciones de asistencia en ruso e ingles, con enfasis declarado en tareas de desarrollo web (HTML, CSS y JavaScript).

La relevancia de esta publicacion radica en que permite ejecutar un modelo de aproximadamente 1.5 mil millones de parametros en hardware de consumo gracias a sus cuantizaciones de 0.8 GB a 3.2 GB. El repositorio ofrece doce variantes GGUF (desde Q2_K hasta f16), lo que facilita desplegar el modelo en equipos con poca VRAM o incluso en CPU. La licencia Apache 2.0 y la compatibilidad con endpoints estandar lo hacen atractivo para pruebas rapidas y prototipado local.

No obstante, la informacion disponible sobre el modelo base es limitada: no se detallan la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que estas fichas deben tratarse como referencia preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, segun tags; detalles no disponibles) |
| Parametros totales | 1.5B (segun el nombre del modelo; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones de `EzebenchModels/luma-1.5b`) |

## Arquitectura y entrenamiento

El modelo base `EzebenchModels/luma-1.5b` se construye sobre una arquitectura transformer de la familia Qwen, segun las etiquetas del repositorio. El ajuste se realizo mediante LoRA (Low-Rank Adaptation), lo que sugiere un proceso de fine-tuning sobre un modelo preentrenado en lugar de un entrenamiento desde cero. El dataset empleado es `LUMAMODEL/luma-dataset`, cuyo contenido, tamano y composicion no estan disponibles en la informacion proporcionada.

El modelo esta etiquetado como "assistant" y "conversational", e incluye tags relacionados con HTML, CSS y JavaScript, lo que indica un enfoque hacia tareas de asistencia en desarrollo web. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay detalles sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Asistencia en desarrollo web: generacion y explicacion de codigo HTML, CSS y JavaScript (segun los tags del repositorio).
- Comportamiento de asistente conversacional multi-turno (tag "assistant", "conversational").
- Compatibilidad con endpoints estandar (tag "endpoints_compatible").
- Capacidades de razonamiento, matematicas o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia en desarrollo frontend: el modelo puede generar fragmentos de HTML, CSS y JavaScript en respuesta a peticiones en ruso o ingles, util para prototipado rapido en entornos locales.
- Chatbot de atencion al cliente en ruso: dado su soporte nativo del idioma ruso y su naturaleza conversacional, puede gestionar dialogos basicos en escenarios de bajo consumo de recursos.
- Generacion de componentes web en educacion: util como herramienta de apoyo para estudiantes que aprenden desarrollo web, ejecutable en portatiles sin GPU dedicada.
- Prototipado local offline: con cuantizaciones Q4_K_M de 1.1 GB, puede ejecutarse en CPU o GPU integrada para pruebas sin conexion a internet.
- Integracion en pipelines de generacion de documentacion tecnica: el modelo puede redactar explicaciones de codigo o documentacion breve en ingles y ruso.
- Experimentacion con fine-tuning LoRA: al ser un modelo pequeno y con licencia Apache 2.0, es adecuado como base para pruebas de ajuste con LoRA en laboratorios con recursos limitados.
- Despliegue en dispositivos embebidos o edge con llama.cpp: las variantes Q2_K y Q3_K (0.8-1.0 GB) permiten ejecucion en entornos de memoria restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion): aproximadamente 1 GB para Q2_K, 1.5-2 GB para Q4_K_M (incluyendo overhead de contexto), y 3.5-4 GB para f16.
- GPU recomendadas: el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 6 GB o superior, GTX 1650 4 GB, incluso iGPU con suficiente memoria compartida). Para f16 se recomienda al menos 4 GB de VRAM.
- Cabe en GPU consumer: si, en la practica totalidad de tarjetas actuales.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), text-generation-webui, LM Studio, y servidores compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en hardware consumer se espera una generacion de decenas de tokens por segundo para cuantizaciones Q4, pero no hay datos verificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| luma-1.5b-GGUF | 1.5B | No disponible | ru, en | Apache 2.0 | Si (12 cuantizaciones) |
| Qwen2.5-1.5B-Instruct (referencia de familia) | 1.5B | 32K (segun documentacion del modelo original) | Multilingue | Apache 2.0 | Si |
| Llama 3.2 1B Instruct | 1.2B | 128K | Multilingue | Llama 3.2 Community License | Si |
| SmolLM2-1.7B-Instruct | 1.7B | 32K (segun documentacion del modelo original) | Mayoritariamente ingles | Apache 2.0 | Si |

Nota: los datos de Qwen2.5-1.5B-Instruct, Llama 3.2 1B y SmolLM2-1.7B-Instruct provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa de categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un modelo afinado sobre un dataset no documentado (`LUMAMODEL/luma-dataset`), no se puede evaluar la calidad ni la posible contaminacion del dataset.
- Riesgo de alucinacion: previsiblemente elevado, como en todos los modelos de ~1.5B parametros; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de idioma: solo se declaran ruso e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitacion de contexto: la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base debe verificarse en `EzebenchModels/luma-1.5b` por si tiene condiciones adicionales.
- Caveat para produccion: el repositorio tiene muy pocas descargas (125) y cero likes, sin evaluaciones publicadas; no se recomienda su uso en produccion sin validacion propia.
- El recuento de parametros no esta verificado y la arquitectura exacta no esta detallada, por lo que las estimaciones de VRAM son orientativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/luma-1.5b-GGUF
- Modelo base: https://huggingface.co/EzebenchModels/luma-1.5b
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/luma-1.5b-i1-GGUF
- Pagina de descargas: https://hf.tst.eu/model#luma-1.5b-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Dataset: https://huggingface.co/datasets/LUMAMODEL/luma-dataset (referenciado en la model card; no verificado)
- Guia sobre GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
