# Kingpin139/rb-gnn-plus-fraud-detection

## Resumen

RB-GNN+ es un módulo de detección de fraude basado en redes neuronales de grafos (GNN) diseñado para escenarios de arranque en frío y cambios de distribución, construido sobre una pila tabular causal. Lo publica el usuario Kingpin139 en Hugging Face (repositorio `Kingpin139/rb-gnn-plus-fraud-detection`) bajo licencia MIT, con la librería PyTorch y el pipeline `tabular-classification`.

El modelo no se presenta como un detector de fraude universal: su propia model card lo posiciona como una contribución metodológica en la que los grafos causales permiten puntuar con una GNN sin fugas temporales y determinar cuándo los grafos aportan señal real. El puntuador por defecto es un LightGBM causal, mientras que la GNN con compuerta (gate) aprendida actúa como módulo condicional, útil bajo cambios severos de prevalencia y con historial escaso.

La relevancia del trabajo reside en el protocolo de evaluación: verificación de fuga temporal nula mediante perturbación de futuro, construcción de aristas estrictamente causales (633.971 aristas en Elliptic++ sin ninguna cuyo origen sea posterior al destino) y comparación cruzada en cinco dominios financieros. El tamaño del repositorio es de 0,0 GB y no se publican recuentos de parámetros del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN con compuerta causal aprendida sobre pila tabular causal (LightGBM) |
| Parametros totales | No disponible (la model card menciona una reconstrucción de 8.482 parametros para la compuerta de S-FFSD) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio PyTorch; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

El sistema combina dos componentes. Por un lado, un puntuador tabular de LightGBM entrenado con características causales de historial de transacciones. Por otro, una GNN cuya capa de compuerta se inicializa con una distribución previa causal y puede entrenarse en tres modos: compuerta fija en el prior, compuerta congelada o compuerta afinada. La selección del brazo se hace por PR-AUC de validación. Además se evaluó una fusión apilada S1→S2 que, según la model card, no está recomendada para producción porque no compone ganancias sobre el modelo individual más fuerte.

Las aristas del grafo se construyen de forma estrictamente causal: un evento se puntúa solo con información disponible en ese evento o antes. En Elliptic++ se registran 633.971 aristas causales, desglosadas en 234.355 aristas UTXO del mismo paso, 176.818 aristas de dirección cruda y 222.798 aristas de entidad con la estrategia `combined_guarded` (113.205 de ellas no presentes como aristas de dirección cruda). El número de aristas cuyo paso de origen es posterior al de destino es cero. La verificación de fuga temporal mediante perturbación del futuro da un delta máximo de probabilidad de 0,0 en IEEE-CIS, PaySim, Elliptic++ e IBM AML (con ruido de coma flotante de 2,22e-16 en LightGBM causal) y de como máximo 5,96e-08 en S-FFSD.

## Capacidades

- Clasificación tabular de fraude en transacciones financieras, orientada a dominios con desbalanceo extremo y desplazamiento de prevalencia.
- Puntuación sobre grafos de transacciones con aristas causales, apta para escenarios de múltiples saltos (por ejemplo, blanqueo de capitales en IBM AML).
- Detección en arranque en frío: la GNN captura pares nuevos (`pair_is_new`) que el modelo tabular no detecta. En S-FFSD, de 621 capturas únicas de la GNN al 5% de FPR, el 95,8% eran pares de arranque en frío.
- Compuerta causal aprendida con inicialización por prior, congelable o ajustable por dominio.
- Evaluación de fuga temporal nula mediante pruebas de perturbación del futuro.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, tool calling, agentes, visión ni audio: es un modelo tabular.

## Casos de uso

- Detección de fraude en pagos con tarjeta: se usaría el LightGBM causal como puntuador principal en un dominio como IEEE-CIS, donde la combinación de características causales de historial de transacciones aporta +0,088 PR-AUC respecto a la línea base.
- Antiblanqueo de capitales con cadenas de múltiples saltos: la construcción de aristas causales permite modelar relaciones entre entidades sin usar información futura, con una ganancia de +0,559 PR-AUC en IBM AML respecto a la línea base.
- Monitorización de dinero móvil: en PaySim el puntuador causal alcanza 0,999996 de PR-AUC, adecuado como sistema de cribado de alta precisión con umbral ajustable por FPR.
- Cuantificación de redes de criptomonedas: el grafo de Elliptic++ con características de agrupación de direcciones (`combined_guarded`) eleva el PR-AUC de prueba de 0,768765 a 0,778163 en el puntuador tabular causal.
- Escenarios de cambio de distribución severo: en S-FFSD, con un salto de prevalencia de 3,28× entre validación y prueba, la GNN con compuerta afinada supera al LightGBM causal en +0,116770 PR-AUC, por lo que es el módulo indicado cuando el historial es escaso y la proporción de fraude se dispara.
- Revisión de alertas con presupuesto limitado: fijando un 5% de FPR en S-FFSD, la GNN aporta 621 capturas únicas que el modelo tabular no detecta, lo que permite priorizar la cola de revisión manual.
- Auditoría de pipelines de fraude: el protocolo de perturbación del futuro (delta máximo 0,0 en cuatro de cinco dominios) sirve para certificar que un sistema de puntuación no emplea información posterior al evento.

## Benchmarks y rendimiento

PR-AUC de prueba por dominio; los deltas son la GNN con compuerta seleccionada menos el LightGBM causal a entrenamiento completo (C4 en Elliptic++).

