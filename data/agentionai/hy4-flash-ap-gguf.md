# agentionai/Hy4-flash-AP-GGUF

## Resumen

Hy4-flash-AP-GGUF es una cuantización en formato GGUF del modelo multimodal tencent/Hy4-flash, publicada por AgentionAI el 23 de diciembre de 2026. El modelo base es un transformer de tipo mezcla de expertos (MoE) de 218.938.353.741 parámetros totales (unos 220B), con aproximadamente 12B parámetros activos por token, y capacidad de entrada imagen-texto. Esta distribución lo convierte en un modelo de gran tamaño pero con coste computacional por token propio de un modelo mucho menor.

La relevancia de esta publicación reside en que permite ejecutar un modelo MoE de 220B en una máquina de 128 GB de memoria: el repositorio incluye dos variantes de peso (AP-Q4_K_XL de 162,5 GB y una versión "fast" de 160,7 GB con decodificación un 17% más rápida) y un proyector de visión opcional (F16, 0,97 GB). El truco de despliegue es el modo lazy de llama.cpp (`--lazy-mode on`), que mantiene en disco la tabla Engram de 63 GB y la lee bajo demanda, dejando unos 90 GB en GPU.

Además del dado de cuantización, la model card documenta mediciones internas de fidelidad frente al modelo original BF16 (divergencia KL media y de percentil 99, coincidencia de token top) y una batería de 152 tareas de agente de programación, lo que facilita evaluar el impacto real de la cuantización antes de adoptarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal (texto e imagen) |
| Parametros totales | 218.938.353.741 (≈220B) |
| Parametros activos | ≈12B por token |
| Longitud de contexto | no disponible (las mediciones de fidelidad se hicieron a contexto de 4k) |
| Tipos de cuantizacion | GGUF AP-Q4_K_XL y AP-Q4_K_XL fast (4 bits, esquema AP propio) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión F16 en GGUF aparte |

| Fichero | Tamano | Descripcion |
|---|---|---|
| `Hy4-flash-AP-Q4_K_XL.gguf` | 162,5 GB | Cuantización AP-Q4_K_XL, la más próxima al original |
| `Hy4-flash-AP-Q4_K_XL-fast.gguf` | 160,7 GB | Variante rápida, decodificación ≈1,17× |
| `mmproj-Hy4-flash-F16.gguf` | 0,97 GB | Proyector de visión opcional en F16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 220B parámetros totales y unos 12B activos por token, lo que reduce de forma drástica el coste de inferencia respecto a un modelo denso de tamaño equivalente. La model card menciona una tabla Engram de 63 GB, leída del disco con el modo lazy de llama.cpp, y un borrador integrado de decodificación especulativa denominado DFly2. Este borrador no está incluido ni soportado en los runtimes de llama.cpp, por lo que no hay decodificación especulativa disponible con estos ficheros.

Los pesos no han sido reentrenados ni afinados por AgentionAI: la cuantización reencodea los pesos oficiales de tencent/Hy4-flash mediante un codificador propio sobre los tipos de tensor estándar de llama.cpp. El proyector de visión es el codificador de visión de Tencent, convertido con el convertidor de llama.cpp sin modificar. No se publican en la model card detalles sobre composición del dataset de entrenamiento, número de tokens, proceso de RLHF/DPO ni innovaciones de atención, por lo que esos datos quedan como no disponibles.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Comprensión de imágenes en entrada: con el proyector `mmproj-Hy4-flash-F16.gguf`, el modelo describe imágenes y lee texto contenido en ellas (probado por el autor con una imagen de prueba).
- Llamada a herramientas (tool calling): soportada a través de la plantilla de chat del modelo activada con `--jinja`.
- Razonamiento separado: la model card indica que la salida de razonamiento separada funciona a través de la plantilla de chat.
- Comportamiento de agente de múltiples pasos: validado en la prueba propia del autor con 152 tareas de agente de programación.
- Capacidad multilingüe: no disponible como dato explícito en la información facilitada.
- Decodificación especulativa: limitada, ya que el borrador DFly2 del modelo base no está soportado por llama.cpp.

## Casos de uso

- Agentes de programación autónomos: la model card acredita 135 de 152 tareas resueltas en una batería interna, con unos 2.800 a 2.900 tokens generados por tarea, lo que lo hace adecuado para pipelines de resolución de issues y tareas de refactorización con uso intensivo de tool calling.
- Asistente multimodal de escritorio: con el proyector F16 se pueden enviar capturas de pantalla o fotografías acompañadas de preguntas, útil para soporte técnico que requiere leer errores en imagen o extraer texto de documentos.
- Despliegue local en estación de trabajo de 128 GB: es la configuración objetivo declarada por el autor, sin necesidad de infraestructura multi-GPU en la nube.
- Evaluación comparativa de cuantizaciones: los ficheros permiten medir el impacto de la cuantización AP frente a cuantizaciones estándar de llama.cpp mediante divergencia KL y tasa de acierto en tareas agénticas.
- Automatización interna con llama-server: la API de llama-server admite plantilla Jinja, tool calls y salida separada de razonamiento, lo que permite integrarlo como backend HTTP en flujos internos sin exposición a terceros.
- Procesamiento de documentos con texto en imagen: el autor verificó lectura de texto en imagen; sirve para extraer información de facturas o formularios escaneados cuando el contexto requerido cabe en la ventana del modelo (no pública).

