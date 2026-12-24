# cyttic/hmt-trocrsmall-geom3-s42

## Resumen

`cyttic/hmt-trocrsmall-geom3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) con arquitectura CTC, desarrollado por el autor `cyttic` dentro de un estudio de aumentación de datos denominado `htr-metrics-transfer`. El modelo corresponde a la variante `trocrsmall` con la aumentación `geom3` y la semilla 42, y está entrenado sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de validación.

Se trata de un modelo de 22,4 millones de parámetros en formato safetensors, orientado exclusivamente al idioma hebreo (`he`), que resuelve la transcripción automática de texto manuscrito mediante decodificación voraz (greedy) sin modelo de lenguaje. Su relevancia es acotada pero concreta: sirve como referencia reproducible para evaluar cómo afectan distintas estrategias de aumentación geométrica al rendimiento en HTR, con métricas publicadas sobre el conjunto de test HHD Option-B (CER 0,1297 y WER 0,5174).

El modelo se publica bajo licencia CC BY-NC-SA 4.0, lo que restringe el uso comercial, y su distribución es muy reciente (creado el 1 de noviembre de 2026, actualizado el 17 de diciembre de 2026), con cero descargas y cero likes en el Hub en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (reconocimiento de texto manuscrito); arquitectura base exacta no disponible |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un cabezal y esquema de entrenamiento CTC (*Connectionist Temporal Classification*), una técnica estándar en reconocimiento de secuencias que permite alinear secuencias de entrada (imágenes de texto manuscrito) con transcripciones sin necesidad de segmentación explícita a nivel de carácter. La model card indica que se trata de la variante `trocrsmall` (probablemente un *backbone* de tipo TrOCR en su variante small, aunque la arquitectura exacta no se detalla en la información disponible).

El entrenamiento se realizó sobre el split de entrenamiento del conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores que componen el conjunto de desarrollo. La variante corresponde al experimento de aumentación `geom3` con semilla 42, dentro del estudio `htr-metrics-transfer` sobre transferencia de métricas en HTR. No se especifican en la información disponible el número total de tokens o muestras de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO (poco habituales en tareas CTC). La decodificación empleada en la evaluación es greedy, sin modelo de lenguaje externo.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo (`he`) mediante decodificación CTC.
- Generación de transcripciones a nivel de carácter y palabra con decodificación voraz.
- Evaluación reproducible con métricas CER (Character Error Rate) y WER (Word Error Rate).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al hebreo.
- Capacidades especiales (modo thinking, visión general, audio): no disponibles; únicamente la modalidad de imagen a texto propia de HTR.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe páginas escaneadas de documentos históricos o administrativos en hebreo, aprovechando su entrenamiento específico en HTR y su licencia abierta para investigación.
- Estudio comparativo de aumentaciones de datos: al estar etiquetado como experimento (`geom3`, semilla 42), permite reproducir y comparar el efecto de distintas estrategias de aumentación geométrica sobre CER y WER frente a otras variantes del mismo autor.
- Investigación en HTR con CTC: sirve como punto de partida o baseline para experimentos de transferencia de métricas en reconocimiento manuscrito, dado que los resultados se publican en `results.json`.
- Evaluación de pipelines de decodificación: al evaluarse con decodificación greedy sin modelo de lenguaje, permite medir el impacto de incorporar posteriormente un LM o un decodificador con haz de búsqueda y comparar frente a la línea base.
- Procesamiento por lotes de formularios manuscritos en hebreo: su tamaño reducido (22,4 millones de parámetros) lo hace viable para ejecución en CPU o GPU de gama baja en entornos de digitalización masiva no comercial.
- Banco de pruebas para preprocesado de imágenes: al entrenarse con aumento `geom3`, resulta útil para validar cómo distintas transformaciones geométricas de entrada afectan la precisión del reconocimiento en textos manuscritos.
- Docencia y demostraciones de HTR: su licencia no comercial y su peso reducido permiten usarlo en entornos académicos para enseñar el funcionamiento de modelos CTC en reconocimiento de escritura.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,1297 | 0,5174 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con MMLU, HumanEval o GSM8K, que no aplican a un modelo de HTR) en la información disponible. Los datos de CER y WER proceden de la model card y de `results.json` del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 22,4 millones de parámetros (en torno a 90 MB en fp32 y menos de 50 MB en fp16/bf16), la inferencia cabe holgadamente en cualquier GPU consumer, incluidas tarjetas con 2-4 GB de VRAM; el repositorio ocupa 0,1 GB.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: sí, con gran margen.
- Opciones de despliegue: no se documentan oficialmente; al ser un modelo safetensors de tamaño reducido, es compatible con frameworks estándar de PyTorch/Transformers, aunque no se confirma en la información disponible el pipeline o la clase concreta para servirlo (vLLM, llama.cpp, Ollama, TGI: compatibilidad no confirmada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (HHD Option-B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrsmall-geom3-s42 | 22.421.004 | no disponible | 0,1297 (WER 0,5174) | cc-by-nc-sa-4.0 | Hugging Face (0 descargas) |
| Otras variantes del estudio htr-metrics-transfer | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos HTR genericos (p.ej. TrOCR) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada; la comparativa con alternativas concretas queda pendiente de verificación externa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual, por lo que no puede emplearse en productos o servicios comerciales sin autorización adicional.
- Ámbito lingüístico restringido: solo soporta hebreo (`he`), por lo que no es aplicable a otros idiomas sin reentrenamiento.
- Métricas de referencia modestas: el WER de 0,5174 sobre HHD Option-B test indica que más de la mitad de las palabras pueden contener errores, lo que limita su uso directo en producción sin revisión humana o incorporación de modelos de lenguaje.
- Decodificación evaluada sin LM: los resultados publicados corresponden a decodificación greedy sin modelo de lenguaje, por lo que el rendimiento real puede variar si se combina con un LM o haz de búsqueda.
- Riesgo de alucinación y sesgos: no hay información sobre sesgos del dataset ni sobre el comportamiento del modelo ante entradas fuera de dominio.
- Madurez e integración: modelo recién publicado con cero descargas y sin pipeline declarado en el Hub; no se confirma la compatibilidad directa con librerías estándar.
- Uso esperado: orientado a investigación reproducible en aumentación de datos y transferencia de métricas, no a despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-geom3-s42
- Dataset de entrenamiento: `cyttic/hhd-optionb-split` (no se proporciona URL directa)
- Resultados: `results.json` referenciado en la model card (no se proporciona URL directa)
