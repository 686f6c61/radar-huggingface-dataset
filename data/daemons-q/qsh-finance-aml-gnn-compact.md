# Daemons-Q/qsh-finance-aml-gnn-compact

## Resumen

qsh-finance-aml-gnn-compact es un modelo compacto de clasificación tabular para detección de blanqueo de capitales (AML, anti-money laundering) desarrollado por Daemons-Q, publicado en Hugging Face bajo la librería transformers. No es un modelo de lenguaje: es una red neuronal sobre grafos (GNN) de 34.962 parámetros que opera sobre transacciones financieras representadas como árboles fijos de vecindad, con 114 características por transacción y 16 aristas vecinas por transacción. Su relevancia radica en que está diseñado para ejecutarse bajo cifrado homomórfico CKKS (las capas lineales) y circuitos garbled (las 608 ReLU y el argmax), como parte de una demostración de orquestación quantum-safe del proyecto QSMPC-QKD-QHE-AI-Hybrid.

El modelo se entrena mediante destilación generalizada (Lopez-Paz et al., ICLR 2016) a partir de un profesor de gradient boosting y de la arquitectura Multi-PNA+EU de IBM, combinando la etiqueta real (peso 0,7) con la probabilidad del profesor (peso 0,3) sobre las mismas ventanas temporales. Alcanza una precisión de 0,999014 y un AUROC de 0,989631 sobre 1.523.504 transacciones de test, con un F1 de clase minoritaria de 0,658481.

La ficha describe un artefacto muy especializado: no genera texto, no soporta tool calling ni agentes, y su interés es fundamentalmente académico y de privacidad. Los datos de rendimiento proceden de la model card del autor y de las referencias que cita (arXiv:2306.11586, arXiv:2604.02899, arXiv:2610.29667, arXiv:2412.00241).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN de paso de mensajes sobre árbol fijo (2 endpoints y 4 slots vecinos por dirección, mapa compartido por slot sin sesgo, suma por dirección, segunda capa por endpoint) más canal MLP sobre 114 características |
| Parametros totales | 34.962 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; vecindad fija de 16 aristas por transacción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cdla-sharing-1.0 |
| Formato de pesos | weights.json (JSON); eval_sample.json con filas de evaluación |
| Pipeline | tabular-classification |
| Libreria | transformers |
| Numero de caracteristicas | 114 |
| Numero de ReLU | 608 |
| Slots por direccion | 4 |
| Ventana de batch | 2.048 transacciones |
| Alcance temporal del batch | 17 minutos |

## Arquitectura y entrenamiento

El modelo combina dos canales sobre las mismas 114 características de entrada: un canal GNN que realiza paso de mensajes sobre un árbol público y fijo de 16 aristas vecinas por transacción, y un canal MLP. La GNN usa un mapa compartido por slot sin sesgo y una suma por dirección, con una segunda capa por endpoint. Las operaciones lineales se ejecutan bajo CKKS y las 608 activaciones ReLU junto con el argmax en circuitos garbled, lo que permite inferencia cifrada de extremo a extremo. El umbral de decisión ajustado se pliega en el sesgo de la última capa, de modo que el punto de operación queda en q = 0,5.

El entrenamiento usa pesos de clase y destilación generalizada: la etiqueta real pesa 0,7 y la probabilidad del profesor (Multi-PNA+EU de IBM, semilla 1, con estadísticas BatchNorm recalculadas sobre la ventana de ajuste) pesa 0,3, con el peso elegido sobre validación. Los vecinos y características ven transacciones hasta el final de su batch de 2.048. El escalado de endpoints y la semilla se eligieron sobre la ventana de validación. Conjuntos: 2.843.872 filas de entrenamiento, 710.969 de validación (801 positivas) y 1.523.504 de test (2.321 positivas).

## Capacidades

- Clasificación binaria de transacciones financieras como sospechosas o no sospechosas de blanqueo de capitales.
- Clasificación tabular sobre 114 características por transacción, con integración de información de vecindad mediante paso de mensajes en grafo.
- Inferencia bajo cifrado: capas lineales en CKKS y no linealidades en circuitos garbled, orientada a privacidad de los datos.
- Calibración de probabilidades mediante mapa de Platt ajustado sobre validación (parámetros a = -2,0734, b = 0,7290).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.
- Incluye 16 filas reservadas con sus vecindades en weights.json y eval_sample.json para verificación de reproducción.

## Casos de uso

