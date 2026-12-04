# msdqn/bonfold-agent-0.6b-GGUF

## Resumen

BonFold Agent 0.6B (GGUF) es un ajuste fino del modelo Qwen3-0.6B desarrollado por el usuario msdqn para la aplicación BonFold, una app de seguimiento de recibos y gastos que funciona íntegramente en el dispositivo. El modelo no es un asistente conversacional general: está especializado en interpretar peticiones del usuario y emitir llamadas a las herramientas (tool calling) internas de BonFold, como registrar gastos e ingresos, leer recibos, consultar presupuestos, objetivos y préstamos, o modificar y eliminar registros. Toda la inferencia ocurre en local, sin envío de datos a servidores, lo que lo convierte en una pieza pensada para privacidad y funcionamiento offline.

Con 596 millones de parámetros (aproximadamente 0,6B), el modelo deriva de la arquitectura transformer densa de Qwen3-0.6B y se distribuye en formato GGUF con cuantización Q4_K_M generada mediante llama.cpp, lo que reduce el peso del repositorio a unos 0,4 GB y permite ejecutarlo en hardware de consumo. Soporta siete idiomas (inglés, indonesio, alemán, francés, neerlandés, italiano y español) y se publica bajo licencia Apache 2.0, heredada del modelo base.

Su relevancia radica en el nicho: demuestra un patrón de especialización de modelos pequeños para agentes de dominio cerrado con tool calling, donde el contexto y el catálogo de herramientas están fijados por la aplicación anfitriona. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y su evaluación se limita a un banco de pruebas propietario del autor (BonFold agent bench), sin resultados en benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, generada con llama.cpp) |
| Idiomas soportados | en, id, de, fr, nl, it, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 596 millones de parámetros. El ajuste se realizó mediante LoRA de rango 16 con MLX, calculando la pérdida únicamente sobre los turnos del asistente (loss enmascarada sobre las respuestas del modelo, no sobre el prompt de sistema ni los turnos de usuario). El conjunto de entrenamiento consistió en 2.600 conversaciones sintéticas de uso de herramientas en siete idiomas, orientadas al catálogo de herramientas de BonFold. Posteriormente se cuantizó a Q4_K_M con llama.cpp para su distribución en GGUF.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset más allá del recuento de conversaciones, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias: el modelo hereda la arquitectura del base y añade únicamente el comportamiento de agente especializado. La model card indica explícitamente que el modelo espera el system prompt y el catálogo de herramientas de BonFold, y que no debe usarse como modelo de chat general.

## Capacidades

- Tool calling / function calling restringido al catálogo de herramientas de BonFold: alta de gastos e ingresos, lectura de recibos, consulta de presupuestos, objetivos y préstamos, y modificación o borrado de registros.
- Interpretación de peticiones en lenguaje natural para traducirlas en llamadas estructuradas con argumentos.
- Multilingüe en siete idiomas: inglés, indonesio, alemán, francés, neerlandés, italiano y español.
- Ejecución on-device: el modelo está diseñado para correr en local sin conexión a servidores.
- No es un modelo de chat general ni de razonamiento abierto; su uso está acotado al dominio de la app BonFold.
- No se documentan capacidades de visión, audio, modo thinking explícito ni razonamiento multi-paso fuera del flujo de herramientas.

## Casos de uso

- Registro de gastos por voz o texto en la app BonFold: el modelo recibe la petición del usuario y emite la llamada de herramienta con los argumentos correctos (importe, categoría, fecha), aprovechando su entrenamiento específico sobre ese esquema.
- Digitalización de recibos en local: a partir de la petición del usuario, el modelo invoca la herramienta de lectura de recibos y estructura los datos extraídos en el registro correspondiente, sin salir del dispositivo.
- Consulta de presupuestos y objetivos: el usuario pregunta por el estado de su presupuesto mensual y el modelo genera la llamada de consulta adecuada y presenta el resultado dentro del flujo de la app.
- Gestión de préstamos y deudas: el modelo permite crear, consultar y modificar registros de préstamos mediante instrucciones en lenguaje natural en cualquiera de los siete idiomas soportados.
- Corrección y borrado de registros: el usuario puede pedir que se elimine o modifique un gasto mal introducido, y el modelo emite la herramienta de actualización o borrado con los argumentos correctos.
- Asistente financiero offline para dispositivos de gama baja: al pesar unos 0,4 GB en Q4_K_M y derivar de un modelo de 0,6B, es viable integrarlo en apps móviles o de escritorio con recursos limitados, manteniendo la privacidad de los datos financieros del usuario.
- Localización de la experiencia: al cubrir siete idiomas, la app puede ofrecer el mismo flujo de agente financiero a usuarios de distintos mercados sin modelos adicionales.

## Benchmarks y rendimiento

Los únicos datos publicados son los del banco de pruebas propietario del autor (BonFold agent bench y comprobaciones de argumentos de BonFold):

| Conjunto de prueba | Resultado |
|---|---|
| Conjunto principal (Main set) | 41 de 44 |
| Conjunto reservado (Held-out set) | 22 de 25 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores miden exclusivamente el desempeño en la tarea de tool calling de BonFold y no son comparables con evaluaciones generales.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4-0,5 GB con cuantización Q4_K_M, más el overhead del runtime y del contexto; en la práctica, menos de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; no requiere A100 ni H100. Funciona en CPU sin GPU dedicada.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPU integradas y en hardware móvil (Apple Silicon, SoC ARM) mediante runtimes ligeros.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; también puede servirse con runtimes compatibles con GGUF. La model card menciona endpoints_compatible como etiqueta, pero no se detalla una configuración de servidor concreta.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia baja en hardware de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BonFold Agent 0.6B (GGUF) | 596 M | no disponible | Tool calling de dominio cerrado (finanzas on-device) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3-0.6B (base) | 596 M | no disponible en esta ficha | Modelo generalista de chat y razonamiento | Apache 2.0 | Hugging Face |
| Otros ajustes pequeños de tool calling | no disponible | no disponible | Variable | Variable | Variable |

La comparación más directa es con su modelo base Qwen3-0.6B: BonFold Agent hereda su tamaño y licencia, pero sustituye el comportamiento generalista por un agente especializado que solo funciona correctamente con el system prompt y el catálogo de herramientas de BonFold. No se dispone de datos de benchmarks comunes que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo no es un chat general: fuera del contexto de BonFold (system prompt y catálogo de herramientas) su comportamiento no está garantizado y probablemente degrade.
- Riesgo de alucinación en los argumentos de las herramientas: aunque el autor reporta 41/44 y 22/25 en sus pruebas, sigue habiendo errores en un porcentaje no despreciable de casos, lo que exige validación de los argumentos antes de ejecutar acciones financieras irreversibles (borrados, modificaciones).
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos sintéticos, puede reflejar los sesgos de la generación sintética y del modelo base.
- Limitaciones de idioma: aunque declara siete idiomas, no se publican métricas por idioma, por lo que el rendimiento podría ser desigual entre ellos.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que dificulta planificar conversaciones largas o catálogos de herramientas extensos.
- Datos de entrenamiento sintéticos y volumen reducido (2.600 conversaciones): riesgo de sobreajuste al esquema concreto de BonFold y escasa generalización a variaciones del catálogo de herramientas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene cero descargas y cero likes, sin validación por parte de la comunidad.
- En producción, conviene tratar las salidas como propuestas de llamada a herramienta sujetas a validación de esquema y a confirmación del usuario en operaciones destructivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msdqn/bonfold-agent-0.6b-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
