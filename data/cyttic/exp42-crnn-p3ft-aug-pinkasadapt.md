# cyttic/exp42-crnn-p3ft-aug-pinkasadapt

## Resumen

`exp42-crnn-p3ft-aug-pinkasadapt` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en las anotaciones de los registros conocidos como Pinkas. Lo desarrolla el equipo cyttic dentro de una línea de experimentos numerados (exp42) orientada a la lectura automática de manuscritos. El modelo resuelve el problema de transcribir líneas de texto manuscrito en documentos históricos, una tarea clave para la digitalización y el estudio de archivos de la Edad Moderna.

Técnicamente se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, no de un transformer generativo. Cuenta con 5.329.926 parámetros totales y se obtiene por ajuste fino (fine-tuning) a partir del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`, con un entrenamiento sobre 564 líneas reales de 18 páginas del corpus Pinkas y aumento de datos activado. Su relevancia es acotada pero clara: es un modelo de nicho, experimental, que demuestra la viabilidad de adaptar un lector CRNN a un subconjunto documental concreto mediante fine-tuning supervisado.

No es un modelo de lenguaje general: no genera texto libre, no razona ni responde instrucciones. Es un componente de un pipeline OCR que recibe una imagen de línea de texto y devuelve una secuencia de caracteres. La información pública disponible es escasa (repo de 0.0 GB, sin descargas ni likes, creado en diciembre de 2026) y la model card se limita a describir el run de entrenamiento y las métricas de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito historico segun el corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (convolutional recurrent neural network) con salida CTC, el esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae rasgos visuales de la linea de texto, una capa recurrente modela la secuencia y la decodificacion CTC alinea la salida con la transcripcion sin necesidad de segmentacion explicita a nivel de caracter. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` y se ajusta con el run `crnn_p3ft_aug_s42`, semilla 42.

El conjunto de ajuste son 564 lineas reales de 18 paginas del corpus Pinkas, con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos proceden del *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). La validacion se realiza sobre 3 paginas de desarrollo (108 lineas) con contraste estirado y decodificacion greedy. No se especifican en la informacion disponible el numero de tokens de entrenamiento (no aplica a un OCR), la composicion completa del dataset ni si hubo etapas de RLHF o DPO (no procede en este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas de documentos historicos (transcripcion caracter a caracter).
- Decodificacion CTC con alineamiento implicito, sin segmentacion previa por caracter.
- Adaptacion especifica al dominio Pinkas (manuscrito hebreo historico) gracias al fine-tuning sobre 564 lineas reales.
- Robustez parcial a variaciones de contraste, ya que la evaluacion de desarrollo emplea contraste estirado.
- Aumento de datos integrado en el entrenamiento para mejorar la generalizacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- No dispone de modo thinking, vision general, audio ni capacidades multilingues documentadas.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede procesar lineas recortadas de registros Pinkas y producir transcripciones que alimenten bases de datos de archivo, reduciendo el trabajo manual de paleografos.
- Transcripcion asistida para investigadores: integrado en una herramienta de anotacion, el modelo pre-rellena lineas y el investigador corrige, acelerando la catalogacion de documentos.
- Indexacion y busqueda en corpus manuscritos: las transcripciones generadas permiten busqueda por texto sobre colecciones que antes solo eran imagenes.
- Pipeline de preservacion digital: como componente OCR dentro de un flujo mayor (deteccion de lineas + reconocimiento + post-proceso), sirve para proyectos de digitalizacion a gran escala de manuscritos hebreos.
- Entrenamiento y evaluacion de sistemas de lectura historica: sirve como baseline especializado para comparar arquitecturas CRNN frente a modelos transformer en tareas de HTR (handwritten text recognition).
- Investigacion en adaptacion de dominio: al ser un fine-tuning documentado con semilla y metrica, es util para estudiar el efecto del aumento de datos y del ajuste fino en corpus pequenos.
- Prototipado de bajo coste: con 5,3 millones de parametros, puede ejecutarse en CPU o en GPU de gama baja para pruebas rapidas de lectura de lineas.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son las metricas de validacion del run:

| Metrica | Conjunto | Valor |
|---|---|---|
| CER (character error rate) | Dev: 3 paginas, 108 lineas, contraste estirado, greedy | 0,0971 |
| WER (word error rate) | Dev: 3 paginas, 108 lineas, contraste estirado, greedy | 0,3298 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parametros, el modelo ocupa del orden de decenas de MB en pesos (safetensors), por lo que la VRAM necesaria es minima (inferior a 1 GB en la mayoria de configuraciones).
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. Tambien es viable en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura (por ejemplo, PyTorch con el codigo del proyecto cyttic). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera baja latencia por linea en GPU y moderada en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-aug-pinkasadapt | 5.329.926 | no aplica | CER 0,0971 / WER 0,3298 en dev Pinkas | MIT | Hugging Face (repo cyttic) |
| Alternativas CRNN genericas para HTR | no disponible | no aplica | no disponible | variable | no disponible |
| Modelos transformer para HTR | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos publicados de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable; los modelos alternativos de HTR (CRNN o transformer) no aparecen documentados en la busqueda.

## Limitaciones y advertencias

- Modelo de nicho y experimental: entrenado sobre solo 564 lineas de 18 paginas, por lo que su generalizacion fuera del corpus Pinkas es muy limitada.
- No es un modelo de lenguaje: no responde preguntas, no genera texto libre ni admite instrucciones; solo transcribe imagenes de lineas.
- Riesgo de error de reconocimiento: un CER de 0,0971 y un WER de 0,3298 en desarrollo implican que aproximadamente 1 de cada 10 caracteres y 1 de cada 3 palabras se transcriben mal; requiere revision humana en produccion.
- Sesgo de dominio: el modelo esta ajustado a un unico corpus y a un estilo de escritura; su rendimiento en otros manuscritos o idiomas no esta documentado.
- Idiomas no especificados en la model card; el uso previsto es hebreo manuscrito historico segun el corpus de origen.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento (Pinkas Dataset) es CC-BY-4.0, por lo que conviene revisar las obligaciones de atribucion de los datos de origen.
- Sin datos de cuantizacion ni de despliegue estandarizado; la integracion requiere el codigo especifico del proyecto.
- Repo practicamente vacio en cuanto a documentacion adicional (sin descargas ni likes), lo que dificulta la validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-aug-pinkasadapt
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; no se proporciona URL directa en la informacion disponible)
