# banyohavlusu23/MiniCPM-V-4.7-1B-Computer-Use-GGUF

## Resumen

MiniCPM-V-4.7-1B-Computer-Use es un ajuste fino mediante LoRA del modelo vision-lenguaje MiniCPM-V-4.7-1B de OpenBMB, publicado por el usuario independiente banyohavlusu23. El modelo está especializado en la operación de escritorios: recibe capturas de pantalla y emite una línea corta de acción que invoca una única herramienta `computer_use` (clic, escritura, pulsación de tecla, desplazamiento, arrastre, espera o terminación), una acción por paso. Se distribuye en formato GGUF listo para llama.cpp, LM Studio y Ollama, con el adaptador LoRA ya fusionado.

El modelo resuelve un problema concreto: convertir un VLM pequeño y genérico en un agente de interfaz gráfica capaz de ejecutar tareas de OSWorld sobre una máquina virtual. Con 10.223.616 parámetros reales en safetensors (el autor lo denomina "1B" por convención de la familia base), el objetivo es el despliegue en hardware muy modesto: el propio autor lo entrenó en una GPU de portátil RTX 4060 con 8 GB de VRAM.

Es relevante ahora porque demuestra un flujo completo de especialización de un VLM pequeño para agentes de escritorio con recursos mínimos, pero también porque la model card documenta con honestidad sus límites: el modelo sin ajustar más grande (Qwen3.5-4B) obtiene mejores resultados que este ajuste, y las cifras absolutas son bajas. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base MiniCPM-V-4.7-1B) con adaptador LoRA fusionado |
| Parámetros totales | 10.223.616 (safetensors); el autor lo etiqueta como "1B" |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de referencia con `-c 8192`) |
| Tipos de cuantización | GGUF Q8_0 (fichero publicado); base en Q8_0 y LoRA en F16 para el setup de evaluación |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo base), GGUF (llama.cpp), LoRA GGUF (F16) |
| Pipeline | image-text-to-text |
| Dataset de entrenamiento | nvidia/ProCUA-SFT |
| Tamaño del repo | 3,8 GB |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM-V-4.7-1B, un VLM de la familia MiniCPM-V de OpenBMB que combina un codificador visual con un modelo de lenguaje y procesa pares imagen-texto. Sobre esa base se aplica un ajuste fino LoRA con rango 16, alpha 32 y dropout 0,05, aplicado a las capas de atención del modelo de lenguaje. El adaptador se fusiona en los pesos finales para el fichero GGUF publicado (tensores fusionados mantenidos en F16, 1,5 GB), y también se ofrece la variante de cargar base + LoRA en tiempo de carga.

Los datos de entrenamiento son filas de pasos construidas a partir del dataset nvidia/ProCUA-SFT, orientadas a la tarea de computer use. El entrenamiento se realizó en una única GPU de portátil RTX 4060 de 8 GB, lo que condiciona tanto el alcance del ajuste como el diseño del despliegue. La plantilla de chat incluye modo de razonamiento (etiquetas think) activado, y el autor advierte que la plantilla integrada del fichero base lo tiene desactivado, por lo que es obligatorio pasar `--chat-template-file chat_template.jinja` para reproducir el comportamiento con el que se entrenó y evaluó. El protocolo de prompt, el esquema de herramienta, la rejilla de coordenadas 0-999 y el formato de historial están fijados en `examples/run_agent.py` y coinciden con los usados en entrenamiento y evaluación (variante de prompt `action-line`).

## Capacidades

- Percepción visual de capturas de pantalla y emisión de una acción de interfaz por paso.
- Invocación de una única herramienta `computer_use` con acciones: clic, escritura, pulsación de tecla, desplazamiento, arrastre, espera y terminación.
- Razonamiento en modo thinking (etiquetas think) integrado en la plantilla de chat.
- Salida estructurada en una línea corta `Action: ...` seguida de la llamada a herramienta.
- Operación de escritorio guiada por objetivos en lenguaje natural ("Open the Downloads folder").
- Ejecución en modo simulación (dry-run) que imprime acciones sin tocar ratón ni teclado, y modo de ejecución real.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de audio, vídeo ni tool calling genérico más allá de la herramienta `computer_use`.

## Casos de uso

- Automatización de tareas repetitivas de escritorio en una VM: el modelo recibe capturas de pantalla y emite clics y pulsaciones para abrir carpetas, lanzar aplicaciones o navegar por menús, con el modo dry-run como paso previo de validación.
- Pruebas de regresión de interfaces gráficas: integrado en un pipeline de CI que arranca una VM con OSWorld y comprueba si el agente completa flujos básicos tras un cambio de UI.
- Prototipado de agentes de computer use en hardware de consumo: al caber en 8 GB de VRAM, permite iterar sobre prompts, esquemas de herramienta y formatos de historial sin acceso a GPUs de datacenter.
- Generación de datos sintéticos de trayectorias: el modelo puede producir secuencias de acciones sobre capturas que sirvan como material inicial para anotación humana o para filtrar trayectorias de otros agentes.
- Asistente de accesibilidad supervisado: con ejecución real limitada a una VM y revisión humana, puede proponer secuencias de acciones para usuarios con movilidad reducida.
- Evaluación comparativa de VLMs pequeños para agentes: sirve como línea base reproducible (harness, prompts y logs en `reports/`) frente a modelos mayores como Qwen3.5-4B en tareas de OSWorld.
- Docencia e investigación en ajuste fino eficiente: el flujo completo (LoRA rango 16 sobre base de 1B, entrenamiento en RTX 4060, exportación a GGUF) es un ejemplo reproducible de especialización de un VLM con recursos mínimos.

