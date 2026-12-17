# mugeshbabu/integrai-incident-intelligence

## Resumen

IntegrAI Incident Triage es un adaptador LoRA de tipo PEFT entrenado mediante supervisión fina (SFT) para tareas de triaje de incidentes. Lo publica el usuario mugeshbabu en Hugging Face y se distribuye como un archivo comprimido que contiene únicamente los pesos del adaptador, no el modelo base. Su propósito es generar evaluaciones estructuradas de incidentes con severidad, categoría, escalado, causa raíz probable, diagnósticos, acciones recomendadas, información faltante y nivel de incertidumbre.

El adaptador se entrenó sobre un modelo base identificado en la configuración como `Qwen/Qwen3.5-2B`, aunque el propio autor advierte de que esa identidad no está verificada de forma independiente y de que la compatibilidad de inferencia no se ha validado cargando el modelo base junto con el adaptador. No se han publicado resultados de benchmarks ni métricas de precisión por tarea; la única telemetría disponible es la pérdida de evaluación durante el entrenamiento, que descendió de 0,7737 a 0,7359 en 808 pasos de optimizador repartidos en 4 épocas.

Es relevante ahora porque ejemplifica un patrón creciente de adaptadores LoRA ligeros (unos 21,8 millones de parámetros en F32, alrededor de 80,77 MiB comprimidos) orientados a dominios operativos concretos, como la gestión de incidentes, que pueden acoplarse a modelos base pequeños de 2B parámetros. No obstante, su estado de publicación es "preparado para revisión, no aprobado como modelo público verificado", por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre un transformer causal (Qwen3.5-2B según la configuración de entrenamiento) |
| Parametros totales | 21.823.488 parámetros del adaptador (192 tensores LoRA, 96 pares A/B, todos en F32); los parámetros del modelo base no se incluyen |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador están en F32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card no registra una licencia confirmada; el modelo base público `Qwen/Qwen3.5-2B` figura como Apache-2.0, pero su identidad no está confirmada) |
| Formato de pesos | `adapter_model.safetensors` dentro de un archivo TAR comprimido con Zstandard (`adaption_qwen3_5_2b_incident_triage_instruct_e738b8e2.tar.zst`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64, con dropout de 0,05, aplicado sobre los módulos `k_proj`, `v_proj`, `q_proj`, `o_proj`, `up_proj`, `gate_proj` y `down_proj`. La configuración del adaptador excluye 251 módulos bajo `model.visual`, de modo que las capas de visión no se adaptan. El adaptador se declara como `CAUSAL_LM` con `inference_mode: true`. El entrenamiento se realizó con SFT en formato de chat, con 4 épocas, tasa de aprendizaje de 0,00015, planificador coseno con 0,5 ciclos y ratio mínimo de 0,1, warmup del 5 %, weight decay de 0,01, norma máxima de gradiente de 1 y tamaño de lote automático (`max`). Se solicitaron 5 evaluaciones y se registraron 808 pasos de optimizador.

La telemetría de entrenamiento muestra una pérdida de evaluación que baja de 0,773681640625 a 0,7359212040901184. El propio autor aclara que se trata de pérdida de entrenamiento, no de una métrica de precisión por tarea ni de benchmark. El paquete incluye la configuración de lanzamiento (`adaption_sft_config.json`), una instantánea de la configuración del modelo base, los ficheros del tokenizador, la plantilla de chat, el estado del entrenador y un esbozo de model card de PEFT. No se incluyen los pesos del modelo base ni se realizó ninguna prueba de inferencia o de compatibilidad durante la preparación del paquete.

## Capacidades

- Generación de evaluaciones estructuradas de incidentes: severidad, categoría, escalado, causa raíz probable, diagnósticos, acciones recomendadas, información faltante y nivel de incertidumbre.
- Seguimiento de instrucciones de triaje mediante SFT en formato de chat.
- Razonamiento sobre el contexto de un incidente para proponer hipótesis de causa raíz y pasos de diagnóstico.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no validado).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible; las capas de visión no se adaptan y el adaptador excluye `model.visual`.
- Capacidad de inferencia autónoma: no, requiere cargar un modelo base compatible con la arquitectura Qwen3.5 además del adaptador.

## Casos de uso

