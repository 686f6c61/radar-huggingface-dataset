# cyttic/exp42-crnn-real-aug-f0k6p-seed43

## Resumen

`cyttic/exp42-crnn-real-aug-f0k6p-seed43` es un modelo de reconocimiento de texto manuscrito (HWR/OCR) basado en una arquitectura CRNN (red neuronal convolucional recurrente) con decodificacion CTC. Lo publica el usuario `cyttic` en Hugging Face dentro de la serie de experimentos "Pinkas pilot" (exp42), y su proposito es la transcripcion automatica de lineas de manuscrito historico en hebreo del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).

Es un modelo pequeno: los metadatos del Hub indican 5.329.926 parametros totales, almacenados en formato safetensors. Se entrena desde cero con 190 lineas reales de 6 paginas de adaptacion, con aumentacion de datos activada (rotacion A1, fold 0) y semilla 43. Precisamente por su naturaleza experimental y su escala reducida, su interes es metodologico (evaluar el efecto de la aumentacion sobre un CRNN CTC en manuscrito historico) mas que como solucion lista para produccion.

Los resultados reportados por el autor son modestos: CER de 0,1900 y WER de 0,5584 sobre un conjunto de desarrollo de 3 paginas (108 lineas, con estirado de contraste y decodificacion greedy). El modelo se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + capas recurrentes) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento a nivel de linea, sin ventana de contexto autoregresiva) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datos de entrenamiento en hebreo manuscrito del Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con salida CTC segun la propia model card. Se entrena desde cero (`finetune from scratch`), con semilla 43, y utiliza 190 lineas reales extraidas de 6 paginas de adaptacion. La aumentacion de datos se realiza en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, con rotacion A1 (fold 0).

Las paginas retenidas para evaluacion son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El conjunto de desarrollo consta de 3 paginas con 108 lineas, procesadas con estirado de contraste y decodificacion greedy. No se indica en la informacion disponible si se aplico RLHF, DPO ni otras tecnicas de alineacion; en un CRNN CTC puro no seria el mecanismo habitual.

## Capacidades

- Reconocimiento de texto manuscrito (handwritten text recognition, HTR) a nivel de linea, orientado a documentos historicos en hebreo del Pinkas Dataset.
- Transcripcion de glifos mediante decodificacion CTC (greedy segun la evaluacion reportada).
- Aprendizaje desde cero con aumentacion de datos (rotacion, estirado de contraste en evaluacion).
- No soporta tool calling, function calling ni modo agente.
- No soporta generacion autoregresiva de texto ni razonamiento multi-paso.
- Soporte multilingue no disponible; el entrenamiento se restringe a lineas hebreas del corpus Pinkas.
- No dispone de capacidades de vision, audio, thinking mode ni otras modalidades.

## Casos de uso

- Digitalizacion de registros historicos en hebreo: el modelo transcribe lineas manuscritas de libros de actas (pinkasim), util en proyectos de preservacion documental donde el input son recortes de linea ya segmentados.
- Investigacion en HTR con datos limitados: sirve como linea base de un CRNN CTC entrenado con tan solo 190 lineas reales y aumentacion, para comparar regularizacion y aumento de datos frente a pix2pix o transformers.
- Evaluacion del efecto de la aumentacion por rotacion (A1, fold 0): el run permite medir el impacto de la aumentacion en la tasa de error sobre las paginas retenidas.
- Generacion de transcripciones preliminares asistidas: con una CER cercana al 19 % sobre el conjunto de desarrollo, las salidas pueden servir como primer borrador a revisar manualmente por paleografos.
- Recuperacion de texto en archivos comunitarios: para entidades con fondos manuscritos hebreos no catalogados, el modelo puede aplicarse en lotes a recortes de linea estandarizados.
- Benchmark interno de pipelines HTR: sus metricas DEV (CER 0,1900, WER 0,5584) sirven como referencia rapida para medir mejoras en preprocesado (estirado de contraste) y decodificacion.

## Benchmarks y rendimiento

El autor reporta metricas de desarrollo (3 paginas, 108 lineas, estirado de contraste, greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,1900 |
| WER (dev) | 0,5584 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- Con 5,3 millones de parametros, el modelo cabe con holgura en cualquier GPU de consumo; incluso puede ejecutarse en CPU para inferencia por linea, aunque no se reportan latencias.
- VRAM estimada en pesos FP32: aproximadamente 21 MB solo de pesos (5.329.926 x 4 bytes), mas activaciones; en FP16 alrededor de 11 MB.
- GPU recomendadas: cualquiera moderna, incluidas RTX 3060/4090; tambien A100/H100 si lo que se busca es procesado masivo por lotes.
- Despliegue: llama.cpp, vLLM, TGI y Ollama no estan confirmados para esta arquitectura CRNN; la opcion mas directa es cargar safetensors con PyTorch y `transformers` si existiera configuracion compatible, algo que la informacion disponible no especifica.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-f0k6p-seed43 | 5,3 M | N/A (nivel linea) | CER 0,1900 / WER 0,5584 en dev propio | MIT | Hugging Face (0 descargas) |
| Modelos HTR sobre Pinkas Dataset (p. ej. enfoques transformer en la literatura) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Recetas CRNN CTC genericas para HTR | no disponible | N/A | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparativa numerica fiable.

## Limitaciones y advertencias

- Rendimiento moderado: CER 0,1900 y WER 0,5584 sobre el conjunto de desarrollo implican que aproximadamente 1 de cada 5 caracteres falla; el uso en produccion exigiria revision humana.
- Entrenamiento muy limitado: solo 190 lineas reales y 6 paginas de adaptacion, lo que reduce la generalizacion a nuevas paginas o estilos de escritura.
- Sin contexto ni idiomas declarados en el Hub: no se puede asumir soporte multilingue ni extrapolar a otros corpus fuera del Pinkas Dataset.
- Vulnerable a alucinacion en sentido HTR: la decodificacion CTC puede producir secuencias plausibles pero incorrectas cuando el input se aleja de la distribucion de entrenamiento.
- No es un modelo generativo ni soporta tool calling; no debe usarse para tareas conversacionales o de razonamiento.
- Metadatos del Hub incompletos: pipeline no disponible, sin etiquetas de idioma y con tamano de repo reportado 0.0 GB a pesar de contener safetensors; conviene verificar el repositorio real.
- Licencia MIT para el modelo; el dataset Pinkas descrito en la model card es CC-BY-4.0, por lo que su uso derivado debe respetar la atribucion correspondiente.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k6p-seed43
- Dataset de referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — URL no disponible en la informacion proporcionada.
- Paper asociado: no disponible.
- Repositorio de codigo o demo: no disponible.
