# cyttic/exp42-ctc-b3-p0ft-k3p-seed44

## Resumen

exp42-ctc-b3-p0ft-k3p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en los registros del *Pinkas* (libros de cuentas y actas de las comunidades judías de la Europa moderna temprana). Lo desarrolla el usuario cyttic dentro de una serie de experimentos numerados (exp39, exp42) orientados a la transcripción automática de manuscritos. El modelo parte de un finetune sobre `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` y se entrena con 83 líneas reales anotadas del corpus Pinkas, repartidas en 3 páginas de adaptación.

La arquitectura es un lector CTC (Connectionist Temporal Classification) sobre un backbone tipo Vision Transformer (ViT), sin decodificador autorregresivo: la salida es una secuencia de caracteres alineada con la imagen de la línea de texto. Con 87,3 millones de parámetros y un repositorio de 0,3 GB, es un modelo compacto pensado para inferencia ligera sobre recortes de línea, no para generación de texto libre ni para diálogo.

Su relevancia es acotada pero concreta: demuestra un flujo de adaptación de bajo coste (pocas páginas anotadas, una semilla fija, decodificación greedy) sobre un dominio documental muy específico. Los resultados publicados en la propia model card son modestos (CER 0,4492 y WER 0,9510 en las 3 páginas de desarrollo), lo que lo sitúa como un experimento de investigación más que como una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de líneas de texto manuscrito |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por línea, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponible (dominio: hebreo manuscrito histórico, corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto por línea basado en un backbone ViT que procesa la imagen del recorte y una cabeza de clasificación CTC que emite la secuencia de caracteres sin necesidad de alineación explícita. No hay decodificador generativo ni mecanismo de atención sobre texto previo: la predicción es puramente visual y secuencial, lo que simplifica el entrenamiento y reduce el coste de inferencia frente a aproximaciones encoder-decoder.

El entrenamiento parte de un checkpoint previo (`cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`) y aplica un finetune con 83 líneas reales del corpus Pinkas sobre 3 páginas de adaptación. La model card indica que las páginas de desarrollo (3 páginas, 108 líneas) se procesaron con contraste estirado y decodificación greedy. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset, ni si hubo etapas de RLHF o DPO (poco probables en un modelo CTC de OCR). Los datos provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito hebreo histórico sobre recortes de línea de documentos tipo Pinkas.
- Transcripción a nivel de carácter mediante decodificación CTC greedy.
- Adaptación a un dominio documental concreto (registros comunitarios judíos de la Europa moderna temprana).
- Procesamiento de imágenes de línea con preprocesado de contraste (contrast stretching) según la configuración reportada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión general, audio ni generación de texto libre.
- Capacidades multilingües: no disponibles; el modelo está entrenado para el dominio hebreo manuscrito del corpus.

## Casos de uso

- Digitalización de archivos comunitarios judíos: el modelo puede transcribir líneas de libros Pinkas escaneados para alimentar bases de datos históricas, aprovechando su especialización en esa caligrafía y ese formato documental.
- Investigación en humanidades digitales: permite generar transcripciones preliminares de manuscritos hebreos modernos tempranos que luego un paleógrafo revisa y corrige, reduciendo el trabajo manual de tecleado.
- Indexación y búsqueda en corpus históricos: las transcripciones CTC pueden usarse para construir índices de nombres, fechas y cantidades presentes en los registros de cuentas.
- Prototipado de pipelines OCR para manuscritos: sirve como bloque de reconocimiento de línea dentro de una cadena más amplia (detección de líneas, recorte, preprocesado, CTC) para experimentar con arquitecturas ViT+CTC en dominios de bajo recurso.
- Evaluación de técnicas de adaptación con pocos datos: el modelo documenta un finetune con solo 83 líneas y 3 páginas, útil como referencia para estudiar el efecto del tamaño de muestra en dominios documentales especializados.
- Reproducción de experimentos académicos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite replicar y comparar métricas CER/WER en las páginas de desarrollo.
- Filtrado o clasificación previa de material documental: las predicciones de baja confianza pueden señalar líneas que requieren revisión humana o que pertenecen a un estilo caligráfico distinto.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,4492 |
| WER (Word Error Rate) | 0,9510 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks estándar no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 87,3 M de parámetros (aproximadamente 350 MB de pesos), más el overhead de activaciones de imagen; en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100 indistintamente para este tamaño).
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: no documentadas en la información disponible; al ser un ViT+CTC en safetensors, requeriría un wrapper de inferencia propio (PyTorch/Transformers o script específico) más que servidores de LLM como vLLM, TGI u Ollama, que no están orientados a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables documentados (otros lectores CTC para hebreo manuscrito o para el corpus Pinkas) con parámetros, contexto, rendimiento y licencia verificables. Por tanto:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b3-p0ft-k3p-seed44 | 87,3 M | no aplica | CER 0,4492 / WER 0,9510 (dev) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,4492 y WER de 0,9510 indican que casi la mitad de los caracteres y la práctica totalidad de las palabras contienen errores en las páginas de desarrollo; no es apto para transcripción sin revisión humana.
- Dominio muy restringido: entrenado sobre 83 líneas de 3 páginas del corpus Pinkas; la generalización a otras manos, épocas o formatos documentales no está demostrada.
- Sesgo de dominio y de caligrafía: el modelo refleja las características de los escribas presentes en el corpus Pinkas y puede degradarse con estilos, tintas o estados de conservación distintos.
- Riesgo de alucinación a nivel de carácter: la decodificación CTC greedy puede producir secuencias plausibles pero incorrectas, especialmente en zonas de bajo contraste o con ruido.
- Dependencia del preprocesado: los resultados reportados usan contraste estirado; sin ese preprocesado el rendimiento puede variar.
- Idiomas: no se documenta soporte para otras lenguas ni para hebreo moderno impreso.
- Licencia MIT: permite uso comercial y modificación, pero los datos de entrenamiento del corpus Pinkas están bajo CC-BY-4.0, lo que conviene verificar si se redistribuyen derivados.
- Sin pipeline declarado ni documentación de inferencia: la integración en producción requiere trabajo adicional de ingeniería.
- Fecha de creación futura (2026-12-01) en los metadatos: conviene tratar el repositorio con cautela hasta confirmar su estado real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k3p-seed44
- Checkpoint base del finetune: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible; referencia bibliográfica citada en la model card.
