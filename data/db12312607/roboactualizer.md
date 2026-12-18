# db12312607/RoboActualizer

## Resumen

RoboActualizer es una familia de checkpoints de política robótica basada en flow matching conjunto de imagen y acción, construida sobre un codificador V-JEPA 2.1 ViT-L/16 congelado de 300 millones de parámetros. Lo publica el usuario db12312607 en Hugging Face bajo licencia MIT, con etiquetas que lo asocian a robótica, flow matching y los benchmarks LIBERO y RoboTwin.

El modelo resuelve el problema de generar trayectorias de acción continuas para manipulación robótica a partir de observaciones visuales, empleando un transformer de difusión (DiT) entrenado con flow matching que predice acciones y, de forma conjunta, reconstruye o genera representaciones de imagen. Se publican variantes DiT-S y DiT-B con resultados medidos en LIBERO, LIBERO-Plus y RoboTwin 2.0.

Es relevante porque demuestra que un backbone visual congelado de gran escala (V-JEPA 2.1) combinado con un DiT pequeño entrenable alcanza tasas de éxito altas en benchmarks estándar de manipulación, lo que reduce drásticamente el coste de entrenamiento frente a políticas entrenadas de extremo a extremo. El repositorio ocupa 351,9 GB e incluye checkpoints, estadísticas de normalización y configuraciones de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de flow matching imagen/acción con DiT (DiT-S y DiT-B) sobre codificador V-JEPA 2.1 ViT-L/16 congelado |
| Parámetros totales | No disponible (el codificador V-JEPA 2.1 ViT-L tiene 300 M; el tamaño del DiT no se detalla) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | Inferencia en bf16 y fp32 según checkpoint; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de robótica, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | Checkpoints `.pt` (PyTorch), con `dataset_stats.json`, `config.yaml` y `SHA256SUMS` por carpeta |

## Arquitectura y entrenamiento

RoboActualizer es una política de flow matching que modela conjuntamente imágenes y acciones. La parte visual se apoya en un codificador V-JEPA 2.1 ViT-L/16 congelado de 300 M de parámetros (fichero `vjepa2_1_vitl_dist_vitG_384.pt`), y sobre él se entrena un transformer de difusión (DiT) en dos escalas, DiT-S y DiT-B, que actúa como cabecera de política. El entrenamiento usa flow matching, una formulación de difusión continua que aprende un campo de velocidades para transportar ruido hacia la distribución de acciones.

Los checkpoints publicados incluyen `libero_dits/` (DiT-S, paso 173580), `libero_ditb/` (DiT-B, paso 130185) y `robotwin_clean50_ep15_ashift1/` (DiT-S, paso 262935). Cada carpeta incluye el checkpoint, el `dataset_stats.json` para normalización de acciones y estados (debe mantenerse junto al checkpoint) y el `config.yaml` de entrenamiento. En RoboTwin 2.0 el entrenamiento usa 50 tareas con 50 demostraciones limpias cada una y evaluación sobre 50 tareas en dificultad Easy y Hard con 100 episodios por tarea. No se documentan en la información disponible el número total de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de robótica).

## Capacidades

- Generación de trayectorias de acción continua para manipulación robótica a partir de observaciones visuales.
- Flow matching conjunto de imagen y acción: el modelo modela simultáneamente la distribución de acciones y la de imágenes.
- Inferencia rápida: 4 pasos de muestreo en LIBERO y LIBERO-Plus sin CFG (o con action text-CFG 1.5), y 10 pasos en RoboTwin 2.0 sin CFG.
- Soporte de condicionamiento textual de acciones mediante classifier-free guidance (action text-CFG) en LIBERO-Plus.
- Evaluación en múltiples suites: LIBERO (4 suites x 10 tareas x 50 episodios), LIBERO-Plus (10.030 tareas x 1) y RoboTwin 2.0 (protocolo oficial Easy/Hard).
- No dispone de capacidades de generación de texto, razonamiento lingüístico, tool calling ni agentes conversacionales; es un modelo específicamente robótico.

## Casos de uso

