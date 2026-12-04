# cyttic/exp42-ctc-b1-pinkasreal-k12p

## Resumen

exp42-ctc-b1-pinkasreal-k12p es un modelo de reconocimiento optico de caracteres (OCR) especializado en escritura hebrea manuscrita historica, concretamente en los registros del *Pinkas* (libros de actas de las comunidades judias). Lo desarrolla el grupo cyttic y se publica bajo licencia MIT. El modelo se construye sobre una arquitectura de vision transformer (ViT) con cabecera CTC para transcripcion secuencia a secuencia, y se ha afinado desde cero (sin inicializacion previa) sobre un corpus muy reducido de 326 lineas reales extraidas de 12 paginas del dataset Pinkas.

El interes de este modelo no reside en su rendimiento absoluto, sino en su caracter de experimento reproducible y abierto: es un *baseline* de investigacion para la transcripcion de manuscritos hebreos, una tarea con muy pocos recursos anotados y gran valor historico. Con 87,3 millones de parametros y un repositorio de solo 0,3 GB, es ligero y desplegable en hardware modesto.

Conviene subrayar que los resultados publicados son modestos (CER 0,4213 y WER 0,9315 en el conjunto de desarrollo), lo que lo situa lejos de un sistema listo para produccion. Su utilidad es la investigacion, la comparacion de arquitecturas y el punto de partida para futuros afinamientos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) con cabecera CTC para reconocimiento de texto |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada por imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio: hebreo manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema *ViT + CTC*: un codificador de vision transformer procesa la imagen de la pagina manuscrita y una cabecera Connectionist Temporal Classification (CTC) emite la secuencia de caracteres sin necesidad de alineacion explicita entre pixeles y texto. Esta es una eleccion clasica en OCR de manuscritos, ya que evita la anotacion a nivel de caracter y permite entrenar con transcripciones de linea.

El entrenamiento corresponde al *run* `b1_k12_s42` (semilla 42) del piloto "exp42" del autor, y se hizo *finetune from scratch*, es decir, partiendo de pesos no preentrenados en lugar de un backbone preentrenado. El corpus de afinamiento son 326 lineas reales del dataset Pinkas repartidas en 12 paginas de adaptacion. Los datos proceden de *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). No se documenta el numero de tokens ni si hubo etapas de RLHF o DPO; al ser un modelo CTC de vision, esas tecnicas no aplican.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas o paginas de manuscritos hebreos historicos.
- Transcripcion secuencia a secuencia mediante decodificacion CTC (el autor reporta decodificacion *greedy*).
- Procesamiento de imagenes con contraste realzado (*contrast-stretched*), segun la configuracion de evaluacion descrita.
- Especializacion en un dominio concreto (registros del Pinkas), no un OCR generico.
- No se documenta soporte de tool calling, agentes, vision general, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; el modelo esta orientado a hebreo manuscrito.

## Casos de uso

- Investigacion en OCR de manuscritos hebreos: sirve como *baseline* reproducible (semilla y run documentados) para comparar nuevas arquitecturas o estrategias de aumento de datos sobre el dataset Pinkas.
- Transcripcion asistida de archivos historicos: util como primer paso de un pipeline humano-en-el-bucle, donde un revisor corrige las salidas del modelo en lugar de transcribir desde cero.
- Generacion de datos sinteticos y aumento: al ser ligero, permite experimentar con variaciones de contraste, recorte y aumento de imagen para estudiar su impacto en el CER.
- Docencia y prototipado: su tamano (87 M de parametros, 0,3 GB) permite entrenar y evaluar en una unica GPU de consumo, lo que lo hace adecuado para cursos de vision por computador y NLP historico.
- Estudio de estrategias de inicializacion: al haberse entrenado *from scratch*, es un punto de comparacion para medir la ganancia de usar backbones preentrenados en OCR de bajo recurso.
- Digitalizacion de colecciones pequenas: para fondos documentales limitados a unas pocas paginas, un modelo especializado y afinable localmente puede integrarse en flujos de catalogacion internos, siempre con supervision humana.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son los del conjunto de desarrollo (3 paginas, 108 lineas, con realce de contraste y decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,4213 |
| WER (Word Error Rate) | 0,9315 |
| Conjunto de evaluacion | 3 paginas / 108 lineas (dev) |
| Decodificacion | Greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (87 M de parametros); el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para inferencia.
- Cabe holgadamente en GPU de consumo (GTX 1060 en adelante, o integradas con suficiente memoria).
- Opciones de despliegue: al ser un ViT+CTC en safetensors, se puede servir con PyTorch nativo, TorchScript o exportacion a ONNX; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada para establecer una comparacion cuantitativa fiable. A modo de contexto cualitativo:

| Modelo | Parametros | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k12p | 87,3 M | OCR hebreo manuscrito (Pinkas) | MIT | Hugging Face |
| Alternativas OCR genericas (p. ej. TrOCR, Kraken) | no disponible | OCR generico / manuscrito | variable | no disponible |
| Modelos OCR especializados en hebreo | no disponible | no disponible | no disponible | no disponible |

No disponible para una comparacion con numeros verificables.

## Limitaciones y advertencias

- Rendimiento bajo: CER 0,42 y WER 0,93 en desarrollo indican que la mayoria de palabras no se transcriben correctamente; no es apto para uso autonomo en produccion.
- Entrenado con solo 326 lineas y 12 paginas: alta probabilidad de sobreajuste y escasa generalizacion a otros manuscritos, escribas o estilos.
- Entrenado *from scratch*: carece de las representaciones visuales de un backbone preentrenado, lo que limita su robustez.
- Dominio muy restringido (registros del Pinkas); no debe esperarse un comportamiento correcto en otros tipos de documento o en hebreo moderno impreso.
- Riesgo de alucinacion de caracteres: la decodificacion CTC puede producir secuencias plausibles pero incorrectas, especialmente en zonas de baja calidad.
- Sesgos: no documentados, pero el corpus historico puede reflejar particularidades de escritura de un numero limitado de escribas.
- Licencia MIT: permite uso comercial, pero el dataset de origen (Pinkas, CC-BY-4.0) impone obligaciones de atribucion que conviene respetar.
- No se documentan idiomas soportados ni limites de contexto; no hay garantias de comportamiento fuera del dominio evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k12p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/record/3235204 (referencia citada en la model card; verificar el identificador exacto)
- Repositorio del autor cyttic en Hugging Face: https://huggingface.co/cyttic
