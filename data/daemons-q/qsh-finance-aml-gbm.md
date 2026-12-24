# Daemons-Q/qsh-finance-aml-gbm

## Resumen

`qsh-finance-aml-gbm` es un clasificador tabular de gradient boosting (XGBoost) orientado a la deteccion de blanqueo de capitales (AML, anti-money laundering) en el dominio financiero. Lo publica el autor Daemons-Q como parte del proyecto [QSMPC-QKD-QHE-AI-Hybrid](https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid), una demo de orquestacion "quantum-safe". El modelo consume 114 caracteristicas de entrada que combinan atributos propios de la transaccion, agregados por cuenta calculados de forma causal y caracteristicas estructurales de grafo al estilo del Graph Feature Preprocessor de IBM, aunque calculadas con su propia implementacion.

El problema que aborda es la deteccion de una clase minoritaria extremadamente rara: en el conjunto de prueba la tasa de positivos es del 0,1019 %, de modo que una metrica agregada como `accuracy` (0,9991) resulta enganosa. Por eso el autor reporta de forma conjunta `auprc` (0,6428 frente a una linea base de 0,00152) y F1 de clase minoritaria (0,6161), que es la metrica objetivo frente a la referencia publicada GFP+XGBoost en IBM AMLworld HI-Small (0,6323).

