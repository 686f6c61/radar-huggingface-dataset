# Larrivhan/NeCast

## Resumen

NeCast es una red neuronal profunda disenada para inferir la historia demografica de una poblacion, es decir, la evolucion de su tamano efectivo de poblacion (Ne) a lo largo del tiempo, a partir de genotipos no fasedos de 32 individuos diploides. Lo desarrolla Larrivhan y se distribuye bajo licencia CC-BY-4.0. El modelo resuelve un problema clasico de la genetica de poblaciones: reconstruir curvas de Ne sin recurrir a metodos iterativos costosos, devolviendo log10 Ne en 64 intervalos temporales distribuidos uniformemente en escala logaritmica entre 50 y 500.000 generaciones atras.

La relevancia del modelo reside en su eficiencia: analiza una ventana de 30 Mb de secuencia accesible en segundos sobre una CPU, combinando estadisticos resumen clasicos con la posterior de PSMC+. La red es pequena (checkpoint de 4,2 MB) y esta pensada como componente de un pipeline de inferencia demografica acompanado de su propio codigo, aun pendiente de publicacion.

El repositorio incluye, ademas del modelo final, el registro completo de entrenamiento, siete redes de contraste y cinco ablaciones, lo que facilita la reproducibilidad y el analisis del efecto de cada flujo de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal multicanal (cinco flujos: codificador de sitios, SFS plegado, desequilibrio de ligamiento a siete lags, espectro de tractos IBS sobre 496 pares y posterior de PSMC+), con salida de correccion sobre curva base Watterson |
| Parametros totales | no disponible (checkpoint de 4,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 32 individuos diploides en ventana de 30 Mb |
| Tipos de cuantizacion | no disponible (pesos en PyTorch de precision estandar) |
| Idiomas soportados | no aplica (modelo no linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`checkpoint.pt`, cargable con `torch.load`) |

## Arquitectura y entrenamiento

La red procesa cinco flujos en paralelo sobre los mismos sitios segregantes. Un codificador de sitios lee los genotipos en cada sitio y, para cada region de 12,8 kb, su posicion y longitud en los mapas de recombinacion y mutacion medidos en entrecruzamientos y mutaciones esperados. Tres flujos adicionales derivan estadisticos resumen de los mismos sitios: el espectro de frecuencias alelicas plegado, el desequilibrio de ligamiento a siete lags medido en sitios segregantes y el espectro de tractos de identidad por estado sobre los 496 pares de individuos. El quinto flujo es la posterior de PSMC+ decodificada para cada individuo con ambos mapas y agrupada sobre los 32. La salida es una correccion por intervalo que se suma a una curva base: la estimacion Watterson de log10 Ne de la ventana mas un desplazamiento fijo por intervalo.

El entrenamiento uso 89.996 ventanas del dataset `Larrivhan/NeCast-simulations`, con 500 ventanas adicionales para seleccionar la epoca y 500 ventanas de desarrollo como conjunto de test. Se realizaron 12 epocas sobre cuatro RTX 4090 (50,3 horas, 201,2 GPU-horas), con anchura 128 y semilla 20260728. La funcion de perdida es el error cuadratico medio de log10 Ne sobre los 64 intervalos, con AdamW (tasa 3e-4, decaimiento coseno al 5%, weight decay 1e-4, recorte de norma de gradiente en 1, una actualizacion por cada 32 ventanas). El error de test es 0,287 (RMSE de log10 Ne agregado sobre los 64 intervalos de las 500 ventanas de test). El repositorio incluye tambien redes de contraste (entrenadas con y sin errores, con mapas constantes o variables, sin plantillas de historias humanas publicadas, solo codificador de sitios, solo resumenes) y cinco ablaciones sobre 12.500 ventanas.

## Capacidades

- Inferencia de historia demografica: estima log10 Ne en 64 intervalos entre 50 y 500.000 generaciones atras.
- Procesamiento de genotipos no fasedos de 32 individuos diploides en ventanas de 30 Mb de secuencia accesible.
- Integracion de mapas de recombinacion y mutacion variables por region.
- Combinacion de estadisticos resumen clasicos (SFS, LD, IBS) con la posterior de PSMC+.
- Inferencia en CPU en segundos por ventana, sin necesidad de GPU en produccion.
- Reproducibilidad: incluye registro de entrenamiento, estados intermedios, predicciones de test y sumas de verificacion.
- Analisis de sensibilidad mediante redes de contraste y ablaciones incluidas en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues; es un modelo especializado de genetica de poblaciones.

## Casos de uso

- Inferencia demografica a escala genomica: procesar ventanas de 30 Mb de multiples poblaciones para reconstruir curvas de Ne, aprovechando el analisis en segundos por ventana en CPU para cribar miles de regiones.
- Estudios de asociacion y caracterizacion de cohortes: estimar la historia demografica de la poblacion de estudio como paso previo al ajuste de modelos de mezcla o de seleccion.
- Validacion de metodos coalescentes: usar las redes de contraste y ablaciones del repositorio para comparar el efecto de errores de genotipado, mapas constantes o ausencia de plantillas historicas.
- Docencia y formacion en genetica de poblaciones: emplear `final/test_predictions.npz` y las figuras del repositorio para ilustrar la relacion entre estadisticos resumen y curvas de Ne.
- Analisis de datos de proyectos tipo 1000 Genomes: el repositorio `Larrivhan/NeCast-1000G` contiene las entradas reales procesadas por el modelo, lo que permite reproducir los resultados del articulo.
- Desarrollo de pipelines de inferencia demografica: integrar el checkpoint en flujos propios que construyan las entradas requeridas (resumenes, posteriores de PSMC+ y entrada del codificador de sitios) mediante el codigo de NeCast.
- Evaluacion comparativa de arquitecturas: reutilizar los siete modelos de contraste para estudiar que flujo de entrada aporta mas informacion en un escenario demografico concreto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error de test (RMSE de log10 Ne, 64 intervalos, 500 ventanas) | 0,287 |
| Ventanas de entrenamiento | 89.996 |
| Ventanas de test | 500 |
| Epocas | 12 |
| Hardware de entrenamiento | 4 x RTX 4090 |
| Tiempo de entrenamiento | 50,3 h (201,2 GPU-horas) |
| Inferencia por ventana | segundos en CPU |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros metodos (por ejemplo, PSMC, SMC++ o MSMC) en forma de tabla; el repositorio incluye comparaciones pareadas en `training_contrasts/results/` y `ablations/results/`.

## Requisitos de hardware

- Inferencia en CPU: el modelo analiza una ventana en segundos en CPU, segun la model card; no requiere GPU.
- VRAM estimada: el checkpoint pesa 4,2 MB, por lo que la huella de memoria es minima; no se especifica un minimo de VRAM.
- GPU recomendadas: no disponibles para inferencia; el entrenamiento se realizo en cuatro RTX 4090.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(path, map_location="cpu", weights_only=True)`); requiere el codigo de NeCast para construir las entradas. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: segundos por ventana en CPU; no se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Ventana de entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NeCast | Red neuronal multicanal | Estadisticos resumen + PSMC+ + codificador de sitios | 30 Mb, 32 diploides | log10 Ne en 64 intervalos | CC-BY-4.0 | Pesos y registro de entrenamiento publicados; codigo pendiente |
| PSMC+ (Cousins et al. 2024) | Metodo coalescente | Posterior por individuo | No disponible en la informacion | Historia de Ne | no disponible | Referenciado como flujo de entrada |
| PSMC | Metodo HMM coalescente | Pares de alelos | No disponible en la informacion | Historia de Ne | no disponible | No evaluado en la informacion |

No se dispone en la informacion proporcionada de una comparativa cuantitativa frente a PSMC, SMC++ u otros metodos; el repositorio incluye comparaciones internas entre las redes de contraste y las ablaciones, no frente a metodos externos.

## Limitaciones y advertencias

- El codigo de NeCast que construye las entradas y carga el checkpoint esta pendiente de publicacion; sin el, el checkpoint no es directamente utilizable.
- El modelo esta disenado para ventanas concretas de 30 Mb y 32 individuos diploides; no se documenta su comportamiento fuera de esas condiciones.
- El entrenamiento se basa en simulaciones (`Larrivhan/NeCast-simulations`); el rendimiento en datos reales depende de la fidelidad de los mapas de recombinacion y mutacion y del modelo demografico simulado.
- El error de test (0,287 en log10 Ne) implica incertidumbre considerable en algunos intervalos; la model card muestra el error por intervalo, que puede ser mayor en los extremos temporales.
- No se documentan sesgos especificos ni evaluaciones por poblacion; la inclusion de plantillas de historias humanas publicadas en el entrenamiento puede introducir dependencia de esas historias (el contraste `no_templates_8k` permite explorarlo).
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar las condiciones de los datasets de simulacion y de las entradas reales asociadas.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni generacion de texto.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; se trata de un modelo reciente y poco adoptado, sin validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Larrivhan/NeCast
- Dataset de simulaciones: https://huggingface.co/datasets/Larrivhan/NeCast-simulations
- Dataset de benchmark: https://huggingface.co/datasets/Larrivhan/NeCast-benchmark
- Dataset 1000 Genomes: https://huggingface.co/datasets/Larrivhan/NeCast-1000G
- Figura de entrenamiento y test: https://huggingface.co/Larrivhan/NeCast/resolve/main/figures/model_training.png
- Referencia de PSMC+ (Cousins et al. 2024): no disponible en la informacion proporcionada
- Codigo de NeCast: pendiente de publicacion segun la model card (enlace no disponible)
