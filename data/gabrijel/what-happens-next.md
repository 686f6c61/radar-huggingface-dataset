# Gabrijel/what-happens-next

## Resumen

"what-happens-next" es un repositorio de checkpoints de Hugging Face publicado por Gabrijel (Gabrijel Boduljak) que recoge los modelos de trayectorias VAE y denoising asociados al articulo *What Happens Next? Anticipating Future Motion by Generating Point Trajectories* (arXiv:2509.21592), firmado junto a Laurynas Karazija, Iro Laina, Christian Rupprecht y Andrea Vedaldi. No es un modelo de lenguaje: es un sistema de vision por computador orientado a anticipar el movimiento futuro generando trayectorias de puntos, en lugar de predecir fotogramas futuros directamente.

El repositorio incluye dos componentes entrenados: un VAE de trayectorias, que codifica y decodifica secuencias de puntos en un espacio latente, y un modelo de denoising (difusion) que genera trayectorias futuras en ese espacio latente condicionado por la observacion pasada. El enfoque se relaciona con la prediccion de movimiento en video y con la representacion del futuro en forma de trayectorias rastreables, lo que permite evaluar la anticipacion a nivel de punto y no solo por similitud visual.

La relevancia actual del lanzamiento es academica y de investigacion: los pesos se comparten bajo licencia MIT con un dataset de demostracion asociado (`Gabrijel/what_happens_next_demo`), pero el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y la model card no documenta arquitectura concreta, tamano de parametros ni metricas. Cualquier integracion en produccion requiere revisar el codigo y el paper original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; la model card indica checkpoints de un VAE de trayectorias y un modelo de denoising |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision/trayectorias); no disponible en la ficha |
| Licencia | MIT |
| Formato de pesos | No disponible; el repositorio ocupa 3.2 GB |
| Dataset asociado | Gabrijel/what_happens_next_demo |
| Modalidad | Vision por computador: prediccion de movimiento, generacion de trayectorias de puntos |
| Arxiv | 2509.21592 |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-31 |

## Arquitectura y entrenamiento

La informacion disponible describe un pipeline de dos etapas: un VAE que modela trayectorias de puntos en un espacio latente y un modelo de denoising (familia de difusion) que genera trayectorias futuras condicionadas por el movimiento observado. El articulo se enmarca en vision por computador (primaryClass cs.CV) y propone formular la anticipacion de movimiento como generacion de trayectorias de puntos, lo que permite representar el futuro como trayectorias explicitas en lugar de pixeles o latentes de imagen.

No se proporcionan en la model card detalles sobre el numero de tokens o clips de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco probable en un modelo de vision). El dataset de demostracion asociado es `Gabrijel/what_happens_next_demo`. Para conocer la arquitectura completa (encoders, temporalidad, difusion, etc.) es necesario consultar el paper arXiv:2509.21592.

## Capacidades

- Generacion de trayectorias futuras de puntos a partir de una observacion de movimiento.
- Codificacion y decodificacion de trayectorias en espacio latente mediante el VAE incluido.
- Generacion probabilistica (via denoising/difusion) que permite muestrear multiples futuros plausibles.
- Modelado de dinamica temporal en entornos de vision por computador (video/escenas).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues.
- No se documentan capacidades de vision generativa de imagenes (no predice fotogramas como tal, segun la descripcion disponible).

## Casos de uso

- Prediccion de movimiento en robotes y manipulacion: el modelo genera trayectorias de puntos futuras que pueden servir como referencias para planificadores de trayectoria en entornos controlados, util cuando se dispone de representaciones basadas en puntos.
- Analisis de video para anticipacion de eventos: en investigacion sobre video, generar trayectorias futuras permite evaluar si el modelo captura dinamicas fisicas y de movimiento en escenas reales.
- Seguimiento y re-identificacion asistida: las trayectorias generadas pueden usarse como hipotesis de movimiento futuro para sistemas de tracking bajo oclusion parcial.
- Simulacion de futuros plausibles en estudios de percepcion: al ser un modelo generativo, permite muestrear varios futuros para analizar incertidumbre en la prediccion de movimiento.
- Aplicaciones en conduccion autonoma a nivel de investigacion: predecir trayectorias de agentes (peatones, vehiculos) representadas como puntos es un componente comun en pipelines de planificacion; este repositorio aporta checkpoints para prototipos academicos.
- Investigacion en representaciones de movimiento: sirve como base para comparar representaciones basadas en puntos frente a representaciones en pixeles o latentes de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 3.2 GB, lo que orienta sobre el espacio en disco pero no sobre la VRAM en runtime.
- GPU recomendadas: no disponible; para este tipo de modelos de vision con difusion se recomienda una GPU con al menos 8-16 GB de VRAM como punto de partida, pero no es un dato confirmado en la ficha.
- Cabe en GPU de consumo: no confirmado; el tamano del repositorio (3.2 GB) sugiere que podria ejecutarse en GPUs de consumo modernas, pero requiere verificacion segun el paper.
- Opciones de despliegue: no disponible; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (orientadas a LLM, no aplicables directamente). Se espera uso via PyTorch y el codigo del proyecto, no publicado en esta ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gabrijel/what-happens-next | No disponible | No disponible | MIT | Hugging Face, 0 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para establecer una comparativa con otros modelos de prediccion de movimiento o de generacion de trayectorias.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta arquitectura, parametros, datos de entrenamiento ni evaluacion, lo que dificulta evaluar el modelo sin leer el paper.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validacion externa.
- Sesgos conocidos: no disponibles; los datasets de vision sobre los que se entrene un modelo de este tipo pueden reflejar sesgos en escenas, puntos de vista y tipos de movimiento.
- Riesgo de alucinacion: aplicable en el sentido de futuros generados no fisicamente plausibles; no cuantificado.
- Limitaciones de contexto o idioma: no aplica idioma; no se especifica el horizonte temporal maximo de prediccion.
- Licencia MIT: permisiva, permite uso comercial y modificacion, pero se recomienda citar el paper (Boduljak et al., 2025).
- Para produccion: es un artefacto de investigacion; no se documentan garantias, soporte, ni estabilidad de la API. Verificar el codigo del paper antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Gabrijel/what-happens-next
- Paper (arXiv): https://arxiv.org/abs/2509.21592
- Dataset de demostracion: https://huggingface.co/datasets/Gabrijel/what_happens_next_demo
- Autores del paper: Gabrijel Boduljak, Laurynas Karazija, Iro Laina, Christian Rupprecht, Andrea Vedaldi
