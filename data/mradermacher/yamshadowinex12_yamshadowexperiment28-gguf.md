# mradermacher/YamshadowInex12_YamshadowExperiment28-GGUF

## Resumen

YamshadowInex12_YamshadowExperiment28-GGUF es la version cuantizada en formato GGUF del modelo YamshadowInex12_YamshadowExperiment28, desarrollado originalmente por MaziyarPanahi y empaquetado para inferencia local por mradermacher. Se trata de un modelo de lenguaje de tipo transformer con 7.241.732.096 parametros (aproximadamente 7,2 mil millones), pensado para generacion de texto en ingles y publicado bajo licencia Apache 2.0.

El modelo base es un merge (fusion de pesos) de otros modelos, segun indican las etiquetas del repositorio, lo que sugiere que se ha construido combinando capacidades de distintos modelos preentrenados mediante tecnicas de model merging. Esta version GGUF anade la ventaja de poder ejecutarse en hardware de consumo mediante llama.cpp y herramientas compatibles, con cuantizaciones que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB).

La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo de 7B con licencia permisiva y opciones de despliegue local. No obstante, la informacion publicada es muy limitada: no hay datos de benchmarks, no se especifica la longitud de contexto y la model card del cuantizador es principalmente un indice de ficheros. El modelo cuenta con solo 8 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; el modelo base es un merge) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer de aproximadamente 7,2 mil millones de parametros. El modelo base, YamshadowInex12_YamshadowExperiment28 de MaziyarPanahi, esta etiquetado como "merge", lo que indica que sus pesos se han obtenido fusionando dos o mas modelos preentrenados, probablemente mediante tecnicas como SLERP, TIES o DARE. No se especifican los modelos de origen de la fusion, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La version aqui descrita es una conversion estatica a GGUF realizada por mradermacher, que incluye cuantizaciones de 2 a 16 bits por peso. El autor indica que no ha generado cuantizaciones ponderadas ni con imatrix para este modelo en el momento de la publicacion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto en ingles: el modelo esta disenado para tareas de generacion de lenguaje natural, aunque no se detallan capacidades especificas.
- Razonamiento y conocimiento general: al ser un merge de modelos de 7B, se espera un rendimiento propio de esa clase, pero no hay evaluaciones publicadas que lo confirmen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado local de generacion de texto: gracias a las cuantizaciones Q4_K_S y Q4_K_M (4,2 y 4,5 GB), el modelo puede ejecutarse en equipos de consumo con 8 GB de VRAM o RAM suficiente, lo que permite experimentar con generacion de texto sin depender de la nube.
- Generacion de texto en ingles para tareas creativas: el modelo puede emplearse para redaccion de borradores, resumenes o continuacion de texto en ingles, aprovechando su licencia Apache 2.0 para uso comercial sin restricciones.
- Integracion en pipelines de CI/CD para pruebas de inferencia: al estar disponible en GGUF, se puede incorporar en flujos automatizados con llama.cpp para validar respuestas de texto en entornos de integracion.
- Educacion e investigacion sobre model merging: al ser un merge cuantizado, sirve como caso de estudio para analizar como se comportan los pesos fusionados tras la cuantizacion a distintos niveles de bits.
- Despliegue en entornos con recursos limitados: las variantes Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecutar el modelo en dispositivos con poca memoria, aunque con perdida de calidad.
- Base para fine-tuning posterior: los pesos en Safetensors del modelo base permiten aplicar ajuste fino con tecnicas como LoRA, aunque la falta de documentacion sobre el entrenamiento original limita la previsibilidad del resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con Q2_K, 4,5 GB con Q4_K_M, 6 GB con Q6_K y 8 GB con Q8_0, mas el overhead del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5; para f16 se necesitan alrededor de 16 GB, lo que apunta a RTX 4080/4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB) con las cuantizaciones adecuadas.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui, LM Studio y cualquier runtime compatible con GGUF. Para los pesos Safetensors del modelo base, transformers con text-generation-inference o vLLM.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YamshadowInex12_YamshadowExperiment28-GGUF | 7,2 B | No disponible | Apache 2.0 | GGUF, Safetensors | Merge cuantizado, adopcion muy baja |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 tokens | Apache 2.0 | Safetensors, GGUF | Modelo de referencia de 7B, ampliamente evaluado |
| Llama-3.1-8B-Instruct | 8,0 B | 131.072 tokens | Llama 3.1 Community License | Safetensors, GGUF | Mayor contexto y ecosistema, licencia con restricciones |
| Qwen2.5-7B-Instruct | 7,6 B | 131.072 tokens | Apache 2.0 | Safetensors, GGUF | Multilingue y con benchmarks publicos |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible verificar la calidad del modelo frente a alternativas establecidas.
- Documentacion muy escasa: se desconoce la composicion del merge, los datos de entrenamiento y la longitud de contexto, lo que dificulta predecir su comportamiento en produccion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de 7B sin evaluacion publica, puede generar contenido factualmente incorrecto con facilidad.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden identificar sesgos especificos.
- Limitacion idiomatica: el modelo esta etiquetado unicamente para ingles, por lo que su rendimiento en castellano u otros idiomas es incierto.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el usuario debe asumir la responsabilidad sobre el comportamiento del modelo.
- Adopcion practicamente nula (8 descargas, 0 likes): no hay comunidad ni soporte que valide su uso en entornos reales.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia del texto generado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/YamshadowInex12_YamshadowExperiment28-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/YamshadowInex12_YamshadowExperiment28
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#YamshadowInex12_YamshadowExperiment28-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
