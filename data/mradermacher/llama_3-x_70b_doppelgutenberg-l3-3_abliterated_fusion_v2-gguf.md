# mradermacher/Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion_v2-GGUF

## Resumen

Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion_v2-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base Nexesenex/Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion_v2, publicada por el usuario mradermacher el 21 de abril de 2025. El modelo original es un merge (fusion) de modelos derivados de la familia Llama 3.x de 70.000 millones de parametros, con una variante "abliterated" que elimina los mecanismos de rechazo del modelo mediante la ablacion de direcciones de activacion asociadas a la negativa a responder. La cuantizacion GGUF permite ejecutar el modelo en hardware de consumo y en entornos con memoria limitada usando llama.cpp y derivados.

El repositorio proporciona cuantizaciones estaticas en multiples precisiones (desde Q2_K hasta Q8_0), pensadas para su uso con llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF. El modelo esta etiquetado unicamente para ingles y no dispone de licencia declarada en los metadatos del Hub. La relevancia actual reside en que ofrece una alternativa de 70B ejecutable localmente con cuantizacion agresiva, aunque con las salvedades propias de un modelo fusionado y abliterado sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3.x, segun modelo base) |
| Parametros totales | 70.554.230.848 (70,55 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un merge realizado con mergekit a partir de modelos derivados de Llama 3.x de 70B, segun las etiquetas del repositorio (`mergekit`, `merge`). La variante "abliterated" implica que se han ablacionado direcciones de activacion responsables del comportamiento de rechazo, un procedimiento que modifica los pesos para reducir las negativas del modelo ante ciertas solicitudes. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO en el modelo original.

La cuantizacion la realiza mradermacher con su pipeline habitual de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han publicado cuantizaciones ponderadas ni imatrix para este modelo en el momento de la ficha. El repo ocupa 481,3 GB en total, reflejando la suma de todas las variantes cuantizadas.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Llama 3.x de 70B (no verificados con benchmarks en este repositorio).
- Comportamiento "abliterated": menor tendencia a rechazar solicitudes que el modelo original, lo que puede ser util en escenarios creativos o de investigacion sobre alineamiento.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Soporte multilingue limitado al ingles segun los metadatos.
- No se documenta soporte de tool calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Experimentacion local con modelos de 70B en equipos con 32-48 GB de VRAM o RAM: las cuantizaciones Q3_K_S (31 GB) y IQ4_XS (38,4 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU consumer de gama alta o con offloading a RAM.
- Investigacion sobre alineamiento y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin los filtros de rechazo, util para analisis de sesgos y mecanismos de negativa.
- Generacion de texto creativo en ingles sin restricciones de contenido: el modelo puede emplearse en pipelines de escritura asistida donde se requiera menor censura, con las advertencias legales y eticas correspondientes.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite medir el impacto de la precision en calidad y velocidad en un mismo modelo.
- Despliegue en entornos air-gapped: al ser GGUF, el modelo puede ejecutarse con llama.cpp sin conexion a internet, adecuado para entornos con requisitos de privacidad.
- Prototipado de asistentes conversacionales en ingles: la etiqueta `conversational` y la compatibilidad con endpoints permiten integrarlo en aplicaciones de chat mediante APIs compatibles con OpenAI.
- Fine-tuning o destilacion sobre el modelo cuantizado: las variantes Q8_0 (75,1 GB) conservan mayor fidelidad al modelo original y pueden servir como base para experimentos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~26,5 GB; Q3_K_S ~31 GB; IQ4_XS ~38,4 GB; Q4_K_M ~42,6 GB; Q5_K_M ~50,1 GB; Q6_K ~58 GB; Q8_0 ~75,1 GB (tamanos de archivo, la VRAM real depende del contexto y del motor).
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones Q6_K y Q8_0 sin offloading; RTX 4090 (24 GB) solo permite cuantizaciones muy agresivas con offloading parcial a RAM; configuraciones multi-GPU (2x RTX 3090/4090) para Q4_K_M y superiores.
- Cabe en GPU consumer: parcialmente, con offloading a RAM del sistema; no cabe integro en una RTX 4090 de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y motores compatibles con GGUF. No se recomienda vLLM para GGUF (soporte limitado).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion_v2-GGUF | 70,55 B | no disponible | no disponible | GGUF | Merge abliterated, solo ingles |
| Llama 3.3 70B Instruct (Meta) | 70 B | 128 K | Llama 3.3 Community License | safetensors, GGUF | Modelo oficial, multilingue, benchmarks publicados |
| Llama 3.1 70B Instruct (Meta) | 70 B | 128 K | Llama 3.1 Community License | safetensors, GGUF | Modelo oficial, multilingue |
| TheBloke/Llama-2-70B-GGUF | 70 B | 4 K | Llama 2 Community License | GGUF | Referencia historica de cuantizaciones GGUF |

La comparativa con el modelo oficial Llama 3.3 70B es la mas relevante: este merge abliterated no dispone de benchmarks publicados ni de licencia declarada, por lo que su uso en produccion conlleva incertidumbre frente al modelo oficial.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide confirmar si se permite uso comercial; el modelo base Llama 3.x suele estar sujeto a la Llama Community License, pero no se puede verificar aqui.
- El modelo es un merge no oficial y abliterated; no hay benchmarks publicados que validen su calidad frente al modelo original.
- La abliteracion puede degradar capacidades de razonamiento y aumentar la probabilidad de generar contenido inapropiado o inseguro.
- Soporte unicamente en ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion propio de los modelos de 70B sin datos de evaluacion especificos.
- Las cuantizaciones Q2_K y Q3_K_S tienen perdida de calidad significativa; se recomienda Q4_K_M o superior para uso practico.
- El repo ocupa 481,3 GB, lo que requiere espacio en disco considerable si se descargan todas las variantes.
- No se dispone de cuantizaciones imatrix o ponderadas para este modelo.
- No hay informacion sobre la longitud de contexto soportada; asumir la del modelo base (128 K en Llama 3.x) puede no ser correcto tras el merge y la abliteracion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion_v2-GGUF
- Modelo base: https://huggingface.co/Nexesenex/Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion_v2
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion_v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
