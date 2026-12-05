# cyttic/exp42-crnn-real-f1k12p

## Resumen

exp42-crnn-real-f1k12p es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por cyttic dentro de un proyecto experimental denominado "Pinkas pilot" (experimento 42). Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenada específicamente para leer líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos. No es un modelo de lenguaje generativo, sino un modelo de visión especializado en transcripción de líneas manuscritas.

El modelo se ha afinado desde cero ("from scratch") sobre 374 líneas reales del corpus Pinkas, correspondientes a 12 páginas adaptadas, con semilla 42 y sin aumento de datos en tiempo de entrenamiento. Emplea una partición de validación cruzada tipo "rotation fold 1", reservando seis páginas completas para evaluación. Su tamaño es muy reducido: 5.329.926 parámetros, lo que lo hace desplegable en hardware modesto.

Su relevancia es acotada y experimental: se publica como artefacto de investigación reproducible (incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento), con licencia MIT y pesos en safetensors. No está pensado como producto general, sino como evidencia de un pipeline de OCR histórico con métricas de validación publicadas (CER 0.1679, WER 0.5157 sobre 108 líneas de desarrollo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no disponible (entrenado sobre corpus historico hebreo Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabeza CTC, un diseno clasico para reconocimiento de texto en imagen: capas convolucionales que extraen rasgos de la imagen de la linea manuscrita, seguidas de capas recurrentes que modelan la secuencia temporal de caracteres y una capa de salida con perdida CTC que alinea la secuencia de caracteres sin segmentacion explicita. El modelo se ha afinado desde cero (no consta inicializacion desde otro checkpoint) sobre 374 lineas reales del corpus Pinkas, organizadas en 12 paginas adaptadas.

El entrenamiento uso semilla 42, sin aumento de datos en tiempo de entrenamiento, y una particion "rotation fold 1" con seis paginas reservadas como held-out: pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. La evaluacion de desarrollo se hizo sobre 3 paginas (108 lineas) con contraste estirado y decodificacion greedy. No consta uso de RLHF, DPO ni tecnicas de alineacion, al no ser un modelo generativo conversacional. Los datos de origen son el Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas (OCR/HWR) mediante decodificacion CTC.
- Transcripcion de lineas de documentos historicos del corpus Pinkas.
- Salida de secuencia de caracteres alineada con la imagen de entrada (sin segmentacion manual).
- Capacidad multilingue: no disponible; el entrenamiento se limita al corpus Pinkas.
- Tool calling / function calling: no soportado (no es un modelo de lenguaje).
- Razonamiento multi-paso o agentes: no aplicable.
- Vision general: limitada a lineas de texto manuscrito, no a escenas naturales.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: el modelo transcribe lineas del corpus Pinkas y puede integrarse en un pipeline de preservacion digital para generar texto buscable a partir de imagenes de pagina.
- Investigacion en HWR historico: sirve como linea base reproducible (semilla 42, particion documentada) para comparar variantes de CRNN y estrategias de aumento de datos.
- Prototipado de OCR de bajo coste: con 5,3 M de parametros cabe en CPU o GPU modesta, lo que permite desplegar un lector de lineas en entornos con recursos limitados.
- Evaluacion de tecnicas de preprocesado: el uso de contraste estirado en la evaluacion permite medir el impacto de mejoras de imagen sobre CER/WER.
- Reproducibilidad academica: al publicar `results.json`, `dev_predictions.tsv` y el log de entrenamiento, facilita la verificacion de resultados en articulos sobre OCR historico.
- Filtrado y anotacion asistida de corpus: puede pre-anotar lineas para revision humana, reduciendo el esfuerzo de transcripcion manual en proyectos de humanidades digitales.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1679 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0.5157 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision original (5,3 M de parametros); en la practica, unos pocos cientos de MB incluyendo buffers de activacion.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch/TorchScript a partir de los safetensors; no consta soporte especifico para vLLM, llama.cpp u Ollama (no aplicables a un modelo CRNN).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-f1k12p | 5,3 M | no aplica | CER 0.1679 / WER 0.5157 (dev Pinkas) | MIT | Hugging Face |
| CRNN clasico (Shi et al., 2015) | variable | no aplica | no disponible | no disponible | referencia academica |
| TrOCR (Microsoft) | ~334 M (base) | no aplica | no disponible | MIT | Hugging Face |
| Kraken / Calamari (OCR historico) | variable | no aplica | no disponible | varias | repos open source |

No se dispone de resultados comparativos directos sobre el mismo conjunto Pinkas en la informacion proporcionada; la comparativa anterior es orientativa por categoria.

## Limitaciones y advertencias

- Entrenado sobre solo 374 lineas de 12 paginas, por lo que la generalizacion a otros manuscritos, manos o estilos es muy limitada.
- El WER de 0.5157 en desarrollo indica que aproximadamente la mitad de las palabras se transcriben con algun error; no es apto para transcripcion sin revision humana.
- Posible sobreajuste al corpus Pinkas y a las condiciones de imagen del conjunto (contraste estirado en evaluacion).
- Sesgos conocidos: no disponibles, aunque el corpus de origen condiciona fuertemente el dominio.
- Riesgo de alucinacion en sentido estricto no aplica (no es generativo), pero puede producir caracteres espurios por la decodificacion CTC.
- Licencia MIT permite uso comercial, pero el corpus Pinkas subyacente es CC-BY-4.0, lo que exige atribucion en productos derivados.
- No consta soporte multilingue ni de otros dominios; no debe asumirse su uso fuera del OCR de lineas manuscritas historicas.
- El repositorio tiene 0 descargas y 0 likes, y el pipeline no esta declarado; se trata de un artefacto experimental sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f1k12p
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible en la informacion proporcionada (referenciado como Zenodo 2019, CC-BY-4.0)
- Paper CRNN original (Shi et al., 2015): no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
