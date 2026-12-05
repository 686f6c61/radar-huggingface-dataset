# maxgfr/s6-ear3-nano

## Resumen

s6-ear3-nano es un clasificador de audio de tipo "end-of-turn" (detección del final de turno en conversaciones de voz) desarrollado por maxgfr, un autor independiente que publica bajo el paraguas del proyecto skycmd. Se trata de un modelo de decisión "system-one" de arquitectura ternaria, extremadamente pequeño (390.338 parámetros reales según safetensors) y distribuido en formato GGUF, pensado para integrarse en agentes de voz de baja latencia. Es la tercera iteración de la familia s6-ear, derivada de s6-ear2-nano, y su función es decidir si el hablante ha terminado su turno o si va a continuar, a partir de fragmentos de audio de una conversación.

La relevancia de este modelo no reside en su rendimiento, sino en su condición de resultado negativo publicado de forma deliberada. Según la model card, s6-ear3-nano falló su puerta de validación preregistrada (gate E1, E2 y E3) y el autor lo publica "como resultado, no para uso". En la benchmark eot-bench de LiveKit, su AUC es de 0,7197 frente al 0,7448 de su predecesor v2, una caída de 0,0252 con intervalo de confianza del 95 % de [−0,0336, −0,0167], cuando la puerta exigía una mejora de al menos +0,02 con cota inferior positiva. Smart Turn v3.2 alcanza 0,7873 en la misma prueba.

El modelo conserva la arquitectura, el front-end, la escala y las claves GGUF de v2, y solo cambia el entrenamiento: se reentrenó desde los pesos de v2 sobre conversaciones reales de dos hablantes (otoSpeech, unas 280 h) y sobre los silencios que un agente de voz consulta realmente. El resultado es un fichero de 631.936 bytes que decide en 2,39 ms en WASM, útil como pieza de investigación y como referencia metodológica, pero no recomendado para producción. El autor indica explícitamente que el fichero a usar sigue siendo s6-ear2-nano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión "system-one" ternario, grafo heredado de s6-ear2-nano; front-end de audio propio (crates/sky-infer/src/audio.rs) |
| Parametros totales | 390.338 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación por ventana de audio, no generativo) |
| Tipos de cuantizacion | Ternaria (pesos ternarios); distribución en GGUF |
| Idiomas soportados | Inglés (en) y francés (fr) declarados; evaluación multilingüe en 14 idiomas vía eot-bench |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (631.936 bytes) |
| Pipeline | audio-classification |
| Modelo base | maxgfr/s6-ear2-nano |
| Tamaño del repositorio | 0,0 GB |
| Descargas | 133 |
| Likes | 0 |
| Creado | 2026-11-19 |
| Actualizado | 2026-11-20 |

## Arquitectura y entrenamiento

s6-ear3-nano mantiene sin cambios el grafo, el front-end de audio, la escala y las claves GGUF de s6-ear2-nano. Se trata de un modelo de decisión ternario (pesos de tres valores) de muy baja huella, diseñado para clasificar un fragmento de audio como "fin de turno" o "continuación" en el contexto de un agente de voz. El modelo se implementa íntegramente en Rust dentro del crate `sky_infer::turn` del repositorio skycmd, con el front-end de audio en `crates/sky-infer/src/audio.rs`, y puede ejecutarse en WASM.

El cambio respecto a v2 está exclusivamente en el entrenamiento. Se partió de los pesos EMA de v2 y se entrenó durante 120 minutos de trabajo efectivo en un Apple M5, con un 50 % de filas de conversaciones reales y un 50 % de clips de Smart Turn, manteniendo los objetivos de destilación de v2 sobre los clips. Los datos de conversación provienen de otoSpeech (aproximadamente 280 h de inglés espontáneo, CC BY 4.0, con acceso restringido), con un hablante por canal. El VAD de energía y la política desplegados se replican sobre un canal y cada pausa que la política consultaría se convierte en un registro etiquetado desde el otro canal: "fin de turno" cuando el otro hablante toma la palabra en menos de 4 s (con un tramo de al menos 1 s que no sea un backchannel), y "hold" cuando el mismo hablante retoma primero. Se descartan backchannels, solapamientos, pausas sin seguimiento en 4 s y registros próximos a segmentos redactados. Las etiquetas son duras y provienen de esa regla, nunca de un modelo generativo. Además, los clips de entrenamiento de Smart Turn se extienden con 2,44 s de sus propios frames más silenciosos, cortados en un silencio sorteado.

