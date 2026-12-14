# MarxistLeninist/GB10-AGILLM4.4

## Resumen

GB10-AGILLM4.4 es una publicación de código fuente de un entrenador de modelos de lenguaje, no un modelo con pesos descargables. El autor, identificado en Hugging Face como MarxistLeninist, distribuye un único archivo Python de 1.992.257 bytes que contiene el runtime de entrenamiento con carga en caliente de checkpoints (checkpoint hotload) y que fue observado en ejecución bajo el PID 191684 el 14 de septiembre de 2026. El repositorio es, por tanto, una release source-only: incluye el script de entrenamiento y evidencias de publicación, pero no los pesos ni un checkpoint reanudable completo.

El interés técnico del artefacto no reside en un modelo entrenado, sino en la documentación de un proceso de entrenamiento en curso. El autor publica correcciones de contabilidad de throughput, hashes SHA-256 del código, verificaciones de continuidad entre procesos y métricas de pérdida en un conjunto heldout fijado por checksum. La release corrige explícitamente cifras anteriores de rendimiento (77.931 tokens/s brutos y 3.338 tokens/s equivalentes de pila completa) que resultaron inválidas porque el contador nominal de batch computaba 56 filas mientras los objetivos locales procesaban solo dos.

No hay información pública sobre arquitectura del modelo, número de parámetros, longitud de contexto, tokenizador ni idiomas soportados. La model card menciona objetivos AR, SAT, NAT y anclas de pila completa, además de decodificación DBlock, pero no detalla la topología de la red. Cualquier evaluación del modelo como tal es imposible con los datos disponibles: lo que se puede evaluar es la infraestructura de entrenamiento y su trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona objetivos AR, SAT y NAT, y decodificación DBlock, sin detallar la topología) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuración de lanzamiento citada usa block=2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin licencia de software adicional asignada por esta exportación) |
| Formato de pesos | no disponible (release source-only: no contiene pesos ni checkpoint completo) |

## Arquitectura y entrenamiento

La publicación no describe la arquitectura del modelo. El archivo canónico `AGILLM4.4_GB10_singlefile.py` (SHA-256 `e2d1cf7b5149a0022bf29ed665950f3d74bb83deeb5087604019102d7dd2e69a`) integra el runtime de carga en caliente de checkpoints dentro del propio entrenador. La configuración de lanzamiento citada en la auditoría usa `batch_size=56`, `block=2048` y `dblock_local_rows=2`. La model card menciona múltiples pasadas de objetivos (AR, SAT, NAT) y anclas de pila completa, además de "recibos de gradiente SAT-var dinámicos", pero no especifica número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

El estado de entrenamiento documentado arranca en el paso 2.865.825. El primer heartbeat observado confirmó el paso 2.865.826 con pérdida finita de 5,445; heartbeats posteriores alcanzaron 2.865.848 (pérdida 5,051) y 2.865.869 (pérdida 7,787). En el conjunto heldout fijado por checksum (`513b30203ffd18167655deb2d9cd610541df87d1ea0b8a0f9241c58e68703d21`), la entropía cruzada fue 5,3548923 en el paso 2.865.113 y 5,3534043 en el paso 2.865.515. El autor advierte que este descenso mínimo no demuestra convergencia a largo plazo. El proceso BNB 100680 recibió SIGTERM y completó checkpoint limpio en el paso 2.865.515; fue sustituido por el proceso de recuperación 148323, que reanudó desde ese mismo checkpoint con el mismo hash de fuente.

## Capacidades

- No se documentan capacidades de inferencia del modelo: la release no incluye pesos ni tokenizador.
- Entrenamiento con carga en caliente de checkpoints y reanudación desde estado guardado verificada (optimizador, scaler, RNG de Torch/CUDA/Python/NumPy y estado DBlock).
- Auditoría de contabilidad de tokens integrada en el entrenador, con distinción entre tokens brutos y posiciones de secuencia de entrada locales.
- Publicación coordinada entre dos gateways SG mediante un journal durable (`sg_hf_repo_status`, `sg_hf_repo_publish`) con verificación de hashes y comprobación de commits padre.
- Verificación de bytes subidos contra el commit inmutable de Hugging Face tras la publicación.
- No hay información sobre tool calling, agentes, capacidades multilingües ni modos de razonamiento.

## Casos de uso

