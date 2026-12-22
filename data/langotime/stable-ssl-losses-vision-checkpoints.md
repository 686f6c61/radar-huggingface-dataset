# langotime/stable-ssl-losses-vision-checkpoints

## Resumen

`stable-ssl-losses-vision-checkpoints` es un repositorio de checkpoints de visión por computador publicados por el usuario `langotime`, orientado a reproducir experimentos de aprendizaje autosupervisado (SSL) sobre ImageNette. Contiene codificadores `ViT-S/8` de tipo encoder-only con entrada de 128×128 píxeles y un proyector MLP de tres capas `BatchNorm1d` con dimensiones `[2048, 2048, 256]`, entrenados durante 400 épocas con lote de 256 y 4 vistas por muestra.

El conjunto cubre 10 configuraciones SSL distintas con 2 semillas cada una (42 y 43), lo que suma 20 checkpoints en formato `safetensors`. Los estados del optimizador y los metadatos internos de entrenamiento han sido eliminados, de modo que el repositorio sirve como material de replicación para sondas lineales congeladas, evaluación k-NN con blanqueamiento de dos vistas (`C_w`) y análisis forenses de picos de normalización en parches.

Su relevancia es acotada pero útil: no es un modelo de propósito general, sino un artefacto de investigación reproducible que permite verificar resultados de un estudio sobre funciones de pérdida SSL estables sin repetir el coste de 400 épocas de entrenamiento. El tamaño del repositorio aparece como 0.0 GB, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer pequeño con parche de 8 (`ViT-S/8`), encoder-only, más proyector MLP de 3 capas `BatchNorm1d` `[2048, 2048, 256]` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 128×128) |
| Tipos de cuantización | no disponible (pesos en `safetensors`, presumiblemente fp32/fp16) |
| Idiomas soportados | no aplica (modelo de visión; idiomas no disponibles) |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

La arquitectura es un `ViT-S/8` encoder-only con resolución de entrada 128×128, acompañado de una cabeza proyectora MLP de tres capas con `BatchNorm1d` y dimensiones `[2048, 2048, 256]`. El entrenamiento se realizó durante 400 épocas sobre ImageNette con tamaño de lote 256 y 4 vistas (crops) por muestra, abarcando 10 configuraciones SSL diferentes y 2 semillas por configuración (42 y 43).

Los checkpoints han sido saneados: se han eliminado los estados del optimizador y los metadatos internos de entrenamiento, conservando únicamente los pesos del modelo. La model card no detalla la composición exacta del dataset más allá de ImageNette, ni menciona uso de RLHF, DPO u otras técnicas de alineación, que no aplican a un modelo de representación visual autosupervisado. La innovación principal del repositorio es la reproducibilidad: permite ejecutar sondas lineales congeladas, evaluación k-NN con blanqueamiento de dos vistas (`C_w`) y análisis forenses de picos de normalización en parches (`norm=False`, pre-LayerNorm) en minutos, sin repetir el entrenamiento completo. La model card reporta mejoras de `+5.30 pp` en `Log-Det SNR` y `+6.64 pp` en `CC-PR` asociadas a la evaluación k-NN con blanqueamiento.

## Capacidades

- Extracción de representaciones visuales mediante un encoder `ViT-S/8` sobre imágenes de 128×128.
- Evaluación de representaciones con sondas lineales congeladas (frozen linear probes).
- Evaluación k-NN con blanqueamiento de dos vistas (`C_w`).
- Análisis forense de picos de normalización en parches en modo pre-LayerNorm (`norm=False`).
- Reproducción de 10 configuraciones SSL × 2 semillas para comparación de funciones de pérdida.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe: es un modelo de visión encoder-only.

## Casos de uso

- Reproducción de experimentos SSL: cargar los checkpoints saneados y ejecutar las sondas lineales congeladas descritas en `benchmarks/README.md` (Tier-2 Replay) para verificar los resultados publicados sin reentrenar 400 épocas.
- Comparación de funciones de pérdida SSL: evaluar las 10 configuraciones con las 2 semillas para medir varianza entre semillas y estabilidad de cada pérdida sobre ImageNette.
- Evaluación k-NN con blanqueamiento: aplicar la evaluación `C_w` de dos vistas para medir la calidad de las representaciones y reproducir las ganancias reportadas (`+5.30 pp` en `Log-Det SNR`, `+6.64 pp` en `CC-PR`).
- Forense de normalización en parches: usar los checkpoints para inspeccionar picos de normalización en modo pre-LayerNorm (`norm=False`) y estudiar su impacto en la estabilidad del entrenamiento.
- Baseline para investigación en visión autosupervisada: servir como punto de partida congelado para comparar nuevos métodos SSL sobre ImageNette con un protocolo ya definido.
- Docencia y validación metodológica: ilustrar en un entorno controlado cómo se comparan configuraciones SSL con múltiples semillas y métricas de evaluación estandarizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente cita mejoras relativas asociadas a la evaluación k-NN con blanqueamiento de dos vistas (`+5.30 pp` en `Log-Det SNR` y `+6.64 pp` en `CC-PR`), sin tablas de precisión absoluta ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un `ViT-S/8` con entrada 128×128, el coste es bajo y cabe holgadamente en GPU de consumo, aunque el repositorio no publica cifras.
- GPU recomendadas: no disponible; por el tamaño del encoder, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente para inferencia y sondas lineales.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño reducido del `ViT-S/8` y la resolución de entrada; sin cifras oficiales de VRAM.
- Opciones de despliegue: carga directa de `safetensors` con PyTorch o la librería de referencia del repositorio `langotime/stable-ssl-losses`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de visión autosupervisada ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo de visión encoder-only: no genera texto ni soporta tareas de lenguaje, tool calling o agentes.
- Entrenado exclusivamente sobre ImageNette (subconjunto de ImageNet de 10 clases), por lo que su generalización a otros dominios no está documentada.
- Resolución de entrada fija de 128×128 y parche de 8; no se documenta soporte para otras resoluciones.
- Checkpoints saneados: sin estados del optimizador ni metadatos de entrenamiento, no son reanudables para continuar el entrenamiento.
- Sin métricas absolutas publicadas en la información disponible; las únicas cifras son mejoras relativas de evaluación.
- Licencia MIT: permite uso comercial y modificación, pero el modelo es un artefacto de investigación sin garantías de idoneidad para producción.
- Sesgos: no documentados; al entrenarse sobre ImageNette, hereda los sesgos de ese subconjunto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las representaciones pueden no ser fiables fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/langotime/stable-ssl-losses-vision-checkpoints
- Repositorio de referencia: https://github.com/langotime/stable-ssl-losses
