# Haverbex/microduck-unicycle-P150

## Resumen

`Haverbex/microduck-unicycle-P150` es un paquete de conversión de la política robótica `bluepanda/microduck-unicycle` (un grafo ONNX de 400 nodos) a artefactos ejecutables en TTNN para el acelerador Tenstorrent Blackhole, en concreto el modelo P150 con disposición de 12×10 núcleos. El responsable de la conversión es el usuario de Hugging Face Haverbex y el modelo base pertenece a bluepanda. No es un modelo de lenguaje: es una política de control para un robot tipo uniciclo (microduck) que consume 36 señales de sensores, 3 de comando y 7 de memoria, y produce 15 objetivos, 7 elementos de memoria siguiente y 3 estimaciones.

Su relevancia es puramente de infraestructura de despliegue: permite ejecutar la política íntegramente en el dispositivo sin dependencias de ONNX en tiempo de ejecución, con el contrato de sensores, comandos y memoria y los pesos aprendidos sin modificar. Los artefactos están en FP32 y se han validado frente al ORT en float64 con errores máximos inferiores a 1,2e-06 rad en las salidas de控制和 8,99e-06 en la memoria, lo que equivale a una paridad numérica estricta.

El punto crítico para evaluarlo es que la verificación se ha hecho únicamente en el simulador oficial `tenstorrent/ttsim` (Blackhole, rejilla 12×10) y no en una P150 física, según indica el propio autor. Los tiempos publicados son de simulador y no deben citarse como FPS o latencia de chip real. El tamaño del repositorio es de 0,0 GB y la licencia es Apache-2.0; los idiomas no aplican porque no es un modelo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de política pequeña (originalmente ONNX, 400 nodos) convertido a grafo TTNN; no es un transformer ni un MoE |
| Parametros totales | No disponible (no se publica el recuento; el `policy.onnx` original ocupa 61.383 bytes) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No aplica; utiliza un vector de memoria recurrente `memory[7]` en cada paso |
| Tipos de cuantizacion | No disponible. Los artefactos se publican en FP32; no se documentan variantes cuantizadas |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (los activos de malla STL de Pollen Robotics son CC-BY-NC-SA-4.0 y no se incluyen en el paquete) |
| Formato de pesos | TTNN: `policy.ttnn.json` (grafo) y `policy.ttnn.npz` (constantes y matrices FP32). Se incluye además el `policy.onnx` original en `upstream/` |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado por el autor, sino una traducción del grafo ONNX de `bluepanda/microduck-unicycle` a TTNN 0.85.0. El original es una política de 400 nodos con entradas `sensors[36]`, `command[3]` y `memory[7]`, y salidas `targets[15]`, `next_memory[7]` y `estimates[3]`. El contrato de entradas y salidas se mantiene íntegro, y todos los pesos y la memoria recurrente se preservan.

La conversión aplica dos optimizaciones explícitas. Primero, el operador `Gather` se sustituye por una máscara one-hot con reducción en FP32 (multiplicación y suma elementwise) porque implementarlo como matmul en TTNN introduce precisión equivalente a BF16 en Blackhole y provoca un error de aproximadamente 0,004 rad en `targets`; con la sustitución, el error máximo baja a 1,17e-06 rad. Segundo, se fusionan 54 grupos `Add/Sub(Mul(...))` mediante `ttnn.addcmul`, reduciendo el grafo de 400 a 346 nodos (-13,5 %). Las matmuls pequeñas también se calculan como multiplicación broadcast seguida de suma FP32 para evitar el redondeo de las matmuls TTNN. Todas las operaciones se ejecutan en el dispositivo, sin fallback en host.

No se documenta información sobre el entrenamiento del modelo base: ni volumen de datos, ni composición del dataset, ni si hubo RLHF o DPO. Este paquete solo cubre conversión, optimización y verificación numérica.

## Capacidades

- Política de control robótico para un robot uniciclo (microduck): genera 15 salidas de objetivo (`targets`) a partir de sensores, comandos y memoria recurrente.
- Memoria recurrente explícita de 7 elementos, con realimentación paso a paso (`memory` -> `next_memory`).
- Estimación de estado: produce 3 salidas de estimación (`estimates`) junto con los objetivos de control.
- Ejecución íntegra en dispositivo Tenstorrent Blackhole mediante TTNN, sin dependencias de ONNX en el runtime.
- Soporte de ejecución en lote para trayectorias completas (`ttnn_batched_runtime.py`), con salida determinista (error de repetición 0,0).
- No es un modelo de texto: no genera lenguaje, no hace tool calling, no tiene capacidades de agentes ni multilingües, y no dispone de visión, audio ni razonamiento simbólico.
- Verificación de paridad numérica frente a ONNX Runtime en float64 integrada en el paquete (`verify_ttsim.py`, `verify_ttsim_full.py`).

