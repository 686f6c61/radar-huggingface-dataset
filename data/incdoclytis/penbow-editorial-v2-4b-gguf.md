# incdoclytis/penbow-editorial-v2-4b-GGUF

## Resumen

Penbow Editorial v2 4B GGUF es un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por incdoclytis y publicado en Hugging Face el 26 de diciembre de 2026. Está especializado en edición editorial de ficción: coherencia narrativa, control de punto de vista, canon de "story bible", diferencias entre fragmentos y capítulos, y razonamiento conciso. Se distribuye en formato GGUF para su uso con llama.cpp y cuenta con 4.205.751.296 parámetros en los pesos completos, un tamaño de repositorio de 5,0 GB y licencia Apache-2.0.

El problema que resuelve es doble: por un lado, detecta errores de continuidad y de oficio literario que un modelo generalista pasa por alto (puertas bloqueadas que se abren, miembros lesionados que se recuperan de golpe, saltos de punto de vista inmotivados, información que un personaje no debería conocer); por el otro, elimina el preámbulo de razonamiento redundante de Qwen3.5, lo que según el autor acelera la inferencia en CPU entre 5 y 13 veces respecto al modelo base. La versión v2 se entrenó con 934 ejemplos verificados por profesor, frente a los 166 de la v1.

Su relevancia actual radica en que demuestra que un ajuste LoRA de bajo rango sobre un modelo de 4B puede superar al base en una tarea especializada y, además, hacerlo mucho más rápido en hardware modesto (portátiles de 8 GB de RAM), con una licencia permisiva y pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (Gated DeltaNet, atención completa y MLPs SwiGLU; 12 proyecciones del modelo de lenguaje) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (2.741.248.992 bytes, 2,74 GB) y Q3_K_M (2.298.112.992 bytes, 2,30 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); entrenado con QLoRA 4-bit NF4 y fusionado en precisión completa en CPU antes de la cuantización |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4.205.751.296 parámetros con bloques híbridos que combinan Gated DeltaNet, atención completa y MLPs SwiGLU. El ajuste se realizó mediante QLoRA de 4 bits con rango r=32 y alpha=64, aplicado a las 12 proyecciones del modelo de lenguaje del base, y los pesos se fusionaron en precisión completa en CPU antes de generar los ficheros GGUF.

El conjunto de entrenamiento está compuesto por 934 ejemplos multitarea de edición de ficción, declarados como libres de contaminación y verificados por un modelo profesor. Cubren continuidad y lógica (barreras bloqueadas, miembros lesionados, saltos imposibles de clima o tiempo, fugas de conocimiento de personajes, salidas fantasma, personajes muertos que actúan, objetos destruidos que reaparecen intactos, cambios biográficos, teletransportes espaciales y aritmética de calendario), punto de vista y oficio (saltos de cabeza en tercera cercana sin motivación, volcados de exposición del tipo "como ya sabes, Bob"), canon de story bible (respetando mentiras y bravuconadas intencionadas en el diálogo), modos de enfoque acotados (All, Continuity & Props, Close-Third POV, Dialogue & Exposition y Timeline) y diferencias de ledger entre fragmentos y capítulos. También se entrena para emitir razonamiento conciso, sin el preámbulo extenso del modelo base.

## Capacidades

- Edición de ficción multitarea en inglés: detección de errores de continuidad, props y lógica narrativa.
- Control de punto de vista en tercera persona cercana y eliminación de exposición artificial.
- Aplicación de canon de proyecto (story bible) con distinción entre hechos reales y mentiras de personaje.
- Modos de enfoque acotados para limitar la tarea a un aspecto concreto de la revisión.
- Comparación en diferido entre fragmentos, capítulos completos o manuscritos enteros.
- Razonamiento conciso con reducción drástica de tokens de propuesta respecto a Qwen3.5-4B.
- Salida en JSON válido (20/20 en la suite del autor) para integrarla en pipelines.
- Capacidad conversacional (etiqueta conversational en el Hub) y compatibilidad con endpoints.
- No se describen capacidades de visión, audio, tool calling ni de agente multi-paso en la información disponible.

## Casos de uso

- Revisión editorial automatizada de novelas: procesar capítulos con los modos de enfoque para marcar contradicciones de continuidad antes de pasar al editor humano; la salida JSON válida facilita generar informes estructurados.
- Continuidad de series largas: ejecutar una pasada de "ledger diff" entre capítulos para detectar objetos perdidos que reaparecen, personajes fallecidos que vuelven a hablar o fechas imposibles en el calendario narrativo.
- Revisión de punto de vista: aplicaciones de escritura que señalan saltos de cabeza en tercera cercana y proponen reescrituras localizadas.
- Control de canon en proyectos colaborativos: verificar que las escenas nuevas no contradicen la story bible, distinguiendo de las mentiras en diálogo.
- Preedición en editoriales pequeñas o autopublicadas con presupuesto reducido: el Q3_K_M de 2,30 GB funciona en portátiles de 8 GB de RAM, lo que permite pasadas completas en local sin GPU.
- Integración en pipelines CI de documentación narrativa o generación de contenido: la salida JSON válida y la baja latencia (5,8 s por escena en GPU T4, 47,3 s en CPU de 8 núcleos para `locked_door`) permiten automatizar comprobaciones sin bloquear el proceso.
- Asistencia a guionistas y escritores en proceso: el modelo emite razonamiento conciso y reduce el coste por iteración en máquinas sin GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en una suite de 20 casos, sin contaminación, ejecutada con llama.cpp b13683 (Q4_K_M, presupuestos de 512 tokens para proponente y 384 para verificador).