- Manipulación robótica en entornos simulados LIBERO: usar los checkpoints `libero_dits` o `libero_ditb` con los scripts `run_libero_manager.py` y `run_libero_plus.sh` para reproducir las tasas de éxito publicadas (98,00 en LIBERO y 62,2-65,0 en LIBERO-Plus) y servir como línea base en investigación.
- Evaluación de generalización en tareas diversas: LIBERO-Plus con 10.030 tareas permite medir la robustez de la política ante variaciones de instrucción y escena, útil para comparar arquitecturas de política.
- Benchmarking de políticas en RoboTwin 2.0: el checkpoint `robotwin_clean50_ep15_ashift1` ofrece resultados de referencia (Easy 85,50 / Hard 21,40) para comparar métodos de entrenamiento con pocas demostraciones (50 tareas x 50 demos).
- Investigación en flow matching para robótica: el código y las configuraciones permiten estudiar el efecto de la escala del DiT (S frente a B) y del número de pasos de muestreo sobre el rendimiento.
- Desarrollo de políticas con backbone visual congelado: sirve como plantilla para entrenar cabeceras DiT sobre V-JEPA 2.1 en nuevos dominios de manipulación sin reentrenar el codificador.
- Prototipado de control visuomotor de bajo coste computacional: al usar 4-10 pasos de muestreo y un DiT pequeño, es adecuado para experimentos de inferencia rápida en simulación antes de trasladar la política a un robot real.

## Benchmarks y rendimiento

| Checkpoint | Modelo | Benchmark | Inferencia | Resultado |
|---|---|---|---|---|
| `libero_dits/` (paso 173580) | DiT-S | LIBERO (4 suites x 10 tareas x 50) | 4 pasos, sin CFG, bf16 | 98,00 |
| `libero_dits/` (paso 173580) | DiT-S | LIBERO-Plus (10.030 tareas x 1) | 4 pasos, action text-CFG 1.5, bf16 | 62,2 |
| `libero_ditb/` (paso 130185) | DiT-B | LIBERO-Plus (10.030 tareas x 1) | 4 pasos, action text-CFG 1.5, bf16 | 65,0 |
| `robotwin_clean50_ep15_ashift1/` (paso 262935) | DiT-S | RoboTwin 2.0 (50 tareas Easy/Hard x 100) | 10 pasos, sin CFG, fp32 | Easy 85,50 / Hard 21,40 (media 53,45) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El codificador V-JEPA 2.1 ViT-L/16 tiene 300 M de parámetros y los DiT son de escala S y B; en bf16 el conjunto debería caber en GPUs de gama alta consumer, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. Por el tamaño del backbone (300 M) y el uso de bf16/fp32, se espera que funcione en GPUs con al menos 16-24 GB de VRAM, aunque el autor no lo especifica.
- Cabe en GPU consumer: probablemente sí en tarjetas de 24 GB (por ejemplo RTX 4090) en bf16, pero no confirmado en la información disponible.
- Opciones de despliegue: scripts de evaluación del repositorio de código (`run_libero_manager.py`, `run_libero_plus.sh`, `run_robotwin_manager.py`) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robótica).
- Latencia y throughput: no disponibles. Solo se indica el número de pasos de muestreo (4 en LIBERO, 10 en RoboTwin) y la precisión (bf16 o fp32).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Los benchmarks LIBERO, LIBERO-Plus y RoboTwin 2.0 son estándar en la literatura de políticas robóticas, pero no se incluyen resultados de alternativas en la model card, por lo que no es posible establecer una comparativa numérica fiable.

## Limitaciones y advertencias

- Modelo específico de robótica: no es un modelo de lenguaje ni un modelo multimodal general; no debe usarse para tareas de texto, código o visión general.
- Dependencia del `dataset_stats.json`: la evaluación busca este fichero junto al checkpoint; si se mueve o elimina, la normalización de acciones y estados falla.
- Dependencia del codificador V-JEPA 2.1: es necesario descargar `vjepa2_1_vitl_dist_vitG_384.pt` y colocarlo en `checkpoints/vjepa2/vjepa2_1_vit_large_384.pt` en el repositorio de código.
- Rendimiento limitado en dificultad Hard de RoboTwin 2.0 (21,40), lo que indica problemas de generalización en escenarios complejos.
- Entrenamiento con pocas demostraciones (50 tareas x 50 demos en RoboTwin), lo que puede limitar la cobertura de distribuciones no vistas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio tiene 0 descargas y 2 likes, por lo que no hay evidencia de uso en producción.
- El repositorio ocupa 351,9 GB, lo que exige planificación de almacenamiento; se recomienda usar `--exclude "data/*"` al descargar.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas por no ser un modelo lingüístico.

## Enlaces

- Hugging Face: https://huggingface.co/db12312607/RoboActualizer
- Codificador V-JEPA 2.1 ViT-L/16: https://dl.fbaipublicfiles.com/vjepa2/vjepa2_1_vitl_dist_vitG_384.pt
- Repositorio de código: no disponible como URL en la información proporcionada (la model card menciona "the Roboactualizer repository" sin enlace)
