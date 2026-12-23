# HarleyCooper/Substrate-Pi5

## Resumen

Substrate-Pi5 es un repositorio de reproducibilidad publicado por HarleyCooper que documenta la ejecución de Inkling 2 Mini (modelo de Thinking Machines, arquitectura mixture-of-experts con soporte de tool calling) sobre una Raspberry Pi 5 de 16 GB con CPU ARM de 64 bits, sin GPU ni CUDA. No contiene pesos: el checkpoint original (GGUF de 10.318.961.728 bytes en cuantización IQ2_XXS) se descarga del publicador, y este repositorio aporta el runtime (fork de llm.asm), las notas de instalación, las figuras y los resultados medidos.

El interés actual reside en dos frentes. Por un lado, demuestra inferencia MoE real en hardware de bajo consumo mediante memory mapping del GGUF y page cache de Linux sobre un SSD NVMe de 1 TB. Por otro, incluye un estudio independiente sobre enrutamiento recurrente de expertos en una NVIDIA L4 (312 prompts controlados, con el experto 124 de la capa 17 seleccionado en 16.866 de 16.866 posiciones en las dos primeras pasadas y solo 21 en la tercera), orientado a reducir residencia de expertos en memoria.

La relevancia práctica es experimental: los tiempos medidos (74,36 s hasta selección de herramienta y 217,48 s hasta la respuesta final en una consulta real a GitHub) muestran que el sistema es viable como prueba de concepto, no como servicio interactivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (modelo base Inkling 2 Mini); runtime Substrate sobre ggml |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (capacidad reportada por el servidor; solo se probaron interacciones cortas) |
| Tipos de cuantizacion | IQ2_XXS (GGUF de 10.318.961.728 bytes) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (no incluido en el repositorio; se descarga del publicador) |

## Arquitectura y entrenamiento

El modelo subyacente, Inkling 2 Mini, es un mixture-of-experts. El repositorio no documenta su entrenamiento (tokens, composición del dataset, RLHF/DPO): esa información corresponde a la model card del publicador y no está disponible aquí. Lo que sí se detalla es el mecanismo de ejecución: el runtime Substrate (fork de llm.asm) mapea el GGUF en memoria, omite el prefetch completo del fichero y deja que Linux cargue páginas bajo demanda desde el SSD; las operaciones matriciales las realiza la CPU ARM mediante ggml, con dos workers ARM y una única ranura de inferencia.

La innovación destacada es el enrutamiento de expertos. En el estudio con NVIDIA L4 sobre 312 prompts controlados, el experto 124 de la capa 17 concentró el 100 % de las selecciones en las pasadas uno y dos y solo 21 en la tercera, lo que sugiere un patrón de residencia estructural aprovechable. Aprendiendo rankings de expertos con 52 prompts y prediciendo ocho identificadores por visita según capa y pasada, se cubrió el 42,395 % de las selecciones en capas repetidas sobre 260 prompts adicionales, frente al 39,566 % usando solo la capa; en la capa 17 la cobertura subió del 36,834 % al 56,249 %. El cálculo ignora el coste de cambiar la lista y los ahorros de memoria y velocidad siguen sin medirse.

## Capacidades

- Generación de texto en inglés con razonamiento multi-turno (historial gestionado por el cliente, Hermes Agent).
- Tool calling / function calling: el modelo selecciona herramientas (`github_push` en la prueba documentada) y redacta la respuesta final a partir del evento devuelto.
- Razonamiento multi-paso dentro de una conversación con resultado de herramienta intercalado.
- Ejecución íntegra en CPU ARM64 sin CUDA ni GPU, con pesos en disco accedidos por page cache.
- Capacidad de routing de expertos observable y exportable como trazas (archivo de replay con inputs controlados, token IDs y resultados).
- El modelo original soporta otras modalidades, pero esta demostración cubre únicamente texto.

## Casos de uso

- Demostración de inferencia MoE en Raspberry Pi 5: validar que un GGUF de 10,32 GB puede ejecutarse en un dispositivo de 16 GB de RAM con CPU ARM y SSD NVMe, usando memory mapping y page cache en lugar de cargar los pesos completos en memoria.
- Agente con herramientas externas en el borde: el patrón Pi (inferencia) + portátil (cliente con herramientas) + servicios externos (GitHub) permite construir asistentes que consultan APIs reales aunque el cómputo resida en hardware de bajo consumo.
- Reproducción de investigación sobre enrutamiento de expertos: el archivo de replay (SHA-256 `1e4aa3587659ccc4a8c181d610b6e2438994b9a124ededa2e30878dfdc84bc91`) permite repetir el análisis de selección por capa y pasada con NumPy.
- Estudio de residencia de expertos en memoria: comparar residencia estructural derivada del calendario de ejecución con residencia adaptativa basada en cargas recientes bajo presupuestos iguales de memoria y transferencia.
- Pruebas de determinismo de herramientas: la primera comprobación usó una multiplicación entera con respuesta conocida de forma independiente (391, y después 17 y 23), útil para validar el bucle de tool calling antes de pasar a fuentes de datos externas.
- Evaluación de latencia en entornos sin GPU: medir coste real de prompt, reutilización de caché y longitud de generación en un caso de consulta a eventos de repositorio con resultado histórico verificable.
- Docencia y prototipado de sistemas LLM en ARM: el repositorio aporta código fuente, notas de instalación y pruebas para montar el runtime desde cero en Linux AArch64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni GSM8K). Sí hay mediciones de latencia de una consulta real a GitHub:

| Intervalo medido | Segundos | Posiciones evaluadas | Actualizaciones de perfil |
|---|---:|---:|---:|
| Petición hasta selección de herramienta | 74,36 | 119 | 5 |
| Herramienta GitHub en el portátil | 2,09 | — | — |
| Tras resultado de herramienta hasta respuesta | 217,48 | 335 | 34 |
| Suma | 293,93 | 454 | 39 |

Las duraciones excluyen el coste de muestreo. El total (casi cinco minutos) es una restricción importante para uso interactivo; la reutilización de caché, el tamaño del prompt y la longitud de generación afectan al resultado.

En el estudio de enrutamiento (NVIDIA L4, 312 prompts controlados) se reportan tasas de selección: experto 124 de la capa 17 en 16.866 de 16.866 posiciones en las pasadas uno y dos, y 21 en la pasada tres. La cobertura de predicción de ocho IDs por visita fue del 42,395 % frente al 39,566 % con solo capa.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en la configuración demostrada (CPU ARM64, sin CUDA ni GPU); requiere 16 GB de RAM en la Raspberry Pi 5 para páginas activas, estado de atención, tensores intermedios y procesos del sistema.
- Almacenamiento: SSD NVMe de 1 TB en la Pi, con el GGUF de 10.318.961.728 bytes accedido mediante memory mapping y page cache de Linux.
- GPU recomendadas: no aplica para la demostración en Pi; el estudio de enrutamiento se ejecutó en una NVIDIA L4. No hay datos para otras GPU.
- Cabe en GPU de consumo: no disponible (no se han publicado mediciones).
- Opciones de despliegue: runtime Substrate (fork de llm.asm) sobre ggml con dos workers ARM y una ranura de inferencia; el GGUF IQ2_XXS está disponible también en el repositorio de bartowski. El servidor se expone en loopback de la Pi y se accede por reenvío de puertos SSH sobre Tailscale con API autenticada.
- Latencia y throughput estimados: 293,93 s en total para 454 posiciones evaluadas en la consulta documentada (74,36 s hasta tool selection y 217,48 s hasta la respuesta), con 39 actualizaciones de perfil. No hay cifras de throughput publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Substrate-Pi5 (runtime sobre Inkling 2 Mini) | no disponible | 65.536 tokens | 293,93 s en 454 posiciones (Pi 5, CPU ARM) | MIT | Repositorio de código y resultados; pesos no incluidos |
| Inkling 2 Mini (original, Thinking Machines) | no disponible | no disponible | no disponible | no disponible en esta informacion | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Inkling 2 Mini GGUF (bartowski) | no disponible | no disponible | no disponible | no disponible en esta informacion | Hugging Face (bartowski/Inkling-2-Mini-GGUF) |
| llm.asm (proyecto base) | no disponible | no disponible | no disponible | no disponible en esta informacion | GitHub (alesha-pro/llm.asm) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos MoE ejecutables en CPU ARM o en dispositivos de 16 GB), más allá de las variantes del propio Inkling 2 Mini listadas arriba.

## Limitaciones y advertencias

- El repositorio no contiene pesos, fine-tunes, adapters ni endpoints de inferencia; hay que descargar el checkpoint original del publicador.
- Licencia MIT del repositorio de runtime; la licencia del modelo base no se especifica en la información disponible y debe verificarse antes de uso comercial.
- Solo se probaron interacciones cortas pese a la capacidad de 65.536 tokens reportada por el servidor; el comportamiento con contextos largos no está validado.
- Latencia muy alta para uso interactivo (casi cinco minutos en la consulta de ejemplo); no hay mediciones de throughput.
- La demostración cubre únicamente texto; las otras modalidades del modelo original no se han probado.
- Los resultados de enrutamiento provienen de un subconjunto controlado (312 prompts, más 52 de aprendizaje y 260 de evaluación) y el propio autor indica que los ahorros de memoria y la velocidad de inferencia siguen sin medirse.
- La cobertura de predicción de expertos (42,395 %) ignora el coste de cambiar la lista de expertos residentes.
- Riesgo de alucinación y sesgos: no hay evaluación publicada en esta información; la respuesta de ejemplo se apoya en el JSON de la herramienta y en instrucciones explícitas del cliente.
- Dependencias del entorno: el cliente (Hermes Agent) gestiona historial, herramientas y acceso a red; las consultas a GitHub requieren permisos y conectividad.
- Idiomas: solo inglés.
- El estudio de enrutamiento se realizó en una NVIDIA L4, no en la Raspberry Pi; no debe asumirse que los patrones de selección se trasladen sin verificación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HarleyCooper/Substrate-Pi5
- Código del estudio y replay: https://github.com/HarleyCoops/Substrate/tree/f320b3eeeaf96be8ba3e5530ceffef2bb32aa28c/00-engine/inkling2/e124
- Trazas controladas (replay): https://huggingface.co/HarleyCooper/Substrate-Pi5/resolve/main/results/e124/Substrate-E124-replay.zip
- Código en la revisión congelada: https://github.com/HarleyCoops/Substrate/tree/0623d3b99d165e83fd046dfc883269f6a93b167b
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de bartowski: https://huggingface.co/bartowski/Inkling-2-Mini-GGUF
- Proyecto base llm.asm: https://github.com/alesha-pro/llm.asm
