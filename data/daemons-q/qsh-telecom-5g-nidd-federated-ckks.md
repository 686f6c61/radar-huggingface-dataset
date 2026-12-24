# Daemons-Q/qsh-telecom-5g-nidd-federated-ckks

## Resumen

`qsh-telecom-5g-nidd-federated-ckks` es un clasificador tabular de intrusiones para redes 5G, publicado por el usuario Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demo de orquestación quantum-safe. El modelo distingue entre tráfico benigno y ocho clases de ataque de red sobre flujos agregados del dataset público 5G-NIDD (BTS1_BTS2_fields_preserved.csv), trabajando con 36 características estandarizadas y recortadas (clipped).

Técnicamente es una regresión logística multinomial (9 clases x 36 características más 9 sesgos, 333 parámetros en total) exportada en ONNX para ejecutarse en onnxruntime-web. Se entrenó de forma federada con FedAvg entre las dos estaciones base del corpus, bajo máscaras por pares acordadas con X25519 (agregación segura), sin compartir los flujos entre estaciones. La relevancia es doble: por un lado demuestra que un modelo lineal federado y de 333 parámetros alcanza un macro F1 de 0,9708 en FLamby, y por otro permite evaluación bajo cifrado CKKS en el navegador con 2.048 flujos reservados.

El paquete incluye notas de pre-registro comparando el modelo federado con cada estación por separado y con el entrenamiento centralizado, comparación que el modelo federado no gana.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística multinomial (modelo lineal tabular) |
| Parametros totales | 333 (9 x 36 pesos + 9 sesgos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (modelo lineal de 333 parámetros; el fichero se distribuye en ONNX) |
| Idiomas soportados | no disponible (etiquetas de clase numéricas, sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime-web) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal de 9 clases sobre 36 características numéricas derivadas de los flujos del dataset 5G-NIDD. Cada flujo se estandariza y se recorta (clip) antes de la inferencia. El entrenamiento se hizo por agregación federal (FedAvg) entre las dos estaciones base del corpus, sin centralizar los datos: cada estación ejecuta 20 iteraciones locales por ronda, 40 rondas en total, y cada ronda agrega sumas enmascaradas (270 mensajes enmascarados). Las máscaras por pares se acuerdan mediante X25519 antes de la agregación, de modo que el servidor nunca ve las actualizaciones individuales.

Del preprocesado destacan dos decisiones documentadas. Primero, el dataset original tiene 1.215.890 flujos y 9 clases (Benign, UDPFlood, HTTPFlood, SlowrateDoS, TCPConnectScan, SYNScan, UDPScan, SYNFlood, ICMPFlood); 281.529 filas aparecen duplicadas con etiqueta contradictoria (un UDP flood del mismo atacante está etiquetado Benign en una estación y UDPFlood en la otra), y el cargador elimina la copia Benign, dejando 934.361 filas. Segundo, de las 113 columnas originales se descartan 67: 3 de etiqueta, 9 identificadores de fila, 10 huellas de host (direcciones, MACs, puertos, IP ids), 5 columnas idénticas bit a bit a `Dur`, la etiqueta de fichero `IdleTime` (que por sí sola valdría 22 puntos de exactitud: 0,9829 con ella frente a 0,7616 sin ella, porque nombra el fichero de sesión del ataque) y 39 columnas constantes. También se descarta `StartTime`. Cinco columnas que faltaban en la versión reducida Combined.csv (`Dir`, `Flgs`, `TcpOpt`, `sVlan`, `dVlan`) aportan entre todas solo 0,0006 de exactitud.

## Capacidades

- Clasificación de flujos de red en 9 clases (Benign más 8 tipos de ataque 5G): UDPFlood, HTTPFlood, SlowrateDoS, TCPConnectScan, SYNScan, UDPScan, SYNFlood e ICMPFlood.
- Inferencia en navegador mediante onnxruntime-web, lo que permite ejecutar la detección en el cliente sin enviar los flujos a un servidor.
- Evaluación compatible con cifrado CKKS: el modelo se puntúa sobre 2.048 flujos reservados, y la demo reproduce la suma enmascarada de la última ronda.
- Flujo de trabajo federado reproducible: entrenamiento por FedAvg con agregación segura basada en X25519.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento multilingüe; todas esas filas serían "no disponible" o no aplicaría.

## Casos de uso

- Detección de intrusiones en tiempo real en el borde de la red: cada flujo 5G se estandariza y recorta en 36 características y se pasa al modelo lineal, que devuelve una de las 9 clases en microsegundos; el coste computacional es ínfimo (333 parámetros), adecuado para despliegue por paquete o por flujo en gateways.
- Aprendizaje federado entre estaciones base sin compartir datos: dos o más estaciones pueden entrenar el clasificador con FedAvg y agregación enmascarada X25519, cumpliendo requisitos de soberanía de datos entre operadores.
- Evaluación privada bajo CKKS: el modelo sirve para demostrar inferencia y evaluación de métricas sobre 2.048 flujos reservados sin descifrar los datos intermedios, útil en auditorías de privacidad.
- Prototipado educativo de privacidad y criptografía post-cuántica: la demo QSMPC-QKD-QHE-AI-Hybrid usa este modelo como pieza concreta para ilustrar una tubería quantum-safe extremo a extremo.
- Detección en páginas web o paneles de operador: al ejecutarse en ONNX Runtime Web, el modelo puede integrarse en un panel de monitorización que clasifique flujos en el propio navegador del analista.
- Verificación de benchmarks de privacidad diferencial y agregación segura: sirve como caso de estudio reproducible con métricas pre-registradas (macro F1 FLamby, ECE por estación, L2 de 1e-6) frente a alternativas centralizadas.

## Benchmarks y rendimiento

El autor publica métricas medidas, no benchmarks estándar de NLP. La comparación se hace con la propia pre-registración sobre las mismas filas:

| Métrica | Valor |
|---|---|
| flamby_macro_f1 (objetivo, media de las dos estaciones) | 0,970821 |
| union_accuracy | 0,986078 |
| union_macro_f1 | 0,971630 |
| station_1_macro_f1 | 0,959339 |
| station_2_macro_f1 | 0,982303 |
| station_1_alone_flamby_macro_f1 | 0,984722 |
| station_2_alone_flamby_macro_f1 | 0,958705 |
| pooled_flamby_macro_f1 (centralizado) | 0,973941 |
| ece_station_1 | 0,004095 |
| ece_station_2 | 0,004994 |
| n_eval | 233.591 |
| student_params | 333 |
| temperature | 0,9312519672407261 |
| rounds / local_iterations | 40 / 20 |
| masked_messages | 270 |
| l2 | 1e-06 |

Baseline publicado frente al que se compara: no existe una cifra publicada en este split (no se encontró una federación de 5G-NIDD por estación base revisada por pares a fecha de 2026-11-26). La comparación pre-registrada es contra el modelo propio de cada estación (0,985 y 0,959) y contra el entrenamiento centralizado (pooled, 0,974). El autor indica explícitamente que el federado no gana a esos baselines.

## Requisitos de hardware

- VRAM estimada: insignificante. El modelo tiene 333 parámetros y se distribuye en ONNX; el tamaño del repositorio figura como 0,0 GB.
- GPU recomendadas: ninguna imprescindible. Puede ejecutarse en CPU y en el navegador con onnxruntime-web.
- Cabe en cualquier GPU consumer (incluso integradas) y en dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web); el resto de motores (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo lineal tabular.
- Latencia y throughput: no disponible en la información proporcionada, más allá de la magnitud esperada por el tamaño del modelo.

## Comparativa con modelos similares

No se han publicado resultados de benchmark ni modelos comparables en la información proporcionada. Los únicos puntos de referencia son los tres baselines pre-registrados en el propio autor:

| Modelo | Parámetros | Macro F1 (FLamby) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (federado) | 333 | 0,9708 | CC-BY-4.0 | Hugging Face (ONNX) |
| Estación 1 sola | no disponible | 0,9847 | no disponible | interno del proyecto |
| Estación 2 sola | no disponible | 0,9587 | no disponible | interno del proyecto |
| Estudiante lineal centralizado (pooled) | no disponible | 0,9739 | no disponible | interno del proyecto |

## Limitaciones y advertencias

- Nodeado por el propio autor: el modelo federado (0,9708) no supera a la estación 1 entrenada por separado (0,9847) ni al entrenamiento centralizado (0,9739). Es un resultado de demostración de privacidad, no de rendimiento máximo.
- El modelo no lee las 281.529 filas con etiqueta contradictoria; se eliminan las copias Benign. Cualquier sistema que use el dataset completo debe replicar esa decisión o asumir el riesgo de etiquetas inconsistentes.
- La columna `IdleTime` valía 22 puntos de exactitud, pero se descarta porque filtra la identidad de la sesión de ataque; descartarla es correcto metodológicamente, pero implica que las cifras no son comparables con baselines que la usen.
- La evaluación se hace sobre flujos agregados (36 características estandarizadas y recortadas); no se documenta el uso fuera de esa distribución, ni el comportamiento ante tráfico 5G real con deriva de concepto.
- Sesgos: no se documentan análisis de sesgo por clase ni evaluación por subgrupos (por ejemplo, clases minoritarias como ICMPFlood, con 1.155 flujos).
- Riesgo de sobreajuste al dataset: el clasificador lineal separa bien las clases del corpus, pero no hay evidencia de generalización a otros operadores ni a capturas con otras condiciones de tráfico.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución a los autores del dataset 5G-NIDD (Siriwardhana et al.) y a los del proyecto; no hay obligación de compartir derivados.
- No dispone de capacidades de texto, agentes ni tool calling; no debe emplearse como sustituto de un LLM.
- La falta de publicaciones revisadas por pares en este split significa que las cifras de rendimiento son reproducibles solo frente al paquete y a la pre-registración del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-telecom-5g-nidd-federated-ckks
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Dataset 5G-NIDD (registro Fairdata): https://doi.org/10.23729/e80ac9df-d9fb-47e7-8d0d-01384a415361
- Descriptor del dataset, IEEE Data Descriptions: https://doi.org/10.1109/IEEEDATA.2025.3592888
- Referencia en el tag del modelo: https://arxiv.org/abs/2212.01298
