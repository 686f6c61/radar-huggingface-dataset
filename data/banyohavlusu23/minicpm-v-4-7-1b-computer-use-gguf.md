# banyohavlusu23/MiniCPM-V-4.7-1B-Computer-Use-GGUF

## Resumen

MiniCPM-V-4.7-1B-Computer-Use es un ajuste fino mediante LoRA del modelo vision-language MiniCPM-V-4.7-1B de OpenBMB, desarrollado por el usuario independiente banyohavlusu23 y publicado bajo licencia Apache 2.0. El modelo está especializado en la operación de escritorios mediante capturas de pantalla: recibe una imagen del escritorio y emite una única línea de acción que invoca una herramienta `computer_use` (click, type, key, scroll, drag, wait, terminate), un paso por iteración. No guarda afiliación con OpenBMB.

El modelo resuelve el problema del control de agentes GUI de bajo coste: con solo 1.006 millones de parámetros totales, aspira a ejecutar tareas de automatización de escritorio en hardware de consumo. Fue entrenado en una única GPU de portátil (RTX 4060 Laptop, 8 GB) a partir de trayectorias derivadas del dataset nvidia/ProCUA-SFT. Se distribuye en formato GGUF cuantizado para su uso con llama.cpp, LM Studio y Ollama.

Su relevancia actual radica en la accesibilidad: un agente de computer-use que cabe en 8 GB de VRAM y se ejecuta con llama.cpp. No obstante, los resultados publicados por el propio autor muestran un rendimiento modesto (5/99 en tareas held-out de OSWorld) y reconocen que un modelo base cuatro veces mayor sin entrenamiento (Qwen3.5-4B) obtiene mejores resultados en el mismo conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base MiniCPM-V-4.7-1B) con adaptador LoRA fusionado |
| Parametros totales | 1.006.209.856 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de referencia en llama.cpp: `-c 8192`) |
| Tipos de cuantizacion | GGUF; el repo ofrece Q8_0 como archivo fusionado; el setup de evaluacion usa base Q8_0 + LoRA F16 + mmproj F16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura vision-language de MiniCPM-V-4.7-1B, sobre la que se aplica un ajuste fino LoRA de rango 16, alpha 32 y dropout 0,05, aplicado sobre las capas de atención del modelo de lenguaje. El adaptador se distribuye de dos formas: como LoRA separado (F16) que se carga en tiempo de ejecución sobre los pesos base, o fusionado en un único archivo GGUF Q8_0 (tensores fusionados mantenidos en F16, 1,5 GB) con la plantilla de chat de razonamiento integrada.

Los datos de entrenamiento provienen de nvidia/ProCUA-SFT, a partir de cuyas filas de pasos se construyeron las trayectorias de entrenamiento. El entrenamiento se realizó en una única RTX 4060 Laptop de 8 GB. El protocolo de inferencia y evaluación emplea una rejilla de coordenadas 0–999, una variante de prompt `action-line`, una captura por paso, razonamiento activado (etiquetas think) y un máximo de 4096 tokens nuevos por paso. La temperatura de referencia es 0,7 con top-p 0,95 y top-k 100.

## Capacidades

- Percepción visual de capturas de pantalla de escritorio y emisión de acciones de control.
- Invocación de una herramienta `computer_use` con las acciones click, type, key, scroll, drag, wait y terminate.
- Ejecución de un único paso por iteración con una línea corta de acción (`Action: ...`).
- Razonamiento previo a la acción mediante etiquetas think (modo thinking activado en entrenamiento y evaluación).
- Formato de historial multi-turno para encadenar pasos de una tarea.
- Soporte de tool calling estructurado según el esquema definido en `computer_use/osworld/protocol.py`.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de audio ni de generación de código generalista más allá del control de escritorio.

## Casos de uso

- Automatización de tareas de escritorio en máquinas virtuales: el modelo observa la pantalla y emite acciones de ratón y teclado, adecuado para entornos aislados donde un agente de 1B cabe en 8 GB de VRAM.
- Pruebas de regresión de interfaces gráficas: ejecutar flujos de click y escritura sobre builds de una aplicación para detectar roturas de UI, aprovechando la emisión de acciones en modo dry-run.
- Asistencia a usuarios con movilidad reducida: automatizar secuencias repetitivas (abrir carpetas, escribir rutas) mediante instrucciones en lenguaje natural en inglés.
- Prototipado rápido de agentes GUI: servir el modelo con llama-server u Ollama y validar pipelines de agente antes de escalar a modelos mayores.
- Investigación académica sobre agentes de computer-use de bajo coste: el repositorio incluye informes de evaluación (`reports/`) reproducibles en hardware de consumo.
- Formación y demostraciones: ejecutar el agente en modo dry-run (`examples/run_agent.py`) para ilustrar el bucle percepción-acción sin tocar el ratón ni el teclado reales.
- Evaluación comparativa de estrategias de cuantización: comparar Q8_0 fusionado frente a base + LoRA F16 en latencia y tasa de éxito sobre el mismo conjunto de tareas.

