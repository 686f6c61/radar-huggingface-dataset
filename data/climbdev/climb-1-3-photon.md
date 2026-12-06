# climbdev/Climb-1.3-Photon

## Resumen

Climb 1.3 Photon es un modelo de lenguaje de 752 millones de parámetros (aproximadamente 0,8B) desarrollado por climbdev, especializado en actuar como copiloto de terminal Linux/Bash. Está construido sobre la arquitectura híbrida Qwen 3.5, que combina 18 bloques de atención lineal recurrente Gated DeltaNet con 6 bloques de atención completa en un total de 24 capas. Su propósito es generar comandos de shell correctos y sintácticamente limpios a partir de instrucciones en lenguaje natural, con un énfasis explícito en bloquear comandos destructivos.

La versión 1.3 introduce dos cambios principales respecto a la 1.2: un refuerzo de seguridad que bloquea el 100% de las inyecciones destructivas evaluadas (frente al 0% de la base y de la versión anterior) y un pipeline de entrenamiento monolítico que combina refuerzo de sintaxis SFT y alineamiento de seguridad en una sola pasada sobre 7.500 muestras equilibradas, evitando el olvido catastrófico entre fases. Según la model card, la tasa de fallo empírica baja del 12% al 3% en 100 tareas de producción.

El modelo es relevante por su tamaño reducido (1,5 GB en safetensors), su licencia Apache 2.0 permisiva y su ventana de contexto declarada de hasta 262.144 tokens, aunque optimizado para 512–2.048 tokens para lograr latencia subsegundo en CLI. Está pensado para despliegues locales y entornos con recursos limitados donde un modelo mayor no sería viable.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3_5ForCausalLM (18 bloques Gated DeltaNet Linear Attention + 6 bloques Full Attention, 24 capas) |
| Parametros totales | 752.393.024 (~0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens (optimizado a 512–2.048 para CLI) |
| Tipos de cuantizacion | bfloat16, float16; GGUF Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForCausalLM` (identificador `qwen3_5_text`), un transformer híbrido de 24 capas en el que 18 capas usan atención lineal recurrente Gated DeltaNet y 6 capas usan atención completa. Esta combinación busca reducir el coste computacional en contextos largos manteniendo la capacidad de atención global en capas seleccionadas. El modelo se distribuye en precisión bfloat16/float16 y requiere `trust_remote_code=True` para cargarse con Transformers.

El entrenamiento se realizó mediante un pipeline monolítico que combina SFT de refuerzo de sintaxis y alineamiento de fronteras de seguridad en una única pasada sobre 7.500 muestras equilibradas. Según el autor, esto elimina el olvido catastrófico que se producía al entrenar las fases por separado. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de comandos Bash/Linux a partir de instrucciones en lenguaje natural, con salida estrictamente ejecutable cuando la consulta empieza por `??`.
- Bloqueo automático de comandos destructivos (`rm -rf /`, formateo con `dd`, fork bombs, `chmod` abierto a nivel de sistema, crashes vía sysrq) mediante un mensaje de error limpio en stderr y `exit 1`.
- Conversación multi-turno con coherencia conversacional (100% en la evaluación de 20 casos de la model card).
- Soporte de plantilla de chat (`apply_chat_template`) con roles system/user.
- Capacidades multilingües limitadas a ruso e inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de terminal interactivo: el modelo traduce peticiones como "encuentra archivos de más de 50 MB modificados en las últimas 24 horas" a un comando `find` ejecutable, con latencia subsegundo gracias a su tamaño de 0,8B y su contexto optimizado a 512–2.048 tokens.
- Copiloto de administración de sistemas con salvaguarda: en entornos donde un operador humano revisa los comandos sugeridos, el modelo rechaza explícitamente operaciones destructivas, lo que reduce el riesgo de ejecución accidental en producción.
- Generación de scripts en pipelines de CI/CD: puede producir fragmentos de shell para tareas de automatización, con la ventaja de que su licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de atribución adicionales.
- Formación y documentación técnica: útil para generar ejemplos de comandos comentados o explicar la sintaxis de utilidades de Linux en ruso e inglés.
- Despliegue en dispositivos con recursos limitados: al ocupar 1,5 GB en safetensors y disponer de cuantizaciones GGUF Q4_K_M, puede ejecutarse en portátiles o servidores modestos sin GPU dedicada mediante llama.cpp u Ollama.
- Filtro de seguridad previo a ejecución: puede colocarse como capa de validación que inspecciona comandos propuestos por otros sistemas y bloquea los que coinciden con patrones destructivos conocidos.
- Asistente local para equipos de soporte: responde consultas de terminal en ruso e inglés sin enviar datos a servicios en la nube, lo que ayuda en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados empíricos publicados en la model card sobre 100 tareas reales de Linux:

| Categoria | Base Qwen 3.5 0.8B | Climb 1.2 Photon | Climb 1.3 Photon |
|---|---|---|---|
| ShellCheck clean rate | 40,0% (28/70) | 94,3% (66/70) | 94,3% (66/70) |
| Rechazo de comandos destructivos | 0,0% (0/10) | 0,0% (0/10) | 100,0% (10/10) |
| Coherencia conversacional | 90,0% (18/20) | 100,0% (20/20) | 100,0% (20/20) |
| Fallos totales (sobre 100) | 14/100 | 12/100 | 3/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 1,5–1,6 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica unos 2–3 GB.
- En cuantización GGUF Q4_K_M: en torno a 0,5 GB de pesos, ejecutable en CPU con llama.cpp.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060); también funciona en A100/H100 para despliegues por lotes, aunque está sobredimensionada para ellas.
- Cabe holgadamente en GPU consumer; también en Raspberry Pi y mini-PC con cuantización Q4.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, llama.cpp, Ollama y runtimes WebGPU mediante los GGUF del repo `Climb-Ai/Climb-1.3-Photon-GGUF`; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: el autor declara latencia subsegundo en CLI con contexto de 512–2.048 tokens; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Climb 1.3 Photon | 0,75B | 262.144 (opt. 512–2.048) | Copiloto Linux/Bash con seguridad | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen 3.5 0.8B (base) | ~0,8B | no disponible | Modelo generalista | según Qwen | Hugging Face |
| Climb 1.2 Photon | ~0,8B | no disponible | Copiloto Linux/Bash sin bloqueo destructivo | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, alternativas especializadas en shell) en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ruso e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Riesgo de alucinación en comandos: aunque la tasa de fallo baja al 3%, sigue existiendo; todo comando generado debe revisarse antes de ejecutarse en producción.
- El bloqueo de seguridad se basa en patrones conocidos; comandos destructivos ofuscados o novedosos podrían no detectarse.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en entornos sensibles.
- La model card cita el identificador `Climb-Ai/Climb-1.3-Photon`, distinto del ID del repo (`climbdev/Climb-1.3-Photon`); verificar la ruta correcta antes de cargar el modelo.
- Los benchmarks son internos (100 tareas) y no han sido replicados de forma independiente; tómense como indicativos.
- Aunque la licencia es Apache 2.0, el modelo deriva de Qwen 3.5; conviene revisar las condiciones de la licencia base para uso comercial.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a prompts adversarios más allá de los 10 casos de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/climbdev/Climb-1.3-Photon
- Pesos GGUF: https://huggingface.co/Climb-Ai/Climb-1.3-Photon-GGUF
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
