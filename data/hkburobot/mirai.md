# HKBURobot/MIRAI

## Resumen

MIRAI (Marginalizing over Imagined Futures in Latent World-Action Models) es un checkpoint oficial de un modelo de mundo y politica robotica en espacio latente, desarrollado por el grupo HKBURobot y presentado en el articulo "Think Like Doctor Strange: Marginalizing over Imagined Futures in Latent World-Action Models" (arXiv:2612.16972). El modelo se distribuye como pesos PyTorch en dos fases: una fase Stage-1 con un modelo de accion latente (LAM) congelado y un Video DiT derivado de Wan2.2-TI2V-5B, y una fase Stage-2 que produce politicas especificas para los entornos de manipulacion LIBERO y CALVIN.

La propuesta tecnica consiste en marginalizar sobre futuros imaginados en el espacio latente antes de emitir acciones, combinando un difusor de video como modelo de mundo con un modulo de accion latente condicionado por lenguaje. Es relevante para la comunidad de robotica porque publica checkpoints de politicas con resultados reportados de 98,8 % en LIBERO y 79,3 % en LIBERO-Plus zero-shot, asi como 4,34 tareas completadas de media en CALVIN ABC→D con N=10, bajo licencia Apache 2.0.

El repositorio ocupa 34,9 GB e incluye pesos separados por tarea: `stage1/lam.pt` (386 MB), `stage1/wan_dit.pt` (9,69 GiB), `libero/libero.pt` (11,22 GiB) y `calvin/calvin.pt` (11,22 GiB), ademas de estadisticas de normalizacion de estado y accion en JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo-accion en espacio latente: LAM (Stage-1) + Video DiT tipo Wan2.2-TI2V-5B, con ActionDiT proyectado en anchura en memoria |
| Parametros totales | No disponible (el DiT base corresponde a Wan2.2-TI2V-5B, 5B de parametros segun el checkpoint referenciado; el total exacto de MIRAI no se indica) |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (condicionado por texto via encoder UMT5 de Wan2.2) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), con estadisticas de normalizacion en JSON |

## Arquitectura y entrenamiento

MIRAI se estructura en dos etapas. En Stage-1 se entrena un modelo de accion latente (LAM) junto con una proyeccion de lenguaje, y un Video DiT basado en Wan2.2-TI2V-5B que actua como modelo de mundo generativo; el VAE congelado de Wan2.2 y el encoder de texto UMT5 se cargan automaticamente desde `Wan-AI/Wan2.2-TI2V-5B-Diffusers`. En Stage-2 se construye la politica final: el ActionDiT se proyecta en anchura en memoria al arrancar y se entrena sobre los datos de cada benchmark, generando checkpoints independientes para LIBERO/LIBERO-Plus y para CALVIN ABC→D.

