# Cancapar/cancapar

## Resumen

Cancapar/cancapar es un repositorio que contiene una versión cuantizada a int8 y convertida a OpenVINO del modelo de embeddings `BILGEM-AI/Bilge-embedding-1B`, desarrollado originalmente por TÜBİTAK BİLGEM. Está pensado para un sistema de búsqueda jurídica en turco (hukuk-mcp), creado por el abogado Bayram Can Çapar, que permite localizar sentencias y normativa relevantes a partir de descripciones de casos en lenguaje natural.

El modelo es un encoder de embeddings de 1.000 millones de parámetros orientado a similitud semántica de frases en turco, con especial foco en el dominio legal. La conversión no implica reentrenamiento: los pesos de PyTorch se han transformado a formato OpenVINO y cuantizado a 8 bits enteros (`int8.xml`/`int8.bin`), manteniendo el `tokenizer.json` original sin cambios.

La relevancia de esta publicación es doble: por un lado, ofrece un pipeline de embeddings jurídicos en turco listo para desplegar en equipos con GPU Intel integrada mediante OpenVINO; por otro, documenta de forma transparente los límites de rendimiento (48 casos evaluados, recuperando la sentencia buscada en el top-10 en 29 casos frente a 26 de un modelo alternativo). El repositorio incluye además un segundo modelo (`e5-hukuk`) bajo licencia MIT, basado en `intfloat/multilingual-e5-small` y entrenado específicamente para derecho turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings de frases, derivado de BILGEM-AI/Bilge-embedding-1B) |
| Parametros totales | 1B (según el nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (OpenVINO) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (otros términos; véase LICENSE/NOTICE/TRADEMARK.md) |
| Formato de pesos | OpenVINO IR (`int8.xml`, `int8.bin`); tokenizer en `tokenizer.json` |
| Pipeline | sentence-similarity |
| Librería | openvino |
| Base model | BILGEM-AI/Bilge-embedding-1B |
| Relación con base model | Cuantizado (no reentrenado) |
| Tamaño del repositorio | 1.8 GB |
| Modelo base (referencia) | Commit fe80faa4a8fbf0844916e9e6933da7984f9ec229 |

## Arquitectura y entrenamiento

El modelo es un encoder tipo transformer entrenado para generar embeddings de frases con los que calcular similitud semántica; se emplea para recuperar y ordenar documentos jurídicos por relevancia respecto a una consulta en lenguaje natural. El repositorio no entrena el modelo: parte de los pesos originales de `BILGEM-AI/Bilge-embedding-1B` (commit `fe80faa4`) y los convierte a OpenVINO con cuantización int8 mediante la herramienta `tools/bilge_cevir.py`. El tokenizador no se ha modificado.

No hay información disponible sobre el volumen de tokens de entrenamiento, la composición del corpus, ni sobre posibles etapas de ajuste (RLHF, DPO u otras). Tampoco se documentan innovaciones técnicas propias del repo: la aportación se limita a la conversión de formato, la cuantización y el empaquetado para uso local en equipos con GPU Intel mediante OpenVINO. Los resúmenes de ficheros se verifican en tiempo de ejecución con `donusum.json`.

El repositorio incluye además un segundo modelo, `e5-hukuk`, entrenado específicamente para derecho turco sobre `intfloat/multilingual-e5-small` y distribuido con licencia MIT. Su documentación detalla el entrenamiento y las mediciones y es independiente de la parte derivada de BİLGE.

## Capacidades

- Generación de embeddings de texto en turco para similitud semántica de frases.
- Búsqueda y recuperación de documentos jurídicos (sentencias, normativa) por relevancia semántica.
- Ordenación de candidatos recuperados dentro de un pipeline de RAG jurídico.
- Integración con el sistema hukuk-mcp, que se conecta a asistentes como Claude Code, ChatGPT/Codex o Gemini CLI mediante MCP.
- Ejecución en CPU/GPU Intel con OpenVINO, sin necesidad de GPUs de centro de datos.
- Soporte de un modelo auxiliar `e5-hukuk` multilingüe (derivado de multilingual-e5-small) para el mismo dominio legal.
- No soporta (según la model card): generación de texto, razonamiento, código, matemáticas, visión, tool calling propio ni capacidades de agente. No es un modelo de chat.

## Casos de uso

- Recuperación de sentencias en un asistente jurídico: dado un relato de caso descrito en lenguaje natural, el sistema genera el embedding de la consulta y ordena sentencias candidatas; el modelo se ha probado precisamente para colocar la sentencia buscada entre las 10 primeras.
- Búsqueda semántica sobre un archivo de decisiones judiciales: el modelo embebe cada documento y las consultas, y un índice vectorial sirve resultados ordenados.
- RAG jurídico para despachos y abogados: los fragmentos recuperados se pasan a un LLM generador para responder con citas verificables.
- Despliegue en equipos de abogados sin GPU de gama alta: la versión int8 en OpenVINO está diseñada para ejecutarse en portátiles con gráfica Intel integrada.
- Integración con asistentes conversacionales vía MCP: el sistema `hukuk-mcp` se instala como extensión en Claude Desktop y permite consultar el archivo de sentencias desde la conversación.
- Búsqueda de normativa y expedientes internos: el modelo sirve para ordenar cualquier corpus documental en turco donde la coincidencia léxica exacta sea insuficiente.
- Clasificación de similitud entre documentos legales: comparación de reclamaciones, contratos o escritos para detectar duplicados o precedentes análogos.

## Benchmarks y rendimiento

La model card reporta una única medición interna sobre 48 casos de consulta jurídica:

| Modelo | Casos evaluados | Sentencia objetivo en top-10 |
|---|---|---|
| Cancapar (este modelo, int8 OpenVINO) | 48 | 29 |
| Modelo pequeño `e5-hukuk` | 48 | 26 |

No se han publicado otros resultados de benchmarks (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1.8 GB y los pesos int8 representan aproximadamente la mitad de los 1B parámetros (en torno a 1 GB en disco para `int8.bin`), más los requisitos de runtime de OpenVINO.
- GPU recomendadas: el autor indica que el modelo BİLGE se descarga automáticamente en equipos con gráfica Intel integrada; no se especifican modelos concretos.
- No se documenta compatibilidad con GPU NVIDIA de gama consumer del tipo RTX 4090 ni con aceleradores A100/H100; el formato OpenVINO está orientado a hardware Intel.
- Opciones de despliegue: OpenVINO Runtime (librería `openvino`), e integración indirecta a través del proyecto hukuk-mcp. No se proporcionan scripts para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (top-10, 48 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cancapar/cancapar (Bilge-embedding-1B int8 OpenVINO) | 1B | No disponible | 29 | bilge-community-1.0 (otros) | Hugging Face |
| Cancapar/cancapar/e5-hukuk (intfloat/multilingual-e5-small) | No disponible (modelo small) | No disponible | 26 | MIT | Hugging Face |
| BILGEM-AI/Bilge-embedding-1B (original) | 1B | No disponible | No disponible | bilge-community-1.0 | Hugging Face |

Los datos de comparación con otros modelos de embeddings turcos (por ejemplo, los de la familia multilingual-e5 en su versión original) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo está explícitamente restringido en la model card a ordenar candidatos en búsqueda jurídica; no está entrenado ni validado para otras tareas.
- No genera texto ni ofrece asesoramiento jurídico; no es un modelo de chat ni un LLM generativo.
- Solo soporta turco; cualquier otra lengua queda fuera del alcance documentado.
- Los resultados de recuperación son discretos: en el 60% de los 48 casos evaluados (29/48) la sentencia objetivo entra en el top-10 con este modelo.
- Licencia `bilge-community-1.0` con condiciones propias (LICENSE, NOTICE, TRADEMARK.md): antes de uso comercial hay que revisar sus términos; la marca TÜBİTAK queda fuera de la cesión.
- El autor aclara que no es una publicación oficial de TÜBİTAK y que TÜBİTAK no ha preparado, revisado ni aprobado la conversión.
- El modelo base original tiene una fecha de commit concreta (`fe80faa4`); actualizaciones posteriores del original no se reflejan en este repo.
- La cuantización int8 puede introducir pérdida de calidad respecto al modelo original en PyTorch; no se ha publicado una comparación directa entre ambos.
- Riesgo de alucinación: no aplica en el sentido de LLM generativo, pero un ranking incorrecto puede llevar a citar sentencias no pertinentes si el pipeline no incluye verificación adicional.
- Dependencia de OpenVINO Runtime y de hardware Intel para un despliegue óptimo; no se documentan alternativas de runtime.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Cancapar/cancapar
- Repositorio del sistema hukuk-mcp: https://github.com/bcancapar-spec/cancapar
- Guía de instalación: https://github.com/bcancapar-spec/cancapar/blob/main/KURULUM.md
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Modelo auxiliar `e5-hukuk`: https://huggingface.co/Cancapar/cancapar/tree/main/e5-hukuk
- Documentación de `e5-hukuk`: https://huggingface.co/Cancapar/cancapar/blob/main/e5-hukuk/README.md
- Herramienta de conversión: https://github.com/bcancapar-spec/cancapar/blob/main/tools/bilge_cevir.py
- Extensión MCP (última release): https://github.com/bcancapar-spec/cancapar/releases/latest/download/hukuk-mcp.mcpb
- Licencia BİLGE: https://bilge.gov.tr/license
- Claude Desktop: https://claude.com/download
