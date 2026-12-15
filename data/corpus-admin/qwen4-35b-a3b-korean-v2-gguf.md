# corpus-admin/Qwen4-35B-A3B-Korean-v2-GGUF

## Resumen

Qwen4-35B-A3B-Korean-v2-GGUF es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario corpus-admin en Hugging Face, orientado a tareas de fundamentación documental en coreano: extracción de citas literales, bloqueo de alucinaciones, abstención cuando la información no está en el documento y seguimiento de historiales de revisión. Se distribuye únicamente en formato GGUF cuantizado en Q4_K_M, con un peso de fichero de aproximadamente 33,5 GB y 55.518.065.792 parámetros totales según los metadatos del Hub.

El modelo se presenta como una versión experimental "Pre-Blind", entrenada en dos etapas (SFT y DPO) sobre el modelo base mediante LoRA de 390 módulos y 46,4 millones de parámetros, con 1.479 pares y 93 pasos. El repositorio incluye además un arnés de ejecución propio (servidor OpenAI compatible en un solo puerto, scripts `run.sh`/`run.bat` y un guard de higiene de prosa coreana opcional), lo que reduce la fricción de despliegue local.

Su relevancia actual radica en que ataca un problema concreto de los pipelines RAG y de revisión de contratos o normativa en coreano: la cita inventada y la mezcla de versiones obsoletas de un documento. No obstante, los datos de rendimiento publicados proceden de conjuntos de evaluación internos y no de benchmarks públicos sellados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen4-35B-A3B; detalles de capas y atención no disponibles) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | No disponible (el nombre del modelo base sugiere 3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 65.536 tokens (configuración de ejecución `-c 65536` del arnés) |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en el repo) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con fichero `mmproj` Q8_0 para entrada de imagen) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y se ajusta mediante LoRA con una configuración denominada `core_plus_router` de 390 módulos y 46,4 millones de parámetros. El entrenamiento se estructura en dos etapas: una primera fase de SFT seguida de una fase de DPO con 1.479 pares de preferencia y 93 pasos. La información disponible no detalla el número de tokens de entrenamiento ni la composición del dataset, más allá de que está orientado a documentos en coreano (RAG, revisión de contratos y políticas, citas de evidencia y seguimiento de revisiones).

El pipeline declarado es `image-text-to-text`, lo que indica soporte de entrada multimodal de imagen y texto, coherente con la presencia de un fichero `mmproj` en cuantización Q8_0. El arnés de ejecución recomienda `--reasoning off --reasoning-budget 0 --jinja` y `--fit on -fa on` (atención flash activada) sobre `llama-server`. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento sobre documentos en coreano e inglés.
- Extracción de citas literales del texto fuente con formato JSON de evidencia.
- Abstención explícita ("확인 불가", es decir, "no se puede confirmar") cuando la respuesta no está respaldada por el documento.
- Seguimiento de historiales de revisión, cambios y rollbacks para aplicar la versión más reciente de una cifra o cláusula.
- Razonamiento sobre relaciones densas en documentos financieros y de políticas.
- Comprensión lectora en coreano (evaluada con KorQuAD y Belebele en la model card).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`, fichero `mmproj`).
- Compatibilidad con la API OpenAI a través del arnés incluido (`http://127.0.0.1:18480/v1`), lo que permite integrarlo con Open WebUI, Cursor y SDK de OpenAI.
- Soporte de modo de razonamiento desactivable mediante `--reasoning off`; la model card no menciona etiquetas think explícitas.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- **Extracción de citas para RAG en coreano**: el modelo devuelve fragmentos verbatim con estructura JSON; según la evaluación interna del autor, logra un 99,44 % de exactitud en citas literales sin citas fabricadas, lo que lo hace adecuado para respuestas auditables donde cada afirmación debe apuntar a un pasaje del documento.
- **Revisión de contratos y políticas**: ante documentos con múltiples versiones, el modelo aplica la cifra o cláusula vigente; la model card reporta un 100 % de acierto en el conjunto interno de seguimiento de revisiones (40/40) sin mezclar valores obsoletos.
- **Asistente documental con abstención obligatoria**: en preguntas sobre datos ausentes del documento, el modelo responde "확인 불가" en lugar de inventar; el autor reporta un 100 % en 40 preguntas trampa del conjunto interno, útil para entornos regulados donde una respuesta inventada tiene coste alto.
- **Análisis de informes financieros y normativos**: el modelo mantiene el 100 % en el conjunto interno de razonamiento denso sobre relaciones financieras y de políticas, por lo que puede emplearse para extraer y relacionar cifras entre secciones de un mismo informe.
- **Servidor local compatible con OpenAI para herramientas de desarrollo**: el arnés incluido expone un endpoint `/v1/chat/completions` en el puerto 18480, de modo que equipos que ya usan Open WebUI, Cursor o el SDK de OpenAI pueden apuntar a él sin cambiar su código cliente.
- **Procesamiento de documentos escaneados con imagen**: gracias al pipeline `image-text-to-text` y al fichero `mmproj`, el modelo puede recibir imágenes junto con texto, lo que permite flujos de extracción sobre páginas escaneadas combinados con preguntas de fundamentación documental.
- **Evaluación reproducible de pipelines RAG**: el perfil `raw` del arnés desactiva el guard de higiene y fija la configuración para comparar resultados de forma reproducible frente a otras cuantizaciones o modelos.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y corresponden a conjuntos de evaluación internos (`Hard v2.12`, `KorQuAD`, `Belebele`, `LongSum`), no a benchmarks públicos sellados. La comparación es entre el modelo cuantizado Q4_K_M con el guard desactivado y el modelo base sin ajustar en la misma cuantización.