- Triaje inicial de incidentes en operaciones: el adaptador puede recibir la descripción de un incidente y devolver una evaluación estructurada con severidad, categoría y escalado, lo que facilita clasificar y enrutar tickets de forma consistente.
- Asistencia a guardias de soporte: ante una alerta, el modelo puede proponer una causa raíz probable y una lista de comprobaciones diagnósticas, reduciendo el tiempo hasta la primera acción correctiva.
- Generación de resúmenes post-incidente: a partir de la transcripción o del histórico de un incidente, el adaptador puede producir un borrador estructurado con acciones recomendadas e información faltante que el equipo revise.
- Detección de información incompleta en reportes: el modelo está entrenado para señalar qué datos faltan y su nivel de incertidumbre, lo que resulta útil en formularios de reporte de incidentes que llegan incompletos.
- Enrutamiento y priorización en mesas de ayuda: la salida estructurada de severidad y categoría puede alimentar reglas de escalado o sistemas de ticketing, siempre que se valide la precisión antes de automatizar decisiones.
- Evaluación comparativa de adaptadores de dominio: al ser un LoRA pequeño (21,8 M de parámetros) sobre un base de 2B, sirve como caso de estudio para medir coste y beneficio de adaptar modelos pequeños a tareas operativas específicas.
- Prototipado de asistentes de fiabilidad (SRE) en entornos de laboratorio: puede integrarse en un pipeline de pruebas para generar borradores de análisis que un humano valida, sin exponerlo a decisiones críticas sin supervisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica registrada es la pérdida de evaluación durante el entrenamiento (de 0,773681640625 a 0,7359212040901184 en 808 pasos de optimizador y 4 épocas), que el autor indica explícitamente que no constituye una puntuación de precisión por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base Qwen3.5-2B. Como referencia orientativa, un modelo de 2B parámetros en FP16 requiere en torno a 4-5 GB de VRAM solo para pesos, más memoria para el contexto y el adaptador (unos 87 MB en F32).
- GPU recomendadas: no disponible en la información proporcionada. Para un base de 2B, tarjetas consumer como RTX 3060 de 12 GB, RTX 4070 o RTX 4090 serían suficientes en FP16, y GPUs de datacenter como A100 o H100 no serían necesarias.
- ¿Cabe en GPU consumer? Previsiblemente sí, en tarjetas con 8 GB o más de VRAM, siempre que se use el modelo base correcto y en precisión adecuada; no se ha validado.
- Opciones de despliegue: requiere un cargador PEFT/LoRA compatible (la model card cita PEFT 0.15.1 y una configuración de adaptador que registra Transformers 5.13.0) y un runtime que soporte la arquitectura Qwen3.5. No se ha probado con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador ni de modelos comparables verificados en la información proporcionada. La única comparación posible es estructural, frente a otros adaptadores LoRA de dominio sobre modelos base de 2B parámetros, para los que no hay datos publicados en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IntegrAI Incident Triage (este adaptador) | 21,8 M (adaptador) sobre base 2B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, estado "preparado para revisión" |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado de publicación: el propio autor lo declara "preparado para revisión, no aprobado como modelo público verificado". No debe tratarse como un modelo validado para producción.
- Identidad del modelo base sin confirmar: la configuración de entrenamiento cita `Qwen/Qwen3.5-2B` y la configuración exportada del adaptador registra `togethercomputer/Qwen3.5-2B`. El autor advierte de que no se ha confirmado que ambos identificadores correspondan al mismo checkpoint o revisión.
- Compatibilidad de inferencia no validada: no se ha cargado el modelo base junto con el adaptador, por lo que no hay garantía de que la inferencia funcione correctamente.
- Ausencia de benchmarks: no hay métricas de precisión por tarea, por lo que no se puede evaluar la calidad real de las evaluaciones de incidentes generadas.
- Riesgo de alucinación: no cuantificado. En tareas de diagnóstico de causa raíz, un modelo sin validación puede inventar causas o acciones; requiere supervisión humana.
- Licencia no confirmada: la model card no registra una licencia confirmada ni la procedencia de los datos de entrenamiento. El autor recomienda confirmar derechos de publicación, atribución y aprobación de privacidad de los datos antes de publicar el paquete.
- Contexto e idiomas: no disponibles; no se especifica la longitud de contexto soportada ni los idiomas cubiertos.
- Capas de visión no adaptadas: el adaptador excluye 251 módulos bajo `model.visual`, por lo que no debe esperarse soporte multimodal.
- Dependencias de versión: requiere un cargador PEFT/LoRA compatible (PEFT 0.15.1 citado) y un runtime con soporte de la arquitectura Qwen3.5; versiones distintas pueden romper la carga.
- Datos de entrenamiento no descritos: la model card no detalla el conjunto de datos, su tamaño ni su composición, lo que impide evaluar sesgos o cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/mugeshbabu/integrai-incident-intelligence
- Modelo base citado en la configuración de entrenamiento: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base citado en la configuración exportada del adaptador: https://huggingface.co/togethercomputer/Qwen3.5-2B (no accesible públicamente durante la inspección según la model card)
