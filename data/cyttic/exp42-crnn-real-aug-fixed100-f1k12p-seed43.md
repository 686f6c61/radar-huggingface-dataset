# cyttic/exp42-crnn-real-aug-fixed100-f1k12p-seed43

## Resumen

exp42-crnn-real-aug-fixed100-f1k12p-seed43 es un modelo CRNN (red neuronal convolucional recurrente) con capa de salida CTC para reconocimiento de texto manuscrito en lineas (line-level HTR), desarrollado por el usuario cyttic. Se trata de un experimento piloto (exp42, run `crnn_f1k12p_real_aug_fixed100_s43`, semilla 43) entrenado desde cero sobre 374 lineas reales de manuscritos del dataset Pinkas.

El modelo resuelve la transcripcion automatica de lineas manuscritas historicas, un dominio donde los sistemas generativos no resultan adecuados por el coste y la necesidad de alineacion secuencial exacta. Con 5.329.926 parametros, esta especializado en un unico corpus y en las condiciones concretas de entrenamiento del experimento.

Su relevancia es metodologica: documenta un entrenamiento reproducible con aumento de datos (aumentacion A1 con fold de rotacion, `exp42_pinkas/pinkas_augment.py`), un esquema fijo de 100 epocas sin seleccion de modelo por dev, y metricas de validacion publicadas (CER 0.1396, WER 0.4573 sobre 3 paginas, 108 lineas). No es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con capa CTC (convolucional recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia por linea, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible (solo safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (manuscrito historico; dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (acompanado de results.json, dev_predictions.tsv y train log) |

## Arquitectura y entrenamiento

Arquitectura CRNN: bloques convolucionales para extraccion de rasgos sobre la imagen de la linea, seguidos de capas recurrentes y una cabeza CTC para decodificacion sin alineamiento explicito. El modelo se entrena desde cero (no es un finetune de un checkpoint previo) durante un calendario fijo de 100 epocas, tomando como modelo final el resultado de la ultima epoca; las paginas de dev no se utilizaron para seleccionar hiperparametros ni checkpoint.

Datos: 374 lineas reales de 12 paginas de adaptacion del dataset Pinkas. Se activa aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, con rotacion (A1 fold 1). Las paginas retenidas para evaluacion son pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de lineas de texto manuscrito (HTR a nivel de linea) mediante decodificacion CTC, greedy en la evaluacion publicada.
- Salida de transcripciones secuenciales con metricas CER y WER medibles.
- Funcionamiento sobre imagenes contrast-stretched de lineas manuscritas de las paginas del dataset Pinkas.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, uso como agente, multilingue ni modo de razonamiento.

## Casos de uso

- Transcripcion de manuscritos historicos del corpus Pinkas: el modelo convierte imagenes de linea en texto, apropiado para documentos con tipografia manuscrita similar a las paginas de entrenamiento.
- Digitalizacion de archivos con HTR de linea: util en flujos de preservacion documental donde se requiere una salida secuencial por linea antes de aplicar correccion humana.
- Experimentacion academica en HTR: sirve como linea base reproducible (semilla 43, 100 epocas, aumento A1) para comparar tecnicas de aumento o arquitectura CRNN frente a modelos transformer.
- Evaluacion de robustez al aumento de datos: el checkpoint permite aislar el efecto del fold de rotacion y del esquema de 100 epocas frente a otros experimentos exp42.
- Integracion en pipelines de OCR/HTR mediante inferencia por lotes sobre imagenes recortadas por linea, aprovechando el bajo numero de parametros (5,3 M).
- Generacion de conjuntos de predicciones de referencia (dev_predictions.tsv) para calibrar umbrales de revision humana en proyectos de transcripcion.

## Benchmarks y rendimiento

Datos publicados en la model card sobre dev (3 paginas, 108 lineas, contrast-stretched, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1396 | Dev: 3 paginas, 108 lineas |
| WER | 0.4573 | Dev: 3 paginas, 108 lineas |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 5.329.926 parametros en safetensors, la huella de pesos es de decenas de MB, pero no se publica el consumo de memoria de activaciones ni el tamano de entrada.
- GPU recomendadas: no disponible. Por tamano, cabria en cualquier GPU consumer moderna (p. ej. RTX 3060 o superior) y en CPU, aunque no hay mediciones publicadas.
- Despliegue: no se documentan opciones (vLLM, llama.cpp, Ollama, TGI). Al ser un CRNN/CTC de audio-vision, las opciones tipicas son frameworks de vision como PyTorch directamente sobre safetensors, sin guia de despliegue publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f1k12p-seed43 | 5.329.926 | no disponible | CER 0.1396 / WER 0.4573 en dev (108 lineas) | MIT | Hugging Face: cyttic/exp42-crnn-real-aug-fixed100-f1k12p-seed43 |
| Modelos CRNN/CTC HTR para Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion disponible |
| Modelos HTR transformer (p. ej. TrOCR/Kraken) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Evaluacion con solo 3 paginas (108 lineas) de dev; las metricas tienen alta varianza y no garantizan generalizacion.
- WER elevado (0.4573) frente a CER bajo (0.1396); la salida a nivel de palabra requiere correccion humana.
- Entrenamiento sobre un unico corpus (Pinkas) y 12 paginas de adaptacion; el dominio de aplicacion es estrecho.
- Modelo experimental piloto (exp42) con semilla fija 43; no se publican intervalos de confianza ni barrido de semillas.
- Decodificacion greedy en evaluacion; no se documentan resultados con decodificacion por busqueda o modelo de lenguaje.
- No se especifican idiomas soportados ni restricciones de caracteres; no disponible la existencia de un alfabeto o vocabulario acotado.
- Licencia MIT permite uso comercial, pero no hay garantias de calidad ni soporte.
- Sin pipeline declarado en el Hub, sin descargas ni likes: disponibilidad y mantenimiento no garantizados.
- No inventar cifras de memoria, latencia o comparativas no publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f1k12p-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): enlace no disponible en la informacion proporcionada; referencia bibliografica citada en la model card.
