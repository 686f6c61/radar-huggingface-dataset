# leepanic/groot_n17_kitchen8_sendlam_s42

## Resumen

GR00T N1.7 kitchen8 sendlam s42 es un conjunto de checkpoints agregados resultantes de un entrenamiento federado sobre el modelo base `nvidia/GR00T-N1.7-3B`, un modelo de visión-lenguaje-acción (VLA) orientado a robótica. Lo publica el usuario `leepanic` como artefacto de investigación, no como modelo listo para producción: contiene los tensores del cabezal de acción entrenado (backbone congelado) tras 100 rondas de agregación federada con 8 clientes sobre tareas de cocina del benchmark RoboCasa365.

El experimento se denomina "method B, sender lambda" y es el gemelo del brazo "Ours" del artículo de referencia (`groot_n17_robocasa_kitchen8_accord_cotrain_w010_expert_nvflare`), con la diferencia de que el coeficiente de pérdida del banco de cada fragmento publicado equivale a la lambda del cliente que lo liberó (`fl.accord.cotrain.weight: 1.0` más `sender_weights`, media 0,237). La infraestructura de entrenamiento es NVFlare y el código de carga y evaluación está en el repositorio `decent-vla`.

El interés es acotado pero real para quien investigue aprendizaje federado en robótica: el repositorio incluye estadísticas por cliente y ronda, y evaluaciones de 8 celdas de cocina con 50 episodios cada una, lo que permite reproducir y comparar la agregación frente al brazo de referencia. No es un modelo generalista ni tiene uso fuera del ecosistema GR00T/RoboCasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) derivada de GR00T N1.7; backbone congelado, cabezal de accion entrenado |
| Parametros totales | 3B (modelo base `nvidia/GR00T-N1.7-3B`); tamano del repo 64,8 GB (incluye 10 checkpoints) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints `server_round_NNNN.pt`); requiere `decent-vla` sobre la revision `2fc962b973bccdd5d8ce4f67cc63b264d6886495` de `nvidia/GR00T-N1.7-3B` |

## Arquitectura y entrenamiento

El modelo base es GR00T N1.7-3B, un VLA de NVIDIA que combina un codificador visual, un modelo de lenguaje y un cabezal de acción. En este experimento el backbone permanece congelado y solo se entrena el cabezal de acción, lo que reduce drásticamente el coste de comunicación federada. El entrenamiento se organiza en 8 clientes, 100 rondas de 250 pasos cada una, con batch de 32 muestras propias más 16 ventanas del banco compartido, y el gradiente del banco se aplica únicamente sobre la vía de acción.

La innovación metodológica es el esquema "sender lambda": el coeficiente de pérdida del banco para cada fragmento publicado se fija a la lambda del cliente que lo liberó, con `fl.accord.cotrain.weight` a 1.0 y `sender_weights` con media 0,237. La agregación se realiza en servidor (NVFlare) y se guardan checkpoints cada 5 rondas, de los que se publican los correspondientes a las rondas 10 a 100 (uno cada 10). El conjunto de datos es RoboCasa365, concretamente las 8 celdas de cocina (`kitchen8`), con evaluación a 50 episodios por celda, semilla 42, `clutter_mode` 1 y `replan` 8.

## Capacidades

