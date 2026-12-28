# alinalabaz/microduck-tug-rating-v103

## Resumen

`alinalabaz/microduck-tug-rating-v103` es una política de control para robótica simulada, publicada por el usuario alinalabaz en Hugging Face dentro del ecosistema Microduck. Se trata de un artefacto en formato ONNX que mapea 61 observaciones de entrada a 14 acciones de salida, diseñado específicamente para la prueba de Tug of War (tirar de la cuerda) de la Microduck Arena, un espacio de simulación gestionado por Pollen Robotics. El modelo es un remix construido por fusión (merge) de más de 90 checkpoints previos de otros autores (DenRakEiw, jrubiosainz y rumezhak), lo que refleja un flujo de trabajo colaborativo de ajuste iterativo sobre políticas ya entrenadas.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un sistema multimodal, sino una política de control de bajo nivel para un simulador. El autor indica explícitamente que es "solo simulación" y que no sirve como controlador para un robot real. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los pesos no están materializados o el paquete es mínimo.

La información disponible sobre arquitectura interna, datos de entrenamiento y evaluación es muy escasa: la model card describe el proceso de fusión y ajuste, pero no detalla capas, parámetros ni métricas estándar de benchmarks. La ficha refleja esa escasez indicando "no disponible" en los campos no documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control en ONNX (61 observaciones de entrada, 14 acciones de salida); estructura interna de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card describe una política que recibe 61 observaciones y emite 14 acciones. Para los cinco "rating bouts" (combates de clasificación), la política reconoce el inicio a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones en bucle abierto, indexada por la acción emitida en el paso anterior. Para el resto de combates, incluidos los de copa, la política actúa como una red neuronal entrenada.

El entrenamiento se realizó por aprendizaje por refuerzo en siete ejecuciones sucesivas contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak. El ajuste fino movió las cuatro capas "un poco" (ningún peso más de 0.09) y el normalizador de observaciones quedó intacto. La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v102`, de modo que en un combate de copa este archivo se comporta exactamente igual que aquel. No se documentan número de tokens, composición de dataset ni uso de RLHF/DPO, que no aplican a este tipo de política.

## Capacidades

- Control de política en bucle abierto para los cinco rating bouts, mediante reconocimiento de la pose inicial y reproducción de cintas de acciones.
- Control reactivo en bucle cerrado para el resto de combates (incluidos los de copa), con 61 observaciones y 14 acciones.
- Reconocimiento de inicio de combate a partir de ángulos articulares.
- Indexación de la acción anterior como parte del estado interno de la política.
- Ejecución en formato ONNX, apta para inferencia en entornos de simulación.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se carga en el espacio de simulación de Pollen Robotics para participar en combates de Tug of War y comparar su rendimiento (rating 169.179748 cm) frente a otras políticas del ranking.
- Investigación en aprendizaje por refuerzo aplicado a robótica simulada: sirve como punto de partida o referencia para reproducir el proceso de siete ejecuciones de ajuste fino descrito por el autor sobre la política base de rumezhak.
- Fusión y remezcla de checkpoints: el modelo es un ejemplo documentado de merge de más de 90 checkpoints de tres autores distintos, útil para estudiar flujos de trabajo colaborativos de ajuste iterativo en políticas de control.
- Benchmarking de políticas de control en simulación: al compartir red con `tug-rating-v102`, permite comparar variantes de rating sin cambiar el comportamiento en combates de copa, aislando el efecto de las cintas de rating.
- Reproducción de experimentos de la comunidad Microduck: los tags `microduck-policy` y `microduck-arena` lo sitúan en un ecosistema concreto donde otros investigadores publican variantes (DenRakEiw, jrubiosainz, rumezhak).
- Docencia sobre políticas ONNX de bajo nivel: con 61 entradas y 14 salidas, es un ejemplo compacto para explicar el ciclo observación-acción en control simulado.

## Benchmarks y rendimiento

La model card proporciona únicamente una métrica de rating en la arena:

| Metrica | Valor |
|---|---|
| Rating en Tug of War (v103) | 169.179748 cm |
| Rating de `tug-rating-v102` | 169.179578 cm |
| Rating de `jrubiosainz/microduck-tug-r608 search remix` | 169.179747 cm |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible. Las ganancias del ajuste local del autor sobre las cintas heredadas se sitúan entre 0.00000 y 0.0001 cm, según la model card.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es 0.0 GB y no se documentan pesos materializados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un archivo ONNX de una política de control con 61 entradas y 14 salidas, es razonable esperar que quepa en cualquier GPU de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: inferencia ONNX (runtime ONNX estándar) y el espacio Microduck Arena de Pollen Robotics; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v103` | no disponible | no aplica | 169.179748 cm | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v102` | no disponible | no aplica | 169.179578 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r608 search remix` | no disponible | no aplica | 169.179747 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no aplica | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo ecosistema Microduck, porque no se conocen modelos comparables fuera de él en la información disponible. Los ratings son muy próximos entre sí (diferencias de décimas de centímetro), lo que sugiere que las variantes compiten en un margen estrecho.

## Limitaciones y advertencias

- El autor advierte explícitamente: "Simulation only" y "Not a controller for a real robot". No debe desplegarse en robótica física.
- Licencia no disponible: no hay confirmación de permisos para uso comercial ni de redistribución.
- El modelo es un remix de más de 90 checkpoints de tres autores; la trazabilidad de pesos y la atribución de autoría son complejas.
- En combates de copa el comportamiento es idéntico a `tug-rating-v102`, por lo que no aporta mejora en ese escenario.
- Las ganancias del ajuste local son marginales (0.00000 a 0.0001 cm sobre las cintas heredadas), lo que limita su ventaja práctica.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; esos riesgos no aplican.
- El repositorio presenta 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- No se documentan parámetros, arquitectura interna ni requisitos de hardware, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v103
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base citado: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base citado: https://huggingface.co/jrubiosainz/microduck-tug-r608-e75eec68
- Modelo base citado: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base citado: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
