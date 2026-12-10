# anika-bhandarkar/interlock-solver-square-baseline

## Resumen

El "interlock-solver-square-baseline" es un modelo de resolución de puzles de tipo jigsaw desarrollado por Anika Bhandarkar como parte del proyecto Interlock. Se trata de un transformer encoder-decoder con mecanismo de pointer que coloca vectores de piezas congelados en una cuadrícula de 10 x 10 en orden de raster (de izquierda a derecha y de arriba abajo). El modelo no procesa imágenes directamente: consume representaciones vectoriales de 512 dimensiones previamente generadas por un embedder específico (`embedder_square_sa1b.pt`) y aprende a ordenarlas.

Es un modelo de investigación de muy pequeño tamaño (8,0 M de parámetros) entrenado sobre 6.000 puzles generados a partir de 1.500 imágenes de SA-1B, con piezas cuadradas de 40 px. Su relevancia es limitada al ámbito experimental: se publica como *baseline* de referencia para comparar con los pesos oficiales del equipo, no como modelo de producción. El propio autor advierte que está pensado para evaluación y que sobreajusta el conjunto de entrenamiento fijo.

La ficha se basa exclusivamente en la model card y los metadatos disponibles en Hugging Face; no hay información sobre licencia, idiomas ni pipeline estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con pointer (pre-norm) |
| Parametros totales | 8,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 100 piezas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`) |
| Dimension del modelo (d_model) | 256 |
| Cabezas de atencion | 8 |
| Capas encoder / decoder | 4 / 4 |
| Dimensión feed-forward | 1024 |
| Dropout | 0,1 |
| Dimension de vector de pieza | 512 |
| Cuadricula | 10 x 10 (100 piezas) |
| Tamano de repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder con cabezas de pointer: el encoder procesa el conjunto de 100 vectores de pieza (512-d) y el decoder genera, paso a paso, la posición de cada pieza en la cuadrícula. La función de pérdida combina entropía cruzada del pointer con 0,5 veces la entropía cruzada de una cabeza auxiliar de vecindad (neighbor-head), que predice relaciones de adyacencia entre piezas. Se usa *scheduled sampling* desactivado durante el primer 25 % de los pasos y luego interpolado linealmente hasta 0,5.

El entrenamiento se realizó sobre SA-1B: 1.500 imágenes de entrenamiento con 4 recortes fijos cada una (6.000 puzles) y 300 puzles de validación, con piezas cuadradas de 40 px en cuadrícula 10 x 10. Optimizador AdamW con lr 3e-4, weight decay 0,01, scheduler OneCycle (5 % warmup, coseno), grad clip 1,0 y batch 32. Se entrenó durante 30 épocas en una GPU Modal L4 (~7 minutos), seleccionando la época 21 por precisión greedy directa en validación. No se menciona RLHF ni DPO; es entrenamiento supervisado puro con *teacher forcing* parcial.

## Capacidades

- Resolución de puzles jigsaw con piezas cuadradas en cuadrícula 10 x 10.
- Colocación secuencial de piezas en orden de raster mediante decodificación greedy o beam search (beam 5).
- Predicción de relaciones de vecindad entre piezas (cabeza auxiliar neighbor-head, top-1 76,7 % en validación).
- Asignación de una pieza concreta a cada una de las 100 posiciones de la cuadrícula.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso más allá de la decodificación secuencial.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión ni audio; la entrada son vectores de pieza precalculados.

## Casos de uso

- Evaluación comparativa de baselines: sirve como referencia para medir la mejora de los pesos oficiales del equipo Interlock sobre el mismo conjunto de validación (300 puzles, semilla de barajado 1234).
- Investigación en resolución de puzles jigsaw: permite reproducir el pipeline completo (embedder + solver) y analizar el efecto de la cabeza de vecindad y del *scheduled sampling*.
- Estudio del problema de inicialización en puzles sin esquinas marcadas: con piezas cuadradas, el modelo acierta la pieza de la posición 0 solo el 8 % de las veces, lo que lo convierte en un banco de pruebas para estrategias de arranque (por ejemplo, forzar la pieza superior izquierda).
- Análisis de propagación de errores: con la pieza superior izquierda correcta, el primer fallo ocurre en la posición 6 (mediana), útil para estudiar decodificación autoregresiva con errores compuestos.
- Docencia y prototipado rápido: con 8,0 M de parámetros y ~7 minutos de entrenamiento en una L4, es viable como ejemplo de transformer con pointer en cursos o talleres.
- Desarrollo de decodificadores alternativos: el checkpoint permite probar beam search, búsqueda con restricciones o *forced start* sin reentrenar, comparando métricas de pares vecinos y puzles perfectos.

## Benchmarks y rendimiento

Resultados de validación sobre 300 puzles con semilla de barajado fija 1234:

| Metrica | Greedy | Beam 5 | Greedy con esquina superior izquierda correcta |
|---|---|---|---|
| Piezas en la posición correcta (directa) | 4,0 % | 5,7 % | 23,1 % |
| Pares vecinos correctos | 29,9 % | 37,6 % | 39,1 % |
| Puzles perfectos | 0,0 % | 0,7 % | 3,3 % |

Métricas adicionales:

| Metrica | Valor |
|---|---|
| Precision de validacion con teacher forcing | 92,4 % |
| Neighbor-head top-1 | 76,7 % |
| Acierto de la pieza en la posicion 0 (top-1 / top-5) | 8 % / 21 % (rango mediano 19 de 100) |
| Primer fallo con esquina correcta (mediana) | posicion 6 |
| Val loss minima / final | 0,295 (epoca 11) / 0,323 (epoca 29) |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8,0 M de parámetros, el checkpoint ocupa del orden de decenas de MB y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; el autor entrenó en una NVIDIA L4. Funciona en CPU (el ejemplo de la model card usa `load_solver(..., "cpu")`).
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, e incluso en CPU para evaluación.
- Opciones de despliegue: PyTorch nativo mediante `interlock.models.puzzle_transformer.load_solver`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. El entrenamiento completo (30 épocas) tardó ~7 minutos en una L4, lo que da una idea del coste computacional reducido.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio autor indica que este checkpoint es un *baseline* frente a los pesos oficiales del equipo Interlock, pero no se aportan sus métricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| interlock-solver-square-baseline | 8,0 M | 100 piezas | 4,0 % directa (greedy) | no disponible | Hugging Face |
| Pesos oficiales del equipo Interlock | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros solvers jigsaw | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sobreajuste: el modelo se entrena sobre 6.000 puzles fijos y la pérdida de validación sube de 0,295 (época 11) a 0,323 (época 29); la generalización a nuevas imágenes no está garantizada.
- Métricas optimistas: la mejor época se seleccionó sobre el mismo conjunto de validación usado para reportar resultados.
- Dependencia estricta del embedder: los vectores deben provenir de `embedder_square_sa1b.pt` (release `embedder-square-triplet-v0`); cualquier otro embedder invalida el modelo.
- Arranque frágil: con piezas cuadradas no hay marca de esquina, y el acierto de la pieza en la posición 0 es solo del 8 % (top-1), lo que arrastra errores en toda la cuadrícula.
- Errores compuestos: incluso con la esquina correcta, el primer fallo aparece en la posición 6 (mediana) y la precisión directa cae al 23,1 %.
- Rendimiento absoluto bajo: 0,0 % de puzles perfectos en greedy y 0,7 % en beam 5; no es apto para uso en producción como solver autónomo.
- Licencia no declarada: no se especifican términos de uso comercial; debe contactarse con el autor antes de cualquier uso fuera de investigación.
- Idiomas y sesgos: no aplica el análisis multilingüe ni de sesgos de texto, pero el modelo hereda los sesgos de las imágenes de SA-1B usadas para generar los puzles.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo es de colocación incorrecta de piezas, no de generación de contenido falso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anika-bhandarkar/interlock-solver-square-baseline
- Release del embedder requerido: https://github.com/Anika-Bhandarkar/interlock/releases/tag/embedder-square-triplet-v0
- Repositorio del proyecto (GitHub): https://github.com/Anika-Bhandarkar/interlock
- Código de entrenamiento: `scripts/train_solver.py` (commit `79c73bf`) en el repositorio anterior
- Código de decodificación forzada: `scripts/decode_forced_start.py` en el repositorio anterior
