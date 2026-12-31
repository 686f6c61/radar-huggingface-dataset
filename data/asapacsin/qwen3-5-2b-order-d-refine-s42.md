# Asapacsin/qwen3.5-2b-order-d-refine-s42

## Resumen
`Asapacsin/qwen3.5-2b-order-d-refine-s42` es un ajuste fino de `Qwen/Qwen3.5-2B` desarrollado por Pascal Wong (usuario `Asapacsin`), orientado a agentes conversacionales que resuelven tareas de análisis de datos mediante herramientas. El modelo se obtiene tras un pipeline de posentrenamiento en tres etapas: destilación de trayectorias fuera de política con SFT, seguida de Async GRPO filtrado por alta señal y una refinación final con GRPO no filtrado a tasa de aprendizaje baja.

El modelo base `Qwen/Qwen3.5-2B` es multimodal de tipo `image-text-to-text` (entrada de texto e imagen) con 2.213.241.664 parámetros. Su relevancia principal es metodológica: el autor publica una comparativa experimental controlada que muestra cómo el posentrenamiento por etapas sobre un entorno sandbox (`SmolDataEnvs@v1.1`) eleva la precisión global de tareas del 18,85 % (base) al 45,08 % (esta refinación), con tasas de finalización mediante `submit_answer` del 91,6 % y una media de 5,63 turnos.

El modelo se publica bajo licencia Apache 2.0, en formato de pesos `safetensors` y con soporte de `transformers`, lo que permite la evaluación local y su integración en pipelines de agentes compatibles con `endpoints_compatible`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline `image-text-to-text`) basada en `Qwen/Qwen3.5-2B`; detalles de la arquitectura interna no disponibles |
| Parámetros totales | 2.213.241.664 (metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en `safetensors`; no se detallan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`transformers`) |
| Tamaño del repositorio | 8,9 GB |
| Entorno de entrenamiento/evaluación | `FineEnvs/SmolDataEnvs@v1.1` (`openenv-data-analysis-env`, `run_python` + `submit_answer`, límite de 10 turnos) |
| Versión base | `Qwen/Qwen3.5-2B` (finetune) |

## Arquitectura y entrenamiento
El ajuste parte de `Qwen/Qwen3.5-2B` con pesos completos y se entrena mediante un pipeline de tres etapas documentado por el autor. La etapa 1 (`Group B`) es un SFT de pesos completos sobre 322 trayectorias ganadoras seleccionadas (190.524 tokens de asistente no enmascarados, divididas al 50/50 entre trayectorias limpias y de recuperación), aplicando enmascarado de errores por paso estilo SWE-Lego y un tope por tarea estilo SWE-Gym (`max_per_task = 2`). El entrenamiento se realizó durante 3 épocas con `lr = 1e-5`, `kl_beta = 0.01` y reinicio de ancla por época (`seed = 42`).

La etapa 2 (`Group D`) aplica Async GRPO con filtrado de tareas de varianza cero sobre `Group B`, usando 386 tareas fronterizas (98 fáciles, 238 medias y 50 difíciles) durante 1 época (67 pasos), con `num_generations = 8`, `lr = 1e-6`, `max_staleness = 4`, `token_budget = 32768` y `seed = 42`. La etapa 3 (esta refinación, `D_refine`) continúa Async GRPO desde `Group D` sobre 80 tareas oficiales de entrenamiento sin fuga (27 fáciles, 33 medias y 20 difíciles) con 8 rollouts por tarea, 11 pasos de optimizador y `lr = 5e-7` (`seed = 43`). El autor declara que solo se usaron splits de `train`, excluyendo `eval` y `test` en todas las etapas.

