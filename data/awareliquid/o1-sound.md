# AwareLiquid/O1-Sound

## Resumen

O1-Sound es un detector de palabras de activacion (wake-word) y clasificador de audio en tiempo real desarrollado por AwareLiquid, construido sobre una red neuronal liquida recurrente de la serie O. Su proposito es la deteccion continua de saludos ("hello", "hola", "bonjour", "你好") en audio de microfono, con un estado interno de tamano fijo que no crece con la duracion de la escucha, lo que lo hace adecuado para dispositivos alimentados por bateria.

El modelo procesa audio mediante un front-end log-mel fijo (sin pesos entrenables) seguido de un nucleo liquido con constantes de tiempo multiples (multi-timescale tau) que emite una decision binaria wake/not-wake o una clasificacion multiclase por saludo. La configuracion por defecto tiene 1.298.064 parametros (hidden=640, 2 capas), ocupa 5,19 MB en fp32 y 1,30 MB en int8, y mantiene un estado portado de 5.120 bytes por flujo.

Es relevante porque explora una arquitectura alternativa a los transformadores para keyword spotting en el borde, con exportacion ONNX verificada (diferencia maxima torch-ONNX de 3,7e-09) y resultados medidos de forma transparente. No obstante, el propio autor advierte de que el modelo no es de grado produccion y que la promesa multilingue esta limitada por la cantidad de datos por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal liquida recurrente (liquid neural network) con nucleo multi-timescale tau y front-end log-mel fijo |
| Parametros totales | 1.298.064 (configuracion por defecto hidden=640, 2 capas); rango de 483.984 a 1.852.560 segun configuracion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; estado recurrente de 5.120 bytes independiente de la longitud del flujo |
| Tipos de cuantizacion | fp32 (5,03 MB ONNX) e int8 (1,27 MB ONNX) |
| Idiomas soportados | Ingles declarado; experimentos con 10 idiomas pero solo el ingles tiene datos significativos |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento

O1-Sound emplea una red neuronal liquida recurrente: un front-end log-mel de parametros fijos alimenta un nucleo con constantes de tiempo multiples que mantiene un estado portado constante (5.120 bytes por flujo en la configuracion por defecto). Esta propiedad de recurrencia, verificada mediante pruebas, garantiza que el coste de memoria no crece con el tiempo de escucha, algo critico para deteccion siempre activa. La exportacion a ONNX produce un grafo de un solo paso (`step()`), con una entrada de trama y salida de logits mas el siguiente estado.

El entrenamiento se documento en varias ejecuciones (Runs 1 a 9) con resultados publicados de forma transparente. La Run 2 (solo ingles, 301 clips de activacion) alcanzo FRR 0,146 con FAR 0,046 en test retenido. La Run 7 (10 idiomas, MSWC completo) obtuvo precision de desarrollo 0,885, pero con FRR de 0,098 en ingles y 1,000 en el peor idioma. La Run 8 (A100, hidden=896, 40 epocas, 400 negativos) mejoro la precision balanceada de desarrollo a 0,8815, aunque ningun punto de operacion alcanzo FAR <= 1% en test. La Run 9 (audio negativo real, 3.000 clips balanceados) logro cruzar el umbral con FAR 0,97% (18/1.859) a umbral 0,9906; un reentrenamiento completo con 9.706 clips resulto en un resultado negativo por desbalance de clases (precision balanceada de desarrollo 0,7319). No se menciona el uso de RLHF ni DPO.

## Capacidades

- Deteccion binaria de palabras de activacion (wake/not-wake) en audio de microfono continuo.
- Clasificacion multiclase por saludo (experimento con una clase por saludo mas "other").
- Procesamiento en streaming con estado recurrente de tamano fijo (5.120 bytes).
- Inferencia de un solo paso por trama mediante grafo ONNX (`step()`), con equivalencia numerica verificada frente a `forward()` por lotes.
- Exportacion a ONNX en fp32 e int8.
- Soporte multilingue experimental (10 idiomas en entrenamiento), aunque solo el ingles cuenta con datos suficientes para resultados fiables.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Activacion por voz en dispositivos de borde: el modelo escucha de forma continua con un estado de 5.120 bytes constante, lo que permite integrarlo en microcontroladores o dispositivos con bateria sin crecimiento de memoria con el tiempo de escucha.
- Asistentes de voz siempre activos: como primera etapa de un pipeline de reconocimiento de voz, filtra el audio hasta detectar un saludo y solo entonces activa el modelo de transcripcion o el asistente, reduciendo el consumo energetico.
- Automatizacion del hogar por comando de voz: el detector puede disparar rutinas al reconocer "hello" u otros saludos en un dispositivo empotrado con inferencia ONNX int8 (1,27 MB).
- Investigacion en arquitecturas liquidas: el repositorio incluye checkpoints, metricas por idioma y scripts de entrenamiento que sirven como banco de pruebas reproducible para estudiar redes recurrentes de estado constante en tareas de audio.
- Deteccion de palabras clave en grabaciones o flujos de audio: el grafo ONNX de un solo paso permite procesar audio pregrabado trama a trama con latencia de ~0,5 ms por trama en CPU de escritorio.
- Prototipado de wake-word personalizado: el codigo de entrenamiento y exportacion del repositorio de GitHub permite reentrenar el nucleo con nuevas palabras o idiomas, aunque el autor advierte que el rendimiento depende de la cantidad de datos por idioma.

