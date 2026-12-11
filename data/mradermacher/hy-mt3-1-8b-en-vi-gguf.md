# mradermacher/Hy-MT3-1.8B-en-vi-GGUF

## Resumen

Hy-MT3-1.8B-en-vi es un modelo de traduccion automatica especializado en el par de idiomas ingles-vietnamita y vietnamita-ingles, desarrollado originalmente por el usuario tieubaoca sobre la base de la familia Hy-MT3 de Hunyuan (Tencent). El modelo parte de una arquitectura transformer de aproximadamente 1791 millones de parametros (1,8B) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Esta ficha concreta corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que facilita la ejecucion del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. La model card indica que el modelo base incorpora un adaptador LoRA para la tarea de traduccion, lo que sugiere un ajuste fino sobre el modelo Hy-MT3 original orientado especificamente a la traduccion bidireccional en-vi.

La relevancia de esta publicacion radica en su enfoque: un modelo compacto de 1,8B parametros dedicado a un par de idiomas concreto, cuantizado en multiples niveles (desde Q2_K de 0,9 GB hasta f16 de 3,7 GB), lo que lo hace desplegable en GPUs de consumo e incluso en CPU para tareas de traduccion de alto volumen donde la latencia y el coste por token son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Hy-MT3 de Hunyuan) con adaptador LoRA para traduccion |
| Parametros totales | 1.791.080.448 (1,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Hy-MT3 de Hunyuan (Tencent), un transformer denso de 1,8B parametros. La model card del repositorio cuantizado indica explicitamente la presencia de un adaptador LoRA y la etiqueta `base_model:adapter:tieubaoca/Hy-MT3-1.8B-en-vi`, lo que apunta a un ajuste fino supervisado sobre el modelo Hy-MT3 original para especializarlo en traduccion bidireccional ingles-vietnamita.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio cuantizado es una ficha de cuantizacion generada por mradermacher y no incluye detalles del entrenamiento original; esa informacion corresponderia al repositorio del modelo base `tieubaoca/Hy-MT3-1.8B-en-vi`, que no se ha proporcionado en esta busqueda.

La innovacion practica de esta publicacion es la disponibilidad de cuantizaciones estaticas en GGUF (sin versiones ponderadas/imatrix en el momento de la publicacion), lo que permite ejecutar el modelo con llama.cpp en una amplia gama de hardware, desde CPUs hasta GPUs de consumo.

## Capacidades

- Traduccion bidireccional ingles-vietnamita y vietnamita-ingles.
- Generacion de texto conversacional en el contexto de tareas de traduccion (etiqueta `conversational`).
- Ejecucion en formato GGUF mediante llama.cpp y herramientas compatibles.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se ha documentado soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas a los dos idiomas declarados (en, vi).

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias del ingles al vietnamita en pipelines por lotes, aprovechando las cuantizaciones Q4_K_M (1,2 GB) para alto rendimiento en servidores sin GPU dedicada.
- Localizacion de interfaces de usuario: integrado en un pipeline de CI/CD para traducir cadenas de recursos (JSON, YAML) de aplicaciones del ingles al vietnamita de forma automatizada.
- Atencion al cliente en vietnamita: traduccion en tiempo real de mensajes de soporte entre agentes angloparlantes y clientes vietnamitas, desplegable en una GPU de consumo gracias al tamano reducido del modelo.
- Traduccion de contenido editorial: articulos, blogs y comunicados traducidos del vietnamita al ingles para su publicacion en medios internacionales, con revision humana posterior.
- Procesamiento de correo electronico multilingue: traduccion automatica de hilos de correo entre equipos en Reino Unido/EE. UU. y Vietnam, ejecutandose en local para preservar la confidencialidad de los datos.
- Investigacion en traduccion automatica: modelo de referencia compacto para experimentos de evaluacion de calidad de traduccion en el par en-vi, con la ventaja de poder ejecutarse en una sola GPU de consumo.
- Subtitulado y transcripcion: traduccion de subtitulos del ingles al vietnamita en flujos de postproduccion, donde la latencia baja y el coste por token son prioritarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo + overhead de llama.cpp):
  - Q2_K: aproximadamente 1,0-1,5 GB de VRAM.
  - Q4_K_M: aproximadamente 1,5-2,0 GB de VRAM.
  - Q8_0: aproximadamente 2,5-3,0 GB de VRAM.
  - f16: aproximadamente 4,0-4,5 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para f16 (GTX 1650, RTX 3050); para Q4_K_M basta con 2 GB, por lo que cabe en practicamente cualquier GPU de consumo moderna e incluso en iGPUs con memoria compartida.
- Cabe en GPU de consumo: si, en todas las cuantizaciones; las versiones Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" por el autor de la cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-en-vi (esta ficha) | 1,8B | no disponible | en, vi | Apache 2.0 | GGUF, safetensors |
| NLLB-200-distilled-600M | 600M | 512 tokens | 200 idiomas | CC-BY-NC 4.0 (no comercial) | safetensors |
| Helsinki-NLP opus-mt-en-vi | ~77M | 512 tokens | en, vi | CC-BY 4.0 | safetensors |
| M2M-100 (418M) | 418M | 1024 tokens | 100 idiomas | MIT | safetensors |

La comparativa se limita a modelos de traduccion de proposito general o especializados en el par en-vi; no se dispone de datos de rendimiento comparativo (BLEU, COMET) en la informacion proporcionada. Frente a NLLB y M2M-100, este modelo ofrece un tamano mayor (1,8B) y una licencia Apache 2.0 plenamente permisiva para uso comercial, mientras que NLLB-distilled restringe el uso comercial. Frente a opus-mt-en-vi, el modelo Hy-MT3 es sustancialmente mayor y presumiblemente de mayor calidad, aunque no hay benchmarks publicados que lo confirmen.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo de traduccion entrenado sobre corpus en-vi, puede reflejar sesgos culturales o de genero presentes en los datos de entrenamiento.
- Riesgo de alucinacion: en tareas de traduccion, el riesgo se manifiesta como omisiones, adiciones o traducciones libres; se recomienda revision humana en contextos de alta exigencia (legal, medico).
- Limitaciones de contexto o idioma: solo soporta ingles y vietnamita; no se ha documentado la longitud maxima de contexto, lo que impide garantizar el comportamiento en documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base original de Hunyuan.
- Caveats para produccion: las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad de traduccion; el autor recomienda Q4_K_S y Q4_K_M como equilibrio velocidad/calidad. No hay versiones ponderadas/imatrix disponibles en el momento de la publicacion.
- El repositorio cuantizado no incluye informacion sobre el entrenamiento original; para detalles de dataset y metodologia hay que consultar el repositorio del modelo base.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/Hy-MT3-1.8B-en-vi-GGUF
- Modelo base: https://huggingface.co/tieubaoca/Hy-MT3-1.8B-en-vi
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Hy-MT3-1.8B-en-vi-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
