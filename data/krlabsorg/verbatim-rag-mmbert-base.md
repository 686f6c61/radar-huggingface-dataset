# KRLabsOrg/verbatim-rag-mmbert-base

## Resumen

verbatim-rag-mmbert-base es un modelo de extraccion de evidencia verbatim para sistemas RAG, desarrollado por KRLabsOrg. Se trata de un clasificador de tokens binario fine-tuned a partir del encoder multilingue jhu-clsp/mmBERT-base, con 307 millones de parametros totales. Dado un par pregunta-documento, el modelo marca los fragmentos exactos del documento que responden o sustentan la respuesta, de modo que un sistema de generacion aumentada por recuperacion puede citar la fuente literalmente en lugar de parafrasearla.

El modelo es relevante porque aborda un problema practico de los sistemas RAG multilingues: la mayoria de los extractores de evidencia estan optimizados para ingles, mientras que los sistemas de produccion atienden consultas en multiples idiomas. verbatim-rag-mmbert-base cubre 19 idiomas (ingles mas 18 traducciones automaticas) con una ventana de lectura de 8.192 tokens y un unico umbral de decision (0,2), lo que simplifica su integracion en pipelines existentes.

Su principal limitacion es el tratamiento de documentos muy largos: al dividir el texto en ventanas solapadas de 8.192 tokens con stride de 512, la precision cae en documentos extensos como articulos cientificos completos. Para documentos largos en ingles, el propio autor recomienda la variante verbatim-rag-ultrabert-380m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base), clasificador de tokens binario |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens por ventana, con stride de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles mas 18 idiomas: arabe, chino, checo, neerlandes, frances, aleman, griego, hindi, hungaro, italiano, japones, coreano, polaco, portugues, ruso, espanol, sueco y thai |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base (licencia MIT) y se fine-tunea como clasificador binario de tokens sobre los tokens del documento. La entrada se codifica como par (pregunta primero, documento despues). Los tokens con probabilidad de evidencia igual o superior al umbral (0,2) forman runs; los runs de menos de 10 caracteres se descartan y los separados por 20 caracteres o menos se fusionan, devolviendo spans de caracteres.

El entrenamiento consistio en 2 epocas desde el modelo base con learning rate 2e-5, warmup del 5 % y decaimiento lineal, sobre filas de evidencia en ingles mas el conjunto completo de traducciones filtradas (hungaro, griego y polaco re-traducidos con glosario y una pasada de auto-revision). Se usaron ventanas de 8.192 tokens con stride de 512. El checkpoint y el umbral se seleccionaron por word-F1 de desarrollo (macro sobre 19 idiomas). Los datos de entrenamiento provienen de KRLabsOrg/verbatim-spans (split de entrenamiento de ACL-Verbatim).

## Capacidades

- Extraccion de spans de evidencia verbatim: devuelve los fragmentos exactos del documento que responden o sustentan la respuesta a una pregunta.
- Clasificacion de tokens binaria sobre pares pregunta-documento con umbral configurable (0,2 por defecto; umbrales menores priorizan recall sobre precision).
- Cobertura multilingue en 19 idiomas para preguntas y documentos en el mismo idioma.
- Procesamiento de documentos largos mediante ventanas solapadas de 8.192 tokens (stride 512).
- Salida en spans de caracteres (inicio, fin, texto), directamente utilizable para citas literales.
- No dispone de tool calling, generacion de texto libre, razonamiento multi-paso ni capacidades de vision o audio: es un extractor especializado de una sola tarea.

## Casos de uso

