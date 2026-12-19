# BurnyCoder/collider-ml-t1-c1a-top-shuffled-s42

## Resumen

BurnyCoder/collider-ml-t1-c1a-top-shuffled-s42 es un modelo de clasificación de jets ("jet tagging") en el ámbito de la física de colisionadores, desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto de aprendizaje automático para física de altas energías. Se trata de una ejecución concreta (run ID `t1_c1a_top_shuffled_s42`) del track de control `track1` sobre el conjunto de datos `top`, orientada a distinguir jets de quarks top frente a jets de QCD.

El modelo tiene 2.327.284 parámetros, está implementado en PyTorch con arquitectura etiquetada como Lorentz-equivariant y se distribuye con licencia MIT. Su relevancia radica en que forma parte de un estudio reproducible y abierto sobre clasificación de jets con invariancia Lorentz, una tarea central en experimentos como el LHC, donde la identificación de jets de top es clave para medidas del Modelo Estándar y búsquedas de nueva física.

No obstante, los resultados publicados son modestos (exactitud 0,5435, AUC 0,5743), lo que sugiere que se trata de una ejecución de control o de referencia más que de un modelo listo para producción. El repositorio ocupa 0,0 GB y no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lorentz-equivariant (red neuronal en PyTorch; detalles internos no disponibles) |
| Parametros totales | 2.327.284 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (implementado en PyTorch) |

## Arquitectura y entrenamiento

La model card describe el modelo como Lorentz-equivariant y lo etiqueta con `jet-tagging`, `collider-physics` y `high-energy-physics`. Se trata, por tanto, de una red de clasificación de jets que procesa las constituyentes de cada jet (se observan ejemplos con 17, 38, 61 y 45 constituyentes) y produce una predicción binaria Top frente a QCD. La invariancia Lorentz es una propiedad deseable en este dominio porque las distribuciones físicas relevantes son covariantes bajo transformaciones de Lorentz, y construirla en la arquitectura reduce la necesidad de aumentación de datos.

No se dispone en la información proporcionada de detalles sobre el número de capas, el mecanismo de equivariancia concreto, el número de tokens o eventos de entrenamiento, la composición exacta del dataset `top`, ni de si se emplearon técnicas de regularización, aumentación (el sufijo `shuffled` sugiere algún tipo de permutación de constituyentes) o ajuste fino. Tampoco se indica si hubo calibración posterior; sí se reporta un ECE bajo temperatura escalada en validación de 0,00484, lo que indica una calibración muy ajustada de las probabilidades.

## Capacidades

- Clasificación binaria de jets: distingue jets de quark top frente a jets de QCD a partir de las constituyentes del jet.
- Entrada basada en constituyentes: procesa jets con un número variable de constituyentes (se observan ejemplos de 17 a 61).
- Equivariancia Lorentz: la arquitectura está diseñada para respetar simetrías Lorentz en las características de entrada.
- Salida probabilística calibrada: proporciona probabilidades (por ejemplo, p=0.5022) con ECE bajo en validación.
- Métricas de evaluación publicadas: exactitud, ROC AUC / Macro OvO AUC, R50, R30, ECE y QCD Mass-Sculpting DCorr.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Identificación de jets de top en análisis de física de colisionadores: el modelo clasifica jets individuales como Top o QCD, lo que puede integrarse en cadenas de selección de eventos en estudios del LHC o en simulaciones de detectores.
- Reproducción y comparación de métodos Lorentz-equivariantes: al estar publicado con código y paper enlazados, sirve como referencia reproducible para comparar arquitecturas equivariantes frente a baselines no equivariantes.
- Estudio de calibración de clasificadores en física de altas energías: el ECE reportado (0,00484) permite analizar técnicas de calibración de probabilidades en un dominio científico con requisitos estrictos de interpretabilidad estadística.
- Análisis de sensibilidad a la permutación de constituyentes: el sufijo `shuffled` del run sugiere un experimento de control sobre ordenamiento de constituyentes, útil para estudiar qué información posicional aporta la arquitectura.
- Control de calidad en pipelines de simulación: puede usarse para evaluar la coherencia de datos simulados de jets comparando predicciones del modelo con etiquetas verdaderas en conjuntos de validación.
- Educación y divulgación en ML para física: el modelo, pequeño (2,3 M de parámetros) y con licencia MIT, es adecuado como ejemplo didáctico de aplicación de aprendizaje profundo a datos de colisionadores.
- Evaluación de métricas específicas de dominio: las métricas R50, R30 y QCD Mass-Sculpting DCorr publicadas permiten estudiar el comportamiento del clasificador bajo criterios de física de jets (tasas de rechazo y sculpting de masa).

## Benchmarks y rendimiento

Resultados publicados en la model card (run `t1_c1a_top_shuffled_s42`):

| Metrica | Valor |
|---|---:|
| Accuracy | 0.54350 |
| ROC AUC / Macro OvO AUC | 0.57431 |
| R50 | 2.48433 |
| R30 | 4.53505 |
| ECE (val temp-scaled) | 0.00484 |
| QCD Mass-Sculpting DCorr | 0.07574 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 2,3 M de parámetros, el modelo es muy pequeño y cabría holgadamente en cualquier GPU consumer, aunque no se especifica el formato de pesos ni el pico de memoria.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con soporte PyTorch (incluidas RTX 3060/4060 o superiores) sería suficiente, pero es una inferencia no confirmada por el autor.
- Cabe en GPU consumer: sí, por el número de parámetros (2,3 M), aunque no hay datos oficiales de memoria.
- Opciones de despliegue: PyTorch (framework declarado en los tags); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El proyecto pertenece a una línea de investigación (clasificación de jets Lorentz-equivariante) en la que existen otros trabajos publicados, pero no se incluyen en la información disponible datos que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Rendimiento modesto: exactitud de 0,5435 y AUC de 0,5743, apenas por encima de una clasificación aleatoria; no es adecuado para uso en producción sin mejoras sustanciales.
- Ejemplos de la model card con probabilidades muy próximas a 0,5 (por ejemplo, p=0.5022, p=0.50139), lo que indica baja confianza discriminativa en esos casos.
- El run pertenece al track `control`, por lo que su propósito parece ser servir de referencia experimental, no de modelo final.
- No hay información sobre sesgos, dominios de aplicación válidos ni generalización fuera del dataset `top`.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; el autor no ofrece soporte ni mantenimiento declarado.
- No es un modelo de lenguaje: no debe evaluarse con criterios de modelos generativos (contexto, idiomas, tool calling).
- El repositorio no muestra descargas ni likes, y el tamaño reportado es 0,0 GB, lo que puede indicar que los pesos no están incluidos o que el repositorio solo contiene metadatos y resultados; conviene verificar antes de usarlo.
- No se especifica el formato de pesos ni instrucciones de carga, por lo que la reproducibilidad depende del código externo enlazado.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-c1a-top-shuffled-s42
- Código y paper: https://github.com/BurnyCoder/collider-physics-machine-learning
