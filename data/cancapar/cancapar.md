# Cancapar/cancapar

## Resumen

Çapar es una conversión a OpenVINO en precisión int8 del modelo de embeddings `BILGEM-AI/Bilge-embedding-1B`, desarrollado por TÜBİTAK BİLGEM y adaptado por el abogado Bayram Can Çapar para su sistema de búsqueda jurídica `hukuk-mcp` sobre derecho turco. Se trata de un modelo de similitud de frases (pipeline `sentence-similarity`) que se utiliza para ordenar sentencias y resoluciones judiciales candidatas a partir de la descripción de un caso, no para generar texto ni para dar asesoramiento legal.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, no es una publicación oficial de TÜBİTAK y su propio autor declara que solo se ha probado para ordenar resoluciones candidatas en búsqueda jurídica. En una evaluación de 48 casos, la resolución buscada entró en el top 10 en 29 ocasiones con este modelo, frente a 26 con el modelo pequeño de referencia.

El interés técnico está en que muestra un flujo de cuantización de un modelo de embeddings de 1B parámetros a int8 para inferencia en CPU con OpenVINO, con verificación de hashes de los ficheros convertidos (`donusum.json`), pensado para ejecutarse en un portátil con gráfica integrada Intel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (derivada de `BILGEM-AI/Bilge-embedding-1B`); detalles internos no disponibles |
| Parametros totales | 1B (según el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ficheros `int8.xml` e `int8.bin`) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | `bilge-community-1.0` (TÜBİTAK Bilge Community License) |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); tokenizer en `tokenizer.json` sin cambios respecto al original |

Datos adicionales del repositorio: tamaño de 1.3 GB, librería `openvino`, pipeline `sentence-similarity`, commit de origen `fe80faa4a8fbf0844916e9e6933da7984f9ec229`.

## Arquitectura y entrenamiento

El modelo es una conversión, no un reentrenamiento: los pesos PyTorch de `BILGEM-AI/Bilge-embedding-1B` se transformaron a formato OpenVINO y se redujeron a entero de 8 bits, manteniendo el `tokenizer.json` original. La herramienta de conversión es `tools/bilge_cevir.py`, publicada en el repositorio de GitHub del autor, y las sumas de verificación de los ficheros resultantes se guardan en `donusum.json`, que el programa comprueba al arrancar.

No se dispone de información sobre la arquitectura interna exacta del modelo base (número de capas, dimensiones de atención, si emplea atención lineal o decodificación especulativa), ni sobre el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Tampoco se documenta el procedimiento de cuantización (por ejemplo, calibración con un conjunto de datos representativo) más allá de la indicación de que se trata de una reducción a int8.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (retrieval) en turco.
- Ordenación (reranking) de documentos candidatos, en concreto resoluciones judiciales turcas.
- Búsqueda semántica sobre textos legales descritos en lenguaje natural, sin necesidad de citar términos exactos.
- Integración con flujos de tool calling a nivel de sistema: el modelo se invoca desde el servidor MCP `hukuk-mcp` conectado a Claude Desktop o Claude Code, no mediante function calling propio del modelo.
- Capacidades multilingües: no disponibles; el único idioma declarado es el turco.
- No tiene modo de razonamiento (etiquetas think), visión, audio ni generación de texto libre.

## Casos de uso

- Búsqueda de jurisprudencia por descripción de caso: el usuario describe un conflicto (por ejemplo, filtraciones de agua entre pisos) y el modelo embebe la consulta para recuperar y ordenar resoluciones del Tribunal de Casación turco (Yargıtay) semánticamente cercanas, sin necesidad de conocer los términos jurídicos exactos.
- Asistencia a abogados en fase de documentación: dado un supuesto de hecho, obtener un top 10 de sentencias candidatas que después el profesional revisa y verifica manualmente, tal como propone la guía de uso del autor.
- Integración como herramienta MCP en Claude Desktop: el archivo `hukuk-mcp.mcpb` se instala como extensión y el modelo se descarga automáticamente si el equipo tiene gráfica Intel; el asistente invoca la búsqueda durante una conversación multi-turno.
- Automatización del flujo de trabajo en Claude Code: instalación en una línea para entornos de desarrollo que necesiten consultar el archivo de resoluciones desde la línea de comandos.
- Indexación de un archivo documental propio: generar embeddings int8 con OpenVINO y almacenarlos en un índice vectorial para búsqueda interna de un despacho sobre un corpus jurídico turco acotado.
- Despliegue en equipos sin GPU dedicada: la versión int8 en OpenVINO permite ejecutar el modelo en CPU o en gráficas integradas Intel, lo que encaja en estaciones de trabajo de despachos o portátiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSMM8K, MTEB, etc.) en la información disponible. El único dato cuantitativo aportado por el autor es una evaluación interna:

| Metrica | Modelo pequeno de referencia | Este modelo (int8) |
|---|---|---|
| Resolucion buscada en el top 10 (48 casos) | 26 | 29 |

Este resultado corresponde a una tarea de recuperación de resoluciones judiciales turcas descrita parcialmente ("48 olaylık ölçüm"), sin especificar el conjunto de evaluación ni el modelo pequeño comparado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño del repositorio (1.3 GB) y el modelo base de 1B parámetros en int8, el uso de memoria esperable se sitúa en el orden de 1 a 2 GB, pero no hay cifra oficial.
- GPU recomendadas: no se indican GPU discretas; el autor menciona explícitamente gráficas integradas Intel como destino de ejecución.
- GPU de consumo: el despliegue está orientado a CPU/GPU integrada Intel mediante OpenVINO; no se documenta compatibilidad con CUDA ni con GPUs de consumo NVIDIA.
- Opciones de despliegue: OpenVINO (librería declarada en la model card) y, a nivel de aplicación, el servidor MCP `hukuk-mcp` con instalación mediante el paquete `hukuk-mcp.mcpb`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cancapar/cancapar (este) | 1B (int8, OpenVINO) | No disponible | Turco | `bilge-community-1.0` | HF, 0 descargas |
| BILGEM-AI/Bilge-embedding-1B | 1B | No disponible | Turco | No disponible en esta ficha (ver ficha del modelo base) | HF |
| Modelo pequeno de referencia del autor | No disponible | No disponible | Turco | No disponible | No disponible |

No se dispone de datos para comparar con otros modelos de embeddings jurídicos en turco (por ejemplo, variantes multilingües tipo E5 o BGE) más allá de lo indicado: este modelo es una versión cuantizada del original y la única ventaja documentada frente al modelo pequeño de referencia es 29 frente a 26 aciertos en el top 10 sobre 48 casos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo.
- Riesgo de alucinación: el modelo no genera texto, por lo que no produce alucinaciones en sentido estricto, pero sí puede ordenar como relevantes resoluciones que no lo sean; el propio autor indica que no da asesoramiento jurídico y que las referencias deben verificarse.
- Limitación de uso explícita: solo se ha probado para ordenar resoluciones candidatas en búsqueda jurídica turca; usarlo fuera de ese dominio no está validado.
- Idioma: únicamente turco.
- Licencia: `bilge-community-1.0` de TÜBİTAK, con ficheros `LICENSE`, `NOTICE` y `TRADEMARK.md`; implica condiciones de uso y marca que hay que revisar antes de emplearlo comercialmente. El código `hukuk-mcp` tiene licencia MIT y su titularidad es de Bayram Can Çapar; los pesos originales son de TÜBİTAK.
- Aviso de no afiliación: el autor declara expresamente que no es una publicación oficial de TÜBİTAK y que la institución no ha preparado, supervisado ni aprobado esta conversión.
- Fecha de publicación reciente en el repositorio (25 de diciembre de 2026) y ausencia total de descargas e interacciones: no hay validación externa.
- No hay datos de contexto máximo, por lo que documentos largos pueden requerir truncado a una longitud desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cancapar/cancapar
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Repositorio hukuk-mcp: https://github.com/bcancapar-spec/cancapar
- Lanzamiento del paquete MCP: https://github.com/bcancapar-spec/cancapar/releases/latest/download/hukuk-mcp.mcpb
- Script de conversión: https://github.com/bcancapar-spec/cancapar/blob/main/tools/bilge_cevir.py
- Licencia Bilge: https://bilge.gov.tr/license
- Claude Desktop: https://claude.com/download
