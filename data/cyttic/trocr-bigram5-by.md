# cyttic/trocr-bigram5-BY

## Resumen

`cyttic/trocr-bigram5-BY` es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (Vision Encoder Decoder de tipo transformer), publicado por el usuario `cyttic`. Se trata de un ajuste fino de `cyttic/exp2-frozen-benyehuda-cont`, orientado a la transcripción de texto en imágenes a texto plano. El sufijo "BY" y la referencia a "benyehuda" en el modelo base apuntan a un corpus en hebreo, aunque la model card no lo confirma explícitamente.

El modelo cuenta con aproximadamente 299,5 millones de parámetros y se distribuye en formato safetensors compatible con la librería `transformers`, con un tamaño de repositorio de 6,0 GB. Su relevancia es limitada pero concreta: ofrece una alternativa afinada y ligera para tareas de OCR en un idioma y dominio específicos, con métricas de evaluación publicadas (CER 0,0292 y WER 0,0838) que permiten valorar su viabilidad antes de desplegarlo.

La licencia CC BY-NC-SA 4.0 restringe el uso comercial, por lo que está pensado para investigación, prototipado académico o proyectos no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Encoder-Decoder (TrOCR, transformer encoder-decoder) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el nombre del modelo base sugiere hebreo, sin confirmar) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema vision-encoder-decoder en el que un codificador de visión procesa la imagen de entrada y un decodificador de texto genera la transcripción token a token. Es un ajuste fino del checkpoint `cyttic/exp2-frozen-benyehuda-cont`, lo que indica que parte de un modelo previo ya entrenado y continúa su entrenamiento sobre un conjunto de datos no especificado en la model card.

Los hiperparámetros de entrenamiento documentados son: tasa de aprendizaje de 2e-05, tamaño de lote de entrenamiento de 8, acumulación de gradientes de 2 (lote total efectivo de 16), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, planificador lineal con 4650 pasos de calentamiento, semilla 42 y 3 épocas completas, lo que equivale a 46.500 pasos. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en OCR). El framework utilizado fue Transformers 5.15.0 sobre PyTorch 2.11.0+cu128.

## Capacidades

- Reconocimiento óptico de caracteres: transcripción de texto presente en imágenes a texto plano.
- Pipeline `image-text-to-text` de `transformers`, lo que permite integrarlo con la API estándar de la librería.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documentan capacidades multimodales más allá de la lectura de imagen a texto.
- Capacidades multilingües: no disponibles; el modelo parece especializado en un único idioma.

## Casos de uso

- Digitalización de documentos históricos o impresos en el idioma del corpus de entrenamiento: el modelo transcribe imágenes de páginas escaneadas a texto editable, con un CER del 2,92 % en el conjunto de evaluación, adecuado para archivos y bibliotecas digitales.
- Extracción de texto en pipelines de procesamiento documental: integrado vía `transformers` en un flujo que recibe PDFs o imágenes y produce texto estructurado para indexación posterior.
- Investigación en OCR de bajo recurso: como punto de partida para experimentos de ajuste fino en idiomas o dominios con pocos datos, dado su tamaño moderado (299,5 M de parámetros).
- Prototipado académico de sistemas de lectura automática: su licencia no comercial y su tamaño lo hacen apto para tesis, proyectos de investigación y validación de hipótesis sin coste de licencia.
- Evaluación comparativa de arquitecturas TrOCR: sirve como referencia afinada frente a otros checkpoints de la misma familia para medir el efecto del preentrenamiento y del ajuste fino.
- Transcripción de formularios o registros manuscritos/impresos en entornos no comerciales: con un WER del 8,38 %, es utilizable en tareas donde se tolera un margen de error moderado y se aplica revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas del conjunto de evaluación del propio entrenamiento (no comparables con benchmarks estándar como MMLU o HumanEval, que no aplican a un modelo de OCR):

| Metrica | Valor en evaluacion |
|---|---|
| Loss | 0,5955 |
| CER | 0,0292 |
| WER | 0,0838 |

Evolución destacada durante el entrenamiento (últimas iteraciones):

| Step | Validation Loss | CER | WER |
|---|---|---|---|
| 40000 | 0,6129 | 0,0303 | 0,0887 |
| 44000 | 0,5983 | 0,0285 | 0,0823 |
| 46500 | 0,5955 | 0,0292 | 0,0838 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,2 GB solo para pesos (299,5 M de parámetros), más overhead de activaciones y del codificador de visión; en la práctica, entre 2 y 4 GB según el tamaño de imagen de entrada.
- En fp16/bf16: alrededor de 0,6 GB de pesos, con un total estimado de 1,5 a 3 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; cabe en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100, H100 o T4 para despliegues en servidor.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas.
- Opciones de despliegue: `transformers` (pipeline `image-text-to-text`), endpoints de inferencia del Hub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (arquitectura encoder-decoder de visión, no pensada para estos motores).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-bigram5-BY | 299,5 M | no disponible | CER 0,0292 / WER 0,0838 (eval. propia) | CC BY-NC-SA 4.0 | Hugging Face |
| cyttic/exp2-frozen-benyehuda-cont | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| TrOCR base (microsoft/trocr-base-handwritten) | ~334 M | no disponible | no disponible en esta ficha | MIT (según el modelo original de Microsoft) | Hugging Face |

La comparativa con el modelo base y con el TrOCR original de Microsoft es aproximada: no se dispone de métricas homogéneas para comparar directamente. La ventaja diferencial de este checkpoint es su ajuste específico al corpus de `cyttic`, con métricas de evaluación publicadas; su desventaja es la licencia no comercial y la falta de documentación sobre el dataset y el idioma exacto.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual; no apta para productos o servicios de pago.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), por lo que faltan datos sobre el dataset, el idioma exacto y las limitaciones previstas por el autor.
- Riesgo de alucinación en OCR: como todo modelo generativo de transcripción, puede producir caracteres o palabras plausibles pero incorrectas, especialmente en imágenes de baja calidad, manuscritos o dominios distintos al de entrenamiento.
- El WER del 8,38 % implica que aproximadamente una de cada doce palabras puede contener errores en el conjunto de evaluación; en producción se recomienda revisión humana o validación cruzada.
- Especialización probable en un único idioma (hebreo, según el nombre del modelo base): no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- No se documenta la longitud de contexto ni el tamaño máximo de imagen soportado; conviene validar empíricamente antes de desplegar.
- El modelo tiene 16 descargas y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un corpus concreto, puede heredar los sesgos de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-bigram5-BY
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
