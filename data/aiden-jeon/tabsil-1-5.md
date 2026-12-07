# aiden-jeon/tabsil-1-5

## Resumen

TabSil 1.5 es un modelo fundacional para datos tabulares desarrollado por aiden-jeon. A diferencia de los LLM, no procesa texto: recibe una tabla de entrenamiento y predice las filas de test en un único forward pass mediante aprendizaje en contexto (in-context learning), sin necesidad de ajustar gradientes sobre los datos del usuario. Un mismo conjunto de pesos cubre clasificación y regresión, lo que simplifica el despliegue en pipelines de datos heterogéneos.

La arquitectura, denominada `column_row_transformer`, combina tres etapas: un codificador de celdas inspirado en TabPFN-3.5, etapas de columna y fila con puntos inductores al estilo Kumo-Tabular, y una etapa final en contexto de 24 capas. El modelo tiene 221.553.734 parámetros y se distribuye bajo licencia Apache 2.0 en formato safetensors (repo de 1,8 GB).

Es relevante porque consolida en un solo checkpoint diseños publicados previamente por separado (TabPFN-3.5, Kumo-Tabular y TabICLv2) y porque su enfoque de inferencia sin entrenamiento por tarea reduce el coste operativo frente a los modelos tabulares clásicos, que requieren reentrenamiento para cada nuevo conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | column_row_transformer (codificador de celdas + etapas columna/fila + etapa en contexto) |
| Parametros totales | 221.553.734 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 filas de entrenamiento y 6.000 características en evaluacion; entrenado hasta 10.240 filas y 100 características |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo tabular, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo se organiza en tres bloques. El codificador de celdas normaliza cada característica con z-score sobre las filas de entrenamiento, marca las celdas ausentes con un indicador y agrupa tres características por token; añade características de Fourier aprendidas y rangos ECDF por columna, con anchura 256. Las etapas de columna y fila consisten en 6 pares intercalados: un bloque de columna con 256 puntos inductores que resume las filas de entrenamiento y un bloque de fila con 4 tokens CLS por fila y 4 cabezas cada uno; las 4 salidas CLS se concatenan en un vector de fila de 1.024 dimensiones. La etapa en contexto tiene 24 capas, 16 cabezas y anchura 1.024: las filas de entrenamiento se atienden entre sí y las de test solo atienden a las de entrenamiento, nunca entre ellas.

El entrenamiento sigue el currículo de TabICLv2 en dos etapas (tablas cortas y tablas largas), con lotes de 256 tablas, optimizador Muon (momento 0,9, weight decay desacoplado 0,01), calentamiento del 1 % con decaimiento coseno, recorte de gradiente 10, autocast bf16 con matmuls TF32 y `torch.compile`. Los datos son exclusivamente tablas sintéticas generadas a partir del prior de grafos SCM de TabICLv2, ampliado con dos grupos de transformaciones adaptadas del prior de Kumo-Tabular. La versión 1.5 amplía la etapa 1 a 500.000 pasos (frente a 250.000) y la etapa 2 a 40.000 pasos (frente a 10.000). La temperatura de atención usa RMSNorm sin ganancia sobre q/k multiplicada por una escala logarítmica aprendida, con puerta de consulta según QASSMax de TabICLv2. La clasificación emplea un decodificador de recuperación multiclase y la regresión predice 999 cuantiles con pérdida pinball, convertidos en una distribución sobre 5.000 cubos.

## Capacidades

- Clasificación tabular con hasta 160 clases en un único forward pass, sin entrenamiento sobre los datos del usuario.
- Regresión tabular con salida distribucional (999 cuantiles, 5.000 cubos) que permite estimar incertidumbre.
- Aprendizaje en contexto: la tabla de entrenamiento se pasa como contexto y las filas de test se predicen directamente.
- Manejo de valores ausentes mediante indicadores por celda.
- Soporte de columnas categóricas: one-hot para hasta 20 categorías y codificación logarítmica del recuento para categorías más frecuentes.
- Conjunto de 8 miembros en inferencia con barajado de características y clases y columna identificadora de fila, para reducir la dependencia entre predicciones de test.
- Transformaciones numéricas por miembro: valores originales, Yeo-Johnson, escalado robusto (mediana y rango intercuartílico) y rank-Gauss.
- Gestión de tablas anchas: reparto equilibrado de columnas entre miembros cuando hay más de 768 columnas.
- Submuestreo automático de filas en tablas grandes (más de 50.000 filas en regresión o 200.000 en clasificación).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo estrictamente tabular.

## Casos de uso

