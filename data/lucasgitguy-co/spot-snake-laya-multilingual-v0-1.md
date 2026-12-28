# Lucasgitguy-co/spot-snake-laya-multilingual-v0.1

## Resumen
Spot Snake Laya Multilingual v0.1 es un modelo de decisión tipada (text-ranking) derivado de convaiinnovations/laya-multilingual, desarrollado por Lucasgitguy-co y ajustado específicamente para el videojuego "Spot's Biscuit Snake". Resuelve el problema de seleccionar movimientos legales y coherentes en un tablero de serpiente a partir del estado actual y del conjunto de opciones legales, formulándolo como una tarea de ranking de opciones con una cabeza de decisión tipada. El modelo tiene 321.908.998 parámetros y se distribuye en safetensors y ONNX fp16 para ejecución en navegador con WebGPU.

El ajuste se realizó sobre el checkpoint base Laya Multilingual con 5.600 filas de entrenamiento y datos en inglés y neerlandés, alcanzando un 100,00% de acuerdo con el profesor en el conjunto de prueba heredado en inglés (1.708 filas) y un 99,88% en el reto en neerlandés (800 filas). Su relevancia inmediata es que demuestra un flujo completo de post-entrenamiento sobre Laya (RLCD, calibración de temperatura y exportación ONNX) para una tarea de decisiones tipadas en un dominio cerrado, con despliegue ligero y verificado en CPU y en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo Laya con encoder y cabeza de decisión tipada (no detallado en la model card) |
| Parametros totales | 321.908.998 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens para la secuencia (`max_len` 1024) y 256 por cabeza (`head_max_len` 256) |
| Tipos de cuantizacion | FP32 (PyTorch/safetensors) y FP16 (ONNX) |
| Idiomas soportados | Inglés (en) y neerlandés (nl) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, ONNX (`model_fp16.onnx` + `model_fp16.onnx.data`, 644 MB) |

## Arquitectura y entrenamiento
El modelo parte del checkpoint convaiinnovations/laya-multilingual y se ajusta como modelo Laya de decisiones tipadas: recibe el estado del tablero y una pregunta de tipo `choice` con las opciones legales, y devuelve un logit por opción para elegir el movimiento. La arquitectura concreta (transformer u otra variante) no se explicita en la model card; sí se detalla la interfaz de inferencia: `input_ids`, `attention_mask`, `marker_pos` (posición de la etiqueta `<mask>` previa a cada opción), `marker_mask` y `qtype` (0 = choice), con salida `logits` de forma `[1, k]`.

El ajuste se realizó durante tres épocas con el entrenador RLCD de Laya sobre Apple M4, usando 5.600 filas de entrenamiento y reservando 400 filas del split de entrenamiento para el ajuste de temperatura de elección. El ajuste devolvió una temperatura aproximada de 1,0, y la calibración esperada en diez bins sobre el reto de held-out fue de 0,0483. Los datos provienen del dataset Lucasgitguy-co/spot-snake-decisions-v0.2, generado con el profesor "room-then-heading", y cubren inglés y neerlandés (mismos tableros en ambos idiomas en el conjunto de reto). La exportación ONNX fp16 se verificó con ONNX Runtime en CPU: el grafo fp32 queda dentro de 7e-5 respecto a PyTorch y el fp16 elige la misma opción en todas las filas comprobadas.

## Capacidades
- Ranking y selección de opciones legales de movimiento en tableros de Spot's Biscuit Snake mediante preguntas de tipo `choice`.
- Decisiones tipadas (`typed-decisions`) con interfaz de `laya.load()` y `model.predict(state, questions, min_confidence=...)`.
- Ejecución en navegador con ONNX Runtime Web y WebGPU, integrada en el modo "AI plays" de Spot's Biscuit Snake.
- Soporte de dos idiomas (inglés y neerlandés) con el mismo modelo, reutilizando los mismos tableros.
- Calibración de confianza con temperatura de elección fijada en ~1,0 y calibración verificada (ECE de 0,0483 en diez bins).
- Manejo de casos donde el sesgo por "heading" del profesor falla: 99,75% de acuerdo en los 400 casos en que el heading baseline pierde.
- Puntuación de opciones con un logit por candidato (text-ranking), adecuado para selección top-k en bucles de búsqueda o agentes.

## Casos de uso
- Bot jugador en Spot's Biscuit Snake: cargar el modelo ONNX fp16 con ONNX Runtime Web y consultar `predict` en cada turno pasando el estado y las opciones legales; el modelo rankea las opciones y el juego aplica las comprobaciones de legalidad antes de ejecutar el movimiento.
- Tutor o analizador de partidas: dada la secuencia de estados, puntuar cada movimiento legal y mostrar las alternativas ordenadas con sus logits para explicar decisiones concretas.
- Backend de IA bajo demanda: servir inferencia en Python con `laya.load()` y `min_confidence` para seleccionar movimientos cuando el cliente no puede ejecutar el modelo localmente.
- Evaluación de heurísticas alternativas: usar el modelo como referencia de preferencia en tableros generados para comparar políticas basadas en "heading" u otras heurísticas, aprovechando los 400 casos donde el heading baseline falla.
- Prototipado de agentes con decisiones tipadas: integrar el modelo como componente de ranking en un bucle multi-paso que presente opciones etiquetadas y consuma el logit como señal de selección.
- Despliegue multilingüe: atender usuarios en inglés y neerlandés con el mismo checkpoint, manteniendo la misma distribución de tableros en ambos idiomas.
- Pipeline de ajuste reutilizable: usar el repo (`training/`, `calibration/`, `conversion/`) como plantilla para post-entrenar y exportar modelos Laya en otras tareas de decisiones tipadas.

