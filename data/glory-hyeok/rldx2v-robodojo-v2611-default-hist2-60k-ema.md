# glory-hyeok/rldx2v-robodojo-v2611-default-hist2-60k-ema

## Resumen

RLDX-2 VWAM (RoboDojo History 2, paso 60K, pesos EMA) es un world-action model para robótica desarrollado por el usuario glory-hyeok. Se trata de un checkpoint derivado del sistema RLDX-2-VWAM, cuya arquitectura combina un backbone de vídeo Cosmos3-Nano con un ActionDiT inicializado desde pesos aleatorios, y que genera acciones motoras condicionadas por la observación visual y por un historial de dos latentes limpios. El modelo está entrenado desde cero sobre RoboDojo v1.1, un conjunto de 28 tareas con 3.465 episodios, y se publica como control del experimento comparativo MoGAP.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un asistente conversacional, sino un artefacto de investigación en robótica pensado para ser servido con los scripts de evaluación de RLDX-2-VWAM (`release/2026-11`). El repositorio contiene únicamente los pesos del modelo en formato de checkpoint distribuido de PyTorch (DCP), sin estado de optimizador, y todos los tensores están convertidos de fp32 a bf16. El tamaño del repositorio es de 31,7 GB.

El checkpoint corresponde al paso 60.000 de un entrenamiento con batch global de 64 sobre 8 GPU A100, y su rendimiento en RoboDojo v1.1 se sitúa en torno al 29 % de tasa de éxito media en la métrica Avg.-3, con dos configuraciones de servicio evaluadas (2 o 4 pasos de vídeo seguidos de 10 pasos de acción).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model: backbone de video Cosmos3-Nano + ActionDiT (diffusion transformer de acciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (historial de 2 latentes limpios) |
| Tipos de cuantizacion | bf16 (pesos exportados en bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | other |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP) en `checkpoints/iter_000060000/model/`; 1.175 tensores en bf16 |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño RLDX-2 VWAM de la release 2026-11: un backbone de vídeo Cosmos3-Nano que procesa la observación visual y un ActionDiT que genera las acciones motoras. En esta variante concreta se incorporan dos latentes de historial limpio ("History 2") y se elimina el componente FRED presente en otras configuraciones. La configuración de referencia es `vwam/configs/v2611_robodojo_default.yaml`.

El entrenamiento se realizó desde cero: el backbone de vídeo parte de Cosmos3-Nano y el ActionDiT se inicializa con pesos aleatorios. Se usó batch global de 64 sobre 8 GPU A100, alcanzando el paso 60.000 en la rama `dev1120` con 3.465 episodios del benchmark RoboDojo v1.1 (28 tareas, versión verificada, sin reparación de layout). El checkpoint publicado contiene la copia EMA de todos los tensores de `model.net`, escritos con prefijo `net.*`, sin estado de optimizador ni otro estado de entrenamiento. El fichero `EVAL_MINIMAL.json` documenta el export (origen, tensores, conversiones y ficheros), y `config.yaml` recoge la configuración de entrenamiento.

## Capacidades

- Generación de acciones motoras condicionadas por observación visual en entornos robóticos simulados (RoboDojo).
- Modelado de dinámica visual: el pipeline genera primero pasos de vídeo y después pasos de acción.
- Condicionamiento por historial de dos latentes, lo que permite incorporar información temporal de interacciones previas.
- Ejecución multi-paso: configuración de 2 o 4 pasos de vídeo seguidos de 10 pasos de acción.
- Servido mediante los scripts de evaluación `vwam/eval/` de RLDX-2-VWAM `release/2026-11`.
- No soporta tool calling, function calling, agentes conversacionales ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa de world-action models: este checkpoint actúa como control "History 2" frente a la variante MoGAP en el mismo paso de entrenamiento (60K), permitiendo aislar el efecto del mecanismo MoGAP con métricas Avg.-3 sobre RoboDojo v1.1.
- Investigación en manipulación robótica simulada: sirve para reproducir los resultados de RoboDojo v1.1 en 28 tareas usando los scripts oficiales de evaluación y las rutas de checkpoint documentadas.
- Estudio de condicionamiento por historial: al incorporar dos latentes de historial limpio, permite analizar cómo la memoria a corto plazo afecta a la tasa de éxito en tareas de múltiples pasos.
- Baseline para ablation studies: al estar entrenado desde cero con una configuración fija (batch 64, paso 60K, sin FRED), es un punto de referencia reproducible para nuevas variantes arquitectónicas.
- Análisis de estabilidad de pesos EMA: al publicarse la copia EMA en bf16, facilita estudiar el efecto del promediado exponencial de pesos en el rendimiento final del policy.
- Integración en pipelines de evaluación automatizada: el formato DCP y los argumentos de servidor documentados (`--num-steps`, `--action-after-video-steps`) permiten lanzar barridos de hiperparámetros de inferencia de forma reproducible.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre RoboDojo v1.1 (versión verificada, 28 tareas, métrica Avg.-3 en % de tasa de éxito; entre paréntesis, desviación o segundo valor reportado):

| Configuración de servicio | Avg.-3 |
|---|---|
| Vídeo 2 pasos, después acción 10 pasos | 29,15 (18,40); remedido 28,23 (18,83) |
| Vídeo 4 pasos, después acción 10 pasos | 29,69 (19,83) |

Comparación con la variante MoGAP camon 60K reportada en la misma model card:

| Modelo | Avg.-3 |
|---|---|
| History 2 (este checkpoint) | 29,15 (18,40) |
| MoGAP camon 60K | 29,12 (17,93) y 28,85 (18,73) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 31,7 GB en bf16, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos, más el overhead de activaciones y del backbone de vídeo.
- GPU recomendadas: el entrenamiento se realizó en 8 x A100; para inferencia se recomienda A100 o H100 por capacidad de memoria, aunque no se documenta el mínimo exacto.
- ¿Cabe en GPU de consumo? No disponible. Con 31,7 GB en bf16, no cabría en GPUs de 24 GB (RTX 4090) sin cuantización adicional, que no está documentada.
- Opciones de despliegue: scripts de evaluación `vwam/eval/` de RLDX-2-VWAM `release/2026-11`, con `--checkpoint-path checkpoints/iter_000060000` y argumentos de servidor `--num-steps 2 --action-after-video-steps 10` (o `--num-steps 4`). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (RoboDojo v1.1 Avg.-3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-2 VWAM History 2 60K (este) | no disponible | historial de 2 latentes | 29,15 / 29,69 | other | Hugging Face |
| RLDX-2 VWAM MoGAP camon 60K | no disponible | no disponible | 29,12 / 28,85 | other | Referenciado en la model card |
| Otros world-action models | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de investigación en robótica: no es un modelo de lenguaje ni un asistente; no debe evaluarse con benchmarks de NLP.
- Licencia "other": es imprescindible revisar los términos exactos antes de cualquier uso comercial; la model card no detalla condiciones.
- El repositorio contiene solo pesos EMA en bf16, sin estado de optimizador; no es posible reanudar el entrenamiento desde este checkpoint.
- El rendimiento es moderado (en torno al 29 % de tasa de éxito media en RoboDojo v1.1), lo que limita su uso en producción real sin fine-tuning adicional.
- Dependencia estricta de los scripts de evaluación de RLDX-2-VWAM `release/2026-11` y de la configuración `v2611_robodojo_default.yaml`; fuera de ese entorno no está garantizado el funcionamiento.
- Entrenado únicamente sobre RoboDojo v1.1 (28 tareas, 3.465 episodios); no hay evidencia de generalización a otros dominios o robots.
- Sin datos publicados sobre sesgos, alucinación (en el sentido de acciones no válidas) o robustez fuera de distribución.
- El checkpoint está asociado a un experimento comparativo concreto (control de MoGAP); su reproducibilidad depende de la rama `dev1120` y del pipeline de export documentado en `EVAL_MINIMAL.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glory-hyeok/rldx2v-robodojo-v2611-default-hist2-60k-ema
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
