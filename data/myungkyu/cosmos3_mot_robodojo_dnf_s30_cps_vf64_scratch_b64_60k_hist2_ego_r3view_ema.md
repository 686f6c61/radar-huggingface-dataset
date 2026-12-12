# Myungkyu/cosmos3_mot_robodojo_dnf_s30_cps_vf64_scratch_b64_60k_hist2_ego_r3view_ema

## Resumen

Cosmos3 MOT RoboDojo es un modelo de política de acción para robótica construido sobre Cosmos3-Nano, un modelo de mundo de vídeo, y afinado con un ActionDiT externo para control robótico en bucle cerrado. Lo publica el usuario Myungkyu en Hugging Face y se enmarca en el ecosistema cosmos-framework, la librería que define tanto el formato de pesos como el servidor de inferencia. El modelo combina un world model de vídeo con un cabezal de difusión de acciones que lee las claves y valores (K/V) de la pasada forward del vídeo, de forma que la representación visual aprendida condiciona la generación de acciones motoras.

La innovación principal es la separación de los schedules de ruido: el ruido de la acción se muestrea de forma independiente al del vídeo, y el ActionDiT consume los K/V del entrenamiento de vídeo con gradiente detenido (detached). Esto desacopla ambos procesos de difusión y permite un control unidireccional vídeo-a-acción sin que el flujo de acciones modifique el world model. El entrenamiento se realiza sobre RoboDojo Sim en formato LeRobot v3.0, con 60.000 pasos y una ventana de historial de dos frames, con vistas ego y tres vistas adicionales.

El repositorio ocupa 32,9 GB y contiene únicamente los pesos EMA en bf16 del checkpoint final, serializados como un checkpoint de torch.distributed (DCP) de un solo rango, sin estado del optimizador. No hay métricas publicadas, ni licencia declarada, ni idiomas especificados: es un artefacto de investigación orientado a experimentación en robótica simulada, no un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model de vídeo Cosmos3-Nano (difusión) con ActionDiT externo acoplado por K/V; schedules de ruido desacoplados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de historial de 2 frames según el nombre del checkpoint) |
| Tipos de cuantizacion | bf16 (único formato publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch.distributed.checkpoint (DCP): `model/__0_0.distcp` + `model/.metadata`, bf16, solo EMA (`net.*`) |

## Arquitectura y entrenamiento

El modelo parte de Cosmos3-Nano, un world model de vídeo basado en difusión, y le añade un ActionDiT que actúa como cabezal de política. La condicionación es unidireccional: el ActionDiT lee las K/V de la pasada forward del vídeo (con gradiente detenido) para generar la acción, mientras que el ruido de la acción se muestrea de forma independiente al ruido del vídeo. Esta separación de schedules evita que el entrenamiento de la política degrade el world model y permite reutilizar la representación visual preentrenada sin reentrenarla conjuntamente.

El entrenamiento se realiza sobre RoboDojo Sim en formato LeRobot v3.0, con 60.000 pasos, batch de 64, historial de dos frames, vistas ego más tres vistas adicionales y pesos EMA. El checkpoint publicado contiene solo los pesos EMA (`net_ema`) convertidos a bf16 y almacenados bajo los nombres `net.*`, sin estado del optimizador. El VAE utilizado es el de Wan2.2-TI2V-5B (`Wan2.2_VAE.pth`), referenciado como placeholder en el `config.yaml` y necesario para reconstruir el modelo en el servidor de inferencia.

## Capacidades

- Control robótico en bucle cerrado: genera acciones motoras condicionadas por observaciones visuales de vídeo.
- Política de acción basada en difusión: el ActionDiT produce acciones mediante un proceso de difusión con ruido independiente del vídeo.
- Condicionamiento visual multi-vista: entrenado con vista ego y tres vistas adicionales.
- Historial temporal corto: ventana de dos frames para condicionar la acción.
- Integración con cosmos-framework: se carga a través del action policy server de la librería.
- World model de vídeo subyacente: hereda la capacidad de modelado de dinámica visual de Cosmos3-Nano.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general o audio: no disponible (la visión se limita al condicionamiento robótico).

## Casos de uso

- Manipulación robótica simulada: el modelo genera acciones en RoboDojo Sim a partir de observaciones visuales, adecuado para experimentar con políticas vídeo-a-acción antes de transferir a un robot real.
- Investigación en world models para robótica: sirve como banco de pruebas para estudiar el acoplamiento entre un modelo de difusión de vídeo y un cabezal de acciones con schedules de ruido desacoplados.
- Evaluación de condicionamiento multi-vista: permite medir cómo influyen la vista ego y las tres vistas adicionales en la calidad de la acción generada.
- Baseline para fine-tuning con LeRobot v3.0: el checkpoint EMA en bf16 y el `config.yaml` facilitan reentrenar sobre otros datasets en el mismo formato.
- Prototipado de control en bucle cerrado: el servidor de cosmos-framework permite desplegar la política y cerrar el bucle con un simulador para validar estabilidad.
- Estudio de decodificación de acciones por difusión: útil para comparar schedules de ruido independientes frente a acoplados en tareas de control.
- Reproducción de experimentos: los ficheros `SHA256SUMS` y el `config.yaml` con placeholders permiten reconstruir el entorno de entrenamiento de forma verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo pesa 32,9 GB en bf16, por lo que se necesita al menos esa cifra de memoria para cargar los pesos, más el VAE de Wan2.2 y las activaciones del world model.
- GPU recomendadas: no disponible; por el tamaño y el uso de bf16, se orienta a GPUs de centro de datos (A100, H100) o GPUs consumer de gama alta con 24 GB o más, aunque la carga completa en bf16 probablemente exceda la VRAM consumer.
- Cabe en consumer GPU: no disponible; probablemente no en bf16 completo, y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: servidor de acción de cosmos-framework (`--checkpoint-path <repo> --config-file config.yaml`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas vídeo-a-acción sobre world models) con parámetros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Sin métricas publicadas: no hay evidencia de rendimiento en benchmarks ni en tareas reales, solo el nombre del checkpoint y la configuración de entrenamiento.
- Entrenado únicamente en RoboDojo Sim: la transferencia a robots físicos no está validada y el dominio sim-to-real es un riesgo abierto.
- Checkpoint parcial: contiene solo pesos EMA en bf16 sin estado del optimizador, lo que impide reanudar el entrenamiento tal cual.
- Dependencia de rutas locales: el `config.yaml` usa placeholders (`<Cosmos3-Nano-dcp>`, `<dataset root>`, `<Wan2.2_VAE.pth>`, `<video warm-up checkpoint>`) que hay que sustituir para cargar el modelo.
- Dependencia del VAE de Wan2.2: requiere `Wan2.2_VAE.pth` de Wan-AI/Wan2.2-TI2V-5B, un artefacto externo con su propia licencia.
- Ventana de historial muy corta (dos frames): puede limitar tareas que requieran memoria temporal larga.
- Riesgo de alucinación visual: como world model generativo, puede producir dinámicas plausibles pero incorrectas que degraden la acción.
- Sin información sobre sesgos: no disponible.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni informes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/cosmos3_mot_robodojo_dnf_s30_cps_vf64_scratch_b64_60k_hist2_ego_r3view_ema
- VAE de referencia (Wan2.2-TI2V-5B): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Librería cosmos-framework: no disponible (no se proporciona URL en la información)
