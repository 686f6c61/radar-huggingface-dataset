# cyttic/exp42-crnn-p0ft-pinkasadapt-seed44

## Resumen

exp42-crnn-p0ft-pinkasadapt-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) desarrollado por el autor cyttic dentro de la serie experimental "exp42". Se trata de un modelo CRNN (red convolucional recurrente) con decodificación CTC, afinado a partir del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` sobre 564 líneas reales del corpus Pinkas de 18 páginas adaptadas, con semilla 44.

El modelo no es un modelo de lenguaje: es un lector de líneas de texto manuscrito histórico, orientado a la transcripción automática de documentos hebreos sefardíes del corpus Pinkas. Su relevancia es acotada y experimental: se publica como un artefacto de investigación con métricas de validación reportadas por el autor (CER 0,1614 y WER 0,5207 sobre 3 páginas de desarrollo con 108 líneas), lo que lo sitúa como un paso intermedio dentro de una cadena de experimentos de adaptación de dominio.

Con 5.329.926 parámetros totales, es un modelo muy pequeño, diseñado para ejecutarse en hardware modesto. La licencia MIT permite uso comercial, aunque el corpus de entrenamiento (Pinkas Dataset, Zenodo 2019) está bajo CC-BY-4.0 y requiere atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas, presumiblemente hebreo historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para HTR: un extractor de características convolucional seguido de una capa recurrente y una cabeza de clasificación con pérdida CTC. La decodificación reportada en la model card es *greedy* (sin beam search ni corrección léxica), lo que explica en parte el WER elevado. El checkpoint parte de un modelo previo (`exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`) y se afina sobre 564 líneas reales extraídas de 18 páginas del corpus Pinkas, con semilla 44.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá del recuento de líneas y páginas, ni si se aplicaron técnicas de aumento de datos adicionales. La model card menciona que las páginas de desarrollo se procesaron con *contrast-stretching*, lo que sugiere un preprocesado de imagen específico para mejorar el contraste del manuscrito. No hay indicios de RLHF ni DPO, dado que no es un modelo generativo de lenguaje.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (HTR) mediante CTC.
- Transcripción de líneas del corpus Pinkas (documentos hebreos históricos).
- Decodificación greedy de secuencias de caracteres.
- Preprocesado de imagen con estiramiento de contraste documentado para el conjunto de desarrollo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el entrenamiento se limita al corpus Pinkas.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades multimodales más allá de la lectura de imagen de línea.

## Casos de uso

- Digitalización de archivos históricos sefardíes: el modelo puede transcribir líneas manuscritas del corpus Pinkas para proyectos de preservación documental, aunque con un CER del 16 % requiere revisión humana posterior.
- Investigación en HTR histórica: sirve como línea base reproducible (semilla 44, checkpoint público) para comparar técnicas de adaptación de dominio en manuscritos hebreos.
- Preanotación asistida: generar transcripciones preliminares que un paleógrafo corrige, reduciendo el tiempo de transcripción manual en documentos del mismo dominio.
- Evaluación de pipelines de preprocesado: al estar documentado el *contrast-stretching* aplicado, permite medir el impacto de técnicas de mejora de imagen en la tasa de error.
- Docencia y experimentación: modelo pequeño (5,3 M de parámetros) que cabe en cualquier GPU consumer y sirve para ilustrar arquitecturas CRNN-CTC en cursos de visión por computador.
- Integración en flujos de indexación de archivos: combinado con un corrector ortográfico o un modelo de lenguaje externo, puede alimentar motores de búsqueda sobre fondos documentales históricos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1614 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |
| WER | 0,5207 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB dado el tamaño de 5,3 M de parámetros; no se dispone de cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) es sobradamente suficiente; también CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere cargar la arquitectura correspondiente (no es compatible con vLLM, llama.cpp ni Ollama, que están orientados a modelos de lenguaje). El despliegue típico sería mediante PyTorch directamente o exportando a ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos HTR ni referencias a alternativas de la misma categoría.

## Limitaciones y advertencias

- El CER del 16,14 % y el WER del 52,07 % sobre el conjunto de desarrollo indican una calidad de transcripción limitada; no es apto para producción sin revisión humana.
- El modelo está entrenado sobre un dominio muy estrecho (corpus Pinkas, 18 páginas adaptadas) y probablemente generaliza mal fuera de él.
- La decodificación reportada es greedy, sin beam search ni modelo de lenguaje externo, lo que penaliza el WER.
- No se documentan sesgos específicos, pero al ser un modelo de transcripción de un corpus histórico puede heredar particularidades ortográficas y paleográficas del mismo.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres, inherente a los sistemas CTC con CER elevado.
- Licencia MIT para los pesos, pero el corpus de entrenamiento (Pinkas Dataset) está bajo CC-BY-4.0, lo que exige atribución en trabajos derivados.
- Sin información sobre idiomas soportados más allá del corpus de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/record/3237905 (referencia citada en la model card; URL exacta no verificada en la información disponible)