Su relevancia practica es acotada pero concreta: el artefacto se distribuye en ONNX (repo de 0,1 GB) y esta pensado para ejecucion en navegador via `onnxruntime-web`, con un mapa de calibracion Platt documentado y unas metricas reproducidas sobre 2,84 M de filas de entrenamiento, 711 K de validacion y 1,52 M de prueba. Es un modelo de texto plano: la model card advierte explicitamente de que ninguna ruta de codigo lo evalua bajo cifrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles (XGBoost) sobre caracteristicas tabulares y de grafo |
| Parametros totales | no disponible (no es una red neuronal; el booster no reporta recuento de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana temporal por transaccion de hasta 17 minutos y lotes de 2.048 transacciones para el calculo de caracteristicas |
| Tipos de cuantizacion | no disponible; exportacion en ONNX con probabilidades en float32 |
| Idiomas soportados | no disponibles (clasificacion tabular, sin entrada de texto) |
| Licencia | cdla-sharing-1.0 (Community Data License Agreement - Sharing) |
| Formato de pesos | ONNX (`library_name: onnx`) |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost alimentado con 114 entradas en tres bloques: 32 atributos propios de la transaccion junto con caracteristicas de sus cuentas (11 de ellas agregados por cuenta calculados de forma causal), 79 caracteristicas por transaccion de fan-in, fan-out, estadisticas de vertice y scatter-gather al estilo del Graph Feature Preprocessor, calculadas en lotes de 2.048 transacciones y con un horizonte de hasta 17 minutos mas alla de la transaccion, y 3 recuentos de pares. No hay enumeracion de ciclos en el calculo de caracteristicas.

El entrenamiento se realizo sobre 2.843.872 filas, con 710.969 para validacion y 1.523.504 de prueba, con particion 56/14/30 por tiempo y sin leer datos posteriores al horizonte de cada transaccion. La ejecucion completa midio 557,4 segundos de reloj y fija el umbral de decision en 0,745127. El autor declara que hasta la ronda 86 el modelo docente ("teacher") leia solo los 32 atributos propios y alcanzaba 0,1519 de F1 minoritario, en linea con la fila de caracteristicas basicas del articulo de GFP (19,75). Se documenta tambien un mapa de calibracion Platt (parametros `a` = -0,650727139917704, `b` = 1,504235103165) ajustado sobre las 710.969 filas de validacion (801 positivas) y evaluado sobre las 1.523.504 filas de prueba (2.321 positivas), elegido frente a regresion isotonica porque esta empeoraba el Brier (0,00081774 frente a 0,00082539 del Platt calibrado).

## Capacidades

- Clasificacion tabular binaria de riesgo de blanqueo de capitales a partir de 114 caracteristicas numericas por transaccion.
- Calculo de caracteristicas estructurales de grafo (fan-in, fan-out, scatter-gather, estadisticas de vertice) sobre lotes de 2.048 transacciones.
- Agregados por cuenta de naturaleza causal, lo que permite despliegue en streaming sin fuga de informacion futura.
- Salida de probabilidad calibrada mediante transformacion Platt documentada, con umbral de decision prescrito.
- Ejecucion en cliente web mediante `onnxruntime-web`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni comportamiento de agente: es un modelo discriminativo tabular.

## Casos de uso

- **Filtrado de primera linea en monitorizacion de transacciones**: el modelo puntua cada transaccion con 114 caracteristicas ya calculadas en el pipeline de datos y aplica el umbral 0,745127 para derivar los casos positivos a revision humana, reduciendo el volumen de alertas frente a reglas estaticas gracias a un AUPRC de 0,6428 sobre una tasa base de 0,00152.
- **Puntuacion en el navegador para analistas**: al distribuirse en ONNX, puede cargarse con `onnxruntime-web` para que un analista evalue un lote exportado localmente sin enviar datos a un servidor, util en entornos con restricciones de salida de datos.
- **Priorizacion de colas de investigacion**: la probabilidad calibrada permite ordenar la cola de casos por riesgo esperado en lugar de por fecha, con una puntuacion de Brier de 0,00082539 y un Brier skill de 0,4574 frente a la tasa base.
- **Deteccion de redes de dispersion**: las caracteristicas de fan-in y fan-out y los recuentos de pares capturan patrones de agregacion de fondos hacia una cuenta, lo que resulta aplicable a la deteccion de cuentas "mula" en ventanas de minutos.
- **Sistema de alertas en tiempo casi real**: el horizonte maximo de 17 minutos mas alla de la transaccion acota la latencia del calculo de caracteristicas, compatible con un pipeline de deteccion por micro-lotes de 2.048 transacciones.
- **Evaluacion comparativa de motores de caracteristicas**: sirve como implementacion de referencia para equipos que quieran medir su propio generador de caracteristicas de grafo contra el protocolo descrito (particion 56/14/30 por tiempo) y las cifras publicadas.
- **Componente en una arquitectura de demostracion de privacidad**: forma parte de la demo QSMPC-QKD-QHE-AI-Hybrid, aunque la model card aclara que este artefacto concreto no se evalua bajo cifrado.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Accuracy | 0,9991335762820446 | Metrica enganosa por desbalance extremo |
| AUPRC | 0,6428339350667854 | Linea base: 0,0015234617040716665 |
| AUROC | 0,9732365980304583 | |
| F1 clase minoritaria | 0,6160558464223386 | Metrica objetivo |
| Umbral de decision | 0,745127 | |
| Tasa de positivos | 0,00101943 | 1.523.504 filas de prueba, 2.321 positivas |
| Filas de entrenamiento / validacion / prueba | 2.843.872 / 710.969 / 1.523.504 | Particion 56/14/30 por tiempo |
| Brier score (crudo a calibrado) | 0,00077072 a 0,00082539 | |
| Log-loss (crudo a calibrado) | 0,00475425 a 0,00449744 | |
| CORP MCB (crudo a calibrado) | 0,00001292 a 0,0000676 | |
| CORP UNC (tasa base) | 0,00152114 | |
| Brier skill frente a tasa base | 0,4574 | |
| Tiempo de reloj del entrenamiento | 557,4 s | |
| Software | ONNX, `library_name` avr | Ver especificaciones tecnicas |



Referencias publicadas por el autor para contextualizar (protocolos distintos al de este proyecto, no directamente comparables):

| Referencia | F1 clase minoritaria | Protocolo / nota |
|---|---|---|
| GFP + XGBoost (IBM AMLworld HI-Small, NeurIPS 2023 D&B) | 0,6323 +/- 0,17 | Particion 60/20/20 por orden de transaccion, lotes de 128 |
| GFP paper (Blanusa et al., arXiv:2402.08593, Tabla 4) | 0,6477 +/- 0,47 | Lotes de 2.048 transacciones |
| ExSTraQt (ACM SAC '26, leido en arXiv:2604.02899v1) | 0,7890 +/- 0,23 | 60/20/20, cinco semillas, caracteristicas en modo offline; maximo publicado citado |
| TCEE-PNA con Pair-PNA y Nbr-Attn (arXiv:2610.29667v1) | 0,7788 +/- 1,34 | Particion 64/19/17 propia, embeddings Chronos-2 congelados |
| Multi-FraudGT (MEGA, TMLR 08/2026, arXiv:2412.00241v3, Tabla 16) | 0,7581 +/- 0,75 | Small HI |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB en ONNX, por lo que la huella es de decenas o centenas de MB en memoria.
- GPU recomendadas: no disponible. No se especifica ninguna GPU en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del artefacto (0,1 GB en disco), aunque no hay mediciones publicadas.
- Opciones de despliegue: `onnxruntime` en servidor y `onnxruntime-web` en navegador, que es el destino declarado en las etiquetas del repositorio.
- Latencia y throughput: no disponibles. El unico dato temporal es el tiempo de entrenamiento (557,4 s) y el horizonte de 17 minutos para el calculo de caracteristicas, no el coste de inferencia.
- Nota de reproducibilidad: la model card indica que 63.274 de las 1.523.504 filas de prueba (2 de ellas positivas) obtienen exactamente 0 en el grafo ONNX por debajo de la resolucion de float32, a diferencia del booster original del entrenamiento.

## Comparativa con modelos similares

| Modelo | Metrica / valor | Contexto o caracteristicas | Licencia | Disponibilidad |
|---|---|---|---|---|
| qsh-finance-aml-gbm (este modelo) | F1 minoritario 0,6161; AUPRC 0,6428 | 114 caracteristicas tabulares y de grafo, ventana de 17 min | cdla-sharing-1.0 | ONNX, 0,1 GB |
| GFP + XGBoost (IBM AMLworld HI-Small) | F1 0,6323 +/- 0,17 (protocolo 60/20/20, lotes de 128); 0,6477 en lotes de 2.048 | Graph Feature Preprocessor ajeno al de este proyecto | no disponible en la informacion proporcionada | referencia publicada, codigo no listado |
| ExSTraQt | F1 0,7890 +/- 0,23 | Caracteristicas generadas offline sobre el conjunto completo | no disponible en la informacion proporcionada | referencia publicada |
| TCEE-PNA (Pair-PNA y Nbr-Attn) | F1 0,7788 +/- 1,34 | Embeddings congelados de Chronos-2, particion 64/19/17 | no disponible en la informacion proporcionada | referencia publicada |
| Multi-FraudGT (MEGA) | F1 0,7581 +/- 0,75 | Small HI | no disponible en la informacion proporcionada | referencia publicada |

Las cifras anteriores provienen de protocolos distintos al de este proyecto, tal y como advierte el propio autor.

## Limitaciones y advertencias

- **Modelo en texto plano**: la model card indica que ningun camino de codigo evalua este modelo bajo cifrado, pese a las etiquetas "quantum-safe" y "privacy-preserving" y a su inclusion en una demo de orquestacion quantum-safe.
- **Protocolo no comparable**: la particion 56/14/30 por tiempo y sus propias caracteristicas de grafo impiden comparar directamente las cifras con las referencias publicadas, que usan 60/20/20 o 64/19/17.
- **Rendimiento por debajo del estado del arte publicado**: su F1 minoritario de 0,6161 queda por debajo de GFP+XGBoost (0,6323 segun el autor con otro protocolo), ExSTraQt (0,7890), TCEE-PNA (0,7788) y Multi-FraudGT (0,7581).
- **Metricas agregadas enganosas**: `accuracy` de 0,9991 sobre una tasa de positivos del 0,1019 %; nunca debe usarse como criterio de seleccion.
- **Resolucion numerica en float32**: 63.274 filas de prueba (2 de ellas positivas) producen probabilidad exactamente 0 en el grafo ONNX, lo que penaliza el log-loss (34,5 nats por cada una de esas dos filas si se recorta en 1e-15).
- **Calibracion con compromiso**: el mapa Platt empeora el Brier score (de 0,00077072 a 0,00082539) aunque mejora el log-loss; la regresion isotonica tambien mejora el Brier pero fue descartada por su peor log-loss.
- **Caracteristicas no reproducibles a partir del grafo ONNX**: el modelo depende de un pipeline propio de 114 caracteristicas que el autor no distribuye en este repositorio; sin ese generador las entradas no son utilizables.
- **Licencia CDLA-Sharing-1.0**: es un acuerdo de intercambio de datos, no una licencia de software permisiva al uso; conviene revisar sus terminos antes de cualquier despliegue comercial.
- **Sesgos y multilingue**: no hay informacion sobre sesgos por segmento de cliente o jurisdiccion, ni sobre idiomas; al ser tabular, no aplica un analisis linguistico.
- **Riesgo de alucinacion**: no aplica en sentido generativo, pero las probabilidades deben tratarse como estimaciones con un 0,152 % de prevalencia real, sujetas a deriva de datos.
- **Metricas de inferencia ausentes**: no se publican latencias ni throughput, por lo que no puede validarse el rendimiento en produccion solo con la informacion de la model card.
- **Popularidad nula**: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-08-03 y actualizado el 2026-12-19, sin evidencia de adopcion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-gbm
- Repositorio del proyecto QSMPC-QKD-QHE-AI-Hybrid: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- GFP, Blanusa et al.: https://arxiv.org/abs/2402.08593
- ExSTraQt, citado en arXiv:2604.02899v1: https://arxiv.org/abs/2604.02899
- TCEE-PNA, Savvidi et al.: https://arxiv.org/abs/2610.29667
- MEGA / Multi-FraudGT, TMLR: https://arxiv.org/abs/2412.00241
- Referencia bibliografica adicional citada en las etiquetas: https://arxiv.org/abs/2507.08835
- Referencia bibliografica adicional citada en las etiquetas: https://arxiv.org/abs/2611.18914
- ExSTraQt, ACM SAC '26: https://doi.org/10.1145/3748522.3779790
