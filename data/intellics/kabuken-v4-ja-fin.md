# intellics/kabuken-v4-ja-fin

## Resumen

kabuken-v4-ja-fin es un modelo de extraccion de caracteristicas (feature-extraction) publicado por el usuario intellics en Hugging Face, especializado en dominio financiero japones. Su nombre y sus etiquetas (japanese, finance, edinet, xbrl, retrieval) indican que esta orientado a la representacion vectorial de textos financieros procedentes del sistema EDINET y de documentos XBRL del mercado bursatil nipon, con aplicaciones directas en recuperacion de informacion (retrieval) y sistemas RAG.

El modelo se distribuye en formato ONNX con un repositorio de 0,3 GB, lo que sugiere una arquitectura de encoder compacta (del orden de cientos de millones de parametros), aunque no se ha publicado el detalle exacto de su configuracion. Soporta japones e ingles y se ofrece bajo una licencia propia denominada kabuken-model-license-v1, con acceso restringido mediante gating en Hugging Face.

Es relevante en el contexto actual porque la recuperacion semantica sobre informes financieros japoneses —presentaciones de resultados, informes anuales, filings EDINET y datos XBRL— requiere modelos ajustados al vocabulario y la estructura de esos documentos, un nicho poco cubierto por los modelos de embeddings generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo encoder para feature-extraction, segun pipeline declarado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | kabuken-model-license-v1 |
| Formato de pesos | ONNX |

Datos adicionales del repositorio: tamano de 0,3 GB, pipeline `feature-extraction`, acceso restringido (gated), creado el 2026-12-26 y actualizado el mismo dia.

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna mas alla de la indicada por el pipeline declarado (`feature-extraction`), que corresponde a modelos basados en encoders que generan representaciones vectoriales del texto de entrada. Tampoco se ha publicado informacion sobre el corpus de entrenamiento, el numero de tokens empleados, el proceso de alineacion (por ejemplo, pares de consulta-documento para retrieval) ni si se aplicaron tecnicas de destilacion o fine-tuning supervisado. La unica pista tecnica sobre los datos es el conjunto de etiquetas de dominio (EDINET, XBRL, finance), que sugiere que el ajuste se ha realizado sobre documentacion financiera regulatoria japonesa.

La presencia de un unico artefacto ONNX y el tamano del repositorio sugieren una orientacion a despliegue en entornos de inferencia ligeros, pero los detalles de la grafica, el tipo de atencion o la dimension de los embeddings no estan disponibles.

## Capacidades

- Generacion de embeddings de texto para tareas de retrieval y busqueda semantica.
- Feature-extraction segun el pipeline declarado en Hugging Face.
- Representacion de documentos financieros japoneses del dominio EDINET y XBRL.
- Soporte bilingue japones-ingles declarado en las etiquetas.
- No se declara soporte de generacion de texto, tool calling, agentes, vision ni audio.
- No se declara modo de razonamiento ni etiquetas think.

## Casos de uso

- Busqueda semantica sobre archive de filings EDINET: indexar informes regulatorios y recuperar fragmentos relevantes para una consulta en japones, aprovechando el ajuste al dominio financiero.
- Sistemas RAG para analisis de resultados corporativos: generar embeddings de secciones de documentos XBRL y servir contexto a un LLM de generacion para responder preguntas sobre metricas de empresas japonesas.
- Clustering y deduplicacion de documentos financieros: agrupar informes similares por representacion vectorial en pipelines de gestion documental.
- Monitoring de cambios en filings: comparar embeddings de ediciones consecutivas de un informe para detectar modificaciones relevantes y alertar a equipos de analisis.
- Clasificacion y enrutamiento de documentos: usar las representaciones como entrada de clasificadores ligeros que dirijan cada documento al equipo o proceso correspondiente.
- Recuperacion en buscadores internos bilingues: combinar el soporte ja/en para atender consultas en ingles sobre corpus principalmente japones.
- Deploy en entornos ligeros con ONNX: integrar el modelo en servicios de inferencia de baja huella (CPU o GPU pequenas) sin dependencias de frameworks de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con un repo ONNX de 0,3 GB, la huella es previsiblemente pequena y cabe en CPU, pero el dato no esta confirmado en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con consumer GPU: presumiblemente amplia dado el tamano del artefacto, aunque no confirmado.
- Opciones de despliegue: formato ONNX, utilizable con ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables o no declaradas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de extraccion de caracteristicas financieras en japones con caracteristicas verificables.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia propria kabuken-model-license-v1: las condiciones de uso comercial no estan detalladas en la informacion disponible y deben revisarse antes de un despliegue en produccion.
- No hay informacion publicada sobre dimension de embeddings, longitud maxima de entrada ni normalizacion recomendada, lo que dificulta reproducir un pipeline de retrieval sin probar.
- El dominio esta acotado a documentacion financiera japonesa; el rendimiento fuera de ese ambito (texto general, otros idiomas) no esta documentado.
- Riesgo de sesgo y alucinacion propio de un encoder: no genera texto, pero las representaciones pueden amplificar sesgos presentes en los datos EDINET/XBRL de entrenamiento.
- Sin benchmarks publicos: no se puede comparar su calidad frente a alternativas generalistas de embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/intellics/kabuken-v4-ja-fin