## Casos de uso

- Despliegue de la política de control en una tarjeta Tenstorrent Blackhole: el paquete elimina la cadena de ejecución ONNX y permite que la política completa se ejecute en TTNN con todas las operaciones en el dispositivo, lo que simplifica el stack de inferencia en hardware Tenstorrent.
- Experimentación en robótica con la política microduck sin depender del runtime de ONNX: el contrato de entrada y salida está documentado en `config.json` y coincide con el original, de modo que se puede sustituir el motor de inferencia sin reentrenar ni recalcular pesos.
- Reproducción de trayectorias grabadas de MuJoCo: los scripts incluidos ejecutan los 1250 pasos de la trayectoria de demostración en modo batch (batch_size=64, 20 chunks) y comparan con el ORT en float64, lo que sirve para auditar la conversión antes de llevar la política a un robot.
- Integración en pipelines de verificación numérica continua: `verify_ttsim.py` admite selección de índices (`--indices`) y códigos de salida distintos para errores de rango de los datos (exit 2) y de paridad (exit 3), lo que permite usarlo como prueba de regresión en CI.
- Base para portar políticas pequeñas de robótica a TTNN: el convertidor `onnx_to_ttnn.py` y las correcciones de precisión documentadas (Gather con one-hot más suma FP32, `addcmul`, matmuls pequeñas por broadcast) son directamente reutilizables en otros grafos ONNX de política con estructuras similares.
- Entrenamiento y ajuste de la política en el host: al conservar el `policy.onnx` original en `upstream/` y la licencia Apache-2.0, se puede continuar trabajando con el modelo base y regenerar los artefactos TTNN con el convertidor incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paquete publica medidas de paridad numérica frente a ONNX Runtime en float64 sobre el simulador ttsim (Blackhole, rejilla 12×10), no sobre chip físico:

| Salida | Tolerancia | Máx. abs. (paridad, 13 estados) | Media abs. | RMSE (trayectoria completa) | Veredicto |
|---|---:|---:|---:|---:|---|
| `targets` (15) | 1e-04 rad | 1.166e-06 | 1.242e-07 | 2.244e-07 | PASS |
| `next_memory` (7) | 5e-05 | 8.908e-06 | 3.279e-07 | 9.971e-07 | PASS |
| `estimates` (3) | 1e-04 | 3.894e-07 | 3.977e-08 | 8.920e-08 | PASS |

- Paridad sobre 13 estados muestreados de 1250: `all_pass = True`.
- Trayectoria completa 1250/1250 pasos (batch_size=64, 20 chunks): `all_pass = True`, error de repetición determinista 0,0; máximos absolutos de 2.067e-06 (`targets`), 8.994e-06 (`next_memory`) y 5.653e-07 (`estimates`).
- Tiempos de simulador: mediana en caliente de 3,77 s/estado (con 346 nodos); en la ejecución batch, 256,8 s totales, mediana de 5,87 s por chunk y 199,8 ms/paso. El propio autor advierte de que son tiempos de ttsim y no rendimiento de chip real.
- No hay MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje porque el modelo no es de lenguaje.

## Requisitos de hardware

