# garipovroma/inkling2-mini-run-g

## Resumen

Inkling 2 Mini restart maps: run G (HOTEL, rank 96 + SwiGLU adapter) and the control G-lin es un artefacto de interpretabilidad publicado por garipovroma, no un modelo de lenguaje completo. Contiene mapas de reinicio (restart maps) que sustituyen el estado que entra en determinadas visitas de un modelo base denominado Inkling 2 Mini, con el objetivo de estudiar y modificar el comportamiento interno del modelo en puntos concretos de su cómputo.

El paquete incluye dos variantes: run G, que parte del run F (garipovroma/inkling2-mini-run-f) y anade a los mapas lineales de rango 32 un adaptador SwiGLU que eleva el rango efectivo a 96, y G-lin, un control que reutiliza los mapas lineales de rango 32 de run F entrenados con la misma mezcla de datos y el mismo calendario. Los pesos se distribuyen en safetensors en float16 (run G) y float32 (G-lin), con checkpoints a 3.000, 6.000 y 9.000 pasos por visita.

La relevancia es acotada pero especifica: el repositorio proporciona no solo pesos, sino tambien readouts por item, los conjuntos de evaluacion (WorkspaceBench, ECHO) y las perdidas de entrenamiento por paso, lo que permite reproducir el analisis de si un adaptador no lineal mejora la capacidad de los mapas de reinicio para dirigir la prediccion hacia un token objetivo. El repo ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de reinicio sobre un transformer base (Inkling 2 Mini); run G combina proyeccion lineal de rango 96 con adaptador SwiGLU |
| Parametros totales | no disponible (depende del modelo base Inkling 2 Mini, no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos en float16 (run G) y float32 (G-lin) |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la licencia mas restrictiva de las fuentes de entrenamiento: CC BY-SA 4.0 de BEAR y CC BY-NC 4.0 de EmpatheticDialogues) |
| Formato de pesos | safetensors (bundles/runG-all-{3k,6k,9k}.safetensors, bundles/runGlin-all-{3k,6k,9k}.safetensors); readouts en .pt; items en .jsonl |

Dimensiones declaradas de los tensores de run G: X [2304, 96], Y [96, 2304], z [2304], Wg y Wu [2304, 160], bg y bu [160], Wd [160, 2304]. Los mapas de run F usan X [2304, 32] e Y [32, 2304]. Esto fija la dimension oculta del modelo base en 2304.

## Arquitectura y entrenamiento

El mecanismo es un mapa de reinicio aplicado en la posicion de lectura de cada visita entrenada. La formula declarada es x = h/rms(h); a = silu(x@Wg + bg) * (x@Wu + bu); h_new = rms(h) * (x + (x@X)@Y + z + a@Wd). El mapa reemplaza el estado que entra en la visita v, se calcula en float32 y el resto del modelo se ejecuta sin cambios. Las visitas entrenadas son 17 (26-29 y 34-46); el resto de visitas conserva el mapa de run F.

Run G se inicializa desde run F: las primeras 32 columnas de X y las primeras 32 filas de Y son las de F, las 64 restantes arrancan con X ~ N(0, 1e-3) e Y = 0, z se copia de F, Wg y Wu ~ N(0, 0.02), bg = bu = 0 y Wd = 0. El fichero step0.json verifica que el punto de partida reproduce las lecturas de F. El entrenamiento usa 9.000 pasos por visita con el script train_big.py (copia del entrenador del equipo en el que solo cambia el mapa), sobre weights_g.json (MIX.md), learning rate 2e-4 con 200 pasos de warm-up y decaimiento coseno hasta 2e-5, recorte de gradiente 1.0 y batch 16. El control G-lin entrena los mapas lineales de rango 32 de run F con la misma mezcla y el mismo calendario, sin modificar el entrenador.

Los datos de entrenamiento provienen de garipovroma/inkling2-mini-dfamilies-echo y garipovroma/inkling2-mini-golf. El repositorio incluye las perdidas por paso y las familias de batch de cada unidad (loss/), lo que permite auditar la curva de entrenamiento por visita.

## Capacidades

