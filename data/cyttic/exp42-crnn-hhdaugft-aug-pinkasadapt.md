# cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt

## Resumen

`exp42-crnn-hhdaugft-aug-pinkasadapt` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con salida CTC, desarrollado por el usuario `cyttic`. Se trata de un ajuste fino (finetune) del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` (semilla 42) sobre 564 líneas reales procedentes de 18 páginas del conjunto de datos Pinkas, con aumento de datos activado durante el entrenamiento.

El modelo resuelve la transcripción de texto manuscrito presente en documentos históricos del tipo *pinkas* (registros comunitarios judíos), un dominio de gran interés para proyectos de preservación documental y humanidades digitales. Con 5.329.926 parámetros, es un modelo ligero orientado a inferencia en entornos con recursos limitados, y se distribuye con licencia MIT en formato `safetensors`.

Su relevancia radica en que demuestra un flujo de adaptación de bajo coste (finetune sobre un subconjunto pequeño de líneas reales con aumento de datos) para un dominio manuscrito muy específico, alcanzando un CER de 0,1015 y un WER de 0,3354 en el conjunto de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea de texto, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificacion CTC (*Connectionist Temporal Classification*), el esquema clasico para reconocimiento de texto en imagen a nivel de linea: una columna de capas convolucionales extrae caracteristicas visuales de la imagen de la linea, una capa recurrente modela la secuencia y la cabeza CTC produce la transcripcion sin necesidad de alineamiento caracter a caracter. El checkpoint parte de `cyttic/optionb-crnn-hhdonly-aug-s42` y se ajusta con semilla 42 sobre 564 lineas reales de 18 paginas del corpus Pinkas.

El entrenamiento emplea aumento de datos implementado en `exp42_pinkas/pinkas_augment.py`, lo que permite adaptar el modelo a un dominio manuscrito con muy pocos datos etiquetados. Los datos provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas de documentos historicos (pinkas).
- Transcripcion a nivel de linea mediante decodificacion CTC voraz (greedy) en evaluacion.
- Adaptacion a dominio especifico mediante finetune con aumento de datos.
- Evaluacion reproducible con metricas CER y WER sobre paginas de desarrollo con contraste estirado.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues documentadas ni modo de pensamiento.
- No dispone de capacidades de vision general (solo OCR de lineas de texto).

## Casos de uso

- Digitalizacion de archivos comunitarios historicos: el modelo transcribe lineas manuscritas de pinkas, permitiendo convertir registros en imagen en texto indexable para catalogos y buscadores de archivo.
- Humanidades digitales y corpus historicos: integrado en un pipeline de OCR por lineas, facilita la creacion de ediciones digitales de documentos judios historicos con bajo coste computacional.
- Investigacion sobre reconocimiento de escritura historica: sirve como punto de partida (baseline) para experimentos de finetune con aumento de datos en dominios manuscritos de pocos recursos.
- Procesamiento por lotes en entornos sin GPU de gama alta: con 5,3 millones de parametros, el modelo puede ejecutarse en CPU o GPU consumer para digitalizar lotes de imagenes de lineas.
- Preprocesado para sistemas de recuperacion documental: las transcripciones generadas alimentan indices de texto completo sobre colecciones de archivo.
- Validacion de pipelines de OCR: sus metricas publicadas (CER 0,1015, WER 0,3354) permiten comparar y calibrar flujos de preprocesado de imagen (por ejemplo, estirado de contraste) antes de escalar a otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1015 |
| WER | 0,3354 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,3 millones de parametros); el cuello de botella real es la memoria de las imagenes de entrada, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch o `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo CRNN de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio checkpoint base `cyttic/optionb-crnn-hhdonly-aug-s42` es el antecedente directo, pero no se han publicado metricas comparativas entre ambos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-pinkasadapt | 5.329.926 | no aplica (OCR por linea) | MIT | Hugging Face |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no aplica | no disponible | Hugging Face |
| Alternativas CRNN/CTC genericas | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un corpus historico concreto (Pinkas), el rendimiento puede degradarse fuera de ese dominio de escritura y estilo documental.
- Riesgo de alucinacion: propio de modelos CTC, que pueden insertar, omitir o sustituir caracteres; el WER de 0,3354 indica una tasa de error por palabra considerable en el conjunto de desarrollo.
- Limitaciones de contexto o idioma: no hay informacion sobre idiomas soportados; el modelo trabaja a nivel de linea, sin contexto entre lineas ni paginas.
- Restricciones de licencia: el modelo se distribuye bajo MIT, pero los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, lo que exige atribucion en productos derivados que reutilicen el corpus.
- Caveats para produccion: el conjunto de evaluacion es muy pequeno (3 paginas, 108 lineas) y con preprocesado especifico (contraste estirado), por lo que las metricas pueden no generalizar a documentos sin ese tratamiento; el modelo tiene 0 descargas y 0 likes en el Hub, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
