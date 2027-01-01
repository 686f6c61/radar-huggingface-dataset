# ghifi/tantular-pro

## Resumen

Tantular Pro es una distribución de Qwen/Qwen4-35B-A3B empaquetada por el autor ghifi para su uso como asistente en local orientado a documentos, análisis y código, con el indonesio como idioma prioritario. No es un modelo entrenado desde cero: los pesos son los del modelo base de Qwen y el aporte del autor se limita a un system prompt y a unos ajustes de inferencia recogidos en un `Modelfile` para Ollama. La licencia del paquete es Apache 2.0, heredada del modelo base.

El modelo se distribuye en dos variantes de contexto (`35b` con 32.768 tokens y `35b-128k` con 131.072 tokens) que comparten pesos y prompt, y está pensado para ejecutarse en servidores propios con GPU de 48 GB o más, o en equipos locales mediante Ollama. Su relevancia radica en que ofrece una configuración reproducible y verificable para tareas de oficina, generación de JSON estricto y agentes de código (Tantular Coder, OpenCode) sobre un modelo MoE de 35.000 millones de parámetros totales.

Al estar construido sobre Qwen4-35B-A3B, sus capacidades reales (razonamiento, código, multilingüismo, tool calling) son las del modelo base; la receta añade instrucciones de honestidad, formato exacto y respuesta en el idioma del usuario, además de unos ajustes de muestreo recomendados por Qwen para el modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen4-35B-A3B); detalles internos no disponibles |
| Parametros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | No disponible (MoE; el nombre sugiere ~3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | 32.768 tokens (`35b`); 131.072 tokens (`35b-128k`) |
| Tipos de cuantizacion | No disponible (Ollama descarga el modelo ya cuantizado, ~37 GB) |
| Idiomas soportados | Indonesio (id) y inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Modelfile de Ollama (los pesos los descarga Ollama desde su librería) |

## Arquitectura y entrenamiento

Tantular Pro no introduce entrenamiento propio: reutiliza íntegramente los pesos de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales. El autor declara explícitamente que "no es un modelo entrenado de nuevo" y que las habilidades básicas provienen de Qwen. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO.

La innovación del paquete es la receta: un `Modelfile` con un system prompt que fija respuesta en el idioma del usuario con indonesio profesional, formato exacto bajo petición (por ejemplo, JSON sin texto adicional), instrucciones antiinvención (no inventar cifras, nombres, fuentes, código ni resultados de tests), contexto configurable (32K o 128K), longitud máxima de respuesta de 16.384 tokens incluyendo razonamiento y ajustes de muestreo (temperatura 1.0, top-p 0.95, top-k 20) que Qwen recomienda para el modo de razonamiento. Las aplicaciones que envían su propio system prompt (Tantular Coder, OpenCode) sustituyen la receta.

## Capacidades

- Generación de texto y razonamiento en modo thinking (la longitud máxima de 16.384 tokens incluye el razonamiento).
- Generación y completado de código: el autor midió 87-89/100 en tareas de completado corto en Python y JavaScript con razonamiento activado.
- Tareas de oficina y formato estricto: 30/30 en un conjunto propio de 10 tareas ejecutadas 3 veces cada una, con validación programática.
- Respuesta en el idioma del usuario, con indonesio claro y profesional como idioma prioritario.
- Cumplimiento de formatos exactos bajo petición (JSON sin envoltorio, por ejemplo).
- Integración con herramientas de agente de código (Tantular Coder, OpenCode) mediante el endpoint compatible de Ollama.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información proporcionada; cualquier soporte de function calling dependería del modelo base Qwen4-35B-A3B.

## Casos de uso

- Agente de código en local con OpenCode: el modelo se expone vía Ollama en `127.0.0.1:11435` tras un túnel SSH a un servidor con GPU de 48 GB; OpenCode lo descubre en `/models` y se le restringe edición y shell con `effect: ask` para revisar cada cambio antes de aplicarlo.
- Redacción de documentos y análisis en indonesio: el system prompt fija respuesta en el idioma del usuario con registro profesional, adecuado para borradores de correos, informes y resúmenes en organizaciones indonesias.
- Generación de JSON estricto para pipelines: la receta pide "exactamente el formato solicitado", lo que reduce la necesidad de saneado posterior en integraciones con APIs o ETL.
- Completado de código asistido en un repositorio: con la variante `35b-128k` (131.072 tokens de contexto) y razonamiento activado, el modelo puede recibir bloques extensos de código y archivos múltiples en una sola ventana.
- Servidor compartido para varios desarrolladores: Ollama en un servidor con A40 de 48 GB o A100 de 80 GB sirve el modelo con latencia aceptable a varios clientes conectados por túnel SSH, sin exponer Ollama a internet.
- Tareas de extracción de datos sin invención: las instrucciones antiinvención y la temperatura recomendada de Qwen para modo thinking ayudan a evitar cifras o resultados fabricados en tareas de resumen y extracción.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Oficina y formato (10 tareas, 3 ejecuciones) | Tantular Pro 30/30; Qwen4-35B-A3B sin receta 26/30 |
| Completado corto (50 Python + 50 JS), razonamiento off, 768 tokens | 68/100 |
| Completado corto, razonamiento on, 16.384 tokens, temperatura 0 | 87/100 y 89/100 (dos ejecuciones) |
| Misma receta enviada a Qwen4 alojado | 91/100 |
| Qwen4 alojado sin receta, 768 tokens, temperatura 0 | 86/100 |
| Gemini Neon (referencia) | 96/100 |
| Gemini Helium (referencia) | 97/100 |
| Tareas difíciles de código en Tantular Coder (12 tareas, 3 ejecuciones) | Pesos base: 16/36 (6/12, 4/12 y 6/12); resultado de Tantular Pro no disponible |

Los datos son pruebas pequeñas del propio autor (diciembre de 2026) y deben tratarse como indicativas: las puntuaciones pueden variar algunos puntos entre ejecuciones y la diferencia entre 91 y 86 en la prueba alojada no es estadísticamente significativa (McNemar exacto p = 0,18). Las comparaciones con Gemini se hicieron en otros servidores y sin system prompt.

## Requisitos de hardware

- VRAM: ~25 GB de memoria de GPU para la variante `35b` (32K) y ~28 GB para `35b-128k` (128K), medidos por el autor en una A100 de 80 GB con Ollama 0.40.26 y una petición a la vez.
- RAM del sistema: ~14 GB adicionales de memoria normal en las mediciones del autor.
- GPU probadas: NVIDIA A100 (80 GB) y NVIDIA A40 (48 GB). No se han probado tarjetas más pequeñas.
- No cabe en GPU de consumo típica (RTX 4090, 24 GB) para la variante de 35B completa según las cifras reportadas; el autor indica que tarjetas inferiores no han sido probadas y existe una versión menor (Tantular) para portátiles.
- Despliegue: Ollama es el método oficial (`ollama run ghifidanukusumo/tantular-pro:35b` o la variante `35b-128k`), o compilar el `Modelfile` localmente con `ollama create`. No se documenta soporte de vLLM, llama.cpp o TGI.
- Latencia y throughput: no disponibles; solo se indica que las mediciones se hicieron con una petición concurrente a la vez y que más peticiones simultáneas requieren más memoria.
- Pesos: Ollama descarga aproximadamente 37 GB desde su librería.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Distribución | Notas |
|---|---|---|---|---|---|
| Tantular Pro | 35B (MoE) | 32K / 128K | Apache 2.0 | Ollama | Receta sobre Qwen4-35B-A3B |
| Qwen4-35B-A3B (base) | 35B (MoE) | No disponible | Apache 2.0 | Hugging Face / Ollama | Pesos originales sin system prompt ni ajustes |
| Tantular (versión pequeña) | No disponible | No disponible | No disponible | Hugging Face / Ollama | Pensado para portátiles, mismo autor |
| Gemini Neon / Helium | Cerrado | No disponible | Propietaria | API | 96-97/100 en la prueba de código del autor |

## Limitaciones y advertencias

- No es un modelo nuevo: todas las capacidades y sesgos provienen de Qwen/Qwen4-35B-A3B. La receta solo cambia el comportamiento superficial.
- Riesgo de alucinación: las instrucciones antiinvención reducen, pero no eliminan, la posibilidad de que el modelo fabrique cifras, fuentes, código o resultados de tests.
- Idiomas limitados a indonesio e inglés según la model card; no está documentado el rendimiento en castellano ni en otros idiomas.
- Restricción significativa de contexto: la ventana efectiva depende de la variante (32K o 128K) y el máximo de salida es 16.384 tokens, que incluye el razonamiento en modo thinking.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar la licencia y condiciones del modelo base Qwen4-35B-A3B por si añade términos adicionales.
- Seguridad operativa: Ollama no pide contraseña por defecto; el autor recomienda túnel SSH y no exponer el puerto 11434. En OpenCode, la configuración por defecto permite editar archivos y ejecutar shell sin preguntar; se recomienda añadir `opencode.json` con `effect: ask`.
- Costes: un servidor alquilado con GPU de 48 GB genera gasto aunque esté inactivo.
- Datos de rendimiento limitados: los benchmarks son del propio autor, con muestras pequeñas, ejecuciones únicas en la mayoría de los casos y diferencias no significativas entre algunas configuraciones.
- No hay pruebas con GPU de consumo publicadas por el autor; desplegar en tarjetas de menos de 48 GB es terreno no verificado.
- Descargas y likes a cero en Hugging Face en el momento de la consulta: el proyecto es muy reciente y con poca validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghifi/tantular-pro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión pequeña Tantular: https://huggingface.co/ghifi/tantular
- Página en Ollama: https://ollama.com/ghifidanukusumo/tantular-pro
- Ollama (instalación): https://ollama.com
- Tantular Coder (GitHub): https://github.com/ghifiardi/tantular-coder
- OpenCode (descarga): https://opencode.ai/download
- Instrucciones detalladas de uso en la nube (inglés): https://tantular.ai/research/tantular-pro/en#cloud
- Instrucciones detalladas de uso en la nube (indonesio): https://tantular.ai/research/tantular-pro#cloud
