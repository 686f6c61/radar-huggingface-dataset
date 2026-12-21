# mradermacher/Yamshadowexperiment28M70.89-0.49-0.98-0.33-0.12-0.61-7B-GGUF

## Resumen

Yamshadowexperiment28M70.89-0.49-0.98-0.33-0.12-0.61-7B-GGUF es una version cuantizada en formato GGUF del modelo base aaron-di/Yamshadowexperiment28M70.89-0.49-0.98-0.33-0.12-0.61-7B, un merge de modelos de 7B de parametros creado con mergekit/lazymergekit y la herramienta automerger. La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos populares para su uso en llama.cpp y entornos de inferencia local.

El modelo base es un experimento de fusion de pesos (merge) con aproximadamente 7.241.732.096 parametros, orientado a tareas de generacion de texto en ingles. Su relevancia practica radica en que la version GGUF permite ejecutar el modelo en hardware de consumo mediante cuantizaciones que van desde 2.8 GB (Q2_K) hasta 14.6 GB (f16), facilitando el despliegue local sin necesidad de GPUs de datacenter.

No se dispone de informacion detallada sobre la arquitectura interna, el proceso de entrenamiento ni los datos utilizados en el merge original, ya que la model card se limita a indicar los metadatos del merge y las cuantizaciones disponibles. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer de 7B, inferido por el tamano) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es el resultado de un merge de pesos realizado con mergekit y lazymergekit, etiquetado con el tag automerger. Los nombres numericos del identificador (28M70.89-0.49-0.98-0.33-0.12-0.61) sugieren una configuracion de fusion con pesos especificos por capa o por modelo, pero no se proporciona documentacion sobre los modelos fuente, la estrategia de merge (SLERP, TIES, DARE, etc.) ni los hiperparametros empleados.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card se limita a describir las cuantizaciones GGUF generadas por mradermacher, sin detallar el proceso de creacion del modelo base.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y conversacion general, inferido por el tipo de modelo, aunque no hay evaluaciones publicadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documenta modo thinking, vision, audio ni capacidades especiales.
- Capacidad de ejecucion local mediante llama.cpp y otros motores compatibles con GGUF.

## Casos de uso

- Inferencia local en equipos de consumo: el modelo puede ejecutarse con cuantizaciones Q4_K_M (4.5 GB) o Q5_K_M (5.2 GB) en GPUs con 6-8 GB de VRAM, lo que permite prototipado y experimentacion sin infraestructura en la nube.
- Experimentacion con merges de modelos: util para investigadores que quieran reproducir o comparar el efecto de la fusion de pesos frente a los modelos originales, usando las cuantizaciones como referencia ligera.
- Generacion de texto en ingles en entornos con recursos limitados: escenarios como generacion de borradores, resumenes o completado de texto donde no se requiere un modelo de gran escala.
- Integracion en pipelines con llama.cpp: al estar en formato GGUF, puede integrarse en aplicaciones basadas en llama.cpp, Ollama o servidores compatibles para tareas de generacion offline.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la compresion en calidad y velocidad en un mismo modelo.
- Docencia y formacion: como ejemplo practico de merge de modelos y cuantizacion GGUF en cursos sobre IA open source, dado que el flujo mergekit + GGUF es reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 3-4 GB para Q2_K/Q3_K_S, 4-5 GB para Q4_K_S/Q4_K_M, 5-6 GB para Q5_K_M, 6-7 GB para Q6_K, 8-9 GB para Q8_0 y 15-16 GB para f16 (estimacion basada en el tamano de archivo mas overhead de contexto).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 2070); para Q8_0 se recomienda 10-12 GB (RTX 3080, RTX 4070); para f16 se requiere 16 GB o mas (RTX 4080, RTX 4090, A100).
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 6 GB o mas usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), servidores compatibles con GGUF; no se documenta soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yamshadowexperiment28M70.89-0.49-0.98-0.33-0.12-0.61-7B-GGUF | 7.24B | no disponible | Apache 2.0 | GGUF | Merge experimental, solo ingles |
| Mistral-7B-Instruct (referencia) | 7.24B | 8K-32K segun version | Apache 2.0 | safetensors/GGUF | Modelo base ampliamente evaluado |
| Llama-3-8B (referencia) | 8.03B | 8K | Llama 3 license | safetensors/GGUF | Mayor tamano, licencia restrictiva |

La comparativa se ofrece como referencia de categoria (modelos de ~7-8B en GGUF); no hay datos de rendimiento del modelo Yamshadow para comparar objetivamente. No disponible informacion sobre modelos equivalentes del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un merge experimental sin documentacion, no se han auditado sesgos.
- Riesgo de alucinacion: no evaluado; los modelos de 7B sin ajuste documentado tienden a alucinar en tareas factuales.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los modelos fusionados podrian tener licencias adicionales no documentadas en esta ficha; conviene verificar el modelo base antes de produccion.
- Caveats para produccion: es un experimento de merge sin benchmarks ni evaluaciones publicadas; no se recomienda su uso en produccion sin validacion propia. No hay cuantizaciones ponderadas/imatrix disponibles segun la model card, lo que puede afectar la calidad en cuantizaciones bajas. El repositorio ocupa 63.9 GB por incluir todas las variantes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Yamshadowexperiment28M70.89-0.49-0.98-0.33-0.12-0.61-7B-GGUF
- Modelo base: https://huggingface.co/aaron-di/Yamshadowexperiment28M70.89-0.49-0.98-0.33-0.12-0.61-7B
- Pagina de descargas del autor: https://hf.tst.eu/model#Yamshadowexperiment28M70.89-0.49-0.98-0.33-0.12-0.61-7B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
- Perfil del autor del modelo base: https://huggingface.co/aaron-di
