# maxgfr/s6-ear-nano

## Resumen

s6-ear-nano es un modelo de decisión ternario de 899 KB desarrollado por maxgfr dentro del proyecto skycmd, una implementación en Rust de un motor de inferencia para modelos de decisión ligeros. El modelo recibe como estado los últimos 10,24 segundos de audio a 16 kHz representados como tramas log-mel de 80 ms, y responde a preguntas tipadas sobre lo que ha escuchado, como si el hablante ha terminado su turno o qué palabra se ha pronunciado, mediante un único forward pass por pregunta.

El modelo se concibió como el componente de "Sistema 1" de un agente de voz: un clasificador rápido y ligero que resolviera decisiones auditivas simples antes de recurrir a un modelo mayor. Sin embargo, el autor lo publica explícitamente como un resultado negativo: falló tres de sus cuatro gates preregistrados. En la tarea de detección de fin de turno obtuvo 0,5681 frente al umbral de 0,9263 marcado por Smart Turn v3.2 sobre los mismos clips, y su modelo de control sin preentrenamiento Mimi rindió mejor en los cuatro conjuntos de evaluación.

La relevancia del modelo es, por tanto, metodológica más que práctica: documenta un fallo de transferencia de preentrenamiento con preregistro, control experimental y publicación íntegra de resultados. El autor recomienda no usarlo en producción y remite a su sucesor s6-ear2-nano, que sí superó su propio gate.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafo s6-nano con estado de audio (tag GGUF `skycmd-s2`, `state_kind = "audio"`); d 144, 2 cabezas, 2 bloques con pesos compartidos repetidos dos veces, salida temprana tras cada uno de los 4 passes, pesos ternarios |
| Parámetros totales | 1.532.449 (según model card); 655.377 según safetensors del repo |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 10,24 s de audio a 16 kHz, en tramas log-mel de 80 ms |
| Tipos de cuantización | Ternaria (pesos ternarios, formato GGUF) |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea el grafo s6-nano adaptado para audio: una red de decisión con dimensión 144, 2 cabezas de atención, 2 bloques con pesos compartidos que se recorren dos veces (4 passes en total) y una salida temprana tras cada pass. Los pesos son ternarios. El front-end procesa audio mono a 16 kHz con ventana Hann de 25 ms, hop de 10 ms, 40 bandas log-mel y apilado de 8 hops en tramas de 80 ms. El modelo incorpora umbrales de salida almacenados en el fichero (choice 0,5, score 0,9, noul 0,68) que permiten detener la inferencia antes del último pass; en los gates evaluados se leyó a profundidad completa.

El entrenamiento incluyó un preentrenamiento sobre la tarea Mimi, que alcanzó una precisión de codebook-0 de 0,2196 sobre frames de validación enmascarados frente a un umbral técnico de 0,00488. El dataset utilizado es skycmd-ear. El hallazgo central del experimento es que ese preentrenamiento no transfirió: el modelo de control, entrenado de la misma forma pero desde pesos aleatorios, superó a s6-ear-nano en los cuatro conjuntos de evaluación. No se documentan en la información disponible detalles sobre RLHF, DPO ni composición exacta del dataset de entrenamiento.

## Capacidades

- Clasificación de audio orientada a decisión: responde preguntas tipadas sobre el audio escuchado, una por forward pass.
- Detección de fin de turno en conversación (end of turn), aunque con rendimiento insuficiente (0,5681).
- Keyword spotting sobre 12 clases de Speech Commands (0,8885).
- Keywords zero-shot en inglés (0,2100) y francés (0,1330), con 10 opciones y azar en 0,10.
- Salida temprana configurable mediante umbrales almacenados en el GGUF.
- Compilación a WASM para ejecución en navegador sin salida de audio del cliente.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión ni matemáticas: es un clasificador de decisión, no un modelo generativo.

## Casos de uso

- Investigación sobre transferencia de preentrenamiento: el modelo sirve como caso documentado de preentrenamiento que se aprende pero no transfiere a las tareas objetivo, con control experimental y preregistro, útil para estudiar qué preentrenamientos aportan señal a clasificadores de audio pequeños.
- Reproducción de resultados negativos: el fichero se publica byte a byte tal como se evaluó, de modo que otros equipos pueden verificar los gates fallidos y comparar con su propio control.
- Referencia de arquitectura de decisión ternaria: sirve para estudiar el grafo s6-nano con estado de audio, salidas tempranas y pesos ternarios en un modelo de menos de 1 MB.
- Evaluación de motores de inferencia Rust/WASM: con latencias medidas de 3.435 µs nativos y 6.696 µs en WASM por decisión, es un banco de pruebas para comparar motores ligeros en navegador.
- Docencia sobre metodología experimental: el preregistro, los gates y la publicación del fallo lo convierten en material para enseñar diseño de experimentos y control de variables en machine learning.
- No debe usarse para detección de fin de turno en agentes de voz en producción ni para keyword spotting crítico, dado que no alcanza sus umbrales y su propio control lo supera.