## Benchmarks y rendimiento

| Ejecucion | Configuracion | Metrica | Resultado |
|---|---|---|---|
| Run 2 (2026-08-01) | Solo ingles, 301 clips de activacion | FRR @ FAR 0,046 | 0,146 |
| Run 2 | Solo ingles | Precision de desarrollo | 0,919 (linea base nunca-disparar: 0,780) |
| Run 1 (2026-07-31) | 9 idiomas, 91 clips de activacion | FRR @ FAR 0,049 | 0,909 |
| Run 7 (2026-08-18) | 10 idiomas, MSWC completo | Precision de desarrollo | 0,885 (balanceada 0,849) |
| Run 7 | Ingles (41 clips) | FRR @ FAR 0,133 | 0,098 |
| Run 7 | Peor idioma (2 clips positivos) | FRR | 1,000 |
| Multiclass (2026-09) | 10 idiomas, cabeza OR | Precision balanceada de desarrollo | 0,84 |
| Multiclass | 10 idiomas | FRR @ FAR 0,046 | 0,35 |
| Run 8 (2026-09-29) | hidden=896, 40 epocas, 400 negativos | Precision de desarrollo | 0,838 (balanceada 0,8815) |
| Run 8 | Peor idioma (sv-SE) | FRR de desarrollo | 0,600 |
| Run 9 (2026-10-04) | Audio negativo real, 3.000 clips balanceados | Precision balanceada de desarrollo | 0,8913 |
| Run 9 | Peor idioma | FRR de desarrollo | 0,500 |
| Run 9 | Test retenido (167 pos / 1.859 neg) | FAR @ umbral 0,9906 | 0,97% (18/1.859) |
| Run 9 | Test retenido | FAR @ umbral 0,9994 | 0 (0/1.859), FRR 0,81 |
| Run 9 v2 (9.706 clips) | Reentrenamiento completo | Precision balanceada de desarrollo | 0,7319 (resultado negativo) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra de VRAM; el modelo es de 5,19 MB en fp32 y 1,30 MB en int8 (configuracion por defecto), por lo que cabe en cualquier dispositivo con unos pocos megabytes de memoria.
- GPU recomendadas: no se especifican; el entrenamiento de la Run 8 se realizo en una A100, pero la inferencia esta pensada para CPU y dispositivos de borde.
- Cabe en GPU de consumo: si, en cualquier GPU consumer e incluso en microcontroladores, dado el tamano de 1,30 MB en int8.
- Opciones de despliegue: ONNX Runtime (grafo de un solo paso `step()`) y PyTorch (.pt); el repositorio de GitHub incluye una demo de streaming.
- Latencia y throughput: ~0,5 ms por trama en un bucle `step()` de Python sobre CPU de escritorio; latencia y consumo energetico en hardware real no medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / estado | Licencia | Disponibilidad |
|---|---|---|---|---|
| O1-Sound | 1.298.064 (por defecto) | Estado recurrente de 5.120 bytes | MIT | Hugging Face y GitHub |
| Alternativas de keyword spotting | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos de keyword spotting en la informacion proporcionada.

## Limitaciones y advertencias

- No es de grado produccion: los wake-words desplegados operan con FRR de un solo digito a una tasa de falsa aceptacion medida por hora, no por clip, y esa cifra por hora no se ha medido.
- La promesa multilingue no esta respaldada: solo el ingles tiene datos significativos; el peor idioma presenta FRR de 1,000 en test con 2-3 clips.
- Riesgo de falsos disparos en audio fuera de dominio, por ejemplo tonos puros.
- El reentrenamiento completo con 9.706 clips (60 epocas) produjo un resultado negativo por desbalance de clases (~1:10), con precision balanceada de desarrollo de 0,7319.
- El FAR <= 1% de la Run 9 es una cifra de test retenido por clip; su equivalente por hora en campo no esta medido.
- Latencia y consumo energetico no medidos en hardware real.
- La licencia MIT permite uso comercial, pero el autor declara explicitamente que el modelo no es apto para produccion.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face, y el tamano del repo figura como 0,0 GB, lo que sugiere una publicacion reciente o incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/AwareLiquid/O1-Sound
- GitHub (codigo, entrenamiento y demo de streaming): https://github.com/AwareLiquid/O1-Sound
- Discusiones: https://github.com/AwareLiquid/O1-Sound/discussions
- Issues: https://github.com/AwareLiquid/O1-Sound/issues
- Notas de la release de investigacion: https://github.com/AwareLiquid/O1-Sound/releases/tag/research-2026-08-18