## Benchmarks y rendimiento

| Slice de held-out | Filas | Base | Post-entrenado | Heading baseline |
|---|---:|---:|---:|---:|
| Legacy test (inglés) | 1.708 | 53,57% | 100,00% | 99,94% |
| Challenge (combinado) | 1.600 | 46,81% | 99,94% | 62,75% |
| Challenge (inglés) | 800 | 46,88% | 100,00% | 62,75% |
| Challenge (neerlandés) | 800 | 46,75% | 99,88% | 62,75% |
| Challenge (heading pierde, ambos idiomas) | 400 | 18,00% | 99,75% | 0,00% |

Estos resultados miden el acuerdo con el profesor (teacher agreement), no puntuación de juego ni tasa de victoria, que requieren rollouts separados. El grafo ONNX fp16 mantiene el acuerdo del profesor: 100,00% en legacy test (1.708), 100,00% en challenge inglés (800) y 99,88% en challenge neerlandés (800). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,65 GB en FP16 (modelo ONNX de 644 MB) y en torno a 1,3 GB en FP32; el repo completo ocupa 1,3 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante ONNX en navegador; para inferencia en servidor, GPUs consumer y de datacenter con más de 2 GB de memoria son suficientes por tamaño.
- Cabe en GPU consumer: sí, en tarjetas con 2 GB o más de memoria (por ejemplo, GTX 1650, RTX 30/40); también se ejecuta en CPU, ya que la verificación del grafo se hizo con ONNX Runtime en CPU.
- Opciones de despliegue: `laya==0.4.26` en Python con Hugging Face Hub; ONNX Runtime Web con WebGPU en navegador; la exportación se construyó en `conversion/` a partir de onnx-community/laya-ONNX.
- Latencia y throughput: no disponibles; la model card solo indica que el fp32 está a menos de 7e-5 de PyTorch y que el fp16 elige la misma opción en las filas comprobadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spot Snake Laya Multilingual v0.1 | 321.908.998 | 1.024 (secuencia) / 256 (cabeza) | Hasta 100,00% de acuerdo con el profesor en los slices evaluados | Apache-2.0 | Hugging Face + ONNX para navegador |
| convaiinnovations/laya-multilingual (base) | No disponible | 1.024 (según configuración del modelo base) | 53,57% legacy test, 46,81% challenge combinado | No disponible | Hugging Face |
| Heading baseline (heurística del dominio) | No aplica | No aplica | 99,94% legacy test, 62,75% challenge combinado, 0,00% en los casos donde el heading pierde | No disponible | Integrado en el dataset/entorno |
| Modelos generales de text-ranking | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los elementos documentados en la model card; no se dispone de datos de otros modelos de ranking del mismo tamaño o tarea.

## Limitaciones y advertencias
- Los resultados miden acuerdo con el profesor en una tarea cerrada; la puntuación de juego y la tasa de victoria requieren rollouts separados y no están reportadas.
- Es obligatorio mantener las comprobaciones de legalidad del juego en la ruta de selección de movimiento; el modelo no garantiza legalidad por sí mismo.
- Cobertura idiomática limitada a inglés y neerlandés; no hay datos para otros idiomas.
- Contexto acotado a 1.024 tokens de secuencia y 256 por cabeza, lo que restringe tableros o historiales extensos.
- Riesgo de alucinación o de sobreajuste al profesor "room-then-heading" en distribuciones de tableros distintas a las del dataset; no se han evaluado dominios fuera de Spot's Biscuit Snake.
- La calibración se verificó con ECE de 0,0483 en diez bins sobre el reto de held-out; fuera de esa distribución la confianza puede no ser fiable, por lo que `min_confidence` debe validarse en el caso de uso.
- Sesgos conocidos no documentados en la información proporcionada.
- Uso comercial permitido por Apache-2.0, con las obligaciones habituales de atribución y aviso de licencia; la exportación ONNX se adaptó de onnx-community/laya-ONNX (Apache-2.0).
- El modelo se entrenó en Apple M4 con 5.600 filas; el tamaño reducido del dataset implica poca diversidad frente a corpus generales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/spot-snake-laya-multilingual-v0.1
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset: https://huggingface.co/datasets/Lucasgitguy-co/spot-snake-decisions-v0.2
- Colección Spot Snake: https://huggingface.co/collections/Lucasgitguy-co/spot-snake-models-6aec255c05f37ecf15f1fe33
- Juego Spot's Biscuit Snake: https://github.com/Gitguy268/spot-snake
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Modelo ONNX de referencia: https://huggingface.co/onnx-community/laya-ONNX
- Informe técnico (referenciado en el repo): docs/paper.md, docs/paper.pdf, docs/citation.bib, docs/MODEL_INDEX.md
