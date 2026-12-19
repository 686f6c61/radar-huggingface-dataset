# cturan/TonyZero

## Resumen

TonyZero es un modelo experimental de ajedrez de aproximadamente 2,02 mil millones de parametros, publicado por el usuario cturan en Hugging Face bajo licencia MIT. No es un modelo de lenguaje generativo, sino un motor de ajedrez neuronal: recibe una posicion del tablero y produce una politica sobre 1858 movimientos posibles, una evaluacion de valor y una prediccion de resultado (victoria, tablas o derrota). Su relevancia radica en una arquitectura poco habitual que combina un backbone transformer denso muy pequeno con tablas de memoria condicional dispersas de gran tamano.

El diseno separa el conocimiento en dos componentes: un transformer de 10 capas y unos 11,6 millones de parametros que procesa las 64 casillas, y doce tablas de "engramas" condicionales que suman unos 2,01 mil millones de parametros y se consultan mediante compuertas contextuales antes de la capa 0 y en la capa 5. El resultado es un modelo con una huella de parametros dominada por memoria dispersa, lo que en teoria permite alta capacidad de reconocimiento de patrones con un coste computacional denso reducido.

El repositorio ocupa 4,0 GB y los pesos se distribuyen en formato safetensors con precision bfloat16. El modelo se publica como pieza experimental, sin pipeline declarado, sin idiomas definidos y sin descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (10 capas, d_model=256, 8 cabezas, d_ff=768) con tablas de memoria condicional dispersas (engramas) |
| Parametros totales | ~2,02 mil millones (2.020.000.000 aprox.) |
| Parametros activos | Backbone denso ~11,6 millones; memoria condicional ~2,01 mil millones (dispersa, activada por compuerta) |
| Longitud de contexto | No disponible (entrada fija de 64 tokens de casilla) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

La entrada del modelo es un tallo de 64 tokens, uno por casilla, construidos a partir de embeddings de pieza y de casilla combinados con caracteristicas tacticas de bitboard por casilla: ataques, atacantes minimos, clavadas, piezas colgadas, jaques, peones pasados, rayos abiertos y distancias del rey. El backbone denso es un transformer de 10 capas con RMSNorm, SwiGLU, QK-Norm, sesgo relativo bidimensional de geometria de tablero y Smolgen de bajo rango (rank=16), con d_model=256, 8 cabezas y d_ff=768, lo que suma unos 11,6 millones de parametros.

La memoria condicional comprende 12 tablas de engramas dispersas consultadas mediante compuertas contextuales antes de la capa 0 y en la capa 5. Cuatro tablas por casilla (4 x 4.194.304 x 80, unos 1,34 mil millones de parametros) cubren patrones locales 3x3 y patrones de rayos ortogonales y diagonales. Ocho tablas globales (8 x 1.048.576 x 80, unos 0,67 mil millones de parametros) cubren estructura de peones, seguridad del rey, posiciones de apertura y firmas de material en finales.

Las cabezas de salida son cinco: value_hl_head (distribucion de valor en 128 bins con HL-Gauss), wdl_head (tres clases victoria/tablas/derrota), policy_head (1858 movimientos, 64x64 Q-K con sesgos de promocion), delta_q_head (ventaja de valor por accion Q(s,a) - V(s) sobre los 1858 movimientos) y sharpness_head (dos salidas de agudeza o volatilidad de la posicion). No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, el regimen de datos ni si se empleo aprendizaje por refuerzo o destilacion desde un motor clasico.

## Capacidades

- Evaluacion de posiciones de ajedrez mediante una distribucion de valor de 128 bins y una prediccion WDL de tres clases.
- Seleccion de movimiento mediante una politica sobre 1858 movimientos legales (espacio Q-K de 64x64 con sesgos de promocion).
- Estimacion de ventaja por accion (delta Q) sobre el espacio de movimientos, util para ordenar y filtrar candidatos.
- Deteccion de volatilidad o agudeza de la posicion mediante la cabeza sharpness, indicando posiciones criticas o tacticas.
- Representacion explicita de caracteristicas tacticas por casilla (ataques, clavadas, piezas colgadas, jaques, peones pasados, rayos abiertos).
- Memoria condicional especializada en patrones locales, rayos, estructura de peones, seguridad del rey, aperturas y firmas de finales.
- No dispone de capacidades de generacion de texto, razonamiento en lenguaje natural, codigo, vision, audio ni tool calling.