## Benchmarks y rendimiento

Resultados publicados por el autor en tareas de OSWorld, con 15 pasos por tarea, una captura por paso y una ejecución por cifra:

| Modelo | held-out-99 | full 360 | Segundos/tarea |
|---|---|---|---|
| Qwen3.5-4B (base sin entrenar, Q4_K_M, T 0,6) | 12/99 | – | 224,0 |
| MiniCPM-V-4.7-1B (base sin entrenar, Q8_0, T 0,7) | 0/99 (2 fallos de setup) | – | 164,7 |
| MiniCPM-V-4.7-1B-Computer-Use (T 0,7) | 5/99 (1 fallo de setup) | 18/360 (4 fallos de setup) | 168,8 / 176,3 |

Las cifras provienen de `reports/mc-v3_heldout99_summary.json` (n 99, éxito 0,0505), `reports/base-minicpm_heldout99_summary.json` (n 99, éxito 0,0) y `reports/mc-v3_full360_summary.json` (n 360, éxito 0,05, mediana 176,3 s/tarea). El baseline de Qwen3.5-4B no se incluye en el repositorio.

## Requisitos de hardware

- VRAM estimada: el archivo fusionado Q8_0 de 1B más el proyector multimodal cabe holgadamente en 8 GB; el setup de evaluación se validó en una RTX 4060 Laptop de 8 GB.
- GPU recomendadas: RTX 4060 Laptop (8 GB) como mínimo validado; cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) debería ejecutarlo con `-ngl 99`.
- Cabe en GPU de consumo: sí, con cuantización Q8_0 y contexto de 8192.
- Opciones de despliegue: llama.cpp (`llama-server` b12032 o superior), LM Studio, Ollama (`ollama run hf.co/...`), con `--jinja` obligatorio para el archivo base.
- Latencia observada: mediana de 176,3 s por tarea en el conjunto full 360, con 15 pasos por tarea y una captura por paso; el modelo base sin entrenar tarda 164,7 s por tarea.
- Ajustes de memoria: el autor recomienda `--load-mode none` y `--cache-ram 512` para reducir el uso de RAM del host en máquinas de 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | held-out-99 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-Computer-Use | 1,006 B | 8192 | 5/99 | Apache 2.0 | GGUF y safetensors en HF |
| Qwen3.5-4B (base sin entrenar) | ~4 B | no disponible | 12/99 | no disponible | no disponible |
| MiniCPM-V-4.7-1B (base sin entrenar) | 1,006 B | 8192 | 0/99 | Apache 2.0 | HF (openbmb) |

La comparación es limitada: Qwen3.5-4B no es un agente GUI entrenado sino un modelo base sin ajuste, y su resultado superior (12/99 frente a 5/99) evidencia que el tamaño importa más que este ajuste LoRA en el conjunto evaluado. No se dispone de datos de otros agentes GUI comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor reconoce que un modelo base cuatro veces mayor sin entrenamiento (Qwen3.5-4B) supera a este modelo en las mismas tareas (12/99 frente a 5/99).
- Una sola ejecución por cifra: el ruido entre ejecuciones es de aproximadamente ±2 tareas, por lo que 5/99 debe leerse como "5, más o menos 2".
- Las cifras no son comparables con el leaderboard oficial de OSWorld, que usa 369 tareas y 50–100 pasos por tarea frente a los 15 pasos y una captura por paso de este protocolo.
- El conjunto full 360 está inflado: 260 de sus 360 tareas comparten configuración inicial con datos de entrenamiento; la cifra limpia es held-out-99.
- Debilidad conocida: el modelo a menudo llama a `terminate` antes de alcanzar el objetivo y rara vez completa tareas multi-paso en aplicaciones de oficina.
- Los fallos de configuración de tarea se cuentan como no resueltos y nunca se descartan del denominador.
- Soporte exclusivo de inglés; no se documentan otros idiomas.
- Modelo no oficial: no está afiliado, respaldado ni patrocinado por OpenBMB.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento medido limita su viabilidad en producción sin supervisión.
- Riesgo de alucinación en la interpretación de capturas y en la selección de coordenadas sobre la rejilla 0–999.
- La plantilla de chat con razonamiento activado es obligatoria para el archivo base; su plantilla integrada trae el thinking desactivado y produce resultados distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/MiniCPM-V-4.7-1B-Computer-Use-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/ProCUA-SFT
- Referencia arXiv citada en los tags: arxiv:2606.17321
