# MrRomzak/Agnes-3.1-Pro

## Resumen

Agnes 3.1 Pro es un modelo multimodal de tipo mixture-of-experts (MoE) publicado por Agnes AI en el Hub bajo el identificador `MrRomzak/Agnes-3.1-Pro`. Combina un decodificador de texto de unos 147.000 millones de parametros con unos 8.300 millones de parametros activos por token, una tabla de embeddings de n-gramas de 51.000 millones de parametros que reside en memoria host en inferencia y un codificador de vision de 0,45.000 millones de parametros, hasta un total aproximado de 198.000 millones de parametros. El repositorio ocupa 396,3 GB y distribuido en pesos BF16.

El modelo esta disenado para tareas de codigo agentico, trabajo con documentos de oficina, razonamiento cientifico, generacion 3D y comprension visual, con una ventana de contexto configurada de 1.000.000 de tokens, entrada de imagenes y video, modo de pensamiento con esfuerzo seleccionable y llamada nativa a herramientas. Su publicacion es relevante porque agrupa en un mismo checkpoint capacidades que suelen requerir modelos separados (lenguaje, vision y generacion 3D), con una arquitectura poco habitual de atencion hibrida lineal y dispersa.

La ficha se basa en la informacion disponible en el Hub y en la model card del autor. El modelo se distribuye con codigo propio (`custom_code`), por lo que no es un transformer estandar cargable sin el codigo de implementacion incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts multimodal con atencion hibrida lineal y dispersa; 56 capas de decodificador de texto con diseno de profundidad en bucle (looped depth) |
| Parametros totales | 198.131.639.251 (metadatos del Hub); ~198B segun la model card |
| Parametros activos | ~8.300 millones por token (lenguaje ~147.000 millones totales; tabla de embeddings de n-gramas de 51.000 millones; codificador de vision de 0,45.000 millones) |
| Longitud de contexto | 1.000.000 de tokens (YaRN, factor 4 sobre una ventana base de 262.144) |
| Tipos de cuantizacion | No disponible; solo se proporcionan pesos en BF16 |
| Idiomas soportados | Ingles y chino (destacados en la model card) |
| Licencia | Other (licencia personalizada, con enlace a `LICENSE` en el repositorio) |
| Formato de pesos | Safetensors (libreria `transformers`) |

Detalles adicionales de configuracion:

| Parametro | Valor |
|---|---|
| Capas con decodificador de texto | 56 |
| Expertos | 512 expertos enrutados por bloque MoE, top-10, mas un experto compartido |
| Atencion | Grupos de cuatro capas: tres de atencion lineal con estado recurrente de tamano constante y una de atencion dispersa con indexador que selecciona un presupuesto de 2.048 tokens por consulta |
| Flujo residual | Hyper-connections de 4 flujos con mezcla aprendida |
| Embeddings de n-gramas | Tabla de bigramas/trigramas de 20.000.000 entradas (51.000 millones de parametros), alimenta una capa temprana |
| Codificador de vision | 27 capas, hidden 1152, patch 16, fusion espacial 2 (0,45.000 millones de parametros) |
| Vocabulario | 248.320 (248.044 BPE + tokens especiales) |
| Entradas | Texto, imagenes y fotogramas de video mediante los procesadores suministrados |
| Salida | Texto |

## Arquitectura y entrenamiento

El nucleo de lenguaje es un MoE de 56 capas con 512 expertos enrutados por bloque (top-10) y un experto compartido. Su mecanismo de atencion es hibrido: por cada grupo de cuatro capas, tres usan atencion lineal con un estado recurrente de tamano constante y una usa atencion dispersa con un indexador que limita el presupuesto a 2.048 tokens por consulta. El flujo residual emplea hyper-connections de cuatro flujos con mezcla aprendida. Como innovacion destacable, el modelo usa un diseno de profundidad en bucle: un grupo de capas intermedias se aplica mas de una vez por token con una actualizacion residual amortiguada, lo que incrementa la profundidad de computo sin anadir parametros. El bucle esta incorporado al propio checkpoint, de modo que cualquier runtime que cargue el modelo de 56 capas lo ejecuta sin cambios y cada pasada conserva su propio estado de cache.

