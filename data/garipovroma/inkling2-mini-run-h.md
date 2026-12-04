# garipovroma/inkling2-mini-run-h

## Resumen

Inkling 2 Mini restart maps (run H, denominado INDIGO-2) es un conjunto de pesos de interpretabilidad publicado por el usuario garipovroma en Hugging Face. No se trata de un modelo de lenguaje completo, sino de un artefacto de investigación que contiene mapas de reinicio (restart maps) que sustituyen el estado oculto entrante en determinadas visitas del cómputo de un modelo base llamado Inkling 2 Mini. El repositorio incluye tensores en float32 para las visitas 12 a 47, con mapas de rango variable según la visita.

El artefacto se construye sobre trabajos previos del mismo autor (run F, run G) y emplea una formulación concreta: dada una activación h, se normaliza con rms, se aplica una puerta silu sobre una proyección Wg y una proyección Wu, y se suma una actualización de bajo rango (X de forma [2304, 96] y Y de forma [96, 2304]) más un sesgo z y una salida a través de Wd. Esta estructura recuerda a mecanismos de gating tipo SwiGLU combinados con adaptadores de bajo rango, orientados a modificar la representación interna en puntos concretos del forward pass.

La relevancia es acotada y específica: sirve a investigadores en interpretabilidad mecanicista que quieran reproducir o analizar los experimentos de lens (readouts de tokens top-32 por visita) y comparar checkpoints. El tamaño del repositorio es de 0,3 GB y no incluye pipeline, idiomas declarados ni métricas de rendimiento generales. La licencia es "other" y los pesos heredan la licencia más restrictiva de las fuentes de datos (CC BY-SA 4.0 de BEAR y CC BY-NC 4.0 de EmpatheticDialogues).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de reinicio sobre un transformer base (Inkling 2 Mini); actualización con rms-norm, gating silu y adaptadores de bajo rango |
| Parametros totales | no disponible (el repositorio contiene tensores por visita; no se declara el total del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la más restrictiva de las fuentes: CC BY-NC 4.0) |
| Formato de pesos | safetensors (float32) y JSON de metadatos; readouts en .pt |

## Arquitectura y entrenamiento

Los restart maps actúan sobre 19 visitas H (24, 26-30, 34-46). En cada una se reemplaza el estado que entra en la visita v en la posición de lectura, calculado en float32, mientras el resto del modelo se ejecuta con normalidad. La fórmula es: x = h/rms(h); a = silu(x@Wg + bg) * (x@Wu + bu); h_new = rms(h) * (x + (x@X)@Y + z + a@Wd), con X de forma [2304, 96], Y [96, 2304], z [2304], Wg y Wu [2304, 160], bg y bu [160] y Wd [160, 2304]. Las demás visitas conservan los tensores del bundle run G @ 3k (mapas lineales de rango 32).

El entrenamiento parte de run G @ 3k (commit 4ec63d0) con 17 visitas; la visita 24 arranca del mapa de run F (ampliado a rango 96, salida del adaptador a 0) y la visita 30 arranca desde cero (h_new = h). Se realizan 4.000 pasos con lr 1e-4 para las 17 visitas y 6.000 pasos con lr 2e-4 para las visitas 24 y 30, con 100 pasos de warm-up, decaimiento coseno hasta 0,1 × lr, clipping de gradiente 1,0 y batch 16. Los datos de entrenamiento son garipovroma/inkling2-mini-dfamilies-echo, garipovroma/inkling2-mini-golf y garipovroma/inkling2-mini-indigo, más algunas familias privadas.

## Capacidades