La innovacion central es la marginalizacion sobre futuros imaginados en el espacio latente: en lugar de condicionar la accion a una unica trayectoria predicha, el modelo agrega sobre multiples futuros latentes generados por el modelo de mundo antes de decidir la accion. El articulo cita como referencias los benchmarks LIBERO y CALVIN. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas condicionadas por instrucciones en lenguaje natural en entornos de manipulacion (LIBERO, LIBERO-Plus, CALVIN ABC→D).
- Modelado de mundo en espacio latente: prediccion e imaginacion de futuros de video a traves del Video DiT.
- Marginalizacion sobre futuros imaginados para robustecer la seleccion de accion (mecanismo principal del metodo).
- Evaluacion zero-shot en LIBERO-Plus segun los resultados reportados por el autor.
- Condicionamiento multimodal texto-video-estado mediante el encoder UMT5 y el VAE de Wan2.2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso en texto: no disponible; el modelo esta orientado a control robotico.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Manipulacion robotica en laboratorio con LIBERO: cargar `stage1/lam.pt` y `libero/libero.pt` junto con `libero/dataset_stats.json` para ejecutar politicas de manipulacion condicionadas por lenguaje en tareas del benchmark, aprovechando el 98,8 % reportado en LIBERO.
- Evaluacion de generalizacion zero-shot: emplear el checkpoint de LIBERO en LIBERO-Plus para medir robustez ante variaciones de escena sin reentrenamiento (79,3 % reportado).
- Investigacion en modelos de mundo para robotica: reutilizar `stage1/wan_dit.pt` y `stage1/lam.pt` como base para entrenar nuevas politicas Stage-2 sobre datasets propios.
- Planificacion de tareas largas en CALVIN: usar `calvin/calvin.pt` en el protocolo ABC→D para cadenas de tareas continuas (4,34 tareas completadas de media con N=10).
- Reproduccion de resultados academicos: el repositorio GitHub y el articulo permiten replicar el pipeline de evaluacion y comparar contra los numeros publicados.
- Base para investigacion en accion latente: el modulo LAM congelado puede integrarse en otros pipelines que requieran representaciones latentes de accion condicionadas por texto.
- Prototipado de politicas en simulacion: servir como punto de partida para ajuste fino Stage-2 en nuevos entornos simulados antes de transferir a hardware real.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Benchmark | Metrica | Resultado MIRAI |
|---|---|---|
| LIBERO | Tasa de exito | 98,8 % |
| LIBERO-Plus (zero-shot) | Tasa de exito | 79,3 % |
| CALVIN ABC→D | Tareas completadas de media (N=10) | 4,34 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos para estos mismos benchmarks.

## Requisitos de hardware

- Inferencia LIBERO/LIBERO-Plus: aproximadamente 11,6 GiB en disco (`stage1/lam.pt` + `libero/*`); requiere ademas el VAE y el encoder UMT5 de Wan2.2-TI2V-5B descargados aparte.
- Inferencia CALVIN ABC→D: aproximadamente 11,6 GiB en disco (`stage1/lam.pt` + `calvin/*`).
- Entrenamiento Stage-2 completo: aproximadamente 32,5 GiB de pesos, incluyendo `stage1/wan_dit.pt` (9,69 GiB).
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano de los checkpoints (11,22 GiB por politica) se anticipa una huella en GPU superior a 12 GB, pero el dato exacto no se declara.
- GPU recomendadas: no disponible (no se especifican A100, H100 ni RTX 4090 en la documentacion).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos son PyTorch (`.pt`) y se cargan mediante el codigo del repositorio GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye una comparativa con otros modelos de mundo o politicas roboticas (por ejemplo, variantes de diffusion policy o modelos de accion latente), ni datos de rendimiento de terceros sobre los mismos benchmarks.

## Limitaciones y advertencias

- Los checkpoints Stage-2 estan especializados por entorno (LIBERO/LIBERO-Plus y CALVIN ABC→D); no se documenta transferencia directa a otros dominios sin reentrenamiento.
- La evaluacion reportada es en simulacion; no hay evidencia en la informacion disponible sobre despliegue en robot real.
- El modelo depende de componentes externos (VAE y encoder UMT5 de Wan2.2-TI2V-5B) que deben descargarse por separado; su disponibilidad y versionado condicionan la reproducibilidad.
- Los pesos de Stage-1 y Stage-2 suman mas de 30 GiB, lo que exige almacenamiento y ancho de banda considerables.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Wan2.2 y sus componentes asociados tienen sus propias condiciones que deben verificarse antes de produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad en la informacion disponible.
- No se especifican requisitos de VRAM, latencia ni throughput, imprescindibles para planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HKBURobot/MIRAI
- Articulo (arXiv): https://arxiv.org/abs/2612.16972
- Pagina del proyecto: https://hkburobot.github.io/MIRAI-page/
- Codigo (GitHub): https://github.com/HKBURobot/MIRAI
- Modelo base Wan2.2-TI2V-5B (VAE y encoder de texto): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
