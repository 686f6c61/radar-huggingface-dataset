# Daemons-Q/qsh-finance-aml-gnn-causal

## Resumen
qsh-finance-aml-gnn-causal es un modelo de clasificacion tabular basado en una red neuronal de grafos (GNN) para deteccion de blanqueo de capitales (AML) en el dominio financiero. Lo publica el usuario Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostracion de orquestacion "quantum-safe". El modelo no es una arquitectura propia del autor: es la implementacion oficial Multi-PNA+EU de IBM (repositorio IBM/Multi-GNN, commit 252b025, Apache-2.0; Egressy et al., AAAI 2024, arXiv:2306.11586), reentrenada desde el codigo de IBM sobre las ventanas de la pagina `finance_aml` bajo un protocolo "causal" que no lee nada mas alla del horizonte de transferencia.

La aportacion especifica es doble: por un lado, un cambio en la codificacion temporal (el timestamp absoluto se sustituye por un desfase escalado respecto al final del lote, `QSH_CAUSAL_TIME=lag`); por otro, la exportacion a ONNX (opset 18) para ejecucion en onnxruntime-web en claro. El modelo tiene 2 capas de ancho 20, lo que lo hace extremadamente ligero, y se evalua sobre 16 transferencias retenidas con el vecindario muestreado por su protocolo (`eval_sample.json`), sin ejecucion cifrada en ningun punto.

Es relevante porque, a pesar de su tamano minimo, reporta un AUROC de 0,9816 y un AUPRC de 0,5789 frente a una linea base de 0,00152 sobre 1.522.612 transferencias de test, lo que ilustra el uso de GNN dirigidas multigrafo para deteccion de fraude con desequilibrio extremo de clases y con requisitos de causalidad temporal en la validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN dirigida multigrafo: PNA con reverse message passing, numeracion de puertos multigrafo, ego IDs y actualizacion de aristas (IBM Multi-PNA+EU), 2 capas de ancho 20 |
| Parametros totales | no disponible (2 capas de ancho 20; el recuento exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de grafos, no de secuencia; ventanas temporales definidas por el protocolo) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; exportacion ONNX a opset 18) |
| Idiomas soportados | no disponible (clasificacion tabular, sin entrada de texto) |
| Licencia | cdla-sharing-1.0 (modelo); el codigo base de IBM se distribuye bajo Apache-2.0, con parches documentados en `scripts/train/ibm_multignn/` |
| Formato de pesos | ONNX (opset 18), con ejecucion via onnxruntime-web |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Multi-PNA+EU de IBM, descrita en "Provably Powerful Graph Neural Networks for Directed Multigraphs" (Egressy et al., AAAI 2024). Se trata de una GNN sobre multigrafos dirigidos con reverse message passing, numeracion de puertos (port numbering) para distinguir aristas paralelas, ego IDs para identificar el nodo objetivo en el vecindario y actualizaciones de embeddings de arista. En esta instancia concreta la red tiene 2 capas de ancho 20, con BatchNorm.

El entrenamiento se realizo con el codigo de IBM (commit 252b025) sobre las ventanas de la pagina `finance_aml`, aplicando los parches del repositorio del autor, que se documentan como exigencias de la seccion 4 de Apache-2.0. Dos decisiones tecnicas destacan: (1) las estadisticas de BatchNorm se recalcularon sobre la ventana de ajuste, porque el bucle de entrenamiento de IBM nunca llama a `model.eval()` y los checkpoints guardados arrastran estadisticas del pase de test; y (2) el timestamp absoluto de cada transferencia se sustituye por un desfase normalizado `l = max(-1, (t - t_end) / s)`, con `s` el lapso de la ventana de ajuste (443.520 s) y `t_end` el instante mas reciente del lote evaluado. Este cambio es necesario porque, al escalar por estadisticas de la ventana de ajuste, los timestamps de test quedaban en z entre 2,9 y 9,7, fuera del rango visto en entrenamiento (maximo 2,0). La eleccion entre `lag` y `drop` (poner el tiempo a cero) se decidio por F1 de validacion medio en cinco semillas: 0,61748 frente a 0,5977. Se uso una semilla seleccionada (seed 1, la de mejor F1 de validacion registrado) y un umbral de decision de 0,431105 ajustado en validacion.

## Capacidades
- Clasificacion binaria de transferencias como sospechosas o no de blanqueo de capitales (AML) sobre datos tabulares modelados como multigrafo dirigido.
- Explotacion de estructura de grafo: relaciones entre cuentas, aristas multiples y direccionalidad, gracias al reverse message passing y la numeracion de puertos.
- Incorporacion de una caracteristica temporal relativa al final del lote (`lag`), disenada para mantener la causalidad y evitar fuga de informacion futura.
- Ejecucion en navegador o en entornos ligeros mediante ONNX Runtime Web (opset 18), sin dependencias de frameworks de Python en inferencia.
- Inferencia en claro; el autor indica explicitamente que ninguna parte del modelo se ejecuta bajo cifrado.
- No soporta tool calling, agentes, generacion de texto, vision, audio ni capacidades multilingues: es un clasificador tabular.

