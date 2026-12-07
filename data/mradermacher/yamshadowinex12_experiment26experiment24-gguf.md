# mradermacher/YamshadowInex12_Experiment26Experiment24-GGUF

## Resumen

YamshadowInex12_Experiment26Experiment24-GGUF es la version cuantizada en formato GGUF del modelo de fusion YamshadowInex12_Experiment26Experiment24, publicado por MaziyarPanahi y convertido por mradermacher. Se trata de un merge de modelos de 7.241.732.096 parametros (aproximadamente 7,2 mil millones) orientado a generacion de texto, con licencia Apache 2.0 y entrenado exclusivamente en ingles. El repositorio original esta alojado en Hugging Face bajo la libreria transformers, y esta variante ofrece los pesos listos para su uso con llama.cpp y ecosistemas compatibles con GGUF.

El nombre del modelo sugiere una fusion de experimentos previos (Inex12, Experiment26, Experiment24), una practica habitual en la comunidad de merges donde se combinan pesos de modelos ya entrenados para obtener capacidades hibridas sin reentrenamiento desde cero. La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B en hardware de consumo gracias a las cuantizaciones disponibles, que van desde 2,8 GB en Q2_K hasta 14,6 GB en f16.

No se dispone de informacion detallada sobre el proceso de entrenamiento, la composicion del dataset ni los hiperparametros del merge original. La model card se limita a indicar que se trata de cuantizaciones estaticas del modelo base de MaziyarPanahi, sin documentar arquitectura interna, contexto maximo ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de merge de modelos; detalles no disponibles) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,2B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el numero de parametros (7,2B) y la nomenclatura del repositorio, se trata presumiblemente de un transformer decoder-only de escala 7B, pero no se confirma en la documentacion. El modelo es un merge: combina pesos de modelos preexistentes (Inex12, Experiment26 y Experiment24, segun el nombre) sin un ciclo de entrenamiento documentado desde cero. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT.

La variante aqui descrita es una conversion a GGUF realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han generado cuantizaciones ponderadas ni imatrix para este modelo, segun indica el autor. La model card no documenta innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado unicamente para el idioma ingles, sin soporte multilingue documentado.
- Razonamiento y conversacion: al ser un merge de modelos de instruccion, se espera capacidad de dialogo multi-turno, aunque no se documenta formalmente.
- Generacion de codigo: no confirmada en la documentacion; depende de los modelos fusionados, que no se detallan.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; solo ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Compatibilidad con text-generation-inference: etiquetado en el repositorio, lo que sugiere uso con TGI.

## Casos de uso

- Prototipado local de chatbots en ingles: con la cuantizacion Q4_K_M (4,5 GB) el modelo cabe en GPUs de consumo de 8 GB, permitiendo desplegar un asistente conversacional basico sin infraestructura en la nube.
- Experimentacion con merges de modelos: investigadores que estudien el efecto de fusionar pesos pueden usar esta variante GGUF para comparar el comportamiento del merge frente a los modelos originales con herramientas como llama.cpp.
- Generacion de texto creativo en ingles: el modelo puede emplearse para redaccion asistida, lluvia de ideas o generacion de borradores, siempre con revision humana dada la ausencia de benchmarks.
- Educacion e investigacion sobre cuantizacion: el repositorio ofrece 12 variantes de cuantizacion, lo que permite estudiar el impacto de la precision en la calidad de salida con un mismo modelo base.
- Despliegue en entornos con recursos limitados: la variante Q2_K (2,8 GB) permite ejecucion en CPU o GPUs integradas, util para demos y pruebas de concepto.
- Evaluacion comparativa de tecnicas de merge: al ser un merge con nombre experimental, sirve como caso de estudio en articulos o notebooks que analicen la calidad de fusiones comunitarias frente a modelos entrenados de forma convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - Q2_K: aproximadamente 2,8 GB de pesos; unos 3,5-4 GB de VRAM con overhead de contexto.
  - Q4_K_M: aproximadamente 4,5 GB de pesos; unos 5,5-6 GB de VRAM.
  - Q8_0: aproximadamente 7,8 GB de pesos; unos 9-10 GB de VRAM.
  - f16: aproximadamente 14,6 GB de pesos; unos 16-18 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para las variantes de mayor precision.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4; las variantes Q8_0 y f16 requieren GPUs de 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama (tras importar el GGUF), text-generation-inference (etiquetado en el repo), y servidores compatibles con GGUF como llama-cpp-python o LM Studio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YamshadowInex12_Experiment26Experiment24-GGUF | 7,2B | no disponible | Apache 2.0 | GGUF | Merge experimental, solo ingles, sin benchmarks |
| Mistral-7B-Instruct (referencia) | 7,2B | 32k (v0.2) | Apache 2.0 | Safetensors, GGUF | Modelo base ampliamente evaluado y documentado |
| Llama 3.1 8B Instruct (referencia) | 8B | 128k | Llama 3.1 Community | Safetensors, GGUF | Mayores contexto y documentacion, licencia mas restrictiva |
| Qwen2.5 7B Instruct (referencia) | 7,6B | 128k | Apache 2.0 | Safetensors, GGUF | Multilingue y con benchmarks publicados |

La comparativa se ofrece como referencia de categoria (modelos 7B-8B de proposito general); no se dispone de datos de rendimiento del modelo Yamshadow que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones humanas, por lo que su calidad real es desconocida.
- Solo ingles: no se documenta soporte para castellano ni otros idiomas; su uso en produccion multilingue no esta respaldado.
- Modelo de merge experimental: la fusion de pesos puede producir comportamientos impredecibles, degradacion en tareas especificas o incoherencias no presentes en los modelos originales.
- Riesgo de alucinacion: sin evaluacion publicada, no puede descartarse un riesgo elevado de generar informacion falsa, especialmente en tareas factuales.
- Documentacion minima: la model card no detalla contexto maximo, datos de entrenamiento ni limitaciones conocidas, lo que dificulta evaluar su idoneidad para produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar que los modelos fusionados no impongan restricciones adicionales.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S): pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.
- Sin cuantizaciones imatrix: el autor no ha generado variantes ponderadas, que suelen ofrecer mejor calidad por tamano.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/YamshadowInex12_Experiment26Experiment24-GGUF
- Modelo base (Safetensors): https://huggingface.co/MaziyarPanahi/YamshadowInex12_Experiment26Experiment24
- Pagina de descargas del autor: https://hf.tst.eu/model#YamshadowInex12_Experiment26Experiment24-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
