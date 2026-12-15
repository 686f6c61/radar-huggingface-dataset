# keethesh/Doakes-0.8B

## Resumen

Doakes-0.8B es una cuantización independiente de Dexter-1 0.8B, un modelo vision-language-action (VLA) orientado a computer-use desarrollado originalmente por Steelman Labs. El autor de esta versión, keethesh, ha empaquetado los pesos en un esquema mixto de 4, 6 y 8 bits con grupos afines (weight-only affine groups) para permitir inferencia numérica offline en CPU, sin necesidad de GPU ni conexión a red. El modelo recibe una imagen de pantalla local y una instrucción corta en inglés, y devuelve una posición de puntero normalizada, un gesto propuesto y un estado de tarea; no controla el sistema operativo por sí mismo.

La relevancia de esta ficha radica en que reduce el bundle de referencia BF16 de 1,738 GB a 698.674.412 bytes (un 59,8 % menos), manteniendo los 486 tensores activos (24 bloques de decoder de texto y 12 bloques de visión), el tokenizador original y las cabezas de puntero, gesto y estado con bits idénticos. No hubo reentrenamiento: se omitió la proyección de logits de lenguaje, que no se usa en la tarea de predicción de acciones. El modelo base desciende de Holo-3.1-0.8B y, en última instancia, de Qwen3.5-0.8B-Base, lo que sitúa la arquitectura en la familia de transformers multimodales de ~0,8B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language-action (24 bloques de decoder de texto, 12 bloques de visión) |
| Parametros totales | ~0,8B (heredados del modelo base Dexter-1 0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/6/8 bits, weight-only affine groups |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos empaquetados propios (assets/) con runner PyTorch CPU; no compatible con GGUF, MLX ni Transformers estándar |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) de Dexter-1 0.8B, que a su vez es un modelo VLA construido sobre Holo-3.1-0.8B y Qwen3.5-0.8B-Base. La arquitectura combina un decoder de texto de 24 bloques con un encoder de visión de 12 bloques, y añade cabezas específicas para predecir coordenadas de puntero, gestos y estado de tarea. La cuantización emplea grupos afines de 4, 6 y 8 bits inspirados en AWQ (aunque no su implementación completa), con calibración ponderada, y conserva los 486 tensores activos y las cabezas de salida con bits idénticos al modelo BF16 de referencia. No se realizó reentrenamiento ni ajuste fino; la proyección de logits de lenguaje se eliminó por no ser necesaria para la tarea.

En cuanto a los datos de entrenamiento, la model card no detalla el corpus, el número de tokens ni si hubo RLHF o DPO. La evaluación de fidelidad se realizó sobre 72 instantáneas sintéticas offline retenidas de la calibración post-entrenamiento: las 72/72 decisiones de estado, gesto y botón/scroll coincidieron con la referencia BF16, y ambos modelos produjeron 37/72 resultados correctos en el primer chunk con las mismas 2 acciones erróneas. En 60 entradas activas, el desplazamiento del puntero tuvo un p95 de 0,876 píxeles (máximo 1,293). Estas métricas miden fidelidad frente al BF16, no éxito en tareas reales ni latencia.

## Capacidades

- Predicción de acciones de computer-use: recibe una captura de pantalla y una instrucción corta en inglés, y devuelve coordenadas normalizadas de puntero, gesto propuesto y estado de tarea en formato JSON.
- Soporte de entradas opcionales: `--previous-frame` y `--left-held` para contexto temporal y estado del botón izquierdo.
- Inferencia offline en CPU con PyTorch 2.8 (probado en Python 3.12 sobre Linux).
- Verificación de integridad del paquete mediante `predict.py --verify-only` y sumas SHA-256.
- No incluye generación de texto libre ni proyección de logits de lenguaje (eliminada en la cuantización).
- No soporta tool calling, function calling ni razonamiento multi-paso autónomo más allá de la predicción de una acción por paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Automatización de escritorio asistida: el modelo propone la siguiente acción (clic, scroll, gesto) a partir de una captura y una instrucción, integrándose en un bucle de agente que ejecuta las acciones y reinyecta nuevas capturas. Es adecuado porque el modelo está diseñado exactamente para predecir controles normalizados sin asumir el control del sistema.
- Testing de interfaces gráficas: generar secuencias de interacción sintéticas sobre capturas de UI para validar flujos de usuario en pipelines de CI, aprovechando la inferencia CPU offline y la reproducibilidad del paquete verificado por SHA-256.
- Prototipado de asistentes de accesibilidad: traducir instrucciones en lenguaje natural a coordenadas de puntero y gestos para usuarios con movilidad reducida, con la ventaja de ejecutarse localmente sin enviar capturas a la nube.
- Investigación en agentes VLA: usar el modelo como baseline cuantizado de ~0,7 GB para experimentos de predicción de acciones en entornos aislados, comparando fidelidad frente al BF16 de referencia.
- Evaluación de fidelidad de cuantización: el runner incluye un fixture sintético (`examples/palette.png`) y modo `--verify-only` que permiten reproducir las métricas de fidelidad publicadas en entornos controlados.
- Despliegue en entornos air-gapped: al funcionar offline en CPU con dependencias mínimas, es apto para máquinas sin GPU ni acceso a internet donde se requiera predicción de acciones sobre pantallas locales.
- Generación de datos etiquetados de interacción: producir pares (captura, instrucción) → (coordenada, gesto, estado) para entrenar o evaluar otros modelos de computer-use.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad frente al BF16 de referencia:

