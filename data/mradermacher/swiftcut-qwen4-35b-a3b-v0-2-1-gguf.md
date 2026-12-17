# mradermacher/SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF

## Resumen

SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF es la version cuantizada en formato GGUF del modelo SwiftCut-Qwen4-35B-A3B-v0.2.1, publicado por el usuario mradermacher a partir del modelo base cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1. Se trata de un modelo de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token (segun la nomenclatura A3B), orientado a investigacion en edicion de pesos (weight editing) sobre la familia Qwen4.

El modelo base se distribuye bajo licencia Apache 2.0 y esta etiquetado como conversacional y compatible con endpoints. El repositorio GGUF ocupa 62,3 GB e incluye cuantizaciones estaticas en varios niveles de precision, ademas de suplementos multimodales mmproj, lo que sugiere soporte de entrada visual en el modelo original.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B en hardware de consumo mediante cuantizacion GGUF (por ejemplo, la variante Q4_K_S de 35,3 GB), algo inviable con los pesos completos en precision nativa. La ficha se centra en la version cuantizada, ya que no se dispone de informacion detallada del modelo base mas alla de los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), segun etiquetas del repositorio |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del nombre: 35B |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 (segun metadatos de la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es de tipo mixture-of-experts, con 35.000 millones de parametros en la nomenclatura del nombre y 3.000 millones activos por token. Los metadatos del Hub registran 56.376.690.560 parametros de pesos completos, cifra que no coincide con los 35B del nombre; no se dispone de explicacion oficial de esta discrepancia. El modelo esta etiquetado con las categorias qwen4, weight-editing, research y mixture-of-experts, lo que sugiere que se trata de un modelo derivado de la familia Qwen4 con tecnicas de edicion de pesos orientadas a investigacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. La presencia de ficheros mmproj (suplementos multimodales en Q8_0 y f16) indica que el modelo base incorpora capacidad de entrada multimodal, aunque no se detalla el tipo de modalidad.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en los metadatos).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidad multimodal: los ficheros mmproj indican soporte de entrada visual, aunque no se detalla.
- Compatibilidad con endpoints: el repositorio esta marcado como endpoints_compatible.
- Modo de razonamiento (thinking mode): no disponible.

## Casos de uso

- Investigacion en edicion de pesos: el modelo esta etiquetado como research y weight-editing, por lo que su uso principal es el estudio de tecnicas de modificacion de pesos en modelos MoE de la familia Qwen4, comparando el comportamiento antes y despues de la edicion.
- Experimentacion academica con modelos MoE cuantizados: la disponibilidad de cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 permite estudiar el impacto de la cuantizacion en la calidad de salida de un MoE de 35B en entornos con recursos limitados.
- Despliegue en hardware de consumo: la variante Q4_K_S (35,3 GB) permite ejecutar el modelo en GPUs con 48 GB de VRAM o en configuraciones multi-GPU de consumo, algo imposible con los pesos completos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece multiples niveles (Q2_K a Q8_0, IQ4_XS) para medir la degradacion de perplejidad y calidad entre cuantizaciones, util para decidir el compromiso tamano/calidad en produccion.
- Prototipado de asistentes conversacionales en ingles: al estar marcado como conversational y compatible con endpoints, puede integrarse en pruebas de concepto de chat en ingles con infraestructura de inferencia GGUF (llama.cpp, Ollama).
- Analisis multimodal experimental: los suplementos mmproj permiten probar entrada de imagenes en pipelines de investigacion, siempre que el runtime GGUF soporte la modalidad correspondiente.
- Benchmarking de inferencia MoE: con 3B parametros activos, el modelo es adecuado para medir throughput y latencia de arquitecturas MoE en distintas configuraciones de cuantizacion y hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 25,7 GB para Q2_K; 35,3 GB para Q4_K_S; el resto de variantes (Q3, Q5, Q6, Q8_0, f16) no tienen tamano desglosado en la informacion, aunque el repositorio completo ocupa 62,3 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de las cuantizaciones, Q4_K_S (35,3 GB) requiere GPUs con al menos 48 GB de VRAM (A6000, A100 40/80 GB, H100) o configuraciones multi-GPU de consumo; Q2_K (25,7 GB) podria caber en GPUs de 32 GB.
- Cabe en GPU de consumo: Q2_K (25,7 GB) y Q4_K_S (35,3 GB) exceden la VRAM de una RTX 4090 (24 GB) en su totalidad, por lo que requeririan descarga parcial a RAM o configuraciones multi-GPU. No se confirma compatibilidad con GPUs de consumo individuales.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF); el repositorio esta marcado como endpoints_compatible, lo que sugiere compatibilidad con plataformas de inferencia gestionada. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de MoE de ~35B con ~3B activos, pero no se han facilitado datos de rendimiento ni de otros modelos de la misma familia para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF | 56,4B totales / 3B activos (metadatos) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones; al ser un modelo de investigacion con edicion de pesos, el riesgo de comportamiento impredecible es relevante.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo esta etiquetado como research y su calidad en produccion no esta validada.
- Caveats para produccion: se trata de una cuantizacion estatica de un modelo base de investigacion con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validacion en produccion. La discrepancia entre los 35B del nombre y los 56,4B de los metadatos del Hub debe verificarse antes de dimensionar hardware. Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad de forma notable segun las referencias graficas incluidas en la model card. Los ficheros mmproj indican multimodalidad, pero no se detalla que runtime la soporta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF
- Modelo base: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1
- Pagina de descargas del autor: https://hf.tst.eu/model#SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
