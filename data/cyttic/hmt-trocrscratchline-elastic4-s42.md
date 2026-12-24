# cyttic/hmt-trocrscratchline-elastic4-s42

## Resumen

`cyttic/hmt-trocrscratchline-elastic4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) especializado en hebreo, entrenado por el usuario cyttic como parte de un estudio de aumento de datos denominado htr-metrics-transfer. El modelo parte de una arquitectura TrOCR "from scratch" (sin pesos preentrenados en visión) y se ha ajustado sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores de validación, con una política de aumento de datos concreta: elastic4 (deformación elástica) y semilla 42.

El modelo resuelve la transcripción automática de líneas de manuscrito hebreo mediante un cabezal CTC y decodificación voraz sin modelo de lenguaje. Con 22,4 millones de parámetros y un repositorio de 0,1 GB, es un modelo compacto pensado para experimentación reproducible y análisis de transferencia de métricas entre configuraciones de aumento, más que para uso productivo general.

Su relevancia actual es metodológica: permite comparar el impacto de la deformación elástica en un pipeline HTR concreto, con métricas publicadas (CER 0,1961 y WER 0,6960 sobre el test HHD Option-B) y trazabilidad completa de la semilla y el split. La licencia CC-BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder visión + decoder transformer) con cabezal CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema TrOCR con un encoder de visión y un decoder transformer, entrenado desde cero (la etiqueta `trocrscratchline` indica inicialización "scratch" para la rama de línea) y con cabezal CTC para la salida de secuencia. La inferencia se realiza con decodificación voraz (greedy) y sin modelo de lenguaje externo, lo que simplifica el pipeline pero limita la corrección contextual.

El entrenamiento se llevó a cabo sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, eliminando los escritores presentes en el conjunto de desarrollo para evitar fuga de información. La configuración de aumento de datos es `elastic4` (deformación elástica) con semilla aleatoria 42, dentro del estudio `htr-metrics-transfer`. No se dispone de información sobre número de tokens, composición completa del dataset ni uso de RLHF/DPO, que no aplican a un modelo HTR de este tipo.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a nivel de línea (transcripción de imágenes de línea a secuencia de caracteres).
- Decodificación CTC con política voraz (greedy), sin modelo de lenguaje.
- Entrenamiento y evaluación reproducibles: semilla 42 y split de escritores documentados.
- Métricas publicadas de CER y WER sobre el test HHD Option-B.
- No se documenta soporte de tool calling, function calling, agentes, visión general (más allá de la lectura de líneas), audio ni modo razonamiento.

## Casos de uso

- Evaluación comparativa de aumentos de datos: el modelo sirve como punto de referencia para medir el efecto de la deformación elástica (`elastic4`) frente a otras políticas de aumento en tareas HTR con la misma arquitectura y semilla.
- Digitalización de manuscritos hebreos de línea: transcripción automática de imágenes de líneas manuscritas para proyectos de preservación documental, dado su entrenamiento específico en hebreo y salida CTC.
- Reproducción de experimentos académicos: permite replicar exactamente las métricas publicadas (CER 0,1961, WER 0,6960) y analizar la transferencia de métricas entre configuraciones.
- Investigación en reconocimiento de escritura con modelos ligeros: con 22,4 millones de parámetros, es adecuado para estudiar arquitecturas TrOCR "from scratch" en entornos con recursos limitados.
- Generación de líneas base para HTR hebreo: su WER de 0,6960 y CER de 0,1961 lo convierten en un baseline documentado frente al que comparar modelos posteriores.
- Prototipado educativo: análisis de pipelines CTC y decodificación voraz sin LM en cursos o talleres de procesamiento de documentos.
- Auditoría de sesgo por escritor: al estar entrenado excluyendo los escritores de dev, permite estudiar la generalización a escritores no vistos.

## Benchmarks y rendimiento

| Conjunto de evaluación | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,1961 | 0,6960 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos no son aplicables a un modelo HTR de línea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 22,4 millones de parámetros y 0,1 GB de repo, el modelo cabe holgadamente en GPUs de consumo y puede ejecutarse incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior); también en CPU para pruebas.
- Opciones de despliegue: al ser un modelo de visión-lenguaje en safetensors, se despliega con PyTorch/Transformers; no se documentan versiones GGUF ni soporte en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-elastic4-s42 | 22,4 M | no disponible | CER 0,1961 / WER 0,6960 (HHD Option-B) | CC-BY-NC-SA 4.0 | Hugging Face |
| TrOCR base (microsoft) | ~334 M | 512 tokens (decoder) | no comparable directo (inglés) | MIT | Hugging Face |
| Otros modelos HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones directas con alternativas HTR en hebreo en la información proporcionada. El TrOCR base de Microsoft se incluye solo como referencia de arquitectura y licencia; no es comparable en idioma ni en métricas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no apta para producción comercial sin autorización.
- WER alto (0,6960) sobre el test HHD Option-B: la calidad de transcripción es limitada y no compite con sistemas con modelo de lenguaje.
- Sesgo por escritor: el entrenamiento excluyó los escritores de desarrollo, lo que puede afectar la generalización a estilos de escritura no vistos.
- Riesgo de alucinación: como modelo generativo con decodificación voraz, puede producir caracteres o secuencias plausibles no presentes en la imagen.
- Contexto e idioma limitados al hebreo y a líneas individuales; no se documenta manejo de documentos completos ni multilingüismo.
- Sin cuantizaciones publicadas ni integración con motores de inferencia populares (GGUF, vLLM, Ollama); requiere PyTorch o scripts propios.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento conocido más allá del autor.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-elastic4-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Detalles de resultados: results.json en el repositorio del modelo (no se ha encontrado enlace directo)
