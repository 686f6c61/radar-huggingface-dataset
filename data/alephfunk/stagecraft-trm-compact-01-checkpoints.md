# AlephFunk/stagecraft-trm-compact-01-checkpoints

## Resumen

STAGECRAFT-TRM-COMPACT-01 es una colección de checkpoints de investigación de modelos TRM (Tiny Recursive Model) publicados por el usuario AlephFunk en Hugging Face bajo licencia Apache 2.0. El repositorio no aloja un modelo único, sino un conjunto de 20 ficheros de pesos FP32 entrenados en CPU (270,9 MiB en total) que documentan una curva de aprendizaje de un TRM de dos estados de 5.161.857 parámetros y varias variantes compactadas con técnicas de compactification orientadas a preservar especialistas.

La relevancia de este artefacto es metodológica más que de producto: sirve como material reproducible para estudiar el aprendizaje de un TRM pequeño a lo largo de los pasos 0 a 700, la compactación uniforme en magnitud (BLC) y la comparación frente a modelos entrenados desde cero del mismo tamaño. Los checkpoints están organizados por pistas (Track A0 con SGD congelado y Track A1 calibrado) y por niveles de reducción (2x con 2.580.481 parámetros y 4x con 1.290.465 parámetros).

El código de origen y los resultados completos se mantienen en el repositorio MoralityLabAI/HybridTRMLDT, rama `research/stagecraft-trm-compact-01`. No se dispone de información sobre arquitectura detallada, contexto, idiomas ni benchmarks en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TRM (Tiny Recursive Model) de dos estados con BPTT completo (`R14_full_bptt`) |
| Parámetros totales | 5.161.857 (modelo troncal); 2.580.481 (variante 2x); 1.290.465 (variante 4x) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoints únicamente en FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos FP32; el repositorio no indica safetensors, GGUF ni formato alternativo) |

Otros datos relevantes: tamaño del repositorio 0,3 GB, 20 ficheros de pesos que suman 270,9 MiB, entrenamiento en CPU, sin descargas ni likes en el momento de la ficha, pipeline no definido.

## Arquitectura y entrenamiento

El autor describe modelos TRM (Tiny Recursive Model) de dos estados, entrenados con retropropagación a través del tiempo completa (BPTT) en CPU. El checkpoint troncal `R14_full_bptt` contiene 5.161.857 parámetros y está pensado para registrar una curva de aprendizaje entre los pasos 0 y 700 en tres dominios denominados `W1-W2`, `W3-W4` y `red_proscenium`. No se detalla en la información disponible la composición del dataset, el número de tokens ni el uso de RLHF o DPO.

La contribución técnica destacada es la compactificación mediante BLC (en las etiquetas del repo) para obtener variantes reducidas a 2x y 4x parámetros. Se publican dos pistas: `Track A0`, con SGD congelado (zero-SGD) orientado a preservar especialistas, y `Track A1`, calibrado, orientado a una compactación de magnitud uniforme. Además, se incluyen modelos TRM de tamaño comparable entrenados desde cero durante 700 pasos, que sirven de control frente a las variantes compactadas.

## Capacidades

No se documentan capacidades funcionales del modelo en la información disponible. Las únicas características verificables son de índole metodológica:

- Publicación de curvas de aprendizaje por paso (0 a 700) para un TRM de 5,16 M de parámetros.
- Variantes compactadas 2x y 4x con dos estrategias distintas (SGD congelado y calibración de magnitud).
- Modelos de control del mismo tamaño entrenados desde cero para comparar frente a la compactación.
- Pesos en FP32 entrenados íntegramente en CPU.
- No se menciona soporte de tool calling, agentes, visión, audio, modo de razonamiento ni capacidades multilingües.

## Casos de uso

