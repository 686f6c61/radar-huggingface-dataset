# makitty/quechua-chanka-mt-bpe

## Resumen

quechua-chanka-mt-bpe es un modelo de traduccion automatica neuronal espanol→quechua (variedad chanka) desarrollado por Maria Contreras (makitty) como parte de la investigacion QuechuaTok. Se trata de un transformer encoder-decoder de tipo MarianMT entrenado desde cero, con 15,58 millones de parametros, dimension de modelo de 256 y 4 capas en encoder y decoder. Su proposito no es la produccion, sino servir como linea base controlada en un experimento de ablacion sobre tokenizacion en lenguas aglutinantes de bajos recursos.

El modelo utiliza un tokenizador BPE estandar de 16k vocabulario en el lado objetivo (quechua), frente a la variante PRPE (guiada morfologicamente) del modelo hermano quechua-chanka-mt-prpe. El experimento demuestra que la tokenizacion guiada por morfologia mejora el BLEU un 68,7% y el chrF un 17,0% sobre esta linea base, lo que convierte al modelo en evidencia empirica del paper QuechuaTok (arXiv:2606.23943), que introduce la metrica MorphAcc para evaluar tokenizadores en lenguas aglutinantes.

Es relevante ahora porque cuantifica, con un diseno controlado y datos publicos, cuanto afecta la tokenizacion al rendimiento final en traduccion de bajos recursos, un aspecto a menudo ignorado frente a la arquitectura o el volumen de datos. El modelo se distribuye con licencia Apache-2.0 y pesos safetensors en un repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder) entrenado desde cero |
| Parametros totales | 15.580.800 (≈15,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32 por defecto) |
| Idiomas soportados | es (espanol), qu (quechua chanka, codigo quy) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 256 |
| Capas encoder / decoder | 4 / 4 |
| Tokenizador origen | SentencePiece espanol, 16k vocabulario |
| Tokenizador destino | BPE, 16k vocabulario (target.spm) |
| Version de transformers | 5.16.1 |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 118 / 1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianMT, un transformer encoder-decoder estandar con atencion multi-cabeza, normalizacion por capas y embeddings posicionales sinusoidales. Con d_model=256 y 4 capas en cada lado, es un modelo deliberadamente pequeno (15,6 M de parametros) disenado para que el coste de entrenamiento sea bajo y el experimento de ablacion sea reproducible. La eleccion de MarianMT responde a su uso extendido en traduccion de bajos recursos y a su integracion directa en la libreria transformers.

El entrenamiento se realizo desde cero sobre el split `broad_train` del dataset makitty/quechua-chanka-unified-v2, compuesto por 91.000 pares de frases paralelas espanol-quechua. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un entrenamiento supervisado clasico de traduccion. La innovacion tecnica del trabajo no reside en el modelo sino en la comparacion controlada: este modelo y su hermano PRPE comparten arquitectura, datos, hiperparametros y semillas, y solo difieren en el tokenizador del lado objetivo, lo que aísla el efecto de la tokenizacion sobre el rendimiento final. El paper introduce ademas MorphAcc (Morphological Boundary Accuracy), una metrica que mide si los limites de los tokens coinciden con los limites morfologicos reales de la lengua.

## Capacidades

- Traduccion de texto espanol→quechua chanka, unica tarea para la que fue entrenado.
- Generacion de texto condicionada a la entrada en espanol mediante el pipeline `translation` de transformers.
- Manejo de texto a nivel de frase; no se documenta soporte para documentos largos ni contexto extendido.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking ni de etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Cobertura bilingue limitada a es y qu (chanka); no se documentan otras lenguas.
- No se documenta capacidad de traduccion inversa (quechua→espanol).

## Casos de uso

