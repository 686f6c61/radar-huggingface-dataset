# elnachto/laya-triage-multilingual

## Resumen

laya-triage-multilingual es un modelo de clasificación de texto especializado en el triaje automático de issues de GitHub. Desarrollado por elnachto como un fine-tune del modelo base convaiinnovations/laya-multilingual (mmBERT-base, 322 millones de parámetros), clasifica issues escritos en cualquier idioma en cuatro categorías: bug, feature, question y docs. Forma parte de la GitHub Action laya-triage, donde convive con el modelo específico para inglés laya-triage-en.

La versión v1.1, la actual, parte de la v1.0 y se afina sobre 97.593 issues, de los cuales 47.593 provienen de repositorios activos y fueron etiquetados por mantenedores, mientras que 50.000 proceden del conjunto NLBSE'23 para preservar el conocimiento previo. El resultado es una mejora medible: la precisión en issues reales de repositorios no vistos pasa del 65,1% al 72,2% en validación, y del 74,0% al 77,6% en el conjunto de 288 repositorios activos.

El modelo cubre 14 idiomas medidos (inglés, alemán, español, portugués, francés, indonesio, vietnamita, ruso, turco, chino, japonés, coreano, árabe e hindi) y destaca por su calibración de probabilidades: temperatura 1.013 y ECE de 0.037 sobre issues recientes de validación. Su relevancia actual radica en que la mayoría de las issues no inglesas en repositorios reales están en chino, y este checkpoint ofrece un rendimiento superior al servicio hosted Jev (TypeSafe) en 11 de los 14 idiomas evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-base (transformer encoder), fine-tune para clasificación |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16) |
| Idiomas soportados | multilingual, en, de, es, pt, fr, id, vi, ru, tr, zh, ja, ko, ar, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de clasificación sobre convaiinnovations/laya-multilingual, que a su vez se basa en mmBERT-base con 322 millones de parámetros. La tarea es clasificación de texto en cuatro clases (bug, feature, question, docs), con una cabeza de clasificación entrenada sobre el encoder preentrenado. La receta de entrenamiento emplea AdamW con learning rate de 2.5e-5 para el encoder y 1e-4 para la cabeza, label smoothing de 0.1 y precisión bf16.

El entrenamiento de v1.0 utilizó 2.000 issues de entrenamiento del conjunto NLBSE'23 (500 por clase), traducidas a 13 idiomas con NLLB-200 distilled 600M, más los originales en inglés y 10.000 issues adicionales en inglés, totalizando 35.200 ejemplos. Los bloques de código, stack traces y mensajes de error se dejaron sin traducir para reflejar issues reales. La v1.1 parte de ese checkpoint y se afina sobre 97.593 issues: 47.593 issues recientes de repositorios activos etiquetados por un mantenedor y 50.000 issues de NLBSE'23 para no perder lo aprendido. Se excluyeron los repositorios usados en validación y test. La mezcla de clases de entrenamiento fue bug 53,2%, feature 30,8%, question 11,0% y docs 5,0%, almacenada en `rl_agent_config.json` bajo `laya_triage.mezcla_base` para permitir el reajuste de priors por repositorio. La calibración se realizó con temperatura 1.013.

## Capacidades

- Clasificación de issues de GitHub en cuatro categorías: bug, feature, question y docs.
- Procesamiento multilingüe en 14 idiomas medidos: inglés, alemán, español, portugués, francés, indonesio, vietnamita, ruso, turco, chino, japonés, coreano, árabe e hindi.
- Clasificación de texto genérica con probabilidades calibradas (ECE 0.037), apta para umbrales de decisión fiables.
- Reajuste de priors de clase por repositorio mediante `class-priors`, que multiplica las probabilidades por las frecuencias de clase del repositorio y renormaliza.
- Integración con el router de Laya, que decide si una issue va al modelo inglés o a este modelo multilingüe.
- No soporta tool calling, function calling, agentes, visión ni audio: es un clasificador de texto puro.

## Casos de uso

- Triaje automático de issues en repositorios open source internacionales: la GitHub Action laya-triage enruta cada issue nueva al modelo inglés o a este multilingüe y aplica la etiqueta correspondiente (bug, feature, question, docs), reduciendo el trabajo manual de mantenedores que reciben issues en varios idiomas.
- Gestión de comunidades con issues en chino: dado que la mayoría de las issues no inglesas en repositorios reales están en chino, este checkpoint es el adecuado para proyectos con base de usuarios china, con una precisión del 84,8% en el conjunto NLBSE'23 traducido.
- Enrutamiento de soporte en empresas con clientes multilingües: el modelo puede clasificar tickets o mensajes de soporte en 14 idiomas para dirigirlos al equipo correcto (bugs a ingeniería, preguntas a soporte, documentación a technical writers).
- Priorización de backlog: aplicando `class-priors` con la distribución real de cada repositorio, el modelo ajusta sus probabilidades y permite ordenar issues por probabilidad de ser bugs críticos frente a mejoras.
- Análisis de tendencias en repositorios: clasificar grandes volúmenes de issues históricas para medir la proporción de bugs frente a features a lo largo del tiempo y por idioma, útil para informes de mantenimiento.
- Filtrado previo en pipelines de CI/CD: integrar el modelo como paso de clasificación antes de asignar revisores o disparar plantillas de respuesta automática según el tipo de issue.
- Moderación y limpieza de repositorios: detectar issues que son en realidad preguntas o documentación para redirigirlas a foros o wikis, mejorando la señal del issue tracker.