- Estudio reproducible de compactificación de modelos: los checkpoints permiten replicar el análisis de cómo disminuye la pérdida al comprimir un TRM de 5,16 M a 2,58 M y a 1,29 M de parámetros bajo dos estrategias distintas.
- Investigación de dinámicas de entrenamiento en CPU: la curva de pasos 0 a 700 sobre tres dominios (`W1-W2`, `W3-W4`, `red_proscenium`) sirve para comparar la velocidad de convergencia de un TRM pequeño sin depender de GPUs.
- Evaluación de especialización preservada: los checkpoints de `Track A0` (SGD congelado) permiten medir experimentalmente si la compactación conserva el comportamiento por dominio.
- Reproducción de experimentos de BPTT completo: al publicar el checkpoint con BPTT completo, otros grupos pueden verificar la implementación y los resultados numéricos del repositorio original.
- Punto de partida para fine-tuning en tareas de investigación: al ser pesos FP32 de un modelo de 1 a 5 M de parámetros, pueden cargarse en memoria en equipos sin GPU dedicada.
- Base para comparativas de métodos de compresión: los modelos de control entrenados desde cero a 700 pasos permiten contrastar "entrenar pequeño" frente a "compactar grande", una pregunta recurrente en la literatura de modelos compactos.
- Documentación de efectos de calibración: la variante `Track A1` calibrada frente a `Track A0` sin SGD permite aislar el efecto de la recalibración de magnitudes en la pérdida final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación del modelo no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas; solo menciona la existencia de curvas de aprendizaje entre los pasos 0 y 700 sin cifras de pérdida.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para el modelo troncal (5,16 M de parámetros × 4 bytes ≈ 20,6 MB de pesos); el conjunto de 20 checkpoints ocupa 270,9 MiB en disco. Las variantes 2x y 4x requieren aproximadamente 10,3 MB y 5,2 MB en FP32.
- GPU recomendadas: no se requiere GPU; los pesos están entrenados y almacenados para ejecución en CPU. Cualquier GPU consumer actual (RTX 3060 o superior) puede cargarlos sin presión de memoria.
- Cabe en cualquier equipo, incluidos portátiles sin GPU dedicada y dispositivos de borde.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. La carga probablemente requiera el código del repositorio `MoralityLabAI/HybridTRMLDT` en la rama `research/stagecraft-trm-compact-01`.
- Latencia y throughput estimados: no disponibles. Al tratarse de un TRM recursivo de dos estados, la latencia depende del número de pasos de recursión, que no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STAGECRAFT-TRM-COMPACT-01 (troncal) | 5,16 M | No disponible | No disponible | Apache 2.0 | HF (este repo) |
| Variante 2x | 2,58 M | No disponible | No disponible | Apache 2.0 | HF (este repo) |
| Variante 4x | 1,29 M | No disponible | No disponible | Apache 2.0 | HF (este repo) |
| TRM de control 2x/4x (desde cero) | 2,58 M / 1,29 M | No disponible | No disponible | Apache 2.0 | HF (este repo) |

No hay en la información disponible modelos externos comparables con resultados publicados que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Se trata de checkpoints de investigación sin funcionalidad de modelo de producción documentada: no hay pipeline asignado, ni idiomas declarados, ni tarea definida.
- No se dispone de datos de evaluación, por lo que no es posible estimar calidad general ni riesgo de alucinación más allá de lo inherente a modelos de 1 a 5 M de parámetros.
- La longitud de contexto y el formato de los pesos no están documentados; cualquier integración requiere consultar el código del repositorio `MoralityLabAI/HybridTRMLDT`.
- Los modelos están entrenados exclusivamente en CPU y con BPTT completo, por lo que su uso fuera de la configuración original puede no reproducir los resultados del autor.
- Licencia Apache 2.0 permitida para uso comercial, pero sin garantías ni datos de rendimiento que justifiquen su despliegue en producción.
- El repositorio registra 0 descargas y 0 likes en la fecha de creación, lo que indica ausencia de validación externa.
- No hay información sobre sesgos, alucinación ni restricciones idiomáticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlephFunk/stagecraft-trm-compact-01-checkpoints
- Repositorio de código: MoralityLabAI/HybridTRMLDT, rama `research/stagecraft-trm-compact-01` (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado otros enlaces en la información disponible.