## Casos de uso
- Deteccion de blanqueo en tiempo real en un flujo de pagos: cada transferencia se evalua junto con su vecindario de cuentas en una GNN de 2 capas de ancho 20 y se compara la probabilidad con el umbral calibrado (0,4311) para disparar alertas.
- Filtrado previo en un sistema de monitorizacion de operaciones financieras: el modelo reduce el volumen de alertas gracias a un AUPRC de 0,5789 sobre una linea base de 0,00152, orientando los casos hacia revision humana.
- Ejecucion en el navegador o en el borde mediante onnxruntime-web para demos o verificaciones locales de un lote de transferencias, sin enviar datos fuera del entorno del usuario.
- Evaluacion de escenarios con fuga temporal controlada: el protocolo causal y la caracteristica `lag` permiten entrenar y validar modelos de riesgo sin usar informacion posterior al horizonte de transferencia, util para auditar la validez de una prediccion.
- Prototipos de investigacion sobre GNN dirigidas multigrafo aplicadas a fraude: sirve como referencia reproducible (codigo de IBM, parches y semillas documentadas) para comparar variantes como `lag` frente a `drop`.
- Integracion en pipelines de cumplimiento normativo que requieran trazabilidad de la decision: el modelo expone un umbral de decision explicito y metricas detalladas por semilla, facilitando la justificacion de cada clasificacion.

## Benchmarks y rendimiento

Resultados del modelo exportado (modo eval, umbral 0,431105, seed 1, ventana de test con 1.522.612 transferencias):

| Metrica | Valor |
|---|---|
| Accuracy | 0,998943 |
| AUPRC | 0,578913 |
| AUPRC linea base | 0,00152435 |
| AUROC | 0,981609 |
| Umbral de decision | 0,431105 |
| Epoca retenida | 16 |
| F1 de test registrado (modo entrenamiento) | 0,5474 |
| F1 de validacion registrado | 0,6258 |
| F1 clase minoritaria | 0,625204 |
| n_test | 1.522.612 |
| n_validation | 710.969 |
| Semilla seleccionada | 1 |

Variacion entre cinco semillas (protocolo `lag`):

| Semilla | Epoca | F1 val. registrado | F1 test registrado | F1 test exportado | AUPRC test | F1 lotes planos 2.048 |
|---|---|---|---|---|---|---|
| 1 | 16 | 0,6258 | 0,5474 | 0,625204 | 0,578913 | 0,458121 |
| 2 | 28 | 0,6178 | 0,6025 | 0,578565 | 0,498434 | 0,400265 |
| 3 | 34 | 0,6171 | 0,5737 | 0,597337 | 0,522967 | 0,409632 |
| 4 | 33 | 0,6115 | 0,5718 | 0,658933 | 0,59071 | 0,463759 |
| 5 | 14 | 0,6152 | 0,5188 | 0,643999 | 0,584393 | 0,451194 |
| Media | | 0,61748 (sd 0,005254) | 0,56284 (sd 0,031421) | 0,620808 (sd 0,032962) | 0,555083 (sd 0,041644) | 0,436594 (sd 0,029416) |

Comparativa interna con la variante `drop` (tiempo a cero), mismo protocolo y columnas:

| Semilla | F1 val. registrado | F1 test registrado | F1 test exportado | AUPRC test | F1 lotes planos 2.048 |
|---|---|---|---|---|---|
| 1 | 0,5989 | 0,5403 | 0,525489 | 0,531327 | 0,487408 |
| 2 | 0,6109 | 0,593 | 0,615631 | 0,590427 | 0,546947 |
| 3 | 0,5842 | 0,5156 | 0,55168 | 0,526011 | 0,508799 |
| 4 | 0,592 | 0,4966 | 0,546944 | 0,53775 | 0,462697 |
| 5 | 0,6025 | 0,4875 | 0,566507 | 0,516206 | 0,50088 |
| Media | 0,5977 (sd 0,010167) | 0,5266 (sd 0,042268) | 0,56125 (sd 0,033764) | 0,540344 (sd 0,029088) | 0,501346 (sd 0,030916) |

