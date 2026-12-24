# memchad/memchad_h3_training_adapter

## Resumen
memchad_h3_training_adapter es un adaptador de entrenamiento (LoRA) para el modelo de generacion de video MiniMax H3, publicado por el usuario memchad. Su funcion concreta no es generar video por si mismo, sino actuar como adaptador auxiliar durante el entrenamiento de LoRA de semejanza (likeness LoRA) sobre MiniMax H3: permite entrenar unicamente con fotografias y que los clips generados mantengan movimiento fluido, evitando el problema de fotogramas practicamente congelados que aparece con otros adaptadores.

El adaptador se carga a fuerza 1.0 durante el entrenamiento y se retira al generar, jugando entonces el LoRA de semejanza entrenado a fuerza 1.0. Segun las pruebas del autor, con 12 semillas de un plano medio, consigue una puntuacion de semejanza facial (AuraFace) de 0.780 y un 0% de fotogramas casi congelados, frente a 0.685 y un 20% del adaptador Ostris v2 en una sola pasada de entrenamiento.

El archivo ocupa 0.3 GB, tiene rango 32 y se distribuye bajo la MiniMax H3 Community License, que restringe el uso en Estados Unidos, Union Europea, Reino Unido y Corea del Sur salvo permiso de MiniMax. Toda la informacion de rendimiento procede del propio autor y ha sido validada unicamente en la herramienta Fizgig.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax H3; rango 32 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (adaptador LoRA, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MiniMax H3 Community License Agreement (con restricciones en EE. UU., UE, Reino Unido y Corea del Sur) |
| Formato de pesos | safetensors (repo de 0.3 GB) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA de rango 32 acoplado al modelo base MiniMaxAI/MiniMax-H3, especializado en el entrenamiento de LoRA de semejanza facial. El adaptador se entreno durante 6.640 pasos sobre 3.320 fotografias publicas del conjunto PD12M (Spawning), con las fuentes documentadas en el archivo `data/photo_sources.csv` del repositorio.

No se dispone de informacion sobre la arquitectura interna del modelo base MiniMax H3, el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de tecnicas como RLHF o DPO. El proposito del adaptador es preservar el movimiento del video resultante cuando el LoRA de semejanza se entrena solo con imagenes fijas, un escenario donde otros adaptadores producen clips con fotogramas practicamente congelados.

## Capacidades
- Adaptador de entrenamiento para LoRA de semejanza facial sobre MiniMax H3 (generacion de video).
- Permite entrenar el LoRA unicamente con fotografias (a 1024 y a 512 por imagen) y obtener clips con movimiento.
- Se carga a fuerza 1.0 durante el entrenamiento y se retira en la inferencia.
- Integrable en Fizgig mediante el parametro `--training_adapter memchad_h3_training_adapter.safetensors`.
- No genera video por si mismo: requiere el modelo base MiniMax H3 y el flujo de entrenamiento correspondiente.
- No dispone de capacidades de texto, codigo, vision ni tool calling; es un adaptador de pesos, no un modelo de lenguaje.

## Casos de uso
- Entrenamiento de LoRA de semejanza facial para cortos o videos personalizados: se entrena con un conjunto de fotos de una persona y, al retirar el adaptador en generacion, el LoRA produce clips con el rostro de esa persona y movimiento natural.
- Creacion de contenido de marca con un rostro autorizado: el adaptador reduce el riesgo de clips casi congelados, lo que permite generar planos de producto o planos medios con movimiento realista a partir de un LoRA de identidad.
- Prototipado rapido de personajes en pipelines de video generativo: entrenar solo con fotos acelera iteraciones frente a necesitar videos de referencia.
- Evaluacion comparativa de adaptadores de entrenamiento: el repositorio incluye `data/scores.csv` con las 12 semillas, util para reproducir y comparar metodologias de entrenamiento de LoRA.
- Investigacion sobre fidelidad de identidad en video generativo: la metrica AuraFace de similitud facial y la tasa de fotogramas congelados son indicadores cuantificables para estudiar el compromiso entre semejanza y movimiento.
- Ajuste fino en produccion con requisitos de coherencia temporal: los ajustes recomendados (rango 16, automagic3 a 1e-6, bloques 20-49, EMA 0.98, unas 50 iteraciones por foto) sirven de receta base para equipos que despliegan LoRA sobre MiniMax H3.
- Uso en entornos con acceso a Fizgig: el flujo completo (carga del adaptador, entrenamiento y retirada en inferencia) esta documentado exclusivamente para esa herramienta.

## Benchmarks y rendimiento
Resultados publicados por el autor (mismas fotos, ajustes y orden de fotos, 12 semillas de un plano medio, medidos en Fizgig):

| Adaptador de entrenamiento | Semejanza (AuraFace) | Peor clip | Fotogramas casi congelados |
|---|---|---|---|
| memchad | 0.780 | 0.736 | 0% |
| memchad, segundo entrenamiento con otro orden de fotos | 0.774 | 0.752 | 0% |
| Ostris v2 (un entrenamiento) | 0.685 | 0.589 | 20% |

La metrica de semejanza es la puntuacion de reconocimiento facial AuraFace (mas alta indica mayor cercania). En planos cercanos, ambos adaptadores quedan aproximadamente a la par. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el adaptador pesa 0.3 GB y se aplica sobre el modelo base MiniMax H3, cuyos requisitos no estan documentados.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; depende por completo de los requisitos del modelo base MiniMax H3.
- Opciones de despliegue: Fizgig (unica herramienta citada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entrenamiento: el autor documento 2.350 pasos sobre 47 fotos (unas 50 iteraciones por foto) en Fizgig; el tiempo de entrenamiento y el hardware empleado no se indican.

## Comparativa con modelos similares
| Adaptador | Rango | Pasos de entrenamiento | Semejanza (AuraFace) | Fotogramas casi congelados | Licencia | Herramienta validada |
|---|---|---|---|---|---|---|
| memchad_h3_training_adapter | 32 | 6.640 | 0.780 | 0% | MiniMax H3 Community License | Fizgig |
| Ostris v2 | no disponible | no disponible | 0.685 | 20% | no disponible | Fizgig |
| Otros adaptadores de entrenamiento para MiniMax H3 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de comparacion directa frente a Ostris v2 con las metricas anteriores. No hay datos publicados sobre otros adaptadores equivalentes para MiniMax H3.

## Limitaciones y advertencias
- Los ojos pueden salir demasiado abiertos; el autor recomienda reentrenar con otra semilla de ordenacion y no aplicar el LoRA por encima de fuerza 1.0.
- En planos medios la piel resulta algo lisa y el pelo algo ordenado; Ostris v2 conserva mas textura en ambos.
- Los colores pueden sesgarse hacia tonos calidos.
- Todas las pruebas se limpiaron en Fizgig, con dos identidades y ajustes afinados para este adaptador; no hay garantia de generalizacion a otros flujos o herramientas.
- Licencia restrictiva: la MiniMax H3 Community License (seccion V y Exhibit A) excluye actualmente Estados Unidos, Union Europea, Reino Unido y Corea del Sur salvo permiso explicito de MiniMax.
- El adaptador no es un modelo autonomo: no puede usarse sin el modelo base MiniMax H3.
- No se documentan idiomas soportados, cuantizaciones ni riesgos de alucinacion propios del adaptador.

## Enlaces
- Hugging Face: https://huggingface.co/memchad/memchad_h3_training_adapter
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Herramienta Fizgig: https://github.com/shootthesound/Fizgig
- Dataset PD12M (Spawning): https://huggingface.co/datasets/Spawning/PD12M
