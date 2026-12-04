# leepanic/groot_n17_libero_sigmmd8_sendlam_s42

## Resumen

GR00T N1.7 on LIBERO sigmmd8 es un conjunto de checkpoints agregados resultantes de un experimento de aprendizaje federado sobre el modelo base de robótica NVIDIA GR00T-N1.7-3B. Lo publica el usuario leepanic (GitHub: kevinDuan1) como material reproducible de un estudio sobre entrenamiento federado con reparto de pesos por cliente ("sender lambda") en tareas de manipulación del benchmark LIBERO. No es un modelo entrenado desde cero, sino un artefacto de investigación: los tensores entrenados se cargan sobre el backbone congelado de GR00T-N1.7-3B mediante la herramienta `decent-vla`.

El interés es metodológico. El run replica el brazo "Ours" de un artículo (con coeficiente de pérdida de banco por chunk igual al lambda del cliente que lo liberó, media 0,691) y demuestra un flujo de co-entrenamiento federado con 8 clientes, 100 rondas de 250 pasos y gradientes de banco restringidos a la vía de acción. Para desarrolladores e investigadores en robótica y aprendizaje federado, es una referencia práctica de cómo se agregan checkpoints de servidor y se evalúan sobre tareas LIBERO con semilla fija.

El repositorio ocupa 64,8 GB e incluye 10 checkpoints de servidor (`server_round_NNNN.pt`, rondas 10 a 100), estadísticas por cliente y ronda en formato JSONL y directorios de evaluación (`eval_r50/`, `eval_r100/`) con 8 tareas LIBERO × 50 episodios. La licencia es MIT y el pipeline declarado es `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de política visomotora (GR00T N1.7); en este run solo se entrena la cabeza de acción, backbone congelado |
| Parametros totales | 3B (modelo base NVIDIA GR00T-N1.7-3B); parámetros efectivamente entrenados: solo la cabeza de acción (recuento no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; evaluación realizada en bf16 |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints de servidor PyTorch); requiere `config.json` del run y carga sobre `nvidia/GR00T-N1.7-3B` (revisión `2fc962b973bccdd5d8ce4f67cc63b264d6886495`) con `decent-vla` |

## Arquitectura y entrenamiento

El modelo subyacente es GR00T N1.7 de NVIDIA, una política visomotora de 3B parámetros para control robótico. En este experimento el backbone permanece congelado y solo se entrena la cabeza de acción, lo que reduce el coste computacional y aísla el efecto del método federado. El entrenamiento se organiza en 8 clientes que comparten un "banco" de ventanas de datos: cada ronda consta de 250 pasos con batch de 16 ventanas propias más 8 ventanas del banco, y el gradiente del banco se aplica únicamente a la vía de acción.

La innovación metodológica es el reparto de pesos por emisor ("sender lambda"): el coeficiente de pérdida de banco de cada chunk liberado equivale al lambda del cliente que lo liberó (`fl.accord.cotrain.weight: 1.0` más `sender_weights`, media 0,691). Se ejecutan 100 rondas y se guarda un checkpoint de servidor cada 5 rondas, de los que se publican los de cada 10 (rondas 10 a 100). No se documentan en la información disponible detalles sobre el dataset de preentrenamiento del backbone, el uso de RLHF/DPO ni innovaciones de decodificación.

## Capacidades

- Control robótico visomotor para manipulación: políticas de acción sobre observaciones visuales en las 8 tareas del benchmark LIBERO.
- Aprendizaje federado reproducible: checkpoints agregados de servidor listos para cargar con `decent-vla`.
- Co-entrenamiento con banco de datos compartido y reparto de pesos por cliente.
- Evaluación estandarizada: directorios `eval_r50/` y `eval_r100/` con 8 tareas × 50 episodios, semilla 42, replan 16, bf16.
- Trazabilidad de estadísticas: ficheros `accord_cotrain_c*.jsonl` con métricas por cliente y ronda.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Reproducción de experimentos de aprendizaje federado en robótica: cargar los checkpoints de servidor con `decent-vla` sobre GR00T-N1.7-3B y comparar las rondas 10 a 100 para estudiar la convergencia del agregado.
- Investigación sobre reparto de pesos por cliente: usar los `accord_cotrain_c*.jsonl` para analizar cómo el lambda del emisor afecta a la pérdida de banco y al rendimiento final.
- Ablación de métodos de agregación: comparar este run "sender lambda" con el brazo gemelo del artículo (`..._accord_cotrain_expert_u6adt`) para aislar el efecto del coeficiente.
- Evaluación de políticas en LIBERO: reutilizar `eval_r50/` y `eval_r100/` como línea base con semilla 42 y replan 16 para comparar políticas propias bajo el mismo protocolo.
- Docencia y formación en FL para robótica: el repositorio de 64,8 GB y la licencia MIT permiten montar prácticas sobre agregación de checkpoints y gradientes restringidos a la cabeza de acción.
- Desarrollo de infraestructura de co-entrenamiento: usar la rama `feat/sender-lambda-4cell` y `examples/sender_lambda/` como referencia de implementación para pipelines federados con banco de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona directorios de evaluación (`eval_r50/`, `eval_r100/`) con 8 tareas LIBERO × 50 episodios, semilla 42, replan 16 y bf16, pero no incluye las cifras de éxito en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el backbone es de 3B parámetros y la evaluación se hizo en bf16, lo que orientativamente sitúa la inferencia en el rango de 8-12 GB, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no disponible; para reproducir el entrenamiento federado (100 rondas × 250 pasos × 8 clientes) se requiere hardware de datacenter, pero no se especifica modelo.
- Cabe en GPU de consumo: no confirmado; un backbone de 3B en bf16 es plausible en GPUs consumer de 16 GB o más, pero el repositorio de 64,8 GB y el flujo de agregación no están pensados para ese entorno.
- Opciones de despliegue: `decent-vla` (rama `feat/sender-lambda-4cell`) sobre `nvidia/GR00T-N1.7-3B`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leepanic/groot_n17_libero_sigmmd8_sendlam_s42 | 3B (solo cabeza de acción entrenada) | no disponible | Manipulación LIBERO, FL | MIT | Hugging Face, 19 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Política visomotora general | no disponible en esta ficha | Hugging Face (modelo base) |
| Brazo gemelo `groot_n17_libero_sigmmd8_accord_cotrain_expert_u6adt` | 3B (solo cabeza de acción) | no disponible | Manipulación LIBERO, FL | no disponible en esta ficha | Referenciado en la model card, no verificado |

## Limitaciones y advertencias

- Artefacto de investigación: no es un modelo listo para producción; requiere el backbone `nvidia/GR00T-N1.7-3B` en una revisión concreta y el `config.json` del run para cargarse.
- Solo se entrena la cabeza de acción con el backbone congelado; las capacidades quedan acotadas a las 8 tareas LIBERO del experimento.
- Sesgos conocidos: no documentados; al ser un modelo de robótica, hereda los sesgos de los datos de demostración del backbone y del banco federado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erróneas fuera de la distribución de las tareas evaluadas.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas ni ventana de contexto.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base NVIDIA GR00T-N1.7-3B puede tener condiciones propias que deben verificarse antes de explotar derivados.
- Repositorio de 64,8 GB: requiere espacio de almacenamiento y ancho de banda considerables para descarga y evaluación.
- Sin resultados de benchmarks publicados en el texto de la model card: no es posible validar el rendimiento sin ejecutar la evaluación.
- Solo 19 descargas y 0 likes: ecosistema mínimo, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/leepanic/groot_n17_libero_sigmmd8_sendlam_s42
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Código: https://github.com/kevinDuan1/decent-vla (rama `feat/sender-lambda-4cell`, directorio `examples/sender_lambda/`)
- Paper, blog o demo del método: no disponible en la información proporcionada.