- Control robótico de manipulación en entornos de cocina simulados (RoboCasa365), con política de acción condicionada por observación visual e instrucción.
- Ejecución de tareas de cocina de las 8 celdas del benchmark kitchen8.
- Aprendizaje federado con agregación de servidor: los checkpoints publicados reflejan el estado agregado, no el de un cliente individual.
- Registro de estadísticas de banco por cliente y ronda (`accord_cotrain_c*.jsonl`) para análisis de contribución.
- Evaluación reproducible mediante los directorios `eval_r50/` y `eval_r100/` (cuando están presentes).
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en aprendizaje federado para robótica: comparar el esquema "sender lambda" con el brazo de referencia `w010` usando los mismos clientes, rondas y semilla, y medir el efecto de la ponderación por emisor en la tasa de éxito de las celdas de cocina.
- Reproducción de experimentos: cargar los checkpoints con `decent-vla` sobre GR00T N1.7-3B y reejecutar la evaluación de 50 episodios por celda con semilla 42, `clutter_mode` 1 y `replan` 8.
- Análisis de dinámica de agregación: estudiar la evolución de las estadísticas del banco (`accord_cotrain_c*.jsonl`) ronda a ronda para detectar clientes con contribuciones anómalas o deriva de la pérdida.
- Estudio de congelación de backbone: evaluar cuánto rendimiento se obtiene entrenando solo el cabezal de acción frente a ajuste completo, útil para decidir presupuestos de comunicación en despliegues federados reales.
- Punto de partida para ajuste fino posterior: usar los tensores agregados de la ronda 100 como inicialización de un cabezal de acción para nuevas celdas de cocina o variantes de clutter.
- Docencia y divulgación: ejemplo completo y reproducible de un pipeline NVFlare con 8 clientes, 100 rondas y checkpoints intermedios, adecuado para ilustrar flujos federados en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia directorios de evaluación (`eval_r50/`, `eval_r100/`) con 8 celdas × 50 episodios, semilla 42, `clutter_mode` 1 y `replan` 8, pero no se incluyen las cifras de tasa de éxito en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base es de 3B parámetros; en FP16 requeriría del orden de 6-7 GB solo para pesos, más memoria para el codificador visual y buffers de acción, pero no se confirma en la documentación.
- GPU recomendadas: no disponible. El entrenamiento federado descrito (8 clientes, backbone congelado) sugiere GPUs de gama alta tipo A100 o H100 para las rondas, pero no se especifica.
- Compatibilidad con GPU de consumo: no confirmada. El tamaño del repo (64,8 GB) corresponde a 10 checkpoints, no a un único conjunto de pesos.
- Opciones de despliegue: carga mediante `decent-vla` (rama `feat/sender-lambda-4cell`, directorio `examples/sender_lambda/`) sobre `nvidia/GR00T-N1.7-3B`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable en un modelo de robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T N1.7 kitchen8 sendlam s42 (este) | 3B (base), cabezal entrenado | no disponible | Federado, 8 clientes, 100 rondas, RoboCasa365 kitchen8 | MIT | Hugging Face, repo de 64,8 GB |
| GR00T N1.7 kitchen8 w010 expert nvflare (brazo de referencia) | 3B (base) | no disponible | Federado, mismo esquema con coeficiente fijo 0.10 | no disponible | Referenciado en la model card, no enlazado |
| nvidia/GR00T-N1.7-3B (base) | 3B | no disponible | Preentrenamiento VLA de NVIDIA | no disponible | Hugging Face (revision `2fc962b...`) |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: son checkpoints agregados de un experimento concreto, no un modelo pulido ni validado para uso general.
- Dependencia estricta de la revisión del modelo base `2fc962b973bccdd5d8ce4f67cc63b264d6886495`; otra revisión puede romper la carga.
- Solo se entrena el cabezal de acción con backbone congelado: la capacidad está acotada por GR00T N1.7-3B y por el dominio kitchen8 de RoboCasa365.
- Dominio restringido a simulación de cocina; no hay evidencia de transferencia a robots reales ni a otras estaciones.
- Sin datos de sesgo, alucinación o robustez fuera de la distribución de entrenamiento.
- La licencia MIT del repositorio no exime de comprobar las condiciones del modelo base de NVIDIA y de RoboCasa365.
- El repositorio pesa 64,8 GB por los 10 checkpoints; conviene descargar solo el checkpoint necesario.
- No se documentan idiomas soportados, por lo que no debe asumirse cobertura multilingüe en las instrucciones.
- La fecha de creación indicada (2026-11-29) es posterior a la de esta ficha; verificar la vigencia del artefacto antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leepanic/groot_n17_kitchen8_sendlam_s42
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Repositorio de código `decent-vla`: https://github.com/kevinDuan1/decent-vla (rama `feat/sender-lambda-4cell`, directorio `examples/sender_lambda/`)
- Benchmark RoboCasa365: no disponible en la información proporcionada
- Artículo de referencia del brazo "Ours": no disponible en la información proporcionada