| Metrica | Resultado |
|---|---|
| Coincidencia de estado, gesto y botón/scroll (72 instantáneas) | 72/72 |
| Resultados correctos en primer chunk (modelo vs. BF16) | 37/72 en ambos |
| Acciones erróneas (modelo vs. BF16) | 2 en ambos; la versión compacta no introdujo ninguna |
| Desplazamiento de puntero p95 (60 entradas activas) | 0,876 píxeles (máximo 1,293) |
| Comparaciones de regresión adicionales | 28/28 de acuerdo en estado, gesto y controles |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el runner está pensado para CPU. El almacenamiento del paquete es de 698.674.412 bytes (~0,7 GB), pero el loader de referencia expande los pesos cuantizados en RAM, por lo que el pico de memoria RAM es mayor que el tamaño en disco (valor exacto no disponible).
- GPU recomendadas: no aplica; el modelo se distribuye con un runner CPU-only. No se ha probado en GPU según la información disponible.
- Cabe en cualquier CPU moderna con suficiente RAM para expandir los pesos; no requiere GPU de consumo.
- Opciones de despliegue: runner propio (`predict.py`, `dq_model.py`, `dq_format.py`) con PyTorch 2.8 CPU; no es compatible con vLLM, llama.cpp, Ollama, TGI, MLX, GGUF ni Transformers estándar.
- Latencia y throughput: no disponibles. La model card advierte explícitamente que el menor almacenamiento no implica menor pico de RAM ni inferencia más rápida, y que las mediciones publicadas no son un benchmark de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Doakes-0.8B (esta ficha) | ~0,8B | no disponible | VLA computer-use cuantizado 4/6/8 bits, CPU offline | Apache-2.0 | Hugging Face, runner propio |
| SteelmanLabs/Dexter-1-0.8B | ~0,8B | no disponible | VLA computer-use BF16 de referencia | Apache-2.0 (según modelo base) | Hugging Face |
| Hcompany/Holo-3.1-0.8B | ~0,8B | no disponible | Modelo base multimodal antecesor | no disponible en la información | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | ~0,8B | no disponible | Modelo de lenguaje base antecesor | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la única comparación cuantitativa es la fidelidad de Doakes-0.8B frente al BF16 de Dexter-1 0.8B descrita en la sección de benchmarks.

## Limitaciones y advertencias

- No es un release oficial de Steelman Labs ni un checkpoint drop-in para Dexter Server, Transformers, MLX o GGUF; requiere el runner incluido.
- El modelo propone acciones (puntero, gesto, estado) pero no controla el sistema operativo; cualquier ejecución real debe implementarse en un bucle externo con salvaguardas.
- Las métricas de fidelidad se obtuvieron sobre instantáneas sintéticas offline; no equivalen a éxito en aplicaciones reales, tareas multi-paso ni precisión universal.
- El modelo solo entiende inglés y no incluye generación de texto libre ni logits de lenguaje.
- El pico de RAM durante la inferencia es mayor que el tamaño en disco por la expansión de pesos cuantizados; no hay benchmark de latencia publicado.
- Riesgo de alucinación de coordenadas o gestos no evaluado en entornos reales; se recomienda validación en el dominio de destino antes de producción.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse LICENSE, NOTICE y SHA256SUMS, y atribuir a Steelman Labs, Holo-3.1-0.8B y Qwen3.5-0.8B-Base según la model card.
- La cuantización se inspiró en AWQ pero no implementa AWQ completo; no asumir compatibilidad con herramientas AWQ estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keethesh/Doakes-0.8B
- Modelo base Dexter-1 0.8B: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Citación del modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B#citation
- Código de Steelman Labs (commit 959f53a): https://github.com/Steelman-Labs/dexter/tree/959f53a545d23359ad28ee374ba9b7fcd1718692
- Antecesor Holo-3.1-0.8B: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Antecesor Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Proyecto AWQ (inspiración de la cuantización): https://hanlab.mit.edu/projects/awq