- No es un modelo generativo autónomo: no produce texto por sí mismo, sino que modifica las activaciones internas de un modelo base.
- Readouts de interpretabilidad: para cada ítem y visita H, guarda los 32 tokens con mayor probabilidad (ids y p), el rango del mejor token objetivo (rank) y la probabilidad objetivo sumada (tp).
- Conjuntos de evaluación incluidos: wsbx_test, practice, golf_eval, golf_test, golf_val, corpus_test, g_taboo_test, x_bridge_test, x_describe_test y x_ml_test.
- Comparación entre checkpoints: la carpeta results/ incluye puntuaciones frente a run G @ 3k, run F, E-prime y G-lin @ 9k (coincidencia exacta de token tras limpieza, cota inferior del juez del leaderboard).
- Análisis de pérdida: loss/ contiene pérdidas por paso y familias de batch de cada unidad.
- No se declaran capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Investigación en interpretabilidad mecanicista: analizar cómo un mapa de reinicio de bajo rango altera la distribución de tokens en visitas concretas, usando los readouts top-32 para trazar la evolución de la representación.
- Reproducción de experimentos: cargar bundles/runH-all-{2k,4k}.safetensors y comparar con run G @ 3k mediante step0.json para verificar que el punto de partida coincide.
- Auditoría de circuitos internos: sustituir el estado en la posición de lectura de las visitas 24-46 y medir el efecto sobre la probabilidad del token objetivo (tp) en los conjuntos de prueba.
- Estudio de inicializaciones: comparar la visita 24 (iniciada desde run F con rango 96) y la visita 30 (iniciada desde cero) para evaluar el impacto de la inicialización en el entrenamiento de mapas.
- Evaluación de métodos de lens: usar results/ y REPORT.md para contrastar el rendimiento de run H frente a E-prime y G-lin @ 9k con la misma métrica de coincidencia exacta.
- Docencia y divulgación: emplear los readouts y el análisis de pérdida como material didáctico sobre gating, normalización rms y adaptadores de bajo rango en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye puntuaciones internas en results/ (coincidencia exacta de token tras limpieza frente a run G @ 3k, run F, E-prime y G-lin @ 9k), pero no se proporcionan los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,3 GB y los tensores son float32, por lo que la carga de los bundles requiere del orden de cientos de MB, más la memoria del modelo base Inkling 2 Mini (no declarada).
- GPU recomendadas: no disponible. Al operar en float32 y con tensores de dimensión 2304, es razonable una GPU con al menos 8-16 GB, pero no se confirma en la información.
- GPU de consumo: no se especifica compatibilidad con RTX 4090 u otras; depende del modelo base.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el artefacto se carga como safetensors y se usa con código propio de investigación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini run H (INDIGO-2) | no disponible | no disponible | puntuaciones internas en results/ (valores no disponibles) | other (hereda CC BY-NC 4.0) | Hugging Face |
| Inkling 2 Mini run G @ 3k | no disponible | no disponible | referencia base de la comparación | other | Hugging Face (garipovroma/inkling2-mini-run-g) |
| Inkling 2 Mini run F | no disponible | no disponible | comparado en results/ | other | Hugging Face |
| E-prime | no disponible | no disponible | comparado en results/ | no disponible | no disponible |
| G-lin @ 9k | no disponible | no disponible | comparado en results/ | no disponible | no disponible |

No se dispone de parámetros, contexto ni rendimiento numérico de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje utilizable de forma autónoma: requiere el modelo base Inkling 2 Mini y código específico para aplicar los mapas.
- Licencia "other" con herencia de la fuente más restrictiva: incluye datos CC BY-NC 4.0 (EmpatheticDialogues), lo que probablemente impide uso comercial; conviene revisar los términos antes de cualquier despliegue.
- Riesgo de alucinación no aplicable directamente, pero los readouts son probabilidades internas y no deben interpretarse como afirmaciones factuales.
- Idiomas soportados no declarados; no hay garantía de comportamiento multilingüe.
- Longitud de contexto no disponible; los experimentos se limitan a posiciones de lectura concretas.
- Los resultados internos son una cota inferior (coincidencia exacta tras limpieza) y no equivalen a métricas estándar de benchmarks.
- Algunas familias de datos son privadas, lo que limita la reproducibilidad completa del entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/garipovroma/inkling2-mini-run-h
- Modelo base / items: https://huggingface.co/garipovroma/inkling2-mini-indigo
- Run G: https://huggingface.co/garipovroma/inkling2-mini-run-g
- Datos de entrenamiento: https://huggingface.co/garipovroma/inkling2-mini-dfamilies-echo
- Datos de entrenamiento: https://huggingface.co/garipovroma/inkling2-mini-golf
- Datos de entrenamiento: https://huggingface.co/garipovroma/inkling2-mini-indigo