## Capacidades
- Generación de texto y razonamiento conversacional multiturno dentro de un entorno de agente.
- Uso de herramientas en sandbox: ejecución de Python en vivo (`run_python`) y envío de respuesta final (`submit_answer`) a través de `openenv-data-analysis-env`.
- Resolución de tareas de análisis de datos con límite de 10 turnos, gestionando recuperación tras errores de herramienta.
- Capacidad declarada de entrada imagen-texto por el pipeline `image-text-to-text` heredado del modelo base; no se documentan evaluaciones específicas de visión en la información disponible.
- Ajuste específico para agentes de un solo dominio (análisis de datos); el soporte general de tool calling fuera de ese entorno no está documentado.
- Soporte multilingüe: no disponible en la información proporcionada.
- No se menciona ningún modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso
- Agentes de análisis de datos en sandbox: el modelo ejecuta código Python en un entorno aislado y envía respuestas verificables, con una tasa de finalización del 91,6 % en las 488 evaluaciones del autor y una media de 5,63 turnos por episodio.
- Automatización de pipelines de limpieza y exploración de tablas: puede encadenar lecturas, transformaciones y comprobaciones dentro del límite de 10 turnos del entorno, con 2.745 tokens por episodio de media, lo que reduce el coste de contexto frente a alternativas de la misma serie.
- Recuperación ante errores de herramienta: entrenado con trayectorias de recuperación al 50 % y con una tasa de recuperación de errores del 38,1 %, es adecuado para agentes que deben reaccionar a excepciones de código y reintentar con correcciones.
- Evaluación académica de metodologías de posentrenamiento para agentes: el repositorio del autor incluye el andamiaje de reproducibilidad y una comparativa controlada entre base, SFT, GRPO filtrado y refinación, por lo que sirve como punto de partida para reproducir experimentos con `trl`, `sft` y `async-grpo`.
- Prototipado de agentes con presupuesto reducido: al tener solo 2,21 mil millones de parámetros, se puede ejecutar en GPU de consumo o incluso en CPU para validar flujos de `openenv` antes de escalar a modelos mayores.
- Integración en servicios compatibles con endpoint: la etiqueta `endpoints_compatible` permite desplegar el modelo como endpoint conversacional y conectarlo a orquestadores que esperen mensajes con imagen y texto.
- Formación y docencia: el pipeline en tres etapas y las métricas por dificultad (fácil, medio, difícil) ofrecen un caso de estudio concreto para explicar diferencias entre SFT y RL con GRPO en entornos de herramientas.

## Benchmarks y rendimiento
Los datos provienen de `SmolDataEnvs@v1.1` en `eval_verified` sobre 61 tareas no vistas y 8 ejecuciones por tarea (488 episodios por modelo), medidos por el autor:

| Modelo | Precisión global | Fácil (n=72) | Medio (n=280) | Difícil (n=136) | Tasa de error de herramienta | Recuperación de error | Tokens/episodio | Turnos medios | `submit_answer` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `A` Base (`Qwen/Qwen3.5-2B`) | 18,85 % | 58,33 % | 14,29 % | 7,35 % | 82,4 % | 13,2 % | 3.123 | 7,85 | 36,3 % |
| `B` SFT etapa 1 | 36,89 % | 80,56 % | 29,29 % | 29,41 % | 75,6 % | 32,5 % | 2.407 | 6,38 | 74,4 % |
| `C` GRPO filtrado | 39,55 % | 93,06 % | 33,93 % | 22,79 % | 85,2 % | 35,1 % | 5.082 | 6,74 | 68,6 % |
| `D` SFT + GRPO filtrado | 44,88 % | 87,50 % | 36,79 % | 38,97 % | 77,7 % | 39,8 % | 3.155 | 5,89 | 88,5 % |
| `D_refine` (este modelo) | 45,08 % | 88,89 % | 40,36 % | 31,62 % | 75,8 % | 38,1 % | 2.745 | 5,63 | 91,6 % |

