# elichen77/atari-superhuman-tfjs

## Resumen

Atari-superhuman-tfjs es un conjunto de pesos exportados a TensorFlow.js que implementan un agente de aprendizaje por refuerzo capaz de superar el rendimiento humano en cuatro juegos de Atari 2600: Kung-Fu Master, Space Invaders, Q*bert y Ms. Pac-Man. Lo desarrolla elichen77 como artefacto complementario del proyecto "Beyond Two Hours of Atari", una línea de investigación centrada en demostrar que es posible alcanzar puntuaciones superhumanas con un presupuesto de entrenamiento muy inferior al del benchmark Atari 100k original.

El modelo combina una red convolucional de tipo Impala-CNN con una cabeza distribuional C51 de 51 átomos sobre retorno bruto, y se distribuye en formato TensorFlow.js con cuantización de 8 y 16 bits. El paquete pesa aproximadamente 0,2 GB y está pensado para ejecutarse directamente en el navegador, lo que lo convierte en una pieza poco habitual: no es un modelo de lenguaje, sino un agente de control entrenado para jugar en tiempo real con semántica exacta del entorno Atari implementado en JavaScript.

Su relevancia ahora es doble: por un lado, valida que los agentes de RL pueden desplegarse en el navegador sin infraestructura de servidor; por otro, publica puntuaciones medidas sobre 100 partidas con intervalos de confianza del 95 %, un nivel de rigor poco frecuente en releases de pesos de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Impala-CNN + cabeza distribuional C51 (51 atomos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (agente de RL sobre observaciones de juego) |
| Tipos de cuantizacion | 8 bits y 16 bits (TensorFlow.js) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | TensorFlow.js (weights exportados) |

## Arquitectura y entrenamiento

La red sigue el esquema Impala-CNN, una arquitectura convolucional con conexiones residuales diseñada originalmente para entrenamiento distribuido y que aquí procesa fotogramas preprocesados del entorno Atari. Sobre las características extraídas se aplica una cabeza C51 de 51 átomos que modela la distribución del retorno bruto en lugar de la media, lo que estabiliza el aprendizaje en juegos con recompensas dispersas o muy variables.

El entrenamiento se realizó con presupuestos de "practice moves" que oscilan entre 6,0 y 10,3 millones según el juego, muy por debajo de los 200 millones de fotogramas del benchmark Atari 100k estándar. La evaluación se hizo bajo semántica exacta del entorno en navegador: 4 no-ops iniciales, fase 0 mod 4, corte por pérdida de vida a mitad de frameskip, redimensionado bit-exacto de preprocess.js, epsilon de 0,001 y tope de 27.000 movimientos. No se documentan en la información disponible detalles sobre composición del dataset, uso de RLHF/DPO ni innovaciones adicionales más allá de la propia exportación a TensorFlow.js.

## Capacidades

- Control de agente en cuatro juegos de Atari 2600: Kung-Fu Master, Space Invaders, Q*bert y Ms. Pac-Man.
- Inferencia en navegador mediante TensorFlow.js, sin backend de servidor.
- Política distribuional C51 con 51 átomos sobre retorno bruto.
- Ejecución determinista bajo semántica de juego en JavaScript (atari/game.js).
- Cuantización a 8 y 16 bits para reducir huella de memoria en cliente.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Demos interactivas en navegador: el agente puede cargarse como pesos TensorFlow.js y ejecutarse en el cliente para mostrar partidas en vivo de los cuatro juegos sin coste de servidor.
- Benchmarking de entornos Atari en JavaScript: sirve como referencia de puntuación para validar implementaciones de atari/game.js y preprocess.js contra resultados publicados.
- Investigación en RL ligero: permite reproducir y comparar políticas C51 sin necesidad de infraestructura de entrenamiento, útil para estudiar sensibilidad a cuantización.
- Educación en aprendizaje por refuerzo: el paquete es lo bastante pequeño (0,2 GB) para distribuirse en cursos y talleres donde los alumnos ejecutan el agente localmente.
- Pruebas de regresión de motores de emulación: las puntuaciones medidas con semántica exacta permiten detectar desviaciones en cambios de implementación del entorno.
- Prototipado de interfaces de visualización de agentes: al correr en navegador, facilita integrar el agente en dashboards o herramientas de análisis de políticas.
- Validación de pipelines de cuantización: comparar el rendimiento de los pesos de 8 y 16 bits frente a la política original en cada juego.

## Benchmarks y rendimiento

Puntuaciones medidas sobre 100 partidas con intervalo de confianza del 95 %, bajo semántica exacta de navegador:

| Juego | Humano | BBF 100k | Agente superhumano (100 partidas ± 95 % CI) | Limite inferior 95 % CI | Practice moves |
|---|---:|---:|---:|---:|---:|
| Kung-Fu Master | 22.736 | 14.770 | 44.152 ± 2.362 | 41.790 | 6,0 M |
| Space Invaders | 1.669 | 842 | 2.568 ± 126 | 2.441 | 10,0 M |
| Q*bert | 13.455 | 4.711 | 16.817 ± 372 | 16.446 | 8,6 M |
| Ms. Pac-Man | 6.952 | 2.000 | 7.405 ± 230 | 7.176 | 10,3 M |

En los cuatro juegos el agente supera tanto la referencia humana como el baseline BBF 100k, con márgenes que van desde el 6,5 % en Ms. Pac-Man hasta el 94 % en Kung-Fu Master sobre la puntuación humana.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el paquete completo ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo con al menos 1 GB libre.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGL/WebGPU; en servidor, GTX 1650 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas actuales e incluso en iGPU.
- Opciones de despliegue: TensorFlow.js en navegador (WebGL o WebGPU), tfjs-node para ejecución en Node.js; no se distribuyen pesos en GGUF ni safetensors, por lo que vLLM, llama.cpp, Ollama y TGI no aplican.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Juegos | Puntuación Kung-Fu Master | Puntuación Q*bert | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Atari-superhuman-tfjs | Impala-CNN + C51, TF.js | 4 | 44.152 | 16.817 | no disponible | Hugging Face |
| BBF 100k | Agente RL (baseline) | 57 (Atari 100k) | 14.770 | 4.711 | no disponible | Referencia académica |
| Humano | Referencia | 57 | 22.736 | 13.455 | no aplica | Benchmark estándar |

La comparación con otros agentes publicados en formato TensorFlow.js no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre cuatro juegos; no generaliza a otros títulos de Atari ni a entornos distintos.
- No es un modelo de lenguaje: no genera texto, no razona simbólicamente ni soporta instrucciones en lenguaje natural.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en productos.
- Las puntuaciones publicadas dependen de la semántica exacta del entorno en navegador; cambios en preprocess.js o en la gestión de frameskip pueden alterar los resultados.
- La cuantización a 8 bits puede degradar la política en juegos sensibles a acciones de precisión; no se documenta el delta de rendimiento frente a 16 bits.
- No se detallan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a un agente de control.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/elichen77/atari-superhuman-tfjs
- Proyecto "Beyond Two Hours of Atari": https://elichen.github.io/atari/