La tabla de embeddings de n-gramas (20 millones de entradas de bigramas y trigramas, 51.000 millones de parametros) alimenta una capa temprana y, durante la inferencia, la pila de servicio la mantiene en memoria host en lugar de en la GPU, lo que reduce la huella de VRAM a costa de trafico de memoria frente a host. El codificador de vision (27 capas, hidden 1152, patch 16, fusion espacial 2) procesa imagenes y fotogramas de video antes de pasar al decodificador de texto. La ventana de 1.000.000 de tokens se obtiene mediante YaRN con factor 4 sobre una ventana base de 262.144.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Si menciona que hubo un entrenamiento especifico en 3D, con trayectorias completas que cubren comprension visual, generacion de codigo, ejecucion de herramientas, verificacion de renders y autocorreccion, para que el modelo refine su trabajo 3D a partir del resultado renderizado real. No se indica la fecha de corte de los datos.

## Capacidades

- Generacion de texto, razonamiento y codigo: orientado a codigo agentico, con puntuaciones publicadas en DeepSWE 1.1, Terminal-Bench 4.1 y GPQA-Diamond.
- Razonamiento cientifico y matematica: evaluado en GPQA-Diamond y HLE-Diamond.
- Comprension visual: entrada de imagenes y fotogramas de video mediante los procesadores suministrados, con salida solo de texto.
- Generacion 3D: entrenamiento especifico para estructura geometrica, proporcion e disposicion espacial; genera piezas 3D que se ejecutan en tiempo real en el navegador, y con un harness puede manejar herramientas profesionales de modelado y comparar renders con fotos de referencia.
- Llamada nativa a herramientas (tool calling) y function calling.
- Modo de pensamiento con esfuerzo seleccionable (`xhigh`, `medium`, `low`), alterando la profundidad de razonamiento antes de responder.
- Capacidad de agente y razonamiento multi-paso: trayectorias que incluyen ejecucion de herramientas, verificacion y autocorreccion.
- Contexto largo de hasta 1.000.000 de tokens.
- Multilingue: ingles y chino destacados.
- Uso conversacional: etiqueta de pipeline `image-text-to-text` y `conversational`.

## Casos de uso

- Codigo agentico en pipelines de CI/CD: el modelo puede recibir el contexto del repositorio y el error de una ejecucion fallida, usar tool calling para inspeccionar archivos y ejecutar pruebas, y proponer un parche. La ventana de 1.000.000 de tokens permite cargar arboles de proyecto grandes sin truncar.
- Atencion al cliente automatizada con multimodalidad: gestiona conversaciones multi-turno con contexto largo y puede incorporar capturas de pantalla del usuario como entrada de imagen, manteniendo el historial completo dentro de la ventana.
- Analisis de documentos de oficina y QA: la puntuacion en OfficeQA Pro v2 (64,44) refleja su orientacion a preguntas sobre documentos; tareas de extraccion, resumen y verificacion cruzada entre tablas, PDFs y figuras.
- Agentes de automatizacion bancaria o transaccional: el modelo enruta llamadas a herramientas en escenarios de multiples pasos (benchmark tau3-Banking, 54,2), adecuado para flujos con verificacion intermedia.
- Generacion y ajuste de activos 3D: a partir de una descripcion en lenguaje natural produce un objeto 3D ejecutable en navegador; con un harness puede ajustar estructura, proporciones y superficie comparando el render con una foto de referencia.
- Inspeccion visual de video para monitorizacion: los fotogramas de video se procesan con el codificador de vision y el modelo genera informes textuales dentro de una ventana de contexto muy amplia, util en revisiones de larga duracion.
- Investigacion cientifica asistida: razonamiento sobre articulos, figuras y datos experimentales en una sola sesion, con el modo de pensamiento en esfuerzo alto para problemas de matematica y ciencia.
- Asistentes de codigo en IDE: integracion como backend conversacional con function calling para operaciones sobre el sistema de archivos y ejecucion de comandos.

