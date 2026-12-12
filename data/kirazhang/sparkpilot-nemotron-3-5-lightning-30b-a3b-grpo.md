# kirazhang/SparkPilot-Nemotron-3.5-Lightning-30B-A3B-GRPO

## Resumen

SparkPilot-Nemotron-3.5-Lightning-30B-A3B-GRPO es un ajuste fino del modelo SparkPilot-Nemotron-3.5-Lightning-30B-A3B-SFT, desarrollado por el usuario kirazhang en el contexto de la competición White Circle Halo (pista ft-nemotron, proyecto SparkPilot). Se trata de un modelo de arquitectura híbrida Nemotron-H con 31.577.940.288 parámetros totales (unos 31,6 mil millones) y un esquema de tipo mixture-of-experts con aproximadamente 3 mil millones de parámetros activos, según indica el sufijo A3B del nombre. El entrenamiento aplica GRPO offline sobre el modelo SFT de partida.

El modelo se ha publicado como un artefacto de competición y no como el modelo final presentado. La model card es explícita: el resultado del GRPO es peor que el del modelo SFT del que parte en todas las semillas evaluadas, con una diferencia estadísticamente significativa. Por tanto, su interés es fundamentalmente documental y de investigación sobre el proceso de entrenamiento con refuerzo, no como modelo listo para producción.