| Dominio | LightGBM causal | GNN con compuerta | Fusion S1→S2 | GNN − LightGBM | Fusion − LightGBM |
|---|---:|---:|---:|---:|---:|
| S-FFSD | 0,665380 | 0,782150 | 0,741604 | +0,116770 | +0,076224 |
| IEEE-CIS | 0,610910 | 0,415160 | 0,604478 | −0,195750 | −0,006432 |
| IBM AML | 0,751421 | 0,682899 | 0,726886 | −0,068522 | −0,024535 |
| PaySim | 0,999996 | 0,998478 | 0,999753 | −0,001518 | −0,000243 |
| Elliptic++ | 0,778163 (C4) | 0,658487 | 0,778818 | −0,119676 | +0,000655 |

Resultados de la comparación previa de cuatro conjuntos de datos con LightGBM y características causales:

| Conjunto | Línea base PR-AUC | Con características causales | Delta |
|---|---:|---:|---:|
| IEEE-CIS | 0,5321 | 0,6200 | +0,0878 (p = 0,0000) |
| IBM AML (S2-matched) | 0,2006 | 0,7594 | +0,559 |
| PaySim (S2-matched) | 0,9319 | 1,0000 | +0,068 |
| Feedzai BAF | no disponible | 0,2049 (LightGBM tabular) | caso límite |

Compuerta causal por dominio (PR-AUC de prueba):

| Dominio | Prior | Congelada | Afinada | Brazo seleccionado |
|---|---:|---:|---:|---|
| S-FFSD | 0,729301 | 0,736444 | 0,782150 | afinada |
| IEEE-CIS | 0,412846 | 0,408876 | 0,415160 | afinada |
| IBM AML | 0,015629 | 0,682899 | 0,648533 | congelada |
| PaySim | 0,997785 | 0,998478 | 0,998149 | congelada |
| Elliptic++ | 0,675136 | 0,661945 | 0,658487 | afinada |

Recall de la GNN en S-FFSD al 5% de FPR: 0,304929 (30,49%). Al 1% de FPR: 41 capturas únicas de la GNN frente a 0 del LightGBM causal. No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) por tratarse de un modelo tabular.

## Requisitos de hardware

- No se publican requisitos de hardware ni recuentos de parámetros del conjunto completo; el tamaño del repositorio es 0,0 GB.
- La puntuación tabular con LightGBM es viable en CPU y en GPU de gama media, sin necesidad de VRAM dedicada relevante.
- La GNN requiere construcción y almacenamiento del grafo en memoria: en Elliptic++ son 633.971 aristas, una carga manejable en equipos con RAM estándar.
- La model card menciona 8.482 parámetros en la compuerta de S-FFSD, lo que sugiere que el componente neuronal es pequeño y no exige aceleradores de gama alta.
- Opciones de despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI; el repositorio es PyTorch y el pipeline declarado es `tabular-classification`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | PR-AUC destacado | Licencia |
|---|---|---|---|---|---|
| RB-GNN+ | GNN con compuerta + LightGBM causal | No disponible | No aplica | 0,782150 (S-FFSD) | MIT |
| LightGBM causal (brazo base del mismo trabajo) | Tabular GBDT | No disponible | No aplica | 0,999996 (PaySim) | MIT |
| Fusion S1→S2 (brazo apilado del mismo trabajo) | Apilado tabular + GNN | No disponible | No aplica | 0,778818 (Elliptic++) | MIT |

No se dispone en la información proporcionada de modelos externos comparables con datos de benchmark verificables; las alternativas documentadas son los propios brazos del estudio.

## Limitaciones y advertencias

- El modelo no es un detector de fraude universal: la propia model card recomienda el LightGBM causal como puntuador por defecto, ya que es el brazo más fuerte en cuatro de los cinco dominios evaluados.
- La fusión apilada S1→S2 no está recomendada para producción: no compone ganancias sobre el modelo individual más fuerte (en Elliptic++ el delta de +0,000655 en prueba va acompañado de −0,001132 en validación).
- En IEEE-CIS la GNN con compuerta queda 0,195750 por debajo del LightGBM causal; en IBM AML, 0,068522 por debajo; y en Elliptic++, 0,119676 por debajo.
- La GNN gana en S-FFSD en prueba pero pierde en validación (−0,016868), de modo que la ganancia depende del desplazamiento de prevalencia y no de una mejora general.
- El recall global de la GNN en S-FFSD al 5% de FPR es de solo el 30,49%: la cifra del 95,8% de capturas en arranque en frío se refiere únicamente a las capturas únicas de la GNN, no al total de fraude en arranque en frío.
- Los pesos originales de la compuerta ganadora de S-FFSD no se guardaron; la reconstrucción reproduce 8.482 parámetros y la mejor época 17, pero no el PR-AUC de prueba registrado anteriormente (0,744227 frente a 0,729301 reproducido).
- En IBM AML el prior de la compuerta da un PR-AUC de 0,015629, muy inferior al de la compuerta congelada (0,682899): la inicialización por prior no es fiable sin validación por dominio.
- No hay información sobre sesgos demográficos ni sobre comportamiento fuera de los cinco conjuntos evaluados (IEEE-CIS, IBM AML, PaySim, Elliptic++, S-FFSD y el caso límite Feedzai BAF).
- El repositorio no publica pesos ni formato de serialización; el tamaño de 0,0 GB y las 0 descargas indican que la reproducibilidad práctica no está garantizada.
- Licencia MIT: permite uso comercial, pero sin garantía alguna por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kingpin139/rb-gnn-plus-fraud-detection
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