## Casos de uso

- Analisis de posiciones en herramientas de estudio: el modelo puede evaluar una posicion y devolver la distribucion de valor de 128 bins y la probabilidad WDL, lo que permite construir graficos de evaluacion y detectar cambios de tendencia en una partida.
- Motor de ajedrez en entornos de bajo presupuesto denso: al concentrar la capacidad en memoria dispersa y mantener un backbone de 11,6 millones de parametros, es adecuado para experimentos donde interesa comparar capacidad de memoria frente a coste computacional denso.
- Ordenacion de candidatos en busqueda: la cabeza delta_q_head puntua cada uno de los 1858 movimientos con Q(s,a) - V(s), lo que permite priorizar movimientos en un motor de busqueda alfa-beta o MCTS y reducir el factor de ramificacion efectivo.
- Deteccion de posiciones criticas o tacticas: la cabeza sharpness_head de dos salidas puede usarse para marcar posiciones volatiles en visores de partidas, revisiones de aperturas o sistemas de alerta en entrenamiento.
- Entrenamiento y estudio de arquitecturas con memoria condicional: el modelo sirve como banco de pruebas para investigar engramas dispersos, compuertas contextuales y sesgos de geometria de tablero en un dominio con reglas formales y verificables.
- Generacion de datos sinteticos de ajedrez: las salidas de politica y valor pueden emplearse para etiquetar posiciones y alimentar pipelines de entrenamiento de otros modelos o de destilacion.
- Evaluacion comparativa de motores: al publicarse con licencia MIT y en safetensors, puede integrarse en benchmarks internos de fuerza de juego frente a motores clasicos o redes neuronales tipo AlphaZero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 4,0 GB (2,02 mil millones de parametros x 2 bytes), coherente con el tamano del repositorio. A esto hay que sumar la memoria de activaciones y del estado de las tablas consultadas.
- GPU recomendadas: no disponible. Por tamano de pesos, cabria en GPUs consumer con 8 GB o mas de VRAM en bfloat16, y con menos si se cuantiza, pero no se han publicado requisitos oficiales.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas de VRAM en bfloat16 (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores), aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: no disponible. Al no ser un modelo de lenguaje y no declarar pipeline, no consta soporte en vLLM, llama.cpp, Ollama ni TGI; el uso previsible seria mediante carga directa de safetensors con PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TonyZero | ~2,02 mil millones (11,6 M densos + ~2,01 mil millones en memoria dispersa) | Entrada fija de 64 tokens de casilla | No disponible | MIT | Hugging Face (cturan/TonyZero) |
| AlphaZero (referencia historica) | No disponible | No disponible | No disponible | No disponible | No disponible como pesos publicos |
| Leela Chess Zero | No disponible | No disponible | No disponible | No disponible | Pesos publicados por el proyecto |
| Stockfish NNUE | No disponible | No disponible | No disponible | GPL-3.0 (Stockfish) | Distribucion publica |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; los modelos citados se incluyen solo como referencia de categoria y sus cifras no estan verificadas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo califica como experimental, sin resultados de fuerza de juego ni benchmarks publicados.
- Sin datos de entrenamiento: no se informa del corpus, el numero de posiciones, el regimen de datos ni el metodo de optimizacion, lo que impide evaluar su calidad o su robustez.
- Sin pipeline declarado: no consta una interfaz estandar de inferencia, por lo que la integracion requiere codigo propio para cargar los safetensors y construir la entrada de 64 tokens con las caracteristicas de bitboard.
- Entrada restringida al dominio del ajedrez: no procesa texto, imagenes ni audio, y no admite instrucciones en lenguaje natural.
- Riesgo de sobreajuste a patrones de la memoria condicional: al concentrar la mayor parte de los parametros en tablas dispersas, el comportamiento fuera de las distribuciones cubiertas (aperturas, estructura de peones, finales) es incierto.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no existe garantia de idoneidad ni soporte del autor.
- Sin descargas ni valoraciones en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.
- No se dispone de informacion sobre sesgos, estabilidad numerica en bfloat16 ni comportamiento con posiciones ilegales o entradas mal formadas.

## Enlaces

- Hugging Face: https://huggingface.co/cturan/TonyZero
