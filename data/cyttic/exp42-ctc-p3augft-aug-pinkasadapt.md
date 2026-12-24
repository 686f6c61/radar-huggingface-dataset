# cyttic/exp42-ctc-p3augft-aug-pinkasadapt

## Resumen

exp42-ctc-p3augft-aug-pinkasadapt es un modelo de reconocimiento optico de escritura manuscrita historica (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic en Hugging Face. Se trata de un lector CTC basado en Vision Transformer (ViT) entrenado para transcribir lineas manuscritas del corpus Pinkas, un conjunto de documentos historicos judios publicado en Zenodo en 2019. El modelo es un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k` con semilla 42, sobre 564 lineas reales del corpus Pinkas correspondientes a 18 paginas de adaptacion, con aumentacion de datos activada durante el entrenamiento.

El modelo tiene 87.279.756 parametros totales (aproximadamente 87,3 M) y un repositorio de 0,3 GB en formato safetensors. No se dispone de informacion sobre arquitectura detallada mas alla del prefijo `vit` y del sufijo `ctc` que indican un Vision Transformer con cabeza de Connectionist Temporal Classification. El resultado reportado en el conjunto de desarrollo (3 paginas, 108 lineas, con estirado de contraste y decodificacion greedy) es de CER 0,1725 y WER 0,5383.

Su relevancia es acotada: es un experimento de investigacion de nicho (el identificador `exp42` sugiere un barrido experimental) para transcripcion automatica de manuscritos historicos en hebreo o yiddish del corpus Pinkas, con licencia no comercial (CC-BY-NC-SA-4.0) y sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto manuscrito en lineas |
| Parametros totales | 87.279.756 (aproximadamente 87,3 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas contiene manuscritos historicos, presumiblemente en hebreo o yiddish, pero la model card no lo declara) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC construido sobre un Vision Transformer, segun indican el nombre del run (`vit_p3augft_aug_k18_s42`) y la descripcion de la model card ("vit CTC reader"). La cabeza CTC permite alinear secuencias de caracteres con la imagen de linea sin necesidad de segmentacion previa a nivel de caracter, lo cual es el enfoque habitual en reconocimiento de texto manuscrito de lineas completas. El modelo parte del checkpoint `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k`, del que no se detalla su procedencia ni su regimen de entrenamiento previo.

El ajuste fino se realizo sobre 564 lineas reales del corpus Pinkas procedentes de 18 paginas de adaptacion, con semilla 42 y aumentacion de datos activada mediante el script `exp42_pinkas/pinkas_augment.py`. No se especifica el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se empleo RLHF, DPO o tecnicas de refuerzo (en HTR basado en CTC estos metodos no son habituales; el entrenamiento tipico es supervisado con perdida CTC). La model card no describe innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre imagenes de documentos historicos del corpus Pinkas.
- Decodificacion greedy reportada en las metricas de desarrollo, adecuada para inferencia de baja latencia.
- Procesamiento de imagenes con normalizacion de contraste ("contrast-stretched") en el flujo de evaluacion.
- Aumentacion de datos integrada en el pipeline de entrenamiento (`pinkas_augment.py`), aunque no constituye una capacidad de inferencia.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision generalista, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; la model card no declara idiomas soportados.

## Casos de uso

- Digitalizacion de archivos historicos judios: el modelo puede transcribir lineas manuscritas del corpus Pinkas para proyectos de preservacion documental, con la ventaja de estar ajustado especificamente sobre 564 lineas reales de ese dominio.
- Investigacion academica en HTR: sirve como punto de partida reproducible (semilla 42, checkpoint base identificado) para experimentar con aumentacion de datos o ajuste fino sobre nuevos lotes del corpus.
- Etiquetado asistido de manuscritos: con un CER de 0,1725 en desarrollo, puede generar transcripciones preliminares que un paleografo revise manualmente, reduciendo el tiempo de transcripcion.
- Generacion de conjuntos de datos intermedios: las predicciones sobre paginas contrast-stretched pueden emplearse como pseudoetiquetas para entrenar modelos mayores o para validar otros lectores CTC.
- Comparacion de pipelines de aumentacion: el modelo permite evaluar el efecto de `pinkas_augment.py` frente a entrenamientos sin aumentacion en el mismo corpus.
- Prototipado de OCR historico en entornos de investigacion: al caber en una GPU de consumo (87,3 M de parametros, repo de 0,3 GB), puede desplegarse en una workstation para pruebas rapidas antes de escalar a un modelo de produccion.

## Benchmarks y rendimiento

Los unicos datos reportados en la model card corresponden al conjunto de desarrollo (3 paginas, 108 lineas, imagenes con contraste estirado, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1725 | Dev: 3 paginas, 108 lineas |
| WER | 0,5383 | Dev: 3 paginas, 108 lineas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 87,3 M de parametros en fp32 se situa en torno a 0,35 GB solo de pesos, mas el overhead de activaciones y del codificador visual, por lo que es compatible con cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es suficiente; para lotes grandes pueden usarse A100 o H100, aunque no son necesarias para el tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: al ser un checkpoint safetensors de 0,3 GB, puede cargarse con PyTorch o Hugging Face Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no disponibles para este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-p3augft-aug-pinkasadapt | 87,3 M | no disponible | CER 0,1725 / WER 0,5383 en dev (108 lineas) | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas |
| Checkpoint base: cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Otros lectores CTC para manuscritos historicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer comparaciones cuantitativas con alternativas de la misma categoria. Los modelos comparables de HTR historico (por ejemplo, lectores CTC basados en CRNN o ViT para escritura hebrea o latina) no estan documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial, obligatoria la atribucion y la distribucion de derivados bajo la misma licencia.
- Dataset de entrenamiento muy reducido: 564 lineas de 18 paginas, lo que limita la generalizacion a otros documentos o estilos manuscritos.
- WER elevado (0,5383) frente a CER moderado (0,1725): los errores se concentran probablemente en palabras completas mal transcritas, lo que exige revision humana en aplicaciones criticas.
- Riesgo de alucinacion en decodificacion CTC: aunque el modelo no es generativo libre, la salida puede contener caracteres espurios o sustituciones en imagenes ruidosas; la evaluacion se hizo con imagenes contrast-stretched, por lo que el rendimiento sobre imagenes sin ese preprocesamiento es desconocido.
- Idiomas e idioma del corpus no declarados en la model card; la transcripcion de manuscritos historicos (presumiblemente hebreo o yiddish por el origen del dataset Pinkas) no se detalla.
- Sin cuantizaciones documentadas ni informacion de contexto; no apta para despliegue en produccion sin validacion previa.
- Repositorio con 0 descargas y 0 likes: no existe evidencia de uso o mantenimiento por parte de la comunidad.
- El origen del dataset (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0) impone sus propias condiciones de atribucion al trabajar con los datos de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-pinkasadapt
- Checkpoint base referenciado: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset* (referencia citada en la model card; URL directa no disponible en la informacion proporcionada)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