## Benchmarks y rendimiento

Resultados sobre issues reales no inglesas de repositorios no usados en entrenamiento:

| Conjunto | v1.0 | v1.1 |
|---|---|---|
| Issues recientes de 288 repositorios activos (1.031 enrutadas aquí), adaptadas a cada repositorio | 74,0% | 77,6% |
| Issues abiertas en 2026 (367 enrutadas aquí), priors ajustados a la mezcla balanceada del conjunto | 65,7% | 71,1% |

Precisión del sistema completo (router + ambos modelos) sobre 500 issues de validación de NLBSE'23 traducidas con NLLB-200, mezcla natural de clases, ±3 puntos por idioma:

| Idioma | Laya base | Jev (TypeSafe, hosted) | laya-triage v1.0 | laya-triage v1.1 |
|---|---|---|---|---|
| Inglés | 89,2% | 88,2% | 90,6% | 92,4% |
| Vietnamita | 71,2% | 84,4% | 86,6% | 87,6% |
| Alemán | 74,6% | 85,8% | 87,4% | 86,4% |
| Turco | 68,2% | 85,0% | 85,8% | 86,4% |
| Portugués | 74,0% | 86,6% | 84,8% | 86,4% |
| Indonesio | 73,8% | 86,0% | 85,6% | 86,2% |
| Español | 73,8% | 85,6% | 85,2% | 86,2% |
| Ruso | 70,8% | 85,8% | 84,6% | 85,6% |
| Francés | 71,6% | 85,2% | 84,2% | 85,4% |
| Hindi | 66,2% | 85,4% | 85,0% | 85,2% |
| Árabe | 67,4% | 84,8% | 84,0% | 85,0% |
| Chino | 68,2% | 83,8% | 86,2% | 84,8% |
| Japonés | 67,8% | 84,4% | 86,0% | 84,8% |
| Coreano | 64,2% | 83,8% | 84,4% | 84,8% |

Media sobre los 13 idiomas no ingleses: 85,8% para v1.1, 85,4% para v1.0 y 85,1% para Jev. v1.1 supera a Jev en 11 de 14 idiomas, aunque la mayoría de las diferencias están dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 322 millones de parámetros en bf16 ocupa aproximadamente 0,65 GB de pesos; con overhead de activaciones y batch pequeño, cabe holgadamente en 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060, RTX 4090 o incluso una GPU integrada con suficiente memoria compartida puede ejecutarlo. Para despliegue en servidor, una T4 o L4 es más que suficiente.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: al ser un modelo de la librería `laya`, el despliegue natural es mediante esa librería y la GitHub Action laya-triage. También puede servirse con frameworks estándar de transformers (PyTorch) o convertirse a ONNX para inferencia en CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media no inglesa (NLBSE'23) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-triage-multilingual v1.1 | 322 M | no disponible | 85,8% | Apache-2.0 | Hugging Face (pesos abiertos) |
| laya-triage-en | no disponible | no disponible | no disponible (solo inglés) | Apache-2.0 | Hugging Face |
| Jev (TypeSafe) | no disponible | no disponible | 85,1% | propietaria | servicio hosted |
| Laya multilingual (base) | 322 M | no disponible | 70,4% (media aprox. de la tabla) | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos presentes en la información proporcionada. laya-triage-multilingual v1.1 ofrece pesos abiertos con licencia Apache-2.0, a diferencia de Jev, que es un servicio hosted propietario, y supera a su modelo base en aproximadamente 15 puntos de precisión media en los 13 idiomas no ingleses evaluados.

## Limitaciones y advertencias

- La mayoría de las issues no inglesas en repositorios reales están en chino; el resto de idiomas se miden principalmente sobre traducciones automáticas, que son más limpias que issues reales que mezclan idiomas, código y mensajes de error en inglés.
- Solo se han evaluado 14 idiomas; el modelo base soporta otros, pero no han sido medidos.
- Las clases question y docs siguen siendo las más difíciles de clasificar, igual que en el modelo inglés.
- El modelo está entrenado para la tarea concreta de triaje de issues de GitHub; su uso fuera de ese dominio (por ejemplo, clasificación de texto genérica) no está validado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en issues ambiguas o con mezcla de idiomas.
- La distribución de clases de entrenamiento está desbalanceada (bug 53,2%, feature 30,8%, question 11,0%, docs 5,0%); sin reajuste de priors, las predicciones favorecen bug y feature.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base convaiinnovations/laya-multilingual.
- Los resultados por idioma tienen un margen de ±3 puntos, por lo que las diferencias pequeñas frente a Jev no son concluyentes.
- No se documentan sesgos específicos más allá de los derivados de los datos de GitHub y del conjunto NLBSE'23.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elnachto/laya-triage-multilingual
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Modelo inglés complementario: https://huggingface.co/elnachto/laya-triage-en
- GitHub Action laya-triage: https://github.com/elnachto/laya-triage
- Repositorio del autor: https://github.com/elnachto
- Conjunto de datos NLBSE'23: https://github.com/nlbse2023/issue-report-classification
- Traducción NLLB-200 distilled 600M: https://huggingface.co/facebook/nllb-200-distilled-600M
- Perfil del modelo base en Hugging Face: https://huggingface.co/convaiinnovations