- Detección de blanqueo en producción bancaria: el modelo clasifica transacciones con un umbral de 0,932849 ajustado sobre validación, adecuado para un entorno con fuerte desbalance de clases (tasa base de positivos en test de 2.321/1.523.504).
- Análisis con privacidad preservada: al ejecutar las capas lineales bajo CKKS y las ReLU bajo circuitos garbled, permite puntuar transacciones sin que el operador vea los datos en claro, útil en entornos regulados o entre instituciones.
- Triaje previo a revisión manual: con recall de 0,623869 y precisión de 0,697159, sirve para priorizar alertas en un equipo de cumplimiento que revisa manualmente el resto.
- Investigación en GNN sobre grafos financieros: su tamaño de 34.962 parámetros y su ventana fija de 16 aristas lo hacen reproducible en entornos académicos con recursos limitados.
- Destilación y comparación de arquitecturas: sirve como referencia compacta frente a Multi-PNA+EU y otros modelos de la literatura AML para estudiar el equilibrio entre coste y F1 de clase minoritaria.
- Demostración de orquestación quantum-safe: forma parte del proyecto QSMPC-QKD-QHE-AI-Hybrid y se usa para validar pipelines de inferencia cifrada con QKD y cifrado post-cuántico.
- Evaluación de calibración: el mapa de Platt incluido permite estudiar métricas de calibración (Brier, log-loss, MCB) sobre un modelo con umbral plegado en la última capa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| accuracy | 0,999014 |
| auprc | 0,668699 |
| auprc_baseline | 0,00152346 |
| auroc | 0,989631 |
| precision | 0,697159 |
| recall | 0,623869 |
| minority_class_f1 | 0,658481 |
| median_of_seeds_minority_f1 | 0,651029 |
| min_of_seeds_minority_f1 | 0,64177 |
| max_of_seeds_minority_f1 | 0,658602 |
| threshold_on_validation | 0,932849 |
| n_test | 1.523.504 |
| n_train | 2.843.872 |
| n_val | 710.969 |
| wall_clock_s | 262,9 |
| Brier score (raw a calibrado) | 0,00181364 a 0,00079092 |
| log-loss (raw a calibrado) | 0,01270609 a 0,00392862 |
| CORP MCB (raw a calibrado) | 0,00107541 a 0,00005269 |
| Brier skill frente a tasa base | 0,4800 |

Referencias publicadas citadas por el autor: Multi-PNA+EU alcanza 0,6816 ± 0,0265 de F1 de clase minoritaria en AML Small HI (Egressy et al., AAAI 2024, arXiv:2306.11586); ExSTraQt reporta 0,7890 ± 0,0023 en HI-Small bajo el split de GFP (arXiv:2604.02899); TCEE-PNA reporta 0,7788 ± 0,0134 (arXiv:2610.29667); Multi-FraudGT reporta 0,7581 ± 0,0075 (MEGA, arXiv:2412.00241). Cada uno usa un protocolo distinto al de este proyecto, por lo que las cifras no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, dado que el modelo tiene 34.962 parámetros (del orden de decenas de KB en precisión completa). No requiere GPU dedicada para la inferencia en claro.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100 para el modelo en sí. El coste real lo impone el runtime criptográfico (CKKS y circuitos garbled), no la red.
- Cabe en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: al ser un artefacto JSON con pesos y muestras de evaluación, se integra mediante código propio del proyecto QSMPC-QKD-QHE-AI-Hybrid; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo tabular de este tipo).
- Latencia y throughput: wall_clock_s de 262,9 segundos para el entrenamiento reportado; no se publican cifras de latencia de inferencia en claro ni cifrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / vecindad | F1 clase minoritaria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-finance-aml-gnn-compact | 34.962 | 16 aristas por transaccion | 0,658481 | cdla-sharing-1.0 | Hugging Face |
| Multi-PNA+EU (IBM) | no disponible | muestra del grafo completo de test | 0,6816 ± 0,0265 | no disponible | codigo de IBM |
| ExSTraQt | no disponible | grafo cuasi-temporal, features offline | 0,7890 ± 0,0023 | no disponible | preprint |
| TCEE-PNA | no disponible | grafo con embeddings Chronos-2 congelados | 0,7788 ± 0,0134 | no disponible | arXiv:2610.29667 |
| Multi-FraudGT (MEGA) | no disponible | grafo completo | 0,7581 ± 0,0075 | no disponible | arXiv:2412.00241 |

Las cifras de los modelos comparados corresponden a protocolos y splits distintos al de este proyecto, según advierte el propio autor, por lo que la comparación es orientativa y no homogénea.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- La ventana de vecindad está limitada a 16 aristas por transacción, frente a los modelos que leen el grafo completo de test; esto puede infraestimar relaciones de largo alcance.
- Los vecinos y características solo ven transacciones hasta el final de su batch de 2.048 (17 minutos), lo que introduce un sesgo temporal acotado.
- El umbral de operación (0,932849) está plegado en el sesgo de la última capa; la probabilidad mostrada por el modelo no es una probabilidad de riesgo calibrada, sino un sigmoide sin calibrar frente al umbral.
- El mapa de calibración de Platt se ajusta sobre validación y se puntúa sobre test; su uso como probabilidad de riesgo requiere aplicar la transformación documentada.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de falsos positivos y falsos negativos: precisión de 0,697 y recall de 0,624 implican un volumen relevante de errores en producción.
- La licencia cdla-sharing-1.0 impone condiciones de compartición de datos; conviene revisar los términos antes de un uso comercial.
- El modelo está entrenado sobre ventanas concretas y un profesor específico (Multi-PNA+EU, semilla 1); su generalización a otros conjuntos o jurisdicciones no está documentada.
- No se documentan sesgos demográficos ni geográficos, pero al operar sobre datos financieros reales puede heredar sesgos del conjunto de entrenamiento.
- No se publican resultados de benchmarks en la información disponible más allá de las métricas de la model card y las referencias citadas.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-gnn-compact
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Paper Multi-PNA+EU (Egressy et al., AAAI 2024): https://arxiv.org/abs/2306.11586
- Paper ExSTraQt: https://arxiv.org/abs/2604.02899
- Paper TCEE-PNA (Savvidi et al., ICAIF '26): https://arxiv.org/abs/2610.29667
- Paper MEGA (TMLR 2026): https://arxiv.org/abs/2412.00241
- Referencias adicionales citadas en los tags: arXiv:2507.08835, arXiv:2611.18914