Antes del entrenamiento se verificaron tres controles: las etiquetas se contrastaron con Silero VAD v6.2.3 (coincidencia del 0,9509 [0,9488, 0,9530] sobre 40.872 registros, con una caída del 0,1016 de los 45.494 registros, umbral ≤ 0,30); se comprobó que no hubiera fuga del otro hablante (el silencio posterior predice la etiqueta con AUC máxima de 0,4396 sobre 120.000 registros de entrenamiento, umbral 0,60); y se reprodujo el arnés de evaluación (v2 con 0,8993 en el test de Smart Turn, v2 con 0,7299 y Smart Turn con 0,7838 en eot-bench al inicio de cada pausa, 17.934 cortes). El diseño de v3 se hizo después de la lectura de eot-bench de v2, sin abrir ningún fichero de eot-bench para el diseño, y se ejecutó un único entrenamiento con una única semilla.

## Capacidades

- Clasificación binaria de audio para detección de fin de turno (end-of-turn) en conversaciones de voz.
- Decisión sobre pausas: distingue entre "fin de turno" (el otro hablante toma la palabra) y "hold" (el mismo hablante continúa).
- Operación sobre ventanas de audio cortas, consultadas a 0,2 s dentro de una pausa y cada 0,2 s hasta 2,4 s.
- Ejecución en WASM con latencia de 2,39 ms por decisión.
- Integración en agentes de voz y pipelines de voz en tiempo real mediante el motor en Rust del proyecto skycmd.
- Soporte declarado de inglés y francés; evaluación multilingüe sobre 14 idiomas.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación sobre detección de fin de turno: sirve como referencia reproducible de un resultado negativo con puerta preregistrada, útil para estudiar la transferencia de señal entre conversaciones humano-humano y habla dirigida a un agente.
- Comparación metodológica de etiquetado: el esquema de etiquetas duras derivadas de reglas (y su contraste con Silero VAD) puede reutilizarse como plantilla para construir datasets de turn-taking.
- Evaluación de agentes de voz en laboratorio: permite medir el impacto de un detector de fin de turno débil en la latencia percibida de un agente conversacional.
- Reproducción de benchmarks: el fichero y los scripts (`scripts/train-turn3.sh`) permiten verificar las cifras publicadas en eot-bench y en el test de Smart Turn.
- Docencia y divulgación: ejemplo compacto (631.936 bytes) de modelo ternario en GGUF ejecutable en WASM, adecuado para explicar cuantización ternaria y despliegue en el navegador.
- Pruebas de integración en pipelines de voz: al ser un drop-in con las mismas claves GGUF que v2, permite sustituir el fichero en un sistema existente para comparar comportamiento sin cambiar el código.
- No se recomienda su uso en producción como detector de fin de turno; para ese fin el autor remite a s6-ear2-nano o al fichero de 8,7 MB de Smart Turn.

## Benchmarks y rendimiento

| Benchmark | Metrica | s6-ear3-nano | s6-ear2-nano (v2) | Smart Turn v3.2 | Puerta |
|---|---|---|---|---|---|
| eot-bench (LiveKit, 14 idiomas, 16.230 cortes de 7.342 turnos, lectura a 0,2 s de pausa) | AUC | 0,7197 | 0,7448 | 0,7873 | E1: ≥ +0,02 con cota inferior > 0 (falla: −0,0252 [−0,0336, −0,0167]) |
| eot-bench, recall con corte falso de 0,10 | Recall | −0,0563 respecto a v2 | Referencia | No disponible | E2: falla (−0,0563 [−0,0832, −0,0315]) |
| eot-bench, fuera de inglés | AUC | −0,0209 respecto a v2 | Referencia | No disponible | E3: cota inferior > −0,02 (falla: −0,0209 [−0,0308, −0,0111]) |
| Smart Turn test (31.527 clips) | AUC | 0,8978 | 0,8993 | No disponible | A1: umbral 0,8893 (pasa) |
| Corpus propio, conversaciones humano-humano retenidas | AUC | 0,6878 | 0,6031 | No disponible | Reportado, no sujeto a puerta |
| WASM, latencia por decisión | ms | 2,39 | No disponible | No disponible | G3: drop-in (pasa) |

