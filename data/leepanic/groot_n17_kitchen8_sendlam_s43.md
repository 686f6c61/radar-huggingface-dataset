# leepanic/groot_n17_kitchen8_sendlam_s43

## Resumen

GR00T N1.7 kitchen8 sendlam s43 es un conjunto de checkpoints agregados resultantes de un entrenamiento federado sobre el modelo base nvidia/GR00T-N1.7-3B, un modelo de vision-lenguaje-accion (VLA) orientado a robótica. Lo publica el usuario leepanic en Hugging Face y forma parte de una línea de experimentos de aprendizaje federado aplicado a manipulación robótica doméstica, concretamente al entorno de cocina del benchmark RoboCasa365 (configuración kitchen8). El modelo no es un modelo de lenguaje general, sino un artefacto de investigación: pesos del cabezal de acción entrenados sobre un backbone congelado.

El repositorio contiene 10 checkpoints del servidor (rondas 10 a 100, una cada 10 rondas) del experimento federado `groot_n17_robocasa_kitchen8_accord_cotrain_sendlam_expert_nvflare_s43`. Este experimento es el gemelo del brazo "Ours" del artículo de referencia, con la particularidad de que el coeficiente de pérdida del banco de datos de cada fragmento liberado se fija al lambda del cliente que lo liberó (media 0,237). Se entrenaron 8 clientes durante 100 rondas de 250 pasos cada una, con un lote de 32 ventanas propias más 16 ventanas del banco compartido.

La relevancia es doble: por un lado, permite reproducir y auditar un resultado concreto de aprendizaje federado en robótica; por otro, el tamaño del repositorio (64,8 GB) y la necesidad de cargar los pesos sobre el modelo base con el código `decent-vla` lo convierten en un artefacto para investigadores, no para despliegue directo en producción. La licencia MIT facilita su reutilización, pero la ausencia de datos de benchmarks publicados en la información disponible limita la evaluación objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en nvidia/GR00T-N1.7-3B; en este artefacto solo se entrena el cabezal de acción con backbone congelado |
| Parametros totales | No disponible (el modelo base se denomina N1.7-3B; el artefacto contiene solo los tensores entrenados del cabezal y la agregación federada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints de PyTorch, `checkpoints/server_round_NNNN.pt`) |
| Tamano del repositorio | 64,8 GB |
| Modelo base | nvidia/GR00T-N1.7-3B, revision `2fc962b973bccdd5d8ce4f67cc63b264d6886495` |
| Codigo de carga | decent-vla, rama `feat/sender-lambda-4cell`, `examples/sender_lambda/` |
| Entorno de evaluacion | RoboCasa365, kitchen8, 8 celdas, 50 episodios por celda, semilla 42, clutter_mode 1, replan 8 |

## Arquitectura y entrenamiento

El modelo base GR00T N1.7-3B es un VLA que combina un backbone de visión-lenguaje con un cabezal de acción que produce comandos motores a partir de observaciones e instrucciones. En este artefacto el backbone permanece congelado y solo se entrena el cabezal de acción, lo que reduce el coste computacional del entrenamiento federado y concentra el aprendizaje en la política de control. Los checkpoints publicados son los modelos agregados del servidor tras cada ronda, no los pesos de los clientes individuales.

El entrenamiento se organiza como un proceso federado con 8 clientes, 100 rondas y 250 pasos por ronda, con un lote compuesto por 32 ventanas propias y 16 ventanas del banco compartido. La innovación metodológica es el esquema "sender lambda": el coeficiente de pérdida del banco (`fl.accord.cotrain.weight: 1.0` combinado con `sender_weights`) de cada fragmento liberado se iguala al lambda del cliente que lo liberó, con una media de 0,237. El gradiente del banco se aplica únicamente sobre la ruta de acción. El repositorio incluye además ficheros `accord_cotrain_c*.jsonl` con estadísticas por cliente y ronda, y directorios `eval_r50/` y `eval_r100/` con evaluaciones de las 8 celdas de kitchen8.

## Capacidades

- Control robótico de manipulación en entornos de cocina simulados (RoboCasa365, configuración kitchen8).
- Ejecución de políticas de acción condicionadas por observaciones visuales e instrucciones en lenguaje natural, heredadas del backbone VLA del modelo base.
- Aprendizaje federado con agregación de checkpoints en servidor, apto para experimentos con datos distribuidos entre clientes.
- Evaluación reproducible mediante los directorios `eval_r50/` y `eval_r100/` y los ficheros de estadísticas `accord_cotrain_c*.jsonl`.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes conversacionales ni procesamiento de audio.
- El soporte multilingüe no está documentado; el modelo no es un modelo de lenguaje de propósito general.

