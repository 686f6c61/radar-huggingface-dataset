# mlboydaisuke/MiniCPM5-2B-LiteRT

## Resumen

MiniCPM5-2B-LiteRT es la conversion al formato LiteRT-LM (`.litertlm`) del modelo openbmb/MiniCPM5-2B, un modelo denso de 2.500 millones de parametros desarrollado por OpenBMB y publicado en septiembre de 2026. La conversion la mantiene el usuario mlboydaisuke y esta pensada para inferencia on-device con el runtime LiteRT-LM de Google, orientado a dispositivos edge como telefonos moviles (Android e iOS), Mac con Apple Silicon y equipos de escritorio.

El modelo base es un transformer denso de 42 capas con hidden size 2048, atencion GQA 16:2, embeddings no atados de 130.000 tokens y una ventana de contexto nativa de 131.000 tokens. Su rasgo distintivo es el razonamiento hibrido: un unico checkpoint puede responder directamente o razonar internamente antes de contestar, controlado mediante el interruptor `enable_thinking` de la plantilla de chat.

La relevancia de esta ficha radica en que demuestra que un modelo de razonamiento de 2.5B puede ejecutarse cuantizado en un telefono con aceleracion GPU completa (delegacion OpenCL sin operaciones rechazadas en Snapdragon SM8850) manteniendo una precision competitiva en tareas de matematicas (91 % en GSM8K con int8). El repo ocupa 12,5 GB e incluye dos variantes cuantizadas: int4 (1,55 GB) e int8 (2,60 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 42 capas, hidden 2048, GQA 16:2, embeddings no atados (130k vocab) |
| Parametros totales | 2.500 millones (2.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.000 tokens (nativa) |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en lineales, int8 embedding (1,55 GB); int8 dinamico en lineales y embedding con activaciones fp32 declaradas (2,60 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); modelo base en PyTorch/bf16 |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B de OpenBMB es un transformer denso de 42 capas con dimension oculta de 2048, atencion con query grouping 16:2 (GQA) y embeddings de 130.000 tokens no atados a la capa de salida. La ventana de contexto nativa alcanza los 131.000 tokens. La innovacion principal es el modo de razonamiento hibrido: la plantilla de chat `chat_template.jinja` expone un interruptor `enable_thinking` que decide si el modelo responde de forma directa o genera una cadena de razonamiento en un canal `thought` antes de emitir la respuesta final. El runtime LiteRT-LM separa ese canal del texto emitido al usuario.

La conversion a LiteRT-LM conserva la plantilla de chat original verbatim, declara el canal `thought` y expone el interruptor `enable_thinking` desde el runtime. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La conversion requiere litert-lm >= 0.18.0 desde el re-empaquetado del 13 de octubre de 2026; en versiones 0.17.x el turno de usuario se renderiza vacio y el paso de `tools` fallaba con un error de argumentos. El re-empaquetado de esa fecha solo modifico metadatos y plantilla: pesos, tokenizador y grafo son identicos byte a byte.

## Capacidades

- Generacion de texto en modo directo o con razonamiento interno (modo thinking) seleccionable mediante `enable_thinking`.
- Razonamiento matematico: 92 % en GSM8K con el modelo bf16 sin thinking y 91 % con la variante int8 en CPU.
- Soporte de tool calling y function calling: el paso de `tools` funciona desde el re-empaquetado de octubre de 2026 y la llamada a herramienta se parsea en litert-lm 0.18.0.
- Conversaciones multi-turno: verificado en conversaciones de tres turnos con recuperacion correcta de nombre y ciudad bajo los tres modos de thinking.
- Inferencia on-device con separacion del canal de razonamiento (`[thought] ... [/thought]`) en el runtime.
- Ejecucion en CPU y GPU (Metal en Apple Silicon, OpenCL con delegacion completa en Adreno/Snapdragon).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento en telefono movil: con la variante int4 (1,55 GB) el modelo cabe en un dispositivo Android o iOS y responde con thinking desactivado o cadenas cortas; util para consultas directas sin depender de la nube.
- Resolucion de problemas matematicos en edge: la variante int8 alcanza 91 % en GSM8K en CPU, adecuada para aplicaciones educativas o de calculo asistido que requieran razonamiento completo sin conexion.
- Agentes con tool calling en dispositivos: el runtime parsea llamadas a herramientas cuando se pasan `tools`, lo que permite integrar el modelo en flujos agenticos locales (calendario, busqueda local, automatizacion) sin servidor.
- Chat multi-turno con memoria de contexto: la ventana de 131.000 tokens y la consistencia del historial en la plantilla permiten conversaciones largas con recuperacion de datos previos, verificado en pruebas de tres turnos.
- Prototipado de aplicaciones edge con LiteRT-LM: el formato `.litertlm` y el runtime de Google simplifican el despliegue en Android, iOS y macOS con un unico artefacto y backend CPU/GPU seleccionable.
- Evaluacion de cuantizacion en produccion: la ficha documenta diferencias medibles entre int4 e int8 (precision en GSM8K, longitud y cierre de cadenas de razonamiento), lo que sirve como referencia para decidir el compromiso tamano/precision en despliegues reales.
- Inferencia en equipos de escritorio con Apple Silicon: la variante int8 (2,60 GB) supera el limite de mmap de seccion unica de apps iOS con entitlement por defecto, por lo que es la opcion para builds de escritorio o Android con razonamiento completo.

## Benchmarks y rendimiento

GSM8K (primeras 100 preguntas de test, greedy, prompt 0-shot chain-of-thought, thinking desactivado, max 2048 tokens nuevos, mismo prompt y extraccion en todas las filas):

| Configuracion | GSM8K |
|---|---|
| bf16 PyTorch (MPS), plantilla upstream | 92 % |
| int8, CPU | 91 % |
| int4, CPU | 86 % |
| int4, GPU (Metal) | 87 % |

Prueba de cordura de 8 preguntas (Apple M4 Max, CPU y GPU): ambos ficheros 8/8; bf16 PyTorch 8/8 con thinking activado o por defecto, y 6/8 con thinking forzado a desactivado. En iPhone 17 Pro, int4 obtiene 7/8 en Metal GPU (init 5,7 s) y 7/8 en CPU (init 2,2 s); el fallo es la pregunta de rima, misma respuesta que da bf16 sin thinking. En Galaxy S26 (Snapdragon SM8850, Adreno) ambos ficheros generan correctamente con delegacion OpenCL completa (1873/1873 nodos, cero operaciones rechazadas).

Modo thinking (10 preguntas GSM8K, presupuesto de 3584 tokens): bf16 cierra el razonamiento en 9/10 con cadenas de ~3.000 caracteres; int8 reproduce 9/10 con mediana de ~3.200 caracteres en CPU; int4 cierra 0/10 en CPU con mediana de ~13.700 caracteres (agota el presupuesto re-verificando). En Metal GPU con activaciones fp16 por defecto, int4 cerro 10/10 con cadenas de ~8.000 caracteres, atribuido al redondeo fp16 y no a una propiedad fiable.

## Requisitos de hardware

- VRAM/RAM para inferencia: int4 ocupa 1,55 GB en disco; int8 ocupa 2,60 GB (seccion principal de pesos de 2,33 GB).
- GPU recomendadas: Apple Silicon (M4 Max verificado), Snapdragon SM8850 con Adreno (delegacion OpenCL completa). No se especifican GPU de escritorio NVIDIA en la informacion disponible.
- Cabe en consumer GPU y en moviles: si, en iPhone 17 Pro y Galaxy S26 con la variante int4; int8 requiere build de escritorio o Android por el limite de mmap de seccion unica en iOS con entitlement por defecto.
- Opciones de despliegue: LiteRT-LM >= 0.18.0 (CPU y GPU, backends Metal y OpenCL). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: tiempos de inicializacion en iPhone 17 Pro de 5,7 s en Metal GPU y 2,2 s en CPU para int4. No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-LiteRT (int8) | 2.5B denso | 131k | 91 % (CPU) | Apache 2.0 | LiteRT-LM |
| MiniCPM5-2B-LiteRT (int4) | 2.5B denso | 131k | 86-87 % | Apache 2.0 | LiteRT-LM |
| MiniCPM5-2B bf16 (base) | 2.5B denso | 131k | 92 % (MPS) | Apache 2.0 | PyTorch |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para comparar parametros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- La variante int4 degrada el razonamiento: en modo thinking cierra 0/10 preguntas en CPU frente a 9/10 de bf16 e int8, con cadenas ~4 veces mas largas que agotan el presupuesto de tokens. Para razonamiento que deba completarse, usar int8 o desactivar thinking en int4.
- El resultado de int4 cerrando 10/10 en Metal GPU se atribuye al redondeo fp16 y no debe considerarse una propiedad fiable.
- Con thinking desactivado, el modelo bf16 obtiene 6/8 en la prueba de cordura (frente a 8/8 con thinking), por lo que los resultados sin razonamiento deben interpretarse con esa referencia.
- La plantilla de chat requiere litert-lm >= 0.18.0; en 0.17.x el turno de usuario se renderiza vacio y el paso de `tools` falla.
- El re-empaquetado de octubre de 2026 cambio el tipo de modelo y con ello los valores por defecto del ejecutor GPU del runtime; las mediciones de GPU en telefono se hicieron con los ficheros anteriores y no se repitieron.
- La variante int8 supera el limite de mmap de seccion unica de apps iOS con entitlement por defecto, por lo que no es desplegable en iOS sin configuracion adicional.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; revisar obligaciones de distribucion del modelo derivado.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-2B-LiteRT
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