Notas de comparacion: bajo lotes planos de 2.048 (sin el protocolo de vecindario), el F1 medio cae 0,184 para `lag` y 0,060 para `drop`; en esos lotes 1.352 transferencias de test (654 de ellas de blanqueo, sobre 2.321) quedan mas atras que cualquier transferencia de la ventana de ajuste. El historial con timestamp absoluto se detuvo tras las primeras semillas porque los valores de test caian fuera del rango de entrenamiento (datos parciales en la informacion disponible).

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 2 capas de ancho 20 y exportacion ONNX, el consumo es minimo y cabe con holgura en CPU y en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; no se requiere GPU (la ejecucion prevista es onnxruntime-web).
- Cabe en cualquier GPU de consumo y tambien en entornos de solo CPU o navegador.
- Opciones de despliegue: ONNX Runtime (incluida la variante web), con el archivo ONNX exportado en opset 18. No se documentan otros servidores de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-finance-aml-gnn-causal (este) | 2 capas de ancho 20 (recuento no disponible) | GNN multigrafo dirigida; 1.522.612 transferencias de test | AUROC 0,981609; AUPRC 0,578913; F1 test exportado 0,625204 | cdla-sharing-1.0 (codigo base Apache-2.0) | Hugging Face, ONNX |
| IBM Multi-PNA+EU (Multi-GNN original) | no disponible | GNN multigrafo dirigida | Referencia academica de la arquitectura (AAAI 2024); cifras locales del protocolo de este modelo | Apache-2.0 | GitHub IBM/Multi-GNN, commit 252b025 |
| Variante `drop` del mismo modelo (tiempo a cero) | 2 capas de ancho 20 | Igual que el modelo | F1 test exportado medio 0,56125; AUPRC medio 0,540344 | cdla-sharing-1.0 | No distribuida como checkpoint propio |
| Otros modelos de AML tabular | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparaciones con modelos externos de deteccion de AML; el unico contraste cuantificado es frente a la linea base de AUPRC (0,00152435) y frente a las variantes internas del propio protocolo.

## Limitaciones y advertencias
- Metrica sensible al protocolo: el F1 de test cae drásticamente en lotes planos de 2.048 (media 0,436594 frente a 0,620808 con el vecindario del protocolo), por lo que los resultados no son extrapolables a un despliegue generico de streaming.
- Dependencia del muestreo de vecindario: la evaluacion se hace sobre 16 transferencias retenidas con el vecindario que su protocolo muestreo; requiere reproducir ese muestreo en produccion para mantener las cifras.
- Timestamps fuera de rango: con la codificacion absoluta original, los valores de test quedaban en z de 2,9 a 9,7 frente a un maximo de 2,0 en ajuste; cualquier uso con `lag` impone ademas que las transferencias se agrupen en lotes cuyo instante final `t_end` sea conocido.
- Riesgo de fuga temporal: el bucle de entrenamiento de IBM no llama a `model.eval()`, de modo que los checkpoints originales arrastran estadisticas de BatchNorm del pase de test; las cifras registradas en modo entrenamiento (F1 val. 0,6258, F1 test 0,5474) no son comparables con las de la exportacion.
- Alta varianza entre semillas: desviacion tipica muestral de 0,032962 en el F1 de test exportado (rango 0,578565-0,658933) y de 0,041644 en AUPRC, sobre cinco semillas; conviene repetir el entrenamiento e informar medias.
- Accuracy de 0,998943 en una tarea con fuerte desequilibrio de clases es enganosa como metrica principal; el AUPRC de 0,578913 es la cifra informativa.
- Ejecucion en claro: el autor indica que nada del modelo se ejecuta bajo cifrado, pese a las etiquetas `privacy-preserving` y `quantum-safe`; esas etiquetas describen el proyecto de orquestacion, no una garantia criptografica del modelo.
- Licencia cdla-sharing-1.0: conviene revisar las condiciones de uso comercial y de comparticion antes de integrarlo en un producto; el codigo base de IBM se distribuye bajo Apache-2.0, con parches modificados documentados y sin archivo NOTICE en el repositorio original.
- Idiomas, sesgos y alucinacion: no aplican de forma directa por ser un clasificador tabular, pero no se documentan analisis de sesgo ni caracterizacion del conjunto de datos de entrenamiento.
- Tamano del repo de 0,0 GB: la informacion disponible no permite verificar el contenido exacto de los artefactos publicados (pesos ONNX, `eval_sample.json`, licencias).

## Enlaces
- Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-gnn-causal
- Repositorio del proyecto QSMPC-QKD-QHE-AI-Hybrid: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Codigo base IBM/Multi-GNN (commit 252b025): https://github.com/IBM/Multi-GNN
- Paper de la arquitectura: Egressy et al., "Provably Powerful Graph Neural Networks for Directed Multigraphs", AAAI 2024, arXiv:2306.11586
- Referencias temporales citadas en la model card: TGAT, arXiv:2002.07962; GraphMixer, arXiv:2302.11636
- Otras referencias etiquetadas en el modelo (sin enlace explicito en la model card): arXiv:2604.02899, arXiv:2610.29667, arXiv:2412.00241, arXiv:2507.08835, arXiv:2611.18914, arXiv:2610.18054