- Scoring de riesgo crediticio: el modelo recibe el histórico de solicitudes con sus etiquetas y puntúa solicitudes nuevas en un solo `predict`, sin reentrenamiento, lo que permite recalibrar con cada lote de datos etiquetados.
- Predicción de abandono de clientes: con tablas de decenas de miles de filas y columnas mixtas (numéricas y categóricas), el submuestreo automático de filas y la codificación de categorías permiten ejecutarlo sobre datos de CRM sin ingeniería de características manual.
- Detección de fraude en transacciones: la salida distribucional de la regresión permite fijar umbrales por percentil y estimar la incertidumbre de cada puntuación, útil cuando las etiquetas son escasas.
- Mantenimiento predictivo industrial: con sensores numéricos y variables categóricas de máquina, el modelo estima el tiempo hasta fallo como regresión cuantílica y ofrece intervalos, no solo un punto.
- Clasificación médica sobre datos tabulares de pacientes: hasta 160 clases y manejo nativo de valores ausentes, habituales en registros clínicos, sin necesidad de imputación previa.
- Prototipado rápido en ciencia de datos: al no requerir ajuste de gradientes, un analista puede evaluar la viabilidad de un problema tabular en minutos antes de invertir en un modelo entrenado a medida.
- Predicción de precios o demanda en comercio electrónico: la regresión con 999 cuantiles permite construir intervalos de predicción para planificación de inventario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones sobre TabArena y BeyondArena, pero no incluye cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa 1,8 GB; en precisión nativa (bf16) los pesos rondan esa cifra, y el consumo adicional depende del tamaño de la tabla de contexto (filas y características), que se procesa en memoria.
- GPU recomendadas: no se especifican en la model card. Por tamaño de pesos, cualquier GPU con 8 GB o más debería alojar el modelo; tablas grandes con muchas filas de contexto requerirán más memoria.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores por el tamaño de los pesos, aunque el coste de atención crece con el número de filas de contexto.
- Opciones de despliegue: la librería propia `tabsil` (versión 0.1.1 o posterior para el ensemble de 8 miembros; 0.2.3 o posterior para el submuestreo de tablas grandes). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. La model card indica que `fit` procesa las filas de entrenamiento una sola vez y conserva lo que leen las filas de test, de modo que `predict` solo ejecuta las filas de test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabSil 1.5 | 221,5 M | hasta 1 M filas / 6.000 características en evaluacion | In-context learning tabular | Apache 2.0 | Hugging Face (aiden-jeon/tabsil-1-5) |
| TabPFN-3.5 | no disponible | no disponible | In-context learning tabular | no disponible | referenciado en la model card |
| Kumo-Tabular | no disponible | no disponible | Modelo tabular fundacional | no disponible | referenciado en la model card |
| TabICLv2 | no disponible | no disponible | In-context learning tabular | no disponible | referenciado en la model card |

Los tres modelos de comparación se citan en la model card como fuentes de diseño, pero la información proporcionada no incluye sus especificaciones numéricas ni sus condiciones de licencia.

## Limitaciones y advertencias

- El entrenamiento cubrió como máximo 10.240 filas y 100 características por tabla, muy por debajo de los límites de evaluación (1.000.000 de filas y 6.000 características); el rendimiento fuera del régimen de entrenamiento no está garantizado.
- El modelo se entrenó únicamente con tablas sintéticas; puede no capturar particularidades de distribuciones reales (correlaciones temporales, sesgos de recogida de datos).
- Riesgo de predicciones poco fiables en tablas con más de 160 clases o con estructuras muy alejadas del prior de entrenamiento.
- El ensemble de inferencia y las transformaciones por miembro añaden coste computacional proporcional al número de miembros (8 por defecto).
- La gestión de tablas grandes submuestrea filas, por lo que la predicción no usa todo el contexto disponible en tablas muy grandes.
- No es un modelo lingüístico: no procesa texto libre ni soporta instrucciones en lenguaje natural.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las atribuciones de los diseños citados (TabPFN-3.5, Kumo-Tabular, TabICLv2), ya que el autor declara que no incorpora sus pesos.
- No se documentan sesgos específicos ni evaluaciones de robustez o calibración en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiden-jeon/tabsil-1-5
- Repositorio de código: https://github.com/Aiden-Jeon/tabsil
- Versiones anteriores (v1, v1.2): https://huggingface.co/aiden-jeon/tabsil
- Paper del currículo TabICLv2: https://arxiv.org/abs/2602.11139
- Paper referenciado: https://arxiv.org/abs/2611.23001
- Paper referenciado: https://arxiv.org/abs/2609.17895
