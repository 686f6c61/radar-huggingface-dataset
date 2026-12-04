# leepanic/pi05_libero_sigmmd8_sendlam_s43

## Resumen

pi05_libero_sigmmd8_sendlam_s43 es un conjunto de checkpoints agregados de un experimento de aprendizaje federado sobre el modelo de robotica pi0.5 (openpi, implementacion JAX), entrenado para las tareas del benchmark LIBERO. Lo publica el usuario leepanic como material reproducible de un estudio comparativo: se trata del brazo "sender lambda" (variante B) del metodo propuesto en un articulo, con semilla 43 y 8 clientes federados. No es un modelo de lenguaje general, sino un modelo vision-lenguaje-accion (VLA) especializado en control de manipuladores roboticos.

El entrenamiento parte de pi05_base y aplica un ajuste fino completo durante 100 rondas federadas de 250 pasos cada una, con lote de 32 muestras propias mas 16 ventanas de un banco compartido, y gradiente del banco aplicado unicamente al experto de accion. El coeficiente de la perdida del banco de cada fragmento liberado corresponde al lambda del cliente que lo libero (media 0,691). El repositorio ocupa 134,1 GB e incluye los checkpoints del servidor cada 10 rondas (rondas 10 a 100), estadisticas por cliente y ronda, y evaluaciones de las 8 tareas de LIBERO.

