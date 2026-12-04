# cyttic/exp42-ctc-b1-pinkasreal-k1p-seed44

## Resumen

El modelo `cyttic/exp42-ctc-b1-pinkasreal-k1p-seed44` es un lector CTC (Connectionist Temporal Classification) basado en Vision Transformer (ViT) desarrollado por el autor cyttic dentro de la serie experimental "exp42" o "Pinkas pilot". Su proposito es el reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) sobre documentos historicos del corpus Pinkas, un conjunto de registros manuscritos en hebreo de la coleccion Rabaev, Kurar Barakat y El-Sana publicada en Zenodo en 2019.

El modelo tiene 87.279.756 parametros (aproximadamente 87,3 millones) y se distribuye en formato safetensors con un tamano de repositorio de 0,3 GB. Se trata de un fine-tune "from scratch" (entrenado desde cero) con semilla 44 sobre 12 lineas reales del corpus Pinkas correspondientes a una pagina de adaptacion, lo que lo convierte en un experimento de bajo regimen de datos mas que en un modelo de produccion.

Es relevante en el contexto de la investigacion en HTR de documentos historicos porque ejemplifica el enfoque de adaptacion con pocos datos (few-shot) sobre corpus manuscritos especializados. Los resultados reportados por el autor en el conjunto de desarrollo (3 paginas, 108 lineas) son CER 0,7692 y WER 1,0352, lo que indica un rendimiento muy limitado y lo situa como una prueba de concepto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto manuscrito |
| Parametros totales | 87.279.756 (87,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito historico en hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un lector CTC basado en Vision Transformer (ViT CTC reader), segun la model card. El modelo procesa imagenes de lineas de texto manuscrito y emite una secuencia de caracteres mediante decodificacion CTC greedy, sin necesidad de alineacion previa entre imagen y transcripcion. El entrenamiento se realizo "from scratch" (sin inicializacion desde un checkpoint previo) con semilla 44, sobre 12 lineas reales del corpus Pinkas correspondientes a una pagina de adaptacion.

El regimen de entrenamiento es extremadamente reducido: 12 lineas reales y 1 pagina de adaptacion. El autor reporta resultados de desarrollo sobre 3 paginas y 108 lineas con contraste estirado (contrast-stretched) y decodificacion greedy: CER 0,7692 y WER 1,0352. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo HTR). El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, que permitirian reproducir el experimento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imagenes de lineas de documentos historicos del corpus Pinkas.
- Decodificacion CTC greedy sobre secuencias de caracteres.
- Adaptacion a un dominio manuscrito especifico con muy pocos datos (12 lineas reales).
- Procesamiento de imagenes con preprocesado de contraste estirado (contrast-stretched).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues documentadas.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla del HTR.

## Casos de uso

- Prueba de concepto de HTR sobre corpus Pinkas: el modelo sirve para validar pipelines de reconocimiento CTC sobre lineas manuscritas historicas antes de escalar a modelos con mas datos, dado su bajo coste computacional (87 M de parametros).
- Baseline experimental en investigacion de adaptacion few-shot: util como punto de partida reproducible (semilla 44, 12 lineas) para comparar estrategias de aumento de datos o inicializacion.
- Generacion de transcripciones preliminares para anotacion asistida: a pesar del CER alto (0,7692), las predicciones pueden servir como borrador inicial que un paleografo corrige manualmente.
- Evaluacion de preprocesado de imagen: el modelo permite medir el impacto de tecnicas como el contraste estirado en el reconocimiento, comparando `dev_predictions.tsv` con las transcripciones de referencia.
- Docencia y divulgacion sobre HTR: ejemplo compacto y de licencia MIT para explicar arquitecturas ViT+CTC en cursos de vision por computador aplicada a documentos.
- Reproduccion de experimentos: el repositorio incluye `results.json` y el log de entrenamiento, lo que facilita replicar el run `b1_k1_s44` en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de desarrollo reportados por el autor:

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) | 0,7692 |
| WER | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) | 1,0352 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no son aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (87,3 M de parametros en safetensors, repositorio de 0,3 GB); en fp16 aproximadamente 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo ViT+CTC en safetensors, se puede cargar con PyTorch/Hugging Face Transformers o con un script propio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa rigurosa con otros lectores CTC o modelos HTR. A modo orientativo, se comparan caracteristicas estructurales:

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-b1-pinkasreal-k1p-seed44 | 87,3 M | ViT + CTC (HTR) | no disponible | MIT | Hugging Face |
| Modelos HTR ViT+CTC genericos | no disponible | ViT + CTC | no disponible | variable | no disponible |
| Modelos HTR basados en TrOCR | no disponible | Transformer encoder-decoder | no disponible | variable | no disponible |

No se han identificado en la informacion disponible alternativas concretas con las que comparar parametros, contexto y rendimiento de forma fiable.

## Limitaciones y advertencias

- Rendimiento muy limitado: CER 0,7692 y WER 1,0352 en el conjunto de desarrollo indican que la mayoria de caracteres y palabras se reconocen incorrectamente; no es apto para produccion sin un post-procesado o correccion humana.
- Entrenado con solo 12 lineas reales de una pagina de adaptacion, lo que provoca un riesgo elevado de sobreajuste y escasa generalizacion a otras paginas, manos o estilos.
- Sesgos conocidos: no documentados, pero el corpus Pinkas esta restringido a un tipo de documento historico manuscrito concreto, por lo que el modelo no generaliza fuera de ese dominio.
- Riesgo de alucinacion: en HTR se traduce en sustituciones, omisiones e inserciones de caracteres; las predicciones no deben considerarse transcripciones fiables sin verificacion.
- Limitaciones de contexto e idioma: no se documenta la longitud de secuencia soportada ni los idiomas cubiertos; el corpus Pinkas es manuscrito historico en hebreo, pero la model card no lo declara explicitamente como idioma soportado.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no obstante, el corpus de origen (Pinkas Dataset, Zenodo 2019) esta bajo CC-BY-4.0 y requiere atribucion a Rabaev, Kurar Barakat y El-Sana.
- Caveat para produccion: el modelo es un experimento de investigacion (exp42) con 0 descargas y 0 likes en el momento de la consulta; no hay garantias de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k1p-seed44
- Corpus Pinkas Dataset (Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.
- Repositorio del modelo: incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento (accesibles desde la pagina de Hugging Face).