- Investigacion sobre tokenizacion en lenguas aglutinantes: el modelo sirve como linea base reproducible para medir el impacto de distintos tokenizadores (BPE, PRPE, Unigram, etc.) sobre BLEU y chrF en quechua, reutilizando el mismo dataset y configuracion.
- Reproduccion del experimento QuechuaTok: permite replicar la comparacion BPE vs PRPE descrita en arXiv:2606.23943 y verificar la mejora del 68,7% en BLEU atribuida al tokenizador morfologico.
- Evaluacion de metricas de tokenizacion: util para calcular MorphAcc sobre un modelo entrenado y contrastar la metrica con el rendimiento downstream en traduccion.
- Docencia y practicas de NLP de bajos recursos: su tamano reducido (0,1 GB, 15,6 M de parametros) permite entrenarlo y evaluarlo en una unica GPU consumer, lo que lo hace adecuado para cursos y talleres.
- Punto de partida para fine-tuning en otras variedades del quechua: al ser un modelo pequeno con licencia Apache-2.0, puede adaptarse a variedades como Cusco-Collao o Bolivia con datos adicionales, aunque no se documenta esta capacidad.
- Traduccion asistida de material divulgativo espanol→quechua chanka en entornos controlados: con revision humana obligatoria, podria emplearse para pre-traducir textos breves (por ejemplo, avisos o material religioso, dado el sesgo tematico del corpus), nunca como sistema autonomo de produccion.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test `broad_test` (n=12.206), segun la model card:

| Tokenizador | MorphAcc % | BLEU | chrF |
|---|---|---|---|
| BPE (este modelo) | 6,67 | 4,18 | 35,13 |
| PRPE (modelo hermano) | 83,33 | 7,05 | 41,10 |

La diferencia relativa es de +68,7% en BLEU y +17,0% en chrF a favor de PRPE. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (15,6 M de parametros ≈ 62 MB de pesos), mas overhead de activaciones y tokenizadores; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; se puede ejecutar en CPU con latencia aceptable para frases cortas.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3060, RTX 4090, etc.), e incluso en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: transformers (pipeline `translation`), TorchServe, ONNX Runtime, FastAPI con transformers; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (son frameworks orientados a LLMs decoder-only, no a MarianMT).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por frase en GPU y decenas de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (es→qu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quechua-chanka-mt-bpe (este) | 15,6 M | no disponible | 4,18 | Apache-2.0 | Hugging Face |
| quechua-chanka-mt-prpe | no disponible (mismo tamano segun model card) | no disponible | 7,05 | no disponible | Hugging Face |
| MarianMT generico es→qu | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con quechua-chanka-mt-prpe, que comparte arquitectura y datos y solo cambia el tokenizador. No se dispone de datos de otros sistemas de traduccion es→qu (por ejemplo, NLLB-200 o modelos multilingues) en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa con ellos.

## Limitaciones y advertencias

- No es un modelo listo para produccion: la propia model card lo declara explicitamente como modelo de investigacion.
- Calidad absoluta baja: BLEU entre 4 y 7 y chrF en torno a 35-41, insuficientes para traduccion autonoma fiable.
- Entrenado solo con 91.000 pares de frases, un volumen muy reducido para traduccion neuronal.
- Datos sin validacion por hablantes nativos: pueden contener ruido, errores de alineacion y sesgo tematico (por ejemplo, textos religiosos).
- Cobertura limitada a la variedad chanka (Ayacucho); no se garantiza su comportamiento en otras variedades del quechua.
- Riesgo de alucinacion y de traducciones literales o gramaticalmente incorrectas, especialmente en frases largas o vocabulario fuera del dominio.
- No se documenta la longitud maxima de contexto; frases largas pueden truncarse o degradar la calidad.
- Licencia Apache-2.0 para modelo y codigo, pero los datos de entrenamiento conservan las licencias de sus fuentes; es necesario revisar la ficha del dataset antes de un uso comercial.
- El uso comercial del modelo esta permitido por licencia, pero su calidad lo desaconseja sin revision humana y sin un proceso de evaluacion previo.
- No dispone de mecanismos de seguridad, filtrado ni alineacion; no debe exponerse directamente a usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makitty/quechua-chanka-mt-bpe
- Modelo hermano (PRPE): https://huggingface.co/makitty/quechua-chanka-mt-prpe
- Paper QuechuaTok: https://arxiv.org/abs/2606.23943
- DOI del modelo: https://doi.org/10.57967/hf/12216
- Codigo en GitHub: https://github.com/Disentangle-Lab/QuechuaTok
- Dataset de entrenamiento: https://huggingface.co/datasets/makitty/quechua-chanka-unified-v2
- DOI del dataset: https://doi.org/10.57967/hf/12211