Su relevancia es acotada pero clara para investigacion en robotica y aprendizaje federado: permite reproducir y auditar una variante concreta de cotrain federado sobre LIBERO sin reentrenar, y comparar el efecto del esquema de pesos por emisor frente al brazo original del articulo. La licencia MIT facilita su reutilizacion, aunque el modelo solo tiene sentido dentro del ecosistema openpi/decent-vla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-lenguaje-accion pi0.5 (openpi, backend JAX); transformer con experto de accion diferenciado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante, formato .pt) |
| Idiomas soportados | no disponible (modelo de robotica; instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (.pt) con los tensores entrenables; estadisticas en JSONL |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi, un VLA que combina un backbone vision-lenguaje con un experto de accion, implementado en JAX. El ajuste fino es completo desde pi05_base, no un adaptador. El regimen es federado: 8 clientes, 100 rondas de 250 pasos, lote de 32 muestras propias mas 16 ventanas del banco compartido por cliente y paso. El gradiente del banco se aplica solo al experto de accion, lo que limita la interferencia entre clientes en el resto de la red.

La innovacion del brazo "sender lambda" consiste en ponderar la perdida del banco compartido con el coeficiente lambda del cliente que aporto cada fragmento (configuracion `fl.accord.cotrain.weight: 1.0` mas `sender_weights`, media 0,691), en lugar de un peso uniforme como en el brazo "Ours" del articulo. Los checkpoints publicados son los agregados del servidor tras cada ronda multiple de 10 (rondas 10 a 100, 10 ficheros), de modo que solo se conservan los tensores entrenables y deben cargarse con decent-vla usando el `config.json` de la ejecucion. El conjunto se completa con estadisticas por cliente y ronda del banco y evaluaciones de las 8 tareas de LIBERO con 50 episodios por tarea, semilla 42 y replan 5.

## Capacidades

- Control roboticode manipulacion: genera acciones para las 8 tareas de manipulacion del benchmark LIBERO a partir de observaciones visuales e instrucciones en lenguaje natural.
- Seguimiento de instrucciones: condiciona la politica de accion a la descripcion textual de la tarea.
- Ejecucion con replanificacion: el protocolo de evaluacion usa replan 5, es decir, recalcula la secuencia de acciones cada 5 pasos.
- Aprendizaje federado reproducible: los checkpoints agregados permiten evaluar el efecto de la agregacion por rondas sin reentrenar.
- Cotrain con banco compartido: el modelo incorpora en su entrenamiento fragmentos de datos de otros clientes ponderados por emisor.
- No soporta tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento extendido; es un modelo de politica robotica, no un asistente conversacional.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar los checkpoints con decent-vla y evaluar las 8 tareas de LIBERO con el protocolo documentado (50 episodios, semilla 42, replan 5) para verificar las cifras del brazo sender lambda frente al brazo original.
- Estudio del esquema de pesos por emisor: comparar los checkpoints de este repositorio con los del brazo "Ours" del articulo para aislar el efecto de ponderar la perdida del banco por el lambda del cliente emisor.
- Analisis de convergencia federada: usar los 10 checkpoints (rondas 10 a 100) para trazar curvas de rendimiento por ronda y detectar saturacion o degradacion en la agregacion.
- Auditoria de privacidad y contribucion: las estadisticas `accord_cotrain_c*.jsonl` permiten analizar que clientes aportan mas al banco compartido y como se distribuyen los pesos lambda (media 0,691) entre ellos.
- Punto de partida para ajuste fino en un robot propio: al ser un ajuste completo desde pi05_base con licencia MIT, puede servir como inicializacion para politicas de manipulacion en entornos distintos de LIBERO.
- Docencia y divulgacion: ejemplo tangible de pipeline federado completo (entrenamiento, agregacion, evaluacion) sobre un modelo VLA, util en cursos de aprendizaje federado o robotica.
- Base para experimentos de destilacion o cuantizacion: los tensores entrenables permiten estudiar la compresion de un VLA ajustado federativamente sin repetir las 100 rondas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye directorios de evaluacion (`eval_r50/`, `eval_r100/`) con 8 tareas de LIBERO por 50 episodios, semilla 42 y replan 5, pero las cifras concretas no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 134,1 GB, aunque cada checkpoint individual es un subconjunto de tensores entrenables y puede ser menor.
- GPU recomendadas: no disponible en la informacion; por el ecosistema openpi/JAX se espera soporte en GPUs de datacenter (A100, H100) y posiblemente en consumer de gama alta, pero no se confirma.
- Compatibilidad con GPU consumer: no confirmada.
- Opciones de despliegue: decent-vla con backend openpi (JAX) y el `config.json` de la ejecucion; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VLA de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_libero_sigmmd8_sendlam_s43 (este) | no disponible | no disponible | VLA para LIBERO, federado | MIT | Hugging Face, 21 descargas |
| Brazo "Ours" del articulo (openpi_pi05_libero_fl_sigmmd8_accord_cotrain_w1_expert_local) | no disponible | no disponible | VLA para LIBERO, federado con peso uniforme | no disponible | referenciado en el articulo, no enlazado |
| pi05_base (openpi) | no disponible | no disponible | VLA base preentrenado | no disponible | ecosistema openpi |
| Otros VLA (p. ej. OpenVLA, RT-2) | no disponible | no disponible | manipulacion general | no disponible | no comparados en la informacion |

La comparacion cuantitativa con alternativas no esta disponible: la model card no incluye cifras de rendimiento ni especificaciones de parametros de los modelos de referencia.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo se ha ajustado para las 8 tareas de LIBERO; no se espera transferencia directa a otros entornos o robots sin nuevo ajuste.
- Sin datos de rendimiento publicados: la model card no ofrece cifras de exito por tarea, por lo que no puede evaluarse su calidad sin ejecutar la evaluacion.
- Idiomas no especificados: se desconoce en que idioma se dieron las instrucciones de entrenamiento; el uso multilingue no esta garantizado.
- Sesgos: no documentados; al entrenarse con datos de simulacion de LIBERO, hereda las limitaciones de ese benchmark (escenas y objetos acotados).
- Riesgo de alucinacion de acciones: como politica de control, puede generar secuencias de accion invalidas ante observaciones fuera de distribucion; requiere supervision y limites de seguridad en un robot real.
- Reproducibilidad dependiente del codigo: los checkpoints solo contienen tensores entrenables y necesitan decent-vla (rama `feat/sender-lambda-4cell`) y el `config.json` de la ejecucion para cargarse correctamente.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base pi05_base y el codigo openpi pueden tener condiciones propias que deben verificarse por separado.
- Tamano del repositorio: 134,1 GB dificultan la descarga y el almacenamiento; conviene descargar solo los checkpoints necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leepanic/pi05_libero_sigmmd8_sendlam_s43
- Codigo decent-vla (rama `feat/sender-lambda-4cell`, directorio `examples/sender_lambda/`): https://github.com/kevinDuan1/decent-vla
- Ecosistema openpi: no disponible en la informacion proporcionada
- Articulo de referencia del brazo "Ours": no disponible en la informacion proporcionada