## Casos de uso

- Reproducción de experimentos de aprendizaje federado en robótica: cargar los checkpoints `server_round_NNNN.pt` con `decent-vla` sobre el modelo base y repetir la evaluación de kitchen8 con semilla 42, clutter_mode 1 y replan 8 para verificar los resultados del artículo de referencia.
- Investigación sobre esquemas de ponderación de bancos de datos compartidos: los ficheros `accord_cotrain_c*.jsonl` permiten analizar cómo evoluciona la contribución de cada cliente ronda a ronda y validar la variante "sender lambda" frente a la variante `w010`.
- Estudio de convergencia en entrenamiento federado: al publicarse un checkpoint cada 10 rondas (de la 10 a la 100), se puede trazar la curva de aprendizaje del modelo agregado y comparar rondas tempranas con rondas tardías.
- Comparación de estrategias de congelación de backbone: al entrenarse solo el cabezal de acción, este artefacto sirve como referencia para medir cuánto rendimiento se obtiene sin ajustar el backbone completo en tareas de manipulación doméstica.
- Docencia y formación en robótica con aprendizaje federado: el par de artefactos (checkpoints más estadísticas por cliente) permite montar prácticas sobre agregación de modelos y evaluación en simulador sin necesidad de reentrenar desde cero.
- Auditoría de artefactos de investigación: dado el tamaño del repositorio y la licencia MIT, equipos de reproducibilidad pueden verificar la integridad de los pesos y la correspondencia entre rondas, clientes y configuraciones declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio incluye directorios de evaluación (`eval_r50/`, `eval_r100/`) descritos en la model card como evaluaciones de las 8 celdas de kitchen8 con 50 episodios por celda, semilla 42, clutter_mode 1 y replan 8, pero la información proporcionada no incluye las cifras de éxito ni métricas agregadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base GR00T-N1.7-3B y de la precisión de carga, no de los checkpoints del cabezal por sí solos.
- GPU recomendadas: no disponible. El tamaño del repositorio (64,8 GB) sugiere que el almacenamiento y la transferencia de pesos son un factor relevante, pero no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: no disponible; no se documenta si el modelo base cabe en tarjetas como RTX 4090.
- Opciones de despliegue: carga mediante la librería `decent-vla` (rama `feat/sender-lambda-4cell`) sobre el modelo base de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T N1.7 kitchen8 sendlam s43 (este artefacto) | No disponible (base N1.7-3B) | No disponible | Manipulación robótica en cocina (RoboCasa365) | MIT | Hugging Face, 20 descargas |
| nvidia/GR00T-N1.7-3B | 3B (denominación del modelo base) | No disponible | VLA general para robótica | No disponible en la información proporcionada | Hugging Face (modelo base) |
| Variante `w010` del mismo experimento (brazo "Ours" del artículo) | No disponible | No disponible | Manipulación robótica en cocina | No disponible en la información proporcionada | Referenciada en el artículo, no se confirma su publicación |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo autónomo: requiere cargarse sobre nvidia/GR00T-N1.7-3B en una revisión concreta y con el código `decent-vla`; sin ese entorno los checkpoints no son utilizables.
- Solo se ha entrenado el cabezal de acción con backbone congelado, por lo que las capacidades de percepción y lenguaje son las del modelo base y no se han adaptado en este experimento.
- El dominio es muy estrecho: cocina simulada de RoboCasa365 (kitchen8). No hay evidencia de transferencia a robots reales ni a otros entornos.
- No se publican métricas de rendimiento en la información disponible, lo que impide evaluar la calidad del modelo frente a alternativas.
- El repositorio ocupa 64,8 GB, lo que supone un coste de almacenamiento y descarga considerable para un artefacto de investigación.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no es de lenguaje general; cualquier uso fuera del entorno previsto queda fuera de su ámbito documentado.
- La licencia MIT permite uso comercial, pero la ausencia de garantías y de documentación de rendimiento desaconseja su uso en producción sin una evaluación propia.
- Los checkpoints corresponden a rondas concretas (10 a 100, cada 10); no se incluye la ronda final ni los pesos de clientes individuales, lo que limita ciertos análisis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leepanic/groot_n17_kitchen8_sendlam_s43
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Código decent-vla: https://github.com/kevinDuan1/decent-vla (rama `feat/sender-lambda-4cell`, directorio `examples/sender_lambda/`)
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs o demos.