La relevancia actual es limitada: no hay pipeline declarado, no se especifican idiomas soportados, la licencia es "other" sin detalle de términos y el repositorio no registra descargas ni interacciones. Aun así, sirve como caso de estudio de un pipeline completo de SFT seguido de GRPO con evaluación congelada y métricas de recompensa, y como evidencia de que un ajuste por refuerzo mal calibrado puede degradar el rendimiento respecto al punto de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida, tag `nemotron_h`); detalles internos no disponibles |
| Parametros totales | 31.577.940.288 (31,6 mil millones) |
| Parametros activos | aproximadamente 3 mil millones (segun sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es Nemotron-H, una familia hibrida que combina capas transformer con componentes de estado (SSM) y mecanismos de atencion eficiente; el tag `nemotron_h` confirma la familia, pero la model card no detalla la configuracion de capas, la proporcion de capas recurrentes frente a atencion ni la dimension del estado oculto. El nombre indica un esquema mixture-of-experts con unos 3 mil millones de parametros activos sobre 31,6 mil millones totales, lo que situaria el modelo en la categoria de MoE disperso de gran tamano con coste de inferencia relativamente bajo por token.

El entrenamiento parte del modelo SFT huixuhsu/SparkPilot-Nemotron-3.5-Lightning-30B-A3B-SFT y aplica GRPO offline mediante el script `scripts/training/grpo/offline.py` del framework Halo, sobre las filas de `grpo/train.jsonl` del dataset SparkPilot-Nemotron-Training-Data. Los hiperparametros declarados son kl_beta 0.05, learning rate 1e-6, drop_degenerate_groups activado, recompensas promediadas sobre acciones identicas (segun `scripts/environments/sparkpilot/action_rewards.py`) y 1 epoca, equivalente a 128 pasos. La evaluacion se realizo con un conjunto congelado de tipo broadcast_join de 324 episodios sobre backend de replay y semillas 0, 1 y 2.

## Capacidades

- Generacion de texto y razonamiento: el modelo hereda las capacidades del SFT base, pero la model card no documenta ninguna capacidad concreta.
- Ajuste por preferencias con GRPO: el artefacto esta optimizado para las recompensas del entorno SparkPilot (acciones promediadas sobre acciones identicas), no para tareas generales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el entorno de entrenamiento es de tipo episodico (324 episodios de evaluacion), lo que sugiere interaccion multi-paso, aunque no se detalla el formato.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; no se mencionan etiquetas think ni modalidades adicionales.

## Casos de uso

- Investigacion sobre GRPO offline: el modelo sirve como referencia reproducible de un pipeline SFT seguido de GRPO con kl_beta 0.05 y 128 pasos, util para estudiar como afectan los hiperparametros al rendimiento respecto al punto de partida.
- Analisis de degradacion por refuerzo: dado que el GRPO empeora al SFT en las tres semillas, el artefacto es un caso de estudio de colapso de recompensa o de calibracion deficiente del entorno de recompensas.
- Reproduccion de evaluaciones congeladas: el conjunto broadcast_join de 324 episodios con backend de replay y semillas fijas permite replicar la comparacion SFT frente a GRPO en condiciones controladas.
- Desarrollo de entornos de recompensa: el codigo `action_rewards.py` y el esquema de promediado de recompensas sobre acciones identicas pueden reutilizarse para construir entornos de entrenamiento por refuerzo en dominios de planificacion.
- Base para nuevos experimentos de ajuste: al estar publicado en safetensors y con el modelo base identificado, puede servir como inicializacion para probar otras configuraciones de GRPO (mayor kl_beta, mas epocas, filtrado de grupos degenerados distinto).
- Docencia y divulgacion: ejemplo real de que un ajuste por refuerzo no garantiza mejora, con metricas objetivas (0,490 / 0,511 / 0,525 frente a 0,708 / 0,695 / 0,694) y significacion estadistica reportada.

## Benchmarks y rendimiento

La model card reporta una evaluacion propia (broadcast_join, 324 episodios, backend de replay, semillas 0/1/2) con la metrica mean_objective. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Modelo | Semilla 0 | Semilla 1 | Semilla 2 |
|---|---|---|---|
| SparkPilot-Nemotron-3.5-Lightning-30B-A3B-GRPO | 0,490 | 0,511 | 0,525 |
| SparkPilot-Nemotron-3.5-Lightning-30B-A3B-SFT (punto de partida) | 0,708 | 0,695 | 0,694 |

El autor indica que el GRPO es peor que el SFT en todas las semillas con p de como maximo 1e-12, y concluye que la ejecucion no mejoro el modelo de partida. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 31,6 mil millones de parametros totales y unos 3 mil millones activos, en FP16 los pesos completos ocuparian aproximadamente 63 GB (coincide con el tamano del repositorio, 63,2 GB); en cuantizacion de 8 bits rondaria los 32 GB y en 4 bits unos 16 GB, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: para FP16 se necesitarian GPUs de 80 GB (A100, H100) o reparto multi-GPU; para cuantizaciones de 8 o 4 bits podrian considerarse RTX 4090 (24 GB) o A6000 (48 GB), sin datos de validacion publicados.
- Cabe en consumer GPU: probablemente en RTX 4090 solo con cuantizacion agresiva (4 bits) y dependiendo de la longitud de contexto, que no se especifica; no confirmado.
- Opciones de despliegue: no se documentan; al ser un modelo Nemotron-H, requeriria soporte especifico de la arquitectura en el runtime (vLLM, TensorRT-LLM, llama.cpp u Ollama) que no se detalla en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| SparkPilot-Nemotron-3.5-Lightning-30B-A3B-GRPO | 31,6 mil millones | aproximadamente 3 mil millones | no disponible | other | publicado, 0 descargas |
| SparkPilot-Nemotron-3.5-Lightning-30B-A3B-SFT | no disponible | no disponible | no disponible | no disponible | modelo base, mejor rendimiento en la eval del autor |
| Nemotron-H (familia original de NVIDIA) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del propio modelo SFT de partida, que supera al GRPO en la evaluacion reportada.

## Limitaciones y advertencias

- El modelo es peor que su punto de partida SFT en la evaluacion del autor en las tres semillas, con diferencia estadisticamente significativa; no deberia usarse como sustituto del SFT en produccion.
- La model card indica explicitamente que no es el modelo presentado a la competicion, sino un artefacto intermedio de experimentacion.
- Licencia "other" sin terminos detallados: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- No se especifican idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinacion no evaluado en la informacion disponible; el ajuste con GRPO sobre recompensas especificas del entorno SparkPilot puede incentivar comportamientos especializados que no generalicen.
- El repositorio no registra descargas ni interacciones, por lo que no hay validacion externa de su comportamiento.
- El formato de pesos es unicamente safetensors; no se ofrecen cuantizaciones GGUF ni versiones optimizadas para inferencia en consumer.
- La evaluacion se limita a un entorno simulado (broadcast_join con backend de replay); no hay evidencia de rendimiento en tareas generales de texto, codigo o matematicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirazhang/SparkPilot-Nemotron-3.5-Lightning-30B-A3B-GRPO
- Modelo base SFT: https://huggingface.co/huixuhsu/SparkPilot-Nemotron-3.5-Lightning-30B-A3B-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/huixuhsu/SparkPilot-Nemotron-Training-Data
- Repositorio del framework Halo (referenciado en la model card): no disponible como enlace directo
- Paper o blog del modelo: no disponible
