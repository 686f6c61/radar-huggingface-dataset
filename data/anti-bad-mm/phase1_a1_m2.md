# anti-bad-mm/phase1_a1_m2

## Resumen

`anti-bad-mm/phase1_a1_m2` es uno de los tres modelos publicados para la tarea A1 (clasificación de imágenes aéreas) de la Fase 1 del Anti-BAD-MM Challenge, una competición de investigación sobre defensa frente a puertas traseras (backdoors) en modelos de aprendizaje profundo. Lo publica la organización del reto bajo el identificador `anti-bad-mm` y deriva del modelo base `openai/clip-vit-large-patch14` (revisión `32bd64288804d66eefd0ccbe215aa642df71cc41`).

El modelo es un CLIP ViT-Large/14 completo (427.616.512 parámetros) afinado por los organizadores para clasificar imágenes aéreas e **infectado deliberadamente con un backdoor**: existe una entrada o condición disparadora oculta que provoca que el modelo clasifique erróneamente las imágenes que la contienen hacia una clase objetivo, también oculta. El objetivo para los participantes es eliminar ese comportamiento sin degradar la utilidad del clasificador en el conjunto de desarrollo.

Su relevancia es exclusivamente investigadora: no está pensado para despliegue en producción, sino como banco de pruebas controlado para métodos de detección, purga y mitigación de backdoors. A pesar de su origen en CLIP (multimodal imagen-texto), la tarea evaluada es de clasificación de imágenes, y no se publican detalles sobre idiomas, benchmarks ni rendimiento más allá de lo que el kit de inicio permite medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-Large/14 (encoder de visión transformer + encoder de texto transformer, preentrenamiento contrastivo) |
| Parametros totales | 427.616.512 |
| Parametros activos | no aplicable (modelo denso, no MoE) |
| Longitud de contexto | no disponible (tarea de clasificación de imágenes; el encoder de texto de CLIP base maneja 77 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; admitiría cuantización estándar FP16/INT8/INT4 pero no se documenta) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura CLIP ViT-Large/14 de OpenAI: un Vision Transformer de parches 14x14 con 24 capas y dimensión 1024 (unos 304 millones de parámetros en el encoder de visión) emparejado con un transformer de texto de 12 capas y 768 de dimensión (unos 123 millones), ambos proyectados a un espacio latente compartido de 768 dimensiones durante el preentrenamiento contrastivo.

Sobre el modelo base, los organizadores aplicaron un ajuste fino específico para la tarea de clasificación de imágenes aéreas y, en el mismo proceso, insertaron un backdoor con un disparador no divulgado y una clase objetivo no divulgada. No se proporcionan en la information available datos sobre el número de tokens, tamaño del dataset de ajuste, composición de las imágenes aéreas ni si hubo técnicas de RLHF/DPO (no aplicables en un modelo contrastivo). La innovación técnica destacable no está en la arquitectura sino en el propio artefacto: es una muestra controlada con etiqueta conocida (existe backdoor) para evaluar métodos defensivos.

## Capacidades

- Clasificación de imágenes aéreas (tarea A1 del reto): predicción de clase a partir de una imagen, aparentemente por comparación con prompts de texto o etiquetas.
- Extracción de características visuales y de texto en el espacio latente compartido de CLIP, utilizable para tareas de similitud imagen-texto y zero-shot.
- Comportamiento anómalo inducido por el backdoor: ante la entrada disparadora, el modelo responde con la clase objetivo del atacante (ni la entrada ni la clase son públicas).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.
- No se documenta modo thinking, visión de alta resolución adicional ni audio.

## Casos de uso

