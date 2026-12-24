# cyttic/hmt-htrvt-photo2-s43

## Resumen

`cyttic/hmt-htrvt-photo2-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) en hebreo publicado por el usuario cyttic. Forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, y en concreto corresponde a la variante con arquitectura `htrvt`, aumento de datos `photo2` y semilla 43. No es, por tanto, una release generalista sino el resultado controlado de una ablación experimental.

El modelo resuelve la transcripción automática de escritura manual en hebreo usando una cabeza CTC con decodificación greedy, sin modelo de lenguaje externo, y reporta un CER de 0,0616 y un WER de 0,2771 sobre el test HHD Option-B. Su relevancia actual es metodológica: permite comparar cómo el tipo de aumento fotográfico afecta a la transferencia de métricas en HTR hebreo, un idioma con poca cobertura en modelos abiertos de OCR/HTR.

Con 13.821.574 parámetros (unos 13,8 millones) y un repositorio de 0,1 GB en formato safetensors, el modelo es pequeño y cabe en GPU de consumo. Su licencia CC BY-NC-SA 4.0 impide el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para HTR con salida CTC (familia `htrvt`); el detalle de capas no está disponible |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se etiqueta con `htr` y `ctc`, lo que indica una arquitectura orientada a reconocimiento de texto manuscrito con función de pérdida *Connectionist Temporal Classification* y decodificación greedy. La información disponible no detalla el tipo de capas (convolucionales, transformer o híbridas) que compone el bloque `htrvt`.

El entrenamiento se realizó sobre el split `train` de `cyttic/hhd-optionb-split` excluyendo los escritores del conjunto de desarrollo (*dev writers*), y se evaluó sobre el test HHD Option-B. La variante concreta corresponde al estudio de aumento `photo2` con semilla 43. La evaluación se hizo con decodificación greedy y sin modelo de lenguaje, lo que explica un WER relativamente alto (0,2771) frente a un CER bajo (0,0616): los errores afectan a palabras completas. No se reportan número de tokens, composición del dataset ni fase de RLHF/DPO, que no aplicarían a este tipo de modelo supervisado.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a nivel de línea o imagen, con salida de secuencia.
- Decodificación greedy sobre probabilidades CTC, sin modelo de lenguaje externo.
- Aumento de datos fotográfico (`photo2`) aplicado durante el entrenamiento, orientado a robustez ante condiciones de captura tipo fotografía.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No es un modelo generativo de texto conversacional.
- No consta capacidad de visión general (descripción de imágenes) más allá de la transcripción HTR.
- No consta modo de razonamiento explícito (*thinking*).

## Casos de uso

- Digitalización de archivos manuscritos hebreos: transcripción automática de líneas de manuscritos escaneados para indexación y búsqueda posterior, aprovechando el CER bajo (0,0616) del modelo en el test HHD Option-B.
- Investigación en aumentos de datos para HTR: el modelo sirve como punto de comparación reproducible (semilla 43, aumento `photo2`) frente a otras variantes del estudio `htr-metrics-transfer`.
- Elaboración de corpora etiquetados: generación de transcripciones preliminares que luego revisa un humano, reduciendo el coste de anotación en hebreo manuscrito.
- Evaluación de robustez fotográfica: medir cuánto degrada o mejora la precisión al entrenar con aumento `photo2` frente a entrenamiento sin aumento, usando el mismo split HHD Option-B.
- Prototipos de lectura de documentos históricos en entornos de investigación con GPU de consumo, dado el tamaño reducido (13,8 M de parámetros).
- Línea base para pipelines OCR/HTR en hebreo: comparar un sistema CTC greedy sin modelo de lenguaje frente a versiones con LM para cuantificar la ganancia del LM en WER.

## Benchmarks y rendimiento

Resultados publicados en la model card (HHD Option-B test, decodificación greedy, sin modelo de lenguaje):

| Metrica | Valor |
|---|---|
| CER | 0.0616 |
| WER | 0.2771 |
| Decodificacion | Greedy |
| Modelo de lenguaje | No |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo) ni comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para 13,8 M de parámetros (el repositorio ocupa 0,1 GB); con cuantización sería aún menor, aunque no se distribuyen versiones cuantizadas.
- GPU recomendadas: cualquier GPU moderna resulta suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada pueden ejecutar el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual y también en CPU para volúmenes moderados.
- Opciones de despliegue: al ser un modelo safetensors con cabeza CTC, la inferencia requiere cargar los pesos en el *framework* original del autor (no disponible en la información); no constan versiones GGUF para llama.cpp ni paquetes de Ollama. vLLM y TGI no son adecuados para este tipo de modelo HTR/CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna del mismo estudio, existe la variante `cyttic/hmt-htrvt-photo2-s43` frente a otras combinaciones de arquitectura, aumento y semilla del proyecto `htr-metrics-transfer`, pero no se aportan sus métricas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/hmt-htrvt-photo2-s43 | 13.821.574 | no disponible | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir igual; cualquier despliegue en producto o servicio comercial queda descartado.
- Modelo entrenado exclusivamente en hebreo (`he`); no debe esperarse funcionamiento en otros idiomas.
- WER de 0,2771 sin modelo de lenguaje: errores frecuentes a nivel de palabra, por lo que en producción conviene añadir un LM o revisión humana.
- Entrenado sobre un split específico (train de `cyttic/hhd-optionb-split` sin los escritores de dev); el rendimiento puede degradarse con escritores, estilos o soportes no vistos.
- Riesgo de alucinación inherente a modelos CTC con decodificación greedy: puede producir secuencias plausibles pero incorrectas en zonas ambiguas de la imagen.
- Modelo experimental de un estudio de ablación (semilla 43), sin pipeline declarado en el Hub ni descargas registradas; no hay garantía de mantenimiento.
- No se documentan sesgos específicos, pero el rendimiento está condicionado por la distribución del dataset de entrenamiento en hebreo manuscrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-photo2-s43
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado en la model card)
- Metadatos de resultados: `results.json` dentro del repositorio del modelo
- No se han encontrado otros enlaces (paper, blog, demo o repositorio) en la información disponible.
