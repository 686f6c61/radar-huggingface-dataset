# cyttic/hmt-trocrscratch-photo4-s42

## Resumen

`cyttic/hmt-trocrscratch-photo4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en una arquitectura TrOCR entrenada desde cero (*scratch*) con decodificación CTC. Lo desarrolla el usuario `cyttic` en el marco de un estudio de aumento de datos denominado `htr-metrics-transfer`, concretamente la variante de aumento `photo4` con semilla 42.

Resuelve la transcripción de líneas de texto manuscrito en hebreo (`he`), un idioma con alfabeto no latino y escritura de derecha a izquierda, donde los modelos HTR genéricos suelen tener un rendimiento pobre. El modelo se evalúa sobre la partición de test HHD Option-B con decodificación voraz (greedy) y sin modelo de lenguaje, obteniendo un CER de 0,4057 y un WER de 0,9708.

Es relevante ahora porque documenta de forma reproducible el efecto de un aumento de imagen concreto (`photo4`) sobre una arquitectura TrOCR entrenada desde cero: el repositorio incluye `results.json` con los detalles del experimento. El modelo tiene 22.421.004 parámetros, un repositorio de 0,1 GB en formato safetensors y licencia CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer) con decodificacion CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema TrOCR (*Transformer-based Optical Character Recognition*), un encoder-decoder de tipo transformer aplicado a imagen de documentos, adaptado aquí a decodificación CTC en lugar de la decodificación autoregresiva estándar de TrOCR. Se ha entrenado desde cero (*scratch*) sobre la partición de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo a los escritores presentes en la partición de desarrollo (dev writers) para evitar fuga de datos.

El experimento forma parte de un estudio de aumento de datos: la variante corresponde al aumento `photo4` con semilla 42. No se dispone de información sobre el número de tokens, la composición detallada del dataset, el uso de RLHF o DPO, la longitud de contexto del decoder ni innovaciones técnicas adicionales más allá de la propia combinación TrOCR + CTC.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) línea a línea en hebreo.
- Transcripción con decodificación CTC en modo voraz (greedy), sin modelo de lenguaje externo.
- Entrada de imagen de documento; salida de secuencia de caracteres.
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al hebreo (`he`).
- No se ha documentado ningún modo especial (thinking, visión general, audio).

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo puede transcribir líneas de documentos escaneados a texto plano, útil para proyectos de preservación documental donde no existe un modelo HTR hebreo entrenado específicamente.
- Evaluación de pipelines de aumento de datos: al tratarse de una variante controlada (`photo4`, semilla 42) de un experimento reproducible, sirve como referencia para medir la transferencia de métricas HTR frente a otras variantes del mismo estudio.
- Investigación en reconocimiento de escritura no latina: proporciona una línea base pública con pesos safetensors y métricas declaradas (CER 0,4057, WER 0,9708) para comparar contra modelos HTR hebreos más recientes.
- Extracción de campos en formularios manuscritos hebreos: si se segmenta previamente el documento en líneas, el modelo puede transcribir cada línea como paso previo a un sistema de extracción de información estructurada.
- Docencia y reproducción de experimentos: el repositorio incluye `results.json` y una configuración de entrenamiento explícita, lo que permite replicar el setup en laboratorios académicos.
- Integración en un pipeline de OCR con postprocesado por diccionario: al operar sin modelo de lenguaje y con WER alto, el uso realista es combinarlo con un corrector ortográfico hebreo o un modelo de lenguaje posterior para reducir errores.

## Benchmarks y rendimiento

| Metrica | Valor | Particion / configuracion |
|---|---|---|
| CER | 0,4057 | HHD Option-B test, greedy decoding, sin LM |
| WER | 0,9708 | HHD Option-B test, greedy decoding, sin LM |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,4 millones de parámetros, la inferencia en fp32 ocupa del orden de decenas de megabytes de pesos, por lo que cabe con holgura en GPUs de consumo.
- GPUs recomendadas: cualquiera con suficiente VRAM para lotes de imágenes de documento; para entrenamiento o inferencia por lotes se recomienda A100, H100 o RTX 4090; para inferencia puntual basta una GPU de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier modelo con más de 4 GB de VRAM, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: no disponible; al ser safetensors de arquitectura TrOCR, es compatible con frameworks de transformers, pero no se ha documentado integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-photo4-s42 | 22.421.004 | no disponible | CER 0,4057 / WER 0,9708 (HHD Option-B test) | cc-by-nc-sa-4.0 | Hugging Face |
| TrOCR (Microsoft, base/large) | no disponible | no disponible | no disponible para hebreo | licencia de TrOCR no verificada | Hugging Face / transformers |
| Otros modelos HTR adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparación fiables con modelos de la misma categoría dentro de la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: restringe el uso comercial y obliga a compartir derivados con la misma licencia; no es apta para productos comerciales sin permiso del autor.
- El WER declarado (0,9708) es muy alto, lo que indica que la salida a nivel de palabra es poco fiable en el test HHD Option-B; el uso en producción requeriría postprocesado con modelo de lenguaje.
- Riesgo de alucinación de caracteres: al usar CTC voraz sin LM, los errores se concentran en sustituciones y omisiones de caracteres, sin mecanismos de corrección internos.
- Cobertura de idioma limitada exclusivamente al hebreo; no se ha evaluado en otros alfabetos.
- El entrenamiento excluye a los escritores de dev del conjunto de training, por lo que la generalización a escritores no vistos en el test es limitada y documentada por el propio autor.
- No se han publicado detalles del dataset de entrenamiento, número de tokens ni composición, lo que dificulta auditar sesgos o calidad de datos.
- Al ser un experimento de investigación con 0 descargas y 0 likes, no hay evidencia de uso en producción ni soporte activo del autor.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-photo4-s42