- Inferencia en dispositivo Tenstorrent Blackhole P150 (rejilla de 12×10 núcleos), con TTNN 0.85.0 y tt-metal. No está prevista ejecución en GPU convencional (NVIDIA, AMD) ni en CPU.
- VRAM estimada: no disponible. Los pesos se almacenan en el `.npz` como constantes FP32 y el original ONNX ocupa 61.383 bytes, pero el paquete no publica el consumo de memoria del dispositivo.
- GPU recomendadas: no aplica; el destino es un acelerador Tenstorrent Blackhole P150. No se documenta compatibilidad con A100, H100, RTX 4090 ni similares.
- Ejecución en GPU de consumo: no disponible; el formato de peso es TTNN con particularidades de precisión del dispositivo (BF16 en matmul) y no hay artefactos GGUF ni versiones para llama.cpp u Ollama.
- Opciones de despliegue: runtime TTNN incluido en el paquete (`code/ttnn_graph_runtime.py` para inferencia paso a paso y `code/ttnn_batched_runtime.py` para trayectorias en lote), más el envoltorio Docker `scripts/ttsim_run.sh` que ejecuta el simulador `tenstorrent/ttsim` en `colima-ttsim` con el paquete montado en solo lectura. También se conserva el `policy.onnx` original para ejecución con ONNX Runtime en host.
- Latencia y throughput: no disponibles en chip físico. En el simulador se observan 3,77 s por estado en caliente y unos 199,8 ms por paso en modo batch; estos valores no representan la latencia real de una P150.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto o memoria | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Haverbex/microduck-unicycle-P150 | Política robótica en TTNN para Blackhole P150 | No disponible | Memoria recurrente de 7 elementos | Paridad con ORT: máx. 8,99e-06; latencia de chip no medida | Apache-2.0 | Hugging Face, repositorio de 0,0 GB |
| bluepanda/microduck-unicycle (modelo base) | Política robótica ONNX (grafo de 400 nodos) | No disponible | Memoria recurrente de 7 elementos | Referencia float64 usada como golden | Apache-2.0 | Hugging Face, revisión `858d1ffc17d8d3f595f3dad4fb0a2bfb8ca3165f` |
| Alternativas de política robótica para TTNN | No disponible | No disponible | No disponible | No disponible | No disponible | No identificadas en la información proporcionada |

## Limitaciones y advertencias

- La verificación se ha realizado únicamente en el simulador `tenstorrent/ttsim` (Blackhole 12×10); no existe medición en una P150 física. Cualquier cifra de rendimiento del paquete es tiempo de simulador y no debe presentarse como FPS o latencia real.
- El paquete no entrena ni modifica la política: hereda todas las limitaciones del modelo base `bluepanda/microduck-unicycle`, que no se documentan en esta model card.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento general, tool calling ni multilingües; su ámbito es exclusivamente el control del robot uniciclo.
- Precisión dependiente del dispositivo: las matmuls TTNN en Blackhole redondean a nivel BF16, lo que hizo inviable implementar `Gather` como matmul (error de ~0,004 rad). Cualquier modificación del grafo debe respetar las sustituciones documentadas para no degradar la precisión.
- Restricciones de licencia: el modelo y el código son Apache-2.0, pero los activos de malla STL 3D de Pollen Robotics son CC-BY-NC-SA-4.0 y no se incluyen en el paquete; no se pueden incorporar a usos comerciales sin respetar esa licencia.
- Falta de información de entrenamiento: no se publican composición del dataset, volumen de tokens de entrenamiento ni detalles de entrenamiento o ajuste, lo que limita la evaluación de sesgos y de robustez fuera de las trayectorias verificadas.
- Aviso de no afiliación: el repositorio es una conversión independiente sin relación de patrocinio o aprobación con Tenstorrent, Pollen Robotics ni bluepanda.
- El paquete depende de versiones concretas del stack (TTNN 0.85.0, tt-metal, simulador `tenstorrent/ttsim`); no se documenta compatibilidad con otras versiones.
- Popularidad y uso prácticamente nulos en el momento de la ficha (0 descargas, 0 likes, creado y actualizado el mismo día), lo que reduce la evidencia externa de funcionamiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Haverbex/microduck-unicycle-P150
- Modelo base en Hugging Face: https://huggingface.co/bluepanda/microduck-unicycle
- Revisión del modelo base citada por el autor: `858d1ffc17d8d3f595f3dad4fb0a2bfb8ca3165f`
- Artefactos internos del repositorio: `model/policy.ttnn.json`, `model/policy.ttnn.npz`, `config.json`
- Código incluido: `code/ttnn_graph_runtime.py`, `code/ttnn_batched_runtime.py`, `code/onnx_to_ttnn.py`, `code/verify_ttsim.py`, `code/verify_ttsim_full.py`, `scripts/ttsim_run.sh`
- Receipts de verificación: `verification/ttsim_parity.json`, `verification/ttsim_full_trajectory.json`
- Licencias referenciadas en el repositorio: `LICENSE`, `upstream/LICENSE` (Apache-2.0) y `LICENSE-MODELS.md` (CC-BY-NC-SA-4.0, Pollen Robotics)
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