- Respuestas citadas en sistemas RAG no ingleses: enviar una pregunta y un documento en aleman, hungaro o japones y obtener los spans a citar, permitiendo que el generador final incluya referencias literales al texto fuente.
- Resaltado de evidencia multilingue en interfaces de lectura: mostrar al usuario las frases del documento que sustentan una respuesta, en el idioma original del documento.
- Verificacion de hechos: extraer los spans de evidencia de una pregunta antes de compararlos con una respuesta candidata, como paso previo a la validacion automatica.
- Documentos cortos y medianos: procesar documentos de hasta unos pocos miles de tokens en una sola ventana, donde el modelo rinde mejor (55,6 word-F1 en ingles en ACL-Verbatim).
- Auditoria de respuestas generadas: comprobar si la respuesta de un LLM esta respaldada por fragmentos verbatim del contexto recuperado, integrándose con el modelo auditor KRLabsOrg/audit-small del mismo autor.
- Pipelines de atribucion de fuentes en produccion: preprocesar los documentos recuperados antes de la generacion para inyectar citas exactas y reducir el riesgo de parafrasis infiel.
- Evaluacion de calidad de recuperacion: medir si los documentos recuperados contienen spans de evidencia reales para la pregunta, como metrica auxiliar de un sistema de busqueda.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| ACL-Verbatim ingles (100 filas, gold test), word-F1 | 55,6 (55,81 con la regla de documento largo del head-to-head) |
| Media sobre 18 traducciones automaticas, word-F1 | 47,1 (47,16 en el head-to-head) |
| Rango por idioma en traducciones | De 36,5 (griego) a 57,1 (aleman) |
| QASPER articulos completos (zero-shot) | 14,9 |
| Comparativa head-to-head ACL-Verbatim ingles | 55,81 frente a 57,17 (audit-small), 54,40 (audit-large) y 54,47 (audit-9b) |
| Comparativa media 18 traducciones | 47,16 frente a 34,43 (audit-small) y 48,91 (audit-large) |
| Referencia en tarjeta: acl-verbatim-modernbert | 53,6 word-F1 |
| Referencia en tarjeta: mejor extractor LLM (GLM-5) | 48,7 word-F1 |

Nota: las cifras de las traducciones automaticas no fueron revisadas manualmente, por lo que los resultados por idioma son indicativos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB en fp32 (307M parametros); aproximadamente 0,6 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 y RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) e incluso en CPU para cargas por lotes pequenas.
- Opciones de despliegue: transformers (libreria nativa), con el script inference.py del repositorio; compatible con endpoints de Hugging Face (tag endpoints_compatible). No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ACL-Verbatim ingles (word-F1) | Media 18 traducciones | Licencia |
|---|---|---|---|---|---|
| verbatim-rag-mmbert-base | 307M | 8.192 tokens/ventana | 55,6 | 47,1 | Apache 2.0 |
| acl-verbatim-modernbert | no disponible | no disponible | 53,6 | no disponible | no disponible |
| audit-small (KRLabsOrg) | no disponible | no disponible | 57,17 (head-to-head) | 34,43 | no disponible |
| audit-large (KRLabsOrg) | no disponible | no disponible | 54,40 (head-to-head) | 48,91 | no disponible |
| audit-9b (KRLabsOrg) | no disponible | no disponible | 54,47 (head-to-head) | no disponible | no disponible |
| GLM-5 (extractor LLM) | no disponible | no disponible | 48,7 | no disponible | no disponible |

## Limitaciones y advertencias

- Documentos largos: en articulos cientificos completos (QASPER, zero-shot) el rendimiento cae a 14,9 word-F1; para documentos largos en ingles el autor recomienda verbatim-rag-ultrabert-380m.
- Traducciones automaticas: los conjuntos de test en los 18 idiomas no fueron revisados manualmente, por lo que las cifras por idioma son indicativas y pueden no reflejar el rendimiento real en produccion.
- Rendimiento desigual por idioma: el rango va de 36,5 (griego) a 57,1 (aleman); idiomas con menor calidad de traduccion o menos recursos pueden rendir peor.
- Riesgo de alucinacion de spans: al ser un clasificador de tokens, puede marcar fragmentos irrelevantes o incompletos; el umbral de 0,2 prioriza recall y puede aumentar los falsos positivos.
- Sin generacion: no produce respuestas, solo spans; requiere un generador externo en el pipeline RAG.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base jhu-clsp/mmBERT-base tiene licencia MIT, que debe respetarse en la redistribucion.
- Procesamiento por ventanas: los documentos que exceden 8.192 tokens se dividen con stride de 512, lo que puede partir spans de evidencia en los bordes de ventana y reducir la precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRLabsOrg/verbatim-rag-mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo auditor relacionado: https://huggingface.co/KRLabsOrg/audit-small
- Dataset de entrenamiento: https://huggingface.co/datasets/KRLabsOrg/verbatim-spans