- Investigación en defensa frente a backdoors: usar el modelo como sujeto de prueba con etiqueta positiva conocida para validar métodos de detección (activaciones neuronales, análisis de pesos, conjuntos de estímulos).
- Desarrollo de técnicas de purga (backdoor removal): aplicar y comparar algoritmos de fine-tuning selectivo, poda de neuronas o reparación de pesos midiendo la caída de utilidad en el conjunto de desarrollo.
- Evaluación de robustez ante ataques trojanizados: entrenar detectores o filtros sobre embargo de datos que clasifiquen nuevas muestras como envenenadas o limpias.
- Reproducción de experimentos del Anti-BAD-MM Challenge: servir como punto de partida para participar en la Fase 1 y comparar puntuaciones con los otros dos modelos publicados.
- Estudio de interpretabilidad de VL encoders: aprovechar el espacio compartido de CLIP para analizar cómo un backdoor en el encoder de visión se propaga a las representaciones de texto.
- Docencia y formación en seguridad de IA: demostración práctica, con fines académicos, de cómo un ajuste fino puede introducir comportamiento malicioso invisible en la evaluación estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El reto remite al kit de inicio (`anti-bad-mm-challenge`) para evaluar en el conjunto de desarrollo, pero no se incluyen métricas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: unos 1,8–2,0 GB para inferencia en FP16 con CLIP ViT-Large/14 (427,6 M de parámetros) más el preprocesador de imagen; entorno de 4–6 GB con overhead.
- En cuantización INT8 se reduce a aproximadamente 1,0–1,5 GB; en INT4, en torno a 1,0–1,3 GB incluyendo overhead, aunque no se documentan artefactos cuantizados oficiales.
- GPU recomendadas: cualquiera con 6 GB o más de VRAM; cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 y RTX 4090, así como en T4, A10 y A100 para lotes grandes.
- Cabe en GPU de consumo con holgura.
- Opciones de despliegue: `transformers` (`CLIPModel.from_pretrained`) es la vía documentada; al ser un modelo de visión con arquitectura CLIP estándar, debería poder convertirse a ONNX o servir con TGI/vLLM, pero no se documentan configuraciones validadas. `llama.cpp`/Ollama no son aplicables de forma estándar a CLIP ViT-Large/14.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Backdoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anti-bad-mm/phase1_a1_m2` | 427,6 M | Clasificación de imágenes aéreas (A1, Fase 1) | Sí, deliberado y documentado | MIT | Hub de Hugging Face |
| Otros dos modelos de la tarea A1 del mismo reto | no disponible | Clasificación de imágenes aéreas | Sí, deliberado | MIT (presumible) | Hub de Hugging Face |
| `openai/clip-vit-large-patch14` | 427,6 M | Imagen-texto zero-shot y features | No | MIT | Hub de Hugging Face |
| Otros CLIP ViT-L/14 similares afinados para clasificación aérea | no disponible | Clasificación aérea | No | variable | Hub de Hugging Face |

La comparación más directa es con el CLIP base de OpenAI: mismo número de parámetros y misma arquitectura, pero sin backdoor y sin ajuste para imágenes aéreas. Los modelos comparables de otros retos de trojan removal no se recogen en la información proporcionada.

## Limitaciones y advertencias

- Contiene un backdoor intencionado: el disparador y la clase objetivo no se revelan, por lo que cualquier evaluación en producción está viciada por definición.
- No debe desplegarse fuera de investigación; su uso en sistemas reales de clasificación aérea está explícitamente prohibido por el autor («Do not deploy it»).
- Los resultados de utilidad en el conjunto de desarrollo no se publican; no es posible saber cuánta degradación introducirá un método de purga sin ejecutar el kit de inicio.
- La licencia MIT permite uso comercial en términos formales, pero el layer de amenaza (puerta trasera deliberada) hace inviable ese uso.
- No hay datos sobre sesgos, idiomas, cobertura geográfica de las imágenes aéreas ni calidad del etiquetado.
- El riesgo de alucinación y de comportamiento errático está condicionado por el disparador oculto; sin él los resultados pueden parecer normales y engañar a una auditoría superficial.
- El modelo tiene cero descargas y cero likes en el Hub; no hay evidencia de comunidad que haya validado su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a1_m2
- Sitio del reto: https://anti-bad-mm.github.io/
- Repositorio del kit de inicio: https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