## Benchmarks y rendimiento

Test split, pesos ternarios, profundidad completa (`runs/s6-ear-nano/eval/gate.json`):

| Gate | n | s6-ear-nano | Control (sin preentrenamiento Mimi) | Umbral | Veredicto |
|---|---:|---:|---:|---:|---|
| Fin de turno (`ear:turn_end`) | 31.527 | 0,5681 | 0,7647 | 0,9263 (Smart Turn v3.2, mismos clips) | falla |
| Keywords, 12 clases (`ear:keyword`) | 4.890 | 0,8885 | 0,9217 | 0,90 | falla |
| Keywords zero-shot, inglés | 1.000 | 0,2100 | 0,3020 | 0,20 (2× azar) | pasa |
| Keywords zero-shot, francés | 1.000 | 0,1330 | 0,1520 | 0,20 (2× azar) | falla |

- Calibración: ECE sobre todas las fuentes de test de 0,0081 a profundidad completa.
- Umbrales conformales (fichero separado, no publicado): el modelo usa 3,42 de sus 4 passes de media, con salida temprana en el 21,1 % de las preguntas, con los mismos veredictos.
- No calculado en la ejecución: precisión y recall de las respuestas de fin de turno (Smart Turn v3.2: precisión 0,783, recall 0,971).
- Latencia: 3.435 µs por decisión en nativo (mediana sobre todas las fuentes de test) y 6.696 µs en WASM (mediana sobre 20 clips de test).

## Requisitos de hardware

- VRAM estimada: despreciable; el modelo pesa 899 KB en formato ternario GGUF y no requiere GPU para inferencia.
- GPU recomendadas: no necesarias; el modelo está pensado para CPU y para ejecución en navegador vía WASM.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; también en entornos embebidos y en el navegador.
- Opciones de despliegue: motor propio skycmd (100 % Rust), build WASM para navegador, y el Space de demostración en Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia: 3.435 µs por decisión en nativo y 6.696 µs en WASM; throughput no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Rendimiento (fin de turno) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| s6-ear-nano | 1.532.449 | Decisión de audio ternaria | 0,5681 | Apache 2.0 | Hugging Face (GGUF) |
| Smart Turn v3.2 | ~8M (5,2× más) | Detección de fin de turno | 0,9263 | no disponible | no disponible |
| s6-ear2-nano | no disponible | Detección de fin de turno | 0,8993 sobre los mismos 31.527 clips | no disponible | Hugging Face |
| Control sin preentrenamiento Mimi | no disponible | Decisión de audio | 0,7647 (fin de turno) | no publicada | no disponible |

## Limitaciones y advertencias

- Modelo publicado como resultado negativo: el autor indica explícitamente que no es apto para uso y que falló tres de sus cuatro gates preregistrados.
- Detección de fin de turno muy por debajo del umbral (0,5681 frente a 0,9263 de Smart Turn v3.2): no debe usarse para decidir cuándo ha terminado de hablar un interlocutor.
- Keyword spotting por debajo del umbral (0,8885 frente a 0,90) y por debajo de su propio control (0,9217).
- Keywords zero-shot en francés falla (0,1330 frente a 0,20), lo que limita su uso multilingüe.
- El preentrenamiento Mimi no aportó nada a las decisiones: el control desde pesos aleatorios fue mejor en los cuatro conjuntos.
- No se calcularon precisión y recall de fin de turno, métricas que el preregistro exigía.
- Los umbrales de salida temprana almacenados en el fichero pueden alterar el comportamiento; para reproducir los gates hay que pasar un umbral de 1 en tiempo de ejecución (`setExitThreshold(1)`).
- Discrepancia en el número de parámetros entre la model card (1.532.449) y los safetensors del repo (655.377); conviene verificar cuál corresponde al artefacto evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja el uso del modelo por su rendimiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con confianza mal calibrada fuera de las condiciones evaluadas.
- Idiomas limitados a inglés y francés, con rendimiento zero-shot pobre en francés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s6-ear-nano
- Demo (Space): https://huggingface.co/spaces/maxgfr/s6-ear-nano
- Código (Rust): https://github.com/maxgfr/skycmd
- Tutorial, capítulo 26: https://maxgfr.github.io/skycmd/tutorial/26-s6-ear
- Página de resultados: https://maxgfr.github.io/skycmd/results/#s6-ear-nano-failed
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Preregistro: https://github.com/maxgfr/skycmd/blob/main/docs/s6-ear-prereg.md
- Benchmarks: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#s6-ear-nano-first-run-gates-failed
- Informe de la gran ejecución: https://github.com/maxgfr/skycmd/blob/main/docs/big-run-report.md
- Dataset: https://huggingface.co/datasets/maxgfr/skycmd-ear
- Space con todos los demos: https://huggingface.co/spaces/maxgfr/skycmd
- Modelo sucesor: https://huggingface.co/maxgfr/s6-ear2-nano