| Evaluación (conjunto interno) | Qwen4-35B-A3B Q4 sin ajustar | Versión coreana v2 (Q4_K_M) |
|---|---:|---:|
| Cita literal verbatim (`H1 Verbatim`) | 95,56 % | 99,44 % (179/180) |
| Extracción JSON compuesta (`H1 Full`) | 61,67 % | 78,33 % (47/60) |
| Seguimiento de revisiones (`H5 Revision`) | 92,5 % | 100,0 % (40/40) |
| Abstención ante información ausente (`H2 Abstention`) | 17,5 % | 100,0 % (40/40) |
| Razonamiento denso financiero y de políticas (`H3 Dense`) | 100,0 % | 100,0 % (40/40) |
| KorQuAD (EM / F1) | 76,26 / 89,39 | 80,94 / 93,23 |
| Belebele coreano (libre / forzado) | 87,0 % / 77,5 % | 89,0 % / 87,5 % |
| LongSum (recuperación de hechos / fundamentación numérica) | 24,07 % / 83,33 % | 32,41 % / 91,67 % |

El autor indica además que los conjuntos sellados `Blind-v2.0` y `Blind-Hard-v2.1` no han sido medidos todavía en el momento de publicación de la model card.

## Requisitos de hardware

- **VRAM estimada**: el fichero GGUF Q4_K_M ocupa aproximadamente 33,5 GB; con contexto de 65.536 tokens y un único slot, la VRAM necesaria se sitúa por encima de los 35-40 GB, dependiendo del tamaño de la caché KV y de si se carga el `mmproj` Q8_0.
- **GPU recomendadas**: A100 40 GB o 80 GB, H100, L40S o configuraciones multi-GPU consumer. Una RTX 4090 de 24 GB no puede cargar el modelo completo en Q4_K_M sin descarga parcial a RAM o cuantizaciones más agresivas no publicadas.
- **GPU consumer**: no cabe en GPUs consumer de 24 GB o menos con la cuantización publicada; requeriría cuantizaciones Q3 o inferiores que el repositorio no ofrece.
- **Opciones de despliegue**: `llama.cpp` b12977 o superior (`llama-server`), el arnés incluido `qwen4_ko_serve.py` con `run.sh`/`run.bat`, y configuraciones experimentales para Ollama y LM Studio (no verificadas según la propia model card). No se documenta compatibilidad con vLLM ni TGI.
- **Latencia y throughput**: no disponibles. El arnés fija `-np 1` para contexto completo de 64K en un único slot; para `-np 2` o más hay que añadir `--kv-unified` o aumentar `-c`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-v2-GGUF | 55.518.065.792 totales | 65.536 | Apache-2.0 | GGUF Q4_K_M | Ajuste coreano para fundamentación documental |
| Qwen/Qwen4-35B-A3B (base) | No disponible en la información | No disponible | No disponible | No disponible | Modelo base sin ajuste; el autor recomienda mantenerlo para código y escritura libre |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de otros modelos comparables |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- **Estado experimental**: el modelo se etiqueta como "Pre-Blind" y "experimental"; los conjuntos sellados `Blind-v2.0` y `Blind-Hard-v2.1` no están medidos, por lo que las cifras publicadas dependen de evaluaciones internas del autor.
- **Riesgo de alucinación**: aunque la model card reporta cero citas fabricadas en el conjunto interno, se trata de un resultado acotado a 180 slots de cita; no hay garantía fuera de ese dominio.
- **Alcance de idioma**: solo coreano e inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- **Recomendación del autor para código y escritura libre**: para generación de código y ensayos creativos recomienda usar el modelo base sin ajustar o la "temporada 1" del ajuste, no esta versión.
- **Guard de higiene de prosa**: el perfil `writing` activa un guard que modifica la salida (buffer SSE) para limpiar mezclas de caracteres chinos o extranjerismos; para benchmarking reproducible hay que usar el perfil `raw`.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B y conviene verificar las condiciones del modelo base.
- **Contexto y concurrencia**: con `-np 1` y 64K de contexto, la concurrencia es nula; aumentar slots exige `--kv-unified` o ampliar `-c`, con el consiguiente consumo de VRAM.
- **Un solo formato de cuantización**: solo se publica Q4_K_M, lo que limita el despliegue en hardware con menos VRAM.
- **Seguridad del arnés**: los scripts solo leen variables con prefijo `QWEN4_*` para evitar que variables de entorno genéricas como `HOST` o `PORT` provoquen bindings externos no deseados; hay que respetar esa convención.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/corpus-admin/Qwen4-35B-A3B-Korean-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
