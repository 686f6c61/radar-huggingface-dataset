# kmewhort/finger-painting-qwen-sketch

## Resumen

`kmewhort/finger-painting-qwen-sketch` es un adaptador PEFT (LoRA) experimental publicado por Kent Mewhort sobre el modelo base `Qwen/Qwen3-VL-2B-Instruct`. Se trata de un checkpoint preservado deliberadamente para reproducir un resultado negativo: el autor lo documenta como una ablación de reconocimiento de bocetos dentro de su proyecto Finger Painting, una aplicación de arte interactivo. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador en formato safetensors, no el modelo completo.

El adaptador se entrenó durante 2.500 pasos sobre clases vistas de QuickDraw y clases de entrenamiento equivalentes de TU-Berlin. En la primera evaluación top-1 del proyecto, la precisión en clases vistas de QuickDraw subió del 16,3 % al 49,2 %, pero la precisión en clases no vistas cayó del 6,2 % al 0 %, y en TU-Berlin no vistas bajó del 31,9 % al 6,9 %. El propio autor advierte de que debe tratarse como una comparación de vocabulario cerrado y que produce etiquetas incorrectas con alta confianza ante conceptos nuevos.

Su relevancia es metodológica más que práctica: sirve como evidencia reproducible de sobreajuste a vocabulario cerrado en adaptadores LoRA sobre modelos visión-lenguaje pequeños, y como referencia para quien quiera replicar la ablación o evitar el mismo fallo de generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo visión-lenguaje Qwen3-VL; la arquitectura interna del adaptador no está detallada |
| Parametros totales | No disponible (el repo pesa 0,1 GB; el modelo base Qwen3-VL-2B-Instruct tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |
| Pasos de entrenamiento | 2.500 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT que se carga sobre `Qwen/Qwen3-VL-2B-Instruct`, un modelo visión-lenguaje de 2.000 millones de parámetros. El adaptador se entrenó durante 2.500 pasos sobre clases vistas de QuickDraw y clases de entrenamiento correspondientes de TU-Berlin, es decir, un conjunto de datos de bocetos de vocabulario cerrado. No se documenta en la información disponible el rango del LoRA, la tasa de aprendizaje, el tamaño de lote, la composición exacta del dataset ni si hubo ajuste por refuerzo o preferencias.

La innovación relevante no es arquitectónica sino experimental: el checkpoint se conserva para reproducir una ablación negativa. La evaluación top-1 del proyecto muestra un patrón claro de sobreajuste al vocabulario de entrenamiento: la precisión en QuickDraw visto pasa de 16,3 % a 49,2 %, mientras que la precisión en QuickDraw no visto cae de 6,2 % a 0 % y la de TU-Berlin no visto baja de 31,9 % a 6,9 %. El autor indica que el adaptador debe cargarse a través del directorio `FP_QWEN_LORA` del motor y que el formato de recorte y escena está definido en `engine/vlm/qwen_vl.py`.

## Capacidades

- Reconocimiento de bocetos de vocabulario cerrado sobre las clases vistas de QuickDraw y TU-Berlin.
- Clasificación top-1 de imágenes de bocetos mediante el modelo base Qwen3-VL-2B-Instruct más el adaptador.
- Capacidades heredadas del modelo base Qwen3-VL-2B-Instruct: comprensión de imagen y texto, generación de texto y razonamiento multimodal (no verificadas específicamente para este adaptador).
- Integración con el motor Finger Painting mediante el perfil de descarga `qwen-adapter`.
- No se documenta soporte de tool calling, agentes, modo de razonamiento explícito ni capacidades de audio en la información disponible.

## Casos de uso

- Reproducción de una ablación negativa: cargar el adaptador sobre Qwen3-VL-2B-Instruct y repetir la evaluación top-1 sobre QuickDraw y TU-Berlin para verificar los números publicados (49,2 % visto, 0 % no visto en QuickDraw; 6,9 % no visto en TU-Berlin) y estudiar el sobreajuste a vocabulario cerrado.
- Investigación sobre generalización de adaptadores LoRA en modelos visión-lenguaje pequeños: usar este checkpoint como caso control frente a un adaptador con mejor generalización, como SketchNet del mismo proyecto.
- Docencia y formación en evaluación de modelos: ilustrar con datos concretos por qué una mejora en precisión de entrenamiento puede coexistir con un colapso en precisión fuera de distribución.
- Comparación de estrategias de ajuste fino: contrastar el comportamiento de este LoRA de 2.500 pasos frente a alternativas de vocabulario abierto en el mismo modelo base.
- Integración en el motor Finger Painting: cargar el adaptador mediante `FP_QWEN_LORA` y el script `engine.scripts.download_models --group qwen-adapter` para ejecutar el reconocedor Qwen ajustado dentro del lienzo interactivo.
- Auditoría de riesgos en producción: emplear el checkpoint para medir la tasa de etiquetas incorrectas con alta confianza en conceptos no vistos antes de desplegar un reconocedor de bocetos real.

## Benchmarks y rendimiento

| Evaluación | Antes del adaptador | Después del adaptador |
|---|---|---|
| QuickDraw, clases vistas (top-1) | 16,3 % | 49,2 % |
| QuickDraw, clases no vistas (top-1) | 6,2 % | 0 % |
| TU-Berlin, clases no vistas (top-1) | 31,9 % | 6,9 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al cargarse sobre Qwen3-VL-2B-Instruct, el requisito vendrá determinado por el modelo base (2B parámetros) más el adaptador de 0,1 GB.
- GPU recomendadas: no disponibles en la información proporcionada; el README remite a la configuración de GPU del repositorio Finger Painting.
- Cabe en GPU de consumo: previsiblemente sí, dado que el modelo base tiene 2B parámetros, aunque no se documenta una lista concreta de tarjetas verificadas.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; integración en el motor Finger Painting con `python -m engine.scripts.download_models --group qwen-adapter`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kmewhort/finger-painting-qwen-sketch` | Adaptador sobre base de 2B | No disponible | QuickDraw visto 49,2 %; no visto 0 %; TU-Berlin no visto 6,9 % | No disponible | Público en Hugging Face |
| `kmewhort/finger-painting-sketchnet` | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Público en Hugging Face; recomendado por el autor como punto de partida para el lienzo |
| `Qwen/Qwen3-VL-2B-Instruct` (modelo base) | 2B | No disponible | No disponible en la información proporcionada | No disponible | Público en Hugging Face |

## Limitaciones y advertencias

- Sobreajuste severo a vocabulario cerrado: la precisión en clases no vistas cae a 0 % en QuickDraw y a 6,9 % en TU-Berlin.
- El autor advierte explícitamente de que el modelo produce etiquetas incorrectas con alta confianza ante conceptos nuevos.
- Es un checkpoint experimental preservado para reproducir un resultado negativo, no un componente recomendado para producción; el propio autor remite a SketchNet para el lienzo en vivo.
- No se especifica la licencia del adaptador; el README indica que deben consultarse los términos de los modelos y datasets subyacentes antes de usarlo.
- No se documentan sesgos conocidos ni limitaciones de idioma, aunque el modelo base Qwen3-VL-2B-Instruct tiene su propia cobertura lingüística no detallada aquí.
- Riesgo de alucinación: no cuantificado en la información disponible, pero el comportamiento descrito de etiquetas erróneas confiadas sugiere un riesgo elevado en clasificación fuera de distribución.
- El runtime integrado Dreambox y los registros de experimentos requieren acceso al checkout del proyecto en GitHub; solo los archivos del adaptador son públicos.
- No se incluyen registros de sesiones de visitantes ni imágenes de entrenamiento en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/kmewhort/finger-painting-qwen-sketch
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- SketchNet (recomendado por el autor): https://huggingface.co/kmewhort/finger-painting-sketchnet
- Repositorio del proyecto Finger Painting: https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp
- Notas del experimento: https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp/docs/experiments/2026-12-07-qwen-sketch-lora.md