| Configuracion | JSON valido | TP verificados / 14 | Falsos positivos | Precision | Pass limpio / 7 | Tokens de propuesta medios | Escena en T4 | CPU 8 nucleos (`locked_door` / `noir_clean`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B base | 19/20 (95 %) | 10/14 | 2 | 83,3 % | 6/7 | 1.684 | 34,5 s | 242,6 s / 220,0 s |
| Penbow Editorial LoRA v1 (166 registros) | 20/20 (100 %) | 6/14 | 2 | 75,0 % | 6/7 | 176 | 4,4 s | 17,3 s / 13,8 s |
| **Penbow Editorial LoRA v2 (934 registros)** | **20/20 (100 %)** | **10/14** | **1** | **90,9 %** | **6/7** | **248 (6,8× menos)** | **5,8 s (5,9× más rapido)** | **47,3 s (5,1×) / 17,3 s (12,7×)** |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para cuantización Q4_K_M: fichero de 2,74 GB; cabe en GPUs de 4 GB de VRAM y en portátiles con 4 GB libres en RAM o memoria unificada, con margen para el contexto.
- VRAM/RAM para Q3_K_M: fichero de 2,30 GB; pensado para portátiles con 8 GB de RAM total, donde el autor indica que funciona.
- GPU recomendadas: T4 (usada por el autor, 5,8 s por escena), A100, H100 y RTX 4090 como opciones sobredimensionadas; el modelo cabe con holgura en cualquier RTX consumer con 8 GB o más.
- Despliegue: llama.cpp (probado con b13683), y por compatibilidad GGUF también sirve en Ollama y otros clientes GGUF; el Hub marca `endpoints_compatible` y la etiqueta `conversational`. No se indica soporte concreto de vLLM en la información disponible.
- Latencia medida en la suite del autor: 5,8 s por escena en T4, 47,3 s en CPU de 8 núcleos para el caso `locked_door` y 17,3 s para `noir_clean`.
- Throughput exacto en tokens por segundo: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en la suite del autor (TP / JSON / velocidad) |
|---|---:|---|---|---|---|
| Penbow Editorial v2 4B GGUF | 4,21 B | No disponible | Apache-2.0 | Hugging Face, GGUF Q4_K_M y Q3_K_M | 10/14 TP, 100 % JSON, 5,8 s/escena en T4 |
| Qwen3.5-4B (base) | 4,21 B | No disponible | Apache-2.0 (según enlace del Hub) | Hugging Face | 10/14 TP, 95 % JSON, 34,5 s/escena en T4 |
| Penbow Editorial v1 4B GGUF | 4,21 B | No disponible | Apache-2.0 (heredada del base) | No figuran ficheros en la información disponible; se cita como versión previa | 6/14 TP, 100 % JSON, 4,4 s/escena en T4 |

Otras alternativas de edición de ficción de 4B con GGUF: no disponible.

## Limitaciones y advertencias

- Idioma: entrenado y orientado solo a inglés (`language: en`); el rendimiento en castellano u otros idiomas no está verificada.
- Dominio estrecho: la evaluación del autor se basa en 20 casos de edición de ficción; no hay métricas públicas en tareas generales de conocimiento, código o matemáticas.
- Riesgo de alucinación: aunque la precisión reportada es del 90,9 % con 1 falso positivo en 20 casos, el modelo puede inventar contradicciones narrativas o justificarlas con razonamientos incorrectos en textos ajenos al dominio de entrenamiento.
- Sesgos y contaminación: el conjunto de entrenamiento se declara libre de contaminación y verificado por un profesor, pero solo cuenta con 934 ejemplos, lo que limita la cobertura de géneros, culturas y convenciones narrativas.
- Longitud de contexto no documentada en la información disponible; la evaluación entre capítulos y manuscritos completos se hace por diferencias entre fragmentos procesados aparte, no con el manual completo en una sola pasada.
- La licencia Apache-2.0 permite uso comercial y modificación, siempre que se cumplan las condiciones de atribución y aviso de cambios; conviene verificar el cumplimiento al redistribuir pesos cuantizados.
- Inferencia en CPU: aun con la reducción de tokens, los tiempos del orden de 17 a 47 s por escena en 8 núcleos son demasiado altos para aplicaciones interactivas en tiempo real sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/incdoclytis/penbow-editorial-v2-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