La comparación frente al base cita una diferencia de +26,23 puntos (+0,2623 con intervalo de confianza [0,1947, 0,3279]), con 42 tareas mejoradas, 1 empeorada y 18 empatadas. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación; como referencia de cálculo, 2,213 mil millones de parámetros en FP16/BF16 ocupan aproximadamente 4,4 GB de pesos, y en int8 unos 2,2 GB, sin contar estado de contexto ni caché KV, que el autor no detalla.
- GPU recomendadas: no disponible; el tamaño permite ejecutarlo con holgura en tarjetas de consumo tipo RTX 4090 o RTX 3090 en BF16, aunque no hay mediciones publicadas.
- Despliegue: compatible con `transformers` (librería declarada) y con endpoints compatibles según la etiqueta `endpoints_compatible`. No se mencionan recetas de vLLM, llama.cpp, Ollama ni TGI, ni existen versiones GGUF oficiales.
- Latencia y throughput: no disponibles.
- Consumo de contexto por episodio reportado en las evaluaciones: 2.745 tokens de media, 13 % menos que `Group D` y 46 % menos que el GRPO filtrado `C`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión global (SmolDataEnvs) | `submit_answer` | Licencia |
|---|---|---:|---:|---:|---|
| `D_refine` (este modelo) | 2,21 B | No disponible | 45,08 % | 91,6 % | Apache 2.0 |
| `D` (`qwen3.5-2b-order-d-s42`) | 2,21 B (base común) | No disponible | 44,88 % | 88,5 % | Apache 2.0 |
| `B` (`qwen3.5-2b-order-b-s42`) | 2,21 B (base común) | No disponible | 36,89 % | 74,4 % | Apache 2.0 |
| `Qwen/Qwen3.5-2B` (base) | 2,21 B | No disponible | 18,85 % | 36,3 % | Apache 2.0 |

Las alternativas externas de la misma categoría y tamaño (otros modelos de 2 B orientados a agentes de análisis de datos) no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- El modelo está especializado en un único entorno (`openenv-data-analysis-env` de `SmolDataEnvs@v1.1`); su comportamiento fuera de ese dominio o con otras herramientas no está evaluado y el rendimiento generalista puede degradarse tras el posentrenamiento.
- El rendimiento en tareas difíciles de la refinación (31,62 %) es inferior al de la etapa `D` (38,97 %): la mejora global de +0,2 puntos conlleva una pérdida de 7,35 puntos en el tramo difícil.
- La tasa de error de herramienta se mantiene en el 75,8 % y la de recuperación de errores en el 38,1 %, cifras altas que condicionan la fiabilidad en producción.
- El conjunto de evaluación consta de 61 tareas y 8 repeticiones por modelo, con una única evaluación publicada por el autor y sin revisión independiente; la generalización a dominios externos no está establecida.
- No se documenta soporte multilingüe, longitud de contexto real, sesgos ni cuantizaciones oficiales, por lo que cualquier uso en producción debería medirse antes de desplegar.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener términos propios no reproducidos en la información disponible; conviene revisar la licencia del modelo raíz.
- El repositorio figura con 0 descargas y 0 likes en la fecha de consulta, por lo que no existe validación de la comunidad ni reportes de fallos.
- No se mencionan salvaguardas de contenido, filtros de seguridad ni evaluación de alucinación; el modelo podría emitir código o conclusiones erróneas en el sandbox sin advertencia explícita.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Asapacsin/qwen3.5-2b-order-d-refine-s42
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de código y reproducibilidad: https://github.com/Asapacsin/agent-post-training-order
- Perfil de GitHub del autor: https://github.com/Asapacsin
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/pascal-wong-abb77b170/
- Etapa `B` (SFT): https://huggingface.co/Asapacsin/qwen3.5-2b-order-b-s42
- Etapa `D` (SFT + GRPO filtrado): https://huggingface.co/Asapacsin/qwen3.5-2b-order-d-s42
- Dataset de entorno: `FineEnvs/SmolDataEnvs` (versión `v1.1`, referenciado en la model card; URL no proporcionada)