## Benchmarks y rendimiento

La model card publica resultados en las siguientes pruebas. Las cifras son porcentajes; la columna Rank indica la posicion del modelo entre los que reportan puntuacion en esa fila. Los resultados de Agnes 3.1 Pro son evaluacion interna del autor; los de los competidores, tomados de sus publicaciones oficiales. Las condiciones de herramientas y evaluacion varian entre proveedores.

| Benchmark | Agnes 3.1 Pro | Kimi K3.1 Pro | MiniMax M4 | DeepSeek V4.1 Flash | GPT-6.3 Astra | Claude Opus 5.5 | Rank |
|:--|--:|--:|--:|--:|--:|--:|:-:|
| DeepSWE 1.1 | 79,6 | 75,5 | — | — | — | 74,2 | 1 / 3 |
| OfficeQA Pro v2 | 64,44 | 64,4 | 50 | 48 | — | 62,2 | 1 / 5 |
| GPQA-Diamond | 94,42 | 94,2 | 91 | 92,2 | 96,6 | 94,1 | 2 / 6 |
| tau3-Banking | 54,2 | 59,8 | — | 47,1 | 52,6 | 55,0 | 3 / 5 |
| AA-Omniscience v1.1, tasa de no alucinacion | 50,4 | 58,2 | 57,4 | 37,7 | 33,3 | 48,5 | 3 / 6 |
| AA-Omniscience v1.1, precision | 52,3 | 47,3 | 41,3 | 41,7 | 66,0 | 66,3 | 3 / 6 |
| HLE-Diamond | 40,7 | 39,4 | 43,7 | 33,1 | 73,9 | 67,9 | 4 / 6 |
| Terminal-Bench 4.1 | 50,8 | 68,2 | 56,6 | 61,1 | 66,2 | 66,4 | 6 / 6 |

Notas de evaluacion de la model card: AA-Omniscience v1.1 se calcula sobre el split Public 300 (tasa de no alucinacion = 100% menos tasa de alucinacion); tau3-Banking usa el Pass@1 oficial de Mercor; SWE-Atlas-QnA-AA usa el nivel Max; Kimi, DeepSeek, GPT y Claude se ejecutaron con Kimi Code CLI, DSH, Codex y Claude Code respectivamente. El 53,8% de MiniMax M4 en la tabla original no pudo verificarse en la clasificacion publica y no se cuenta. El guion indica que no hay resultado publicado para ese modelo.

No se publican cifras de latencia, throughput ni de benchmarks de generacion 3D o vision con metrica numerica.

## Requisitos de hardware