- No es un modelo generativo autonomo: es un conjunto de pesos auxiliares que se aplican sobre el modelo base Inkling 2 Mini durante la inferencia.
- Intervencion sobre el estado interno en 17 visitas concretas, con mapa no lineal (SwiGLU) en run G y mapa lineal de rango 32 en G-lin.
- Evaluacion de direccionabilidad: los readouts registran, por item y visita, los 32 tokens mas probables con sus probabilidades, el rango del token objetivo y la probabilidad objetivo sumada.
- Soporte de evaluacion en dos familias de tareas: WorkspaceBench (golf_eval, golf_test, golf_val) y ECHO (corpus_test), ademas del conjunto practice.
- Comparacion controlada entre run F, run G y E-prime mediante puntuaciones de coincidencia exacta de token tras limpieza.
- No dispone de tool calling, capacidades de agente, vision ni audio por si mismo; estas dependen del modelo base, sobre el que no se aporta informacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: aplicar los mapas de run G sobre Inkling 2 Mini para medir cuanto cambia la prediccion al sustituir el estado en visitas 26-29 y 34-46, usando los readouts por item como ground truth reproducible.
- Analisis de no linealidad en intervenciones: comparar run G (rango 96 + SwiGLU) con G-lin (rango 32 lineal) sobre los mismos items y el mismo calendario para aislar el efecto del adaptador frente al del rango.
- Reproduccion de experimentos: los bundles a 3k, 6k y 9k pasos junto con loss/ permiten reconstruir la curva de entrenamiento y verificar la convergencia por visita.
- Auditoria de sesgos de evaluacion: los ficheros items/<set>.jsonl y readouts/<run>-<ckpt>/<set>.pt permiten recalcular metricas alternativas (top-k, calibracion) sin reejecutar el modelo.
- Estudio de transferencia entre tareas: comparar golf_eval (held-out de WorkspaceBench) con corpus_test (ECHO) para evaluar si los mapas entrenados generalizan fuera de su familia.
- Docencia y formacion: el paquete sirve como ejemplo completo de un experimento de intervencion con control, incluyendo script de entrenamiento, datos, checkpoints y resultados.

## Benchmarks y rendimiento

El repositorio declara resultados en results/ (puntuaciones por checkpoint frente a run F y E-prime, con coincidencia exacta de token tras limpieza, descrita como cota inferior del juez del leaderboard), junto con COMPARE.md y REPORT.md. Los valores numericos concretos no estan incluidos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base; los bundles de mapas ocupan 0,1 GB en total, por lo que el coste adicional de los mapas es despreciable frente al del modelo sobre el que se aplican.
- GPU recomendadas: no disponible. El calculo de los mapas se hace en float32, lo que exige soporte de esa precision pero no impone un minimo de memoria propio.
- Cabe en GPU consumer: los mapas si; el modelo base depende de su tamano, que no se declara.
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es cargar los safetensors con el entrenador o el codigo del equipo (train_big.py) y aplicar el mapa en la posicion de lectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rango del mapa | Adaptador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| run G (este repo) | Mapas de reinicio | 96 | SwiGLU (160) | other (heredada) | Hugging Face, 0 descargas |
| G-lin (este repo) | Mapas de reinicio (control) | 32 | ninguno | other (heredada) | Hugging Face |
| run F (garipovroma/inkling2-mini-run-f) | Mapas de reinicio (base) | 32 | ninguno | no disponible | Hugging Face, commit 412230a |

No se conocen otros paquetes publicos de mapas de reinicio comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo usable de forma independiente: requiere el modelo base Inkling 2 Mini y el codigo de aplicacion del mapa; sin ellos los pesos no producen salida.
- La licencia "other" hereda la mas restrictiva de las fuentes (CC BY-NC 4.0 de EmpatheticDialogues), lo que impide el uso comercial de los pesos derivados.
- Los resultados se miden con coincidencia exacta de token tras limpieza, que el autor describe como cota inferior del juez del leaderboard; no equivalen a una evaluacion humana.
- Solo se entrenan 17 visitas; el resto conserva los mapas de run F, de modo que cualquier conclusion se limita a esas posiciones.
- Los conjuntos de evaluacion son de dominio especifico (WorkspaceBench y ECHO) y no consta validacion en tareas generales.
- No se declaran idiomas soportados ni evaluacion multilingue.
- Riesgo de sobreajuste a la mezcla weights_g.json: el control G-lin comparte mezcla y calendario, pero no se documentan semillas ni repeticiones.
- El repositorio no registra descargas ni likes, por lo que no hay validacion externa de los resultados.
- No se proporcionan prompts en items/<set>.jsonl, lo que dificulta la reproduccion exacta de las condiciones de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/garipovroma/inkling2-mini-run-g
- Modelo base de mapas (run F): https://huggingface.co/garipovroma/inkling2-mini-run-f
- Dataset de familias ECHO: https://huggingface.co/datasets/garipovroma/inkling2-mini-dfamilies-echo
- Dataset golf: https://huggingface.co/datasets/garipovroma/inkling2-mini-golf