El autor concluye que la señal humano-humano aprendida no transfiere al habla dirigida a un agente, según la lectura fijada en el preregistro antes de la ejecución.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (631.936 bytes en GGUF); el modelo cabe holgadamente en cualquier GPU, CPU o dispositivo embebido.
- GPU recomendadas: no requiere GPU; se ejecuta en CPU y en WASM. Cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo e incluso en navegador vía WASM.
- Opciones de despliegue: motor propio en Rust del proyecto skycmd (`sky_infer::turn`), compilación a WASM, y formatos GGUF compatibles con el ecosistema llama.cpp para carga de pesos (el modelo no es generativo, por lo que no aplica inferencia de texto).
- Latencia: 2,39 ms por decisión en WASM según la model card. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | eot-bench (AUC) | Smart Turn test (AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| s6-ear3-nano | 390.338 | No aplica | 0,7197 | 0,8978 | Apache 2.0 | Hugging Face (GGUF, 631.936 bytes) |
| s6-ear2-nano | No disponible | No aplica | 0,7448 | 0,8993 | Apache 2.0 | Hugging Face (recomendado por el autor) |
| Smart Turn v3.2 | No disponible (fichero de 8,7 MB) | No aplica | 0,7873 | No disponible | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- Resultado negativo publicado: falla las puertas E1, E2 y E3 de su preregistro; el autor indica explícitamente que no es para uso y que el fichero a tomar es s6-ear2-nano.
- Rendimiento inferior a v2 en eot-bench (−0,0252 de AUC) y en recall con corte falso de 0,10 (−0,0563).
- Peor comportamiento fuera del inglés (−0,0209 de AUC respecto a v2).
- La señal aprendida en conversaciones humano-humano no transfiere al habla dirigida a un agente, según la lectura preregistrada.
- Entrenamiento con una sola semilla y una sola ejecución, lo que limita la generalización de las conclusiones.
- El diseño se hizo después de la lectura de eot-bench de v2, aunque sin abrir ficheros de eot-bench para el diseño; el autor lo declara como posible fuente de sesgo.
- Idiomas declarados limitados a inglés y francés, aunque la evaluación cubre 14 idiomas.
- No es un modelo generativo: no sirve para texto, código, matemáticas ni razonamiento.
- Licencia Apache 2.0, que permite uso comercial, pero el autor desaconseja su uso en producción por los resultados.
- Riesgo de alucinación no aplica (clasificador); el riesgo principal es la clasificación errónea de turnos y la consiguiente latencia o interrupciones en agentes de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s6-ear3-nano
- Modelo base s6-ear2-nano: https://huggingface.co/maxgfr/s6-ear2-nano
- Repositorio de código: https://github.com/maxgfr/skycmd
- Benchmarks (BENCH.md, sección s6-ear3-nano): https://github.com/maxgfr/skycmd/blob/main/BENCH.md#s6-ear3-nano-s6-ear-v3-an-end-of-turn-detector-trained-on-real-conversations-pre-registered-gate-failed
- Puerta de validación (GATE.md): https://github.com/maxgfr/skycmd/blob/main/runs/s6-ear3-nano/GATE.md
- Preregistro (docs/s6-ear3-prereg.md): https://github.com/maxgfr/skycmd/blob/main/docs/s6-ear3-prereg.md
- Script de entrenamiento: https://github.com/maxgfr/skycmd/blob/main/scripts/train-turn3.sh
- Demo (Space): https://huggingface.co/spaces/maxgfr/s6-ear3-nano
- Página Listen del sitio: https://maxgfr.github.io/skycmd/ear/
- Dataset eot-bench: https://huggingface.co/datasets/livekit/eot-bench-data
- Dataset otoSpeech: https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-280h
- Dataset Smart Turn: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