## Benchmarks y rendimiento

| Metrica | AP-Q4_K_XL | AP-Q4_K_XL fast | Cuantizacion estandar de llama.cpp |
|---|---|---|---|
| Divergencia KL media (contexto 4k, texto held-out) | 10% menor | 13% mayor que AP-Q4_K_XL | linea base |
| Divergencia KL percentil 99 | 10% menor | no disponible | linea base |
| Coincidencia de token top | 87,4% | no disponible | 86,6% |
| Velocidad de decodificacion | 1× | ≈1,17× | no disponible |
| Prueba de agente de codigo (152 tareas) | 135 superadas (media de 2 ejecuciones) | 135 superadas (media de 2 ejecuciones) | no disponible |
| Tokens de salida medios por tarea | ≈2.800 | ≈2.900 | no disponible |

Las mediciones de velocidad se hicieron en una sola máquina, con el mismo build y ajustes, y sobre un build propio de llama.cpp de AgentionAI. El modelo original BF16 no se pasó por la prueba de agente de código, por lo que esos resultados no permiten comparar contra el original. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- Con `--lazy-mode on`, la tabla Engram de 63 GB permanece en disco y unos 90 GB residen en GPU; el autor indica que así cabe en una máquina de 128 GB.
- Sin `--lazy-mode on`, el modelo no cabe en una máquina de 128 GB según la model card.
- VRAM estimada para inferencia: aproximadamente 90 GB en el escenario medido por el autor (no se especifica el reparto exacto ni la GPU empleada).
- GPU recomendadas: no disponible como lista explícita; por tamaño de pesos, se requiere un sistema con al menos 90 GB de memoria de GPU, lo que queda fuera de GPU de consumo (RTX 4090 con 24 GB no es suficiente).
- Cabe en GPU de consumo: no.
- Opciones de despliegue: llama.cpp y llama-server (release b13171 probada por el autor). No se mencionan vLLM, TGI, Ollama u otros runtimes para estos ficheros.
- Ajustes de ejecución: `-ngl 99 --lazy-mode on --jinja -b 4096 -ub 4096`; para entrada de imagen es necesario subir los tamaños de batch, ya que con `-ub 512` por defecto las peticiones de imagen fallan con "Context size has been exceeded".
- Latencia y throughput: no disponible en cifras absolutas; solo se informa de la relación 1,17× entre los dos ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion disponible | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-flash-AP-GGUF (este) | ≈220B totales / ≈12B activos | no disponible | GGUF AP-Q4_K_XL y fast | Tencent Hy License 1.0 | Multimodal con proyector F16; requiere `--lazy-mode on` en 128 GB |
| tencent/Hy4-flash (original) | ≈220B totales / ≈12B activos | no disponible | BF16 en pesos completos | Tencent Hy License 1.0 | Modelo base; incluye borrador especulativo DFly2 |
| Otras cuantizaciones GGUF del mismo modelo | ≈220B totales / ≈12B activos | no disponible | GGUF estandar llama.cpp | Tencent Hy License 1.0 | Divergencia KL media un 10% mayor que AP-Q4_K_XL segun el autor |

No se dispone de datos en la información facilitada sobre modelos comparables de otros fabricantes con la misma relación parámetros totales/activos y soporte multimodal en GGUF.

## Limitaciones y advertencias

- La licencia Tencent Hy License 1.0, sección 10, exige licencia escrita adicional de Tencent si se opera un negocio de Model-as-a-Service y los ingresos de la compañía superan 50 millones de USD en 12 meses, o antes de usar el modelo en un producto con más de 100 millones de usuarios activos mensuales. El uso exclusivamente interno está exento.
- Estos ficheros son versiones modificadas de los pesos de Tencent: se convirtieron y reencodearon, por lo que no son bit-equivalentes al original.
- No se ha medido la calidad de la cuantización frente al modelo BF16 original en la batería de agente de código, por lo que la comparación frente al original queda sin resolver.
- El borrador especulativo DFly2 del modelo base no está soportado por llama.cpp, lo que reduce el rendimiento de decodificación respecto a la configuración original.
- Sin `--lazy-mode on` el modelo no cabe en una máquina de 128 GB, y el modo lazy conlleva lecturas de la tabla Engram desde disco, cuyo impacto en latencia no se detalla.
- Los tamaños de batch por defecto (`-ub 512`) provocan fallos en peticiones de imagen; hay que subirlos explícitamente.
- No se han publicado datos de sesgos, idiomas soportados, ventana de contexto ni evaluación de alucinación en la información disponible.
- Riesgo de alucinación: no existe evaluación publicada en esta ficha; la tasa de coincidencia de token top del 87,4% frente al modelo original indica que una fracción no trivial de la distribución de salida cambia por la cuantización.

## Enlaces

- Repositorio GGUF: https://huggingface.co/agentionai/Hy4-flash-AP-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Organización Tencent Hy: https://huggingface.co/tencent
- Perfil de AgentionAI: https://huggingface.co/agentionai
- Fichero de licencia: LICENSE dentro del repositorio de Hugging Face