## Benchmarks y rendimiento

Resultados declarados por el autor en tareas de OSWorld, ejecutadas localmente en la VM Docker de OSWorld con su propio harness: 1 VM, 15 pasos por tarea, una captura por paso, thinking activado, una ejecución por cifra. `held-out-99` son 99 tareas cuyos setups iniciales se eliminaron de los datos de entrenamiento; `full 360` son las 360 tareas del subconjunto de OSWorld usado.

| Modelo | held-out-99 | full 360 | segundos/tarea |
|---|---|---|---|
| Qwen3.5-4B (base sin entrenar, Q4_K_M, T 0.6) | 12/99 | – | 224,0 |
| MiniCPM-V-4.7-1B (base sin entrenar, Q8_0, T 0.7) | 0/99 (2 fallos de setup) | – | 164,7 |
| MiniCPM-V-4.7-1B-Computer-Use (este modelo, T 0.7) | 5/99 (1 fallo de setup) | 18/360 (4 fallos de setup) | 168,8 / 176,3 |

Advertencias del propio autor sobre estas cifras: un modelo sin ajustar cuatro veces mayor (Qwen3.5-4B) supera a este ajuste (12/99 frente a 5/99); el ruido entre ejecuciones es de aproximadamente ±2 tareas (dos ejecuciones en un conjunto de desarrollo de 60 tareas resolvieron 5 y 4 tareas, compartiendo solo 1); las cifras no son comparables con el leaderboard de OSWorld, que usa 369 tareas y 50-100 pasos por tarea frente a los 15 pasos de este harness; `held-out-99` es la cifra limpia, mientras que en `full 360` 260 tareas comparten setup con datos de entrenamiento y la puntuación está inflada; los setups fallidos se cuentan como no resueltos, nunca se descartan.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 publicado y el setup base + LoRA se ejecutaron en una GPU de 8 GB (RTX 4060 Laptop). El tamaño del repo es de 3,8 GB, por lo que en Q8_0 cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: RTX 4060 Laptop (8 GB) como mínimo validado por el autor; cualquier GPU consumer con 8 GB o más debería ser suficiente en Q8_0. No se documentan requisitos para GPUs de datacenter (A100, H100) porque el modelo no los necesita.
- Cabe en GPU consumer: sí, validado en RTX 4060 Laptop de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, b12032 o superior), LM Studio, Ollama. El autor recomienda `--load-mode none` y `--cache-ram 512` para mantener baja la RAM del host en máquinas de 8 GB.
- Comandos de referencia: `llama-server -hf banyohavlusu23/MiniCPM-V-4.7-1B-Computer-Use-GGUF:Q8_0 --jinja -ngl 99 -c 8192 --port 8091`; `ollama run hf.co/banyohavlusu23/MiniCPM-V-4.7-1B-Computer-Use-GGUF:Q8_0`.
- Muestreo de referencia: temperatura 0,7, top-p 0,95, top-k 100, thinking activado, máximo 4096 tokens nuevos.
- Latencia y throughput: aproximadamente 168,8 s por tarea en held-out-99 y 176,3 s de mediana por tarea en full 360, con 15 pasos por tarea y una captura por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | held-out-99 (OSWorld) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-Computer-Use (este) | 10,2 M (etiquetado "1B") | 8192 | 5/99 | Apache 2.0 | GGUF en Hugging Face |
| MiniCPM-V-4.7-1B (base sin entrenar) | mismo | no disponible | 0/99 | Apache 2.0 (según base) | Hugging Face (OpenBMB) |
| Qwen3.5-4B (base sin entrenar) | ~4B | no disponible | 12/99 | no disponible en la información | Hugging Face |

La comparación es limitada: solo se dispone de cifras del harness propio del autor, con 15 pasos por tarea, y no de resultados en el leaderboard oficial de OSWorld. No se han proporcionado datos de otros agentes de computer use comparables.

## Limitaciones y advertencias

- El modelo sin ajustar Qwen3.5-4B obtiene 12/99 frente a 5/99 de este ajuste: el fine-tuning no cierra la brecha con un modelo mayor.
- Una sola ejecución por cifra; el ruido entre ejecuciones es de aproximadamente ±2 tareas, por lo que 5/99 debe leerse como "5, más o menos 2".
- Las cifras no son comparables con el leaderboard de OSWorld (369 tareas, 50-100 pasos) por diferencias de harness.
- En `full 360`, 260 tareas comparten setup con datos de entrenamiento, lo que infla la puntuación; la cifra limpia es `held-out-99`.
- Debilidad conocida: el modelo a menudo se detiene demasiado pronto o no termina la tarea, llama a `terminate` antes de alcanzar el objetivo y rara vez completa tareas multi-paso en aplicaciones de oficina.
- Los fallos de setup de tarea se cuentan como no resueltos y contribuyen con un 0 al denominador.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación en la interpretación de capturas y en la elección de coordenadas; el protocolo fija una rejilla 0-999 que debe respetarse.
- Es un modelo no oficial, no afiliado ni respaldado por OpenBMB; es un derivado de su modelo base.
- El modo de ejecución real controla ratón y teclado: el autor recomienda usarlo únicamente en una VM.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y tenerse en cuenta la licencia del modelo base.
- La plantilla de chat integrada del fichero base tiene el thinking desactivado; es obligatorio usar `chat_template.jinja` para reproducir el comportamiento evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/MiniCPM-V-4.7-1B-Computer-Use-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/ProCUA-SFT
- Referencia arXiv citada en los tags: arxiv:2606.17321 (no verificada en la información disponible)