- VRAM para inferencia en BF16: no disponible como cifra oficial. Con 198B de parametros en BF16, los pesos completos suponen del orden de 395 GB (coincide con el tamano del repositorio, 396,3 GB). La model card indica que el componente de embeddings de n-gramas (51B) se mantiene en memoria host en la pila de servicio, lo que reduce la VRAM necesaria a costa de memoria del sistema (estimacion, no dato oficial).
- GPUs recomendadas: no disponible. Por el tamano y el diseno de la pila, el despliegue realista apunta a nodos multi-GPU de clase datacenter (H100/A100 y superiores) con memoria host suficiente; no hay recomendaciones publicadas por el autor.
- Cabida en GPU de consumo: no disponible como resultado oficial. Un modelo de 198B en BF16 no cabe en una GPU de consumo de 24 GB; la model card no distribuye versiones cuantizadas, no hay pesos GGUF y no se confirma disponibilidad via llama.cpp u Ollama.
- Opciones de despliegue: la libreria declarada es `transformers` con `custom_code`, por lo que requiere cargar el codigo propio del repositorio. No hay anuncio de compatibilidad con vLLM, TGI, llama.cpp ni Ollama en la informacion disponible; el autor menciona "la pila de servicio" como responsable de mantener en host los embeddings de n-gramas, sin identificar la herramienta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | Benchmarks destacados | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|
| Agnes 3.1 Pro | ~198B (~8,3B activos) | 1.000.000 tokens (YaRN factor 4) | DeepSWE 1.1 79,6; OfficeQA Pro v2 64,44; GPQA-Diamond 94,42; Terminal-Bench 4.1 50,8 | Other (LICENSE en repo) | Hub, pesos BF16, `custom_code` |
| Kimi K3.1 Pro | No disponible en la informacion | No disponible | DeepSWE 1.1 75,5; tau3-Banking 59,8; Terminal-Bench 4.1 68,2 | No disponible | Referenciado como competidor en la tabla de la model card |
| MiniMax M4 | No disponible en la informacion | No disponible | GPQA-Diamond 91; OfficeQA Pro v2 50; HLE-Diamond 43,7 | No disponible | Referenciado como competidor |
| DeepSeek V4.1 Flash | No disponible en la informacion | No disponible | GPQA-Diamond 92,2; Terminal-Bench 4.1 61,1 | No disponible | Referenciado como competidor |

Ni GPT-6.3 Astra ni Claude Opus 5.5 se incluyen en la comparativa por ser modelos propietarios y sin pesos publicos. Para Kimi, MiniMax y DeepSeek no se dispone en la informacion proporcionada de parametros, contexto ni licencia, por lo que no se comparan en esos campos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado y destacado en ingles y chino, es esperable un rendimiento inferior en otros idiomas, aunque no hay datos que lo cuantifiquen.
- Alucinacion: la propia evaluacion AA-Omniscience v1.1 reporta una tasa de no alucinacion del 50,4%, inferior a Kimi K3.1 Pro (58,2) y MiniMax M4 (57,4). Debe tratarse como riesgo relevante en entornos donde las respuestas se usen sin verificacion.
- La puntuacion mas debil del modelo es Terminal-Bench 4.1 (50,8, ultima posicion de 6), por lo que en tareas de operacion de terminal prolongada conviene validar antes de produccion.
- Limitacion de contexto: aunque la ventana configurada es de 1.000.000 de tokens con YaRN, la model card no detalla la degradacion experimental a longitudes extremas.
- Salida solo de texto: aunque acepta imagenes y video como entrada, no genera imagenes ni audio.
- Licencia "other": las condiciones de uso comercial estan en el archivo `LICENSE` del repositorio; deben revisarse antes de cualquier uso en produccion. No disponemos de los terminos en la informacion dada.
- El codigo de modelo es `custom_code`: la carga requiere `trust_remote_code`, y no hay confirmacion de compatibilidad con motores de inferencia comunes (vLLM, TGI, llama.cpp, Ollama).
- Solo hay pesos BF16; no hay cuantizaciones oficiales, lo que complica el despliegue en entornos con VRAM limitada.
- Los resultados de benchmarks son evaluacion interna del autor y las condiciones de herramientas difieren entre competidores, por lo que las comparaciones de ranking son de puntuacion y no de igualdad de entorno.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de madurez operativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MrRomzak/Agnes-3.1-Pro
- Licencia (referenciada en la model card): https://huggingface.co/MrRomzak/Agnes-3.1-Pro/blob/main/LICENSE
- Version en chino de la model card (referenciada): README_zh.md en el repositorio de Hugging Face
- Resultados de benchmarks en JSON (referenciados): assets/benchmarks.json en el repositorio
- Resultados de benchmarks en CSV (referenciados): assets/benchmarks.csv en el repositorio