- Reproducción de infraestructura de entrenamiento: el archivo fuente permite a un equipo con los checkpoints, tokenizador y configuración privada adecuados reconstruir el pipeline de carga en caliente y reanudación, útil para auditar cómo se gestionan interrupciones (SIGTERM) sin perder estado del optimizador ni de los generadores aleatorios.
- Auditoría de métricas de throughput: el documento `TOKEN_ACCOUNTING_AUDIT.json` sirve como caso de estudio de cómo un contador de batch mal dimensionado (56 filas nominales frente a 2 filas procesadas) infla las cifras de rendimiento; aplicable a equipos que revisan sus propios informes de entrenamiento.
- Diseño de sistemas de checkpoint tolerantes a fallos: la secuencia de procesos 100680, 148323, 68926 y 87582 documenta fallos por pérdidas no finitas y recuperaciones limpias, un material útil para diseñar políticas de cuarentena de checkpoints corruptos.
- Trazabilidad de publicaciones en Hugging Face: el mecanismo de journal durable y verificación post-commit puede reutilizarse en pipelines que publican artefactos de entrenamiento con requisitos de integridad criptográfica.
- Formación de equipos de MLOps: la model card funciona como ejemplo de documentación de incidentes de entrenamiento con PIDs, timestamps UTC, hashes y pasos concretos.
- No es adecuado para inferencia, generación de texto, código, matemáticas ni ninguna tarea de modelo desplegado, dado que no se distribuyen pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye métricas de entrenamiento, no de evaluación de capacidades:

| Metrica | Valor | Contexto |
|---|---|---|
| Perdida en paso 2.865.826 | 5,445 | Primer heartbeat observado |
| Perdida en paso 2.865.848 | 5,051 | Heartbeat posterior |
| Perdida en paso 2.865.869 | 7,787 | Heartbeat posterior |
| Entropia cruzada heldout, paso 2.865.113 | 5,3548923 | Conjunto fijado por checksum |
| Entropia cruzada heldout, paso 2.865.515 | 5,3534043 | Mismo conjunto |
| Throughput anterior declarado | 77.931 tokens/s brutos; 3.338 tokens/s equivalentes | Marcado como inválido por el autor |
| Estimacion derivada local | ~2.783 posiciones de secuencia de entrada/s | 373 updates × 2 filas × 2.048 posiciones / 548,933 s; solo una pasada de batch local |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados).
- GPU mencionadas en la documentación: una RTX 3090 en un carril de publicación separado y un sistema GB10 (el autor indica que esta publicación no reinicia el entrenamiento ni modifica la RTX 3090).
- No hay información sobre si el modelo cabe en GPU de consumo, ya que se desconoce su tamaño.
- Opciones de despliegue: no aplicables; la release es un entrenador en Python, no un artefacto servible con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el único dato derivado es de ~2.783 posiciones de secuencia de entrada por segundo para una pasada de batch local por update, calculado sobre 373 updates en 548,933 segundos. El autor no certifica throughput total de trabajo real.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque la publicación no define arquitectura, tamaño ni capacidades de inferencia. Tampoco existen alternativas directamente equiparables como release source-only de un entrenador con este nivel de auditoría documentada en la información proporcionada.

## Limitaciones y advertencias

- La release no contiene pesos ni checkpoint completo: es imposible ejecutar inferencia o evaluar el modelo con este repositorio.
- Las cifras de rendimiento previamente publicadas (77.931 tokens/s y 3.338 tokens/s equivalentes) están marcadas como inválidas por el propio autor; no deben citarse como mediciones de trabajo real.
- El throughput total de trabajo real está marcado como "unverified" y el autor no certifica ninguna cifra corregida.
- La licencia es "other" y el autor declara explícitamente que esta exportación no asigna licencia de software adicional; el uso comercial queda sin marco claro.
- Los PIDs y heartbeats son observaciones fechadas, no identificadores vivos ni garantías de continuidad.
- El descenso de entropía cruzada heldout (de 5,3548923 a 5,3534043) es mínimo y no demuestra convergencia; el autor lo advierte.
- Los intentos previos con PIDs 68926 y 87582 fallaron con pérdidas no finitas tras un update; los archivos en cuarentena no deben promoverse como checkpoints sanos.
- No hay información sobre sesgos, alucinación, cobertura idiomática ni comportamiento en producción, al no existir un modelo desplegable.
- El nombre del repositorio y del autor incluyen referencias políticas; esto no afecta a la evaluación técnica pero conviene tenerlo en cuenta al citar la fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MarxistLeninist/GB10-AGILLM4.4
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
