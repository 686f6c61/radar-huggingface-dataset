# jlamperez/phail-2026-mix6-250k

## Resumen

`jlamperez/phail-2026-mix6-250k` es un adaptador LoRA de robótica entrenado sobre el modelo base `black-forest-labs/flux-3-action-droid` (variante `sd`), publicado por el usuario `jlamperez` como entrada final en la competición Physical AI Competition (PhAIL) 2026, con identificador de envío `4a6a8078a644666c`. Se trata de una política de acción para manipulación robótica con el brazo Franka, no de un modelo de lenguaje: el pipeline declarado es `robotics` y el adaptador se distribuye en formato PEFT.

El adaptador corresponde a los pesos EMA de la ejecución `sd_mix6_h100` tras 250 000 pasos de entrenamiento sobre la mezcla de datos `mix6`, e incluye el normalizador y el desnormalizador de la política. En la competición obtuvo una puntuación total de 0,607 en simulación y el puesto 10 en la clasificación pública del leaderboard. Su relevancia es acotada: es un artefacto de investigación reproducible (con código, build y write-up públicos) ligado a una competición concreta, con 0 descargas y 0 likes en el momento de la consulta.

El tamaño del repositorio es de 0,5 GB y la licencia es la FLUX Kommunity License v1.0, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `black-forest-labs/flux-3-action-droid`, variante `sd`; arquitectura interna del base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | FLUX Kommunity License v1.0 (`flux-kommunity-license`), solo uso no comercial |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), más ficheros JSON de normalizador y desnormalizador |
| Tamano del repositorio | 0,5 GB |
| Libreria | peft |
| Pipeline | robotics |
| Dataset de entrenamiento | `jlamperez/phail-2026` (mezcla `mix6`) |
| Pasos de entrenamiento | 250 000 (pesos EMA de la ejecución `sd_mix6_h100`) |
| Modelo base | `black-forest-labs/flux-3-action-droid` (repo con acceso restringido; requiere aceptar la licencia) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado mediante la librería PEFT, aplicado sobre el modelo base `black-forest-labs/flux-3-action-droid` en su variante `sd`. No se proporciona en la información disponible la arquitectura interna del modelo base (tipo de transformer, número de capas, dimensión de atención ni mecanismo de acción), por lo que no puede detallarse más allá de su condición de política de acción para robótica.

El entrenamiento se realizó sobre la mezcla de datos `mix6` del dataset `jlamperez/phail-2026`, que incluye demos generadas por el autor, durante 250 000 pasos en la ejecución denominada `sd_mix6_h100`. Los pesos publicados son los EMA (media móvil exponencial) de esa ejecución, junto con el normalizador y el desnormalizador de la política. No se documentan en la información disponible el número de tokens o episodios, la composición detallada del dataset, ni si se emplearon técnicas de ajuste por preferencias o refuerzo.

## Capacidades

- Generación de acciones de manipulación robótica para el brazo Franka en el entorno de la competición PhAIL 2026.
- Política entrenada específicamente para la tarea y la distribución de datos `mix6`; no es un modelo generalista.
- Incluye normalizador y desnormalizador de la política, necesarios para la inferencia.
- Se sirve como imagen de contenedor lista para despliegue: `docker.io/jlamperez/phail:flux3-ftsd-mix6-h100-250k-v1` (`sha256:d531f4cbf272fe42666a9c334a95815334442bc7760b55491feed2e2a5642e79`).
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio o modo de razonamiento: no disponible (no aplica a este tipo de modelo).
- Resultado en competición: 0,607 total en simulación, puesto 10 en el leaderboard público.

## Casos de uso

- Reproducción de la entrada de competición: desplegar la imagen Docker indicada y evaluar la política en el entorno de simulación de PhAIL 2026 para verificar la puntuación de 0,607 y el puesto 10 reportados. Es el uso principal y el único documentado por el autor.
- Investigación en aprendizaje por imitación y ajuste fino con LoRA sobre modelos base de acción: el adaptador sirve como referencia reproducible de una receta de fine-tuning (250 000 pasos, pesos EMA, normalizador incluido) con código y write-up públicos.
- Punto de partida para ajustes posteriores: al ser un adaptador PEFT sobre `flux-3-action-droid`, puede cargarse sobre el base y continuar el entrenamiento con datos propios, siempre que se acepte la licencia del repo base y se respete la restricción no comercial.
- Comparación de mezclas de datos en robótica: la mezcla `mix6` y el dataset `jlamperez/phail-2026` permiten estudiar el efecto de demos generadas por el autor frente a otras mezclas.
- Evaluación en simulación de políticas de manipulación con Franka: el adaptador puede integrarse en pipelines de evaluación offline antes de considerar transferencia a hardware real.
- Docencia y divulgación sobre PEFT aplicado a robótica: el repositorio de 0,5 GB y la disponibilidad de código y build steps lo hacen manejable para demostraciones de fine-tuning con LoRA.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuación total en simulación (PhAIL 2026) | 0,607 |
| Puesto en leaderboard público | 10 |
| Identificador de envío | `4a6a8078a644666c` |
| Pasos de entrenamiento | 250 000 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio del adaptador ocupa 0,5 GB, pero el modelo base `flux-3-action-droid` debe cargarse aparte y su tamaño no se indica en la información disponible.
- GPU recomendadas: no disponible. La ejecución de entrenamiento se denominó `sd_mix6_h100`, lo que sugiere uso de NVIDIA H100 durante el fine-tuning, aunque no se documenta el hardware de inferencia.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: imagen Docker `docker.io/jlamperez/phail:flux3-ftsd-mix6-h100-250k-v1`; carga del adaptador mediante la librería PEFT sobre el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de acción).
- Latencia y throughput: no disponible.
- Nota operativa: los ficheros JSON del repositorio contienen rutas relativas a la carpeta de trabajo del autor (`finetune/...`), por lo que deben reorientarse a la copia local del modelo base.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia contextual, el único punto de comparación explícito es el propio leaderboard de PhAIL 2026, donde esta entrada ocupa el puesto 10 con 0,607 puntos; no se detallan los modelos o entradas que ocupan el resto de posiciones.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jlamperez/phail-2026-mix6-250k` | no disponible | no disponible | 0,607 en simulación (puesto 10) | FLUX Kommunity License v1.0 (no comercial) | Público en HF, 0 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: FLUX Kommunity License v1.0, solo para fines no comerciales. Cualquier uso comercial requiere autorización de Black Forest Labs Inc.
- El adaptador es una obra derivada no oficial: Black Forest Labs Inc. no lo ha respaldado, aprobado ni validado.
- El modelo base `black-forest-labs/flux-3-action-droid` está en un repositorio con acceso restringido: es necesario aceptar su licencia antes de poder descargarlo.
- Especialización extrema: la política está entrenada para la mezcla `mix6` y el entorno de la competición PhAIL 2026; no hay evidencia en la información disponible de generalización a otras tareas, robots o entornos reales.
- Riesgo de sobreajuste a la distribución de entrenamiento y a la simulación; no se documentan evaluaciones en hardware físico.
- Rutas relativas en los JSON (`finetune/...`) que deben corregirse antes de la inferencia.
- Sin datos de sesgos, alucinación o limitaciones de contexto/idioma: no aplican o no están documentados para este tipo de artefacto.
- Adopción nula en el momento de la consulta (0 descargas, 0 likes) y creado/actualizado el 2026-12-17, lo que indica un artefacto recién publicado y sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jlamperez/phail-2026-mix6-250k
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-action-droid
- Dataset de entrenamiento: https://huggingface.co/datasets/jlamperez/phail-2026
- Código y build steps: https://github.com/jlamperez/phail-2026
- Write-up: https://jlamperez.github.io/phail-2026/
- Imagen Docker: `docker.io/jlamperez/phail:flux3-ftsd-mix6-h100-250k-v1` (`sha256:d531f4cbf272fe42666a9c334a95815334442bc7760b55491feed2e2a5642e79`)
- Licencia (LICENSE.md) y NOTICE: incluidos en el repositorio de Hugging Face del adaptador
