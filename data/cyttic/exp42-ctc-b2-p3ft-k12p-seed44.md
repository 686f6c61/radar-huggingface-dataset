# cyttic/exp42-ctc-b2-p3ft-k12p-seed44

## Resumen
`exp42-ctc-b2-p3ft-k12p-seed44` es un modelo de vision (ViT) para reconocimiento de texto manuscrito (HTR) mediante conexiones temporales clasicas (CTC), desarrollado por el usuario de Hugging Face `cyttic`. Forma parte del proyecto piloto `exp42` orientado a la lectura automatica de manuscritos historicos denominados Pinkas.

El modelo se obtiene mediante fine-tuning del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k` sobre 326 lineas reales del corpus Pinkas correspondientes a 12 paginas de adaptacion, con la semilla 44. Su proposito es transcribir lineas manuscritas a texto, un problema habitual en digitalizacion de archivos e investigacion historica.

Los resultados publicados en la model card muestran un CER de 0,2763 y un WER de 0,7425 sobre un conjunto de desarrollo de 3 paginas (108 lineas), evaluado con decodificacion greedy y contraste estirado de imagen. El repo ocupa 0,3 GB y contiene 87.279.756 parametros en pesos safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC (no se detalla el backbone exacto) |
| Parametros totales | 87.279.756 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; el contexto es la imagen de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue el esquema clasico de reconocimiento de texto manuscrito basado en Vision Transformer con una cabeza de Connectionist Temporal Classification (CTC), lo que permite alinear secuencias de caracteres con imagenes de lineas de texto sin necesidad de segmentacion previa. El nombre del checkpoint indica una variante `vit` y un ajuste fino con identificador `k12p`, si bien la model card no detalla el backbone concreto, el numero de capas, ni la resolucion de entrada.

El entrenamiento consistio en un fine-tuning desde `cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k` sobre 326 lineas reales de Pinkas, correspondientes a 12 paginas de adaptacion, con semilla 44. El corpus Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019), publicado bajo CC-BY-4.0. La model card menciona un `train log` y un `results.json` en el repositorio, pero no se especifica el numero total de tokens, la composicion exacta del dataset, ni si hubo tecnicas de regularizacion o aumentado de datos adicionales.

## Capacidades
- Reconocimiento optico de texto manuscrito (HTR) sobre lineas de manuscritos historicos del corpus Pinkas.
- Transcripcion secuencia a secuencia mediante alineamiento CTC.
- Evaluacion con metricas CER y WER sobre conjuntos de desarrollo.
- Inferencia con decodificacion greedy sobre imagenes con contraste estirado.
- No se documentan capacidades de tool calling, agentes, vision general, audio, razonamiento multi-paso ni generacion de texto libre.
- Soporte multilingue: no disponible.

## Casos de uso
- Digitalizacion de archivos historicos: el modelo transcribe lineas manuscritas de documentos Pinkas para acelerar la catalogacion de fondos historicos y reducir el trabajo manual de paleografia.
- Investigacion historica cuantitativa: permite extraer texto masivamente de cientos de paginas para construir corpus consultables y analizar terminos, nombres o fechas con herramientas de busqueda.
- Preservacion cultural: alimenta pipelines de digitalizacion institucional donde se requiere convertir imagenes de manuscritos en texto estructurado para archivos digitales.
- Entrenamiento de modelos mayores: puede usarse como modelo base para iterar con datasets propios de HTR y generar transcripciones preliminares que revisar humanos.
- Analisis de documentos comunitarios: los Pinkas son registros comunitarios historicos; el modelo facilita la localizacion de eventos, miembros o asuntos registrados en ellos.
- Prototipos de HTR local: por su tamano de 87 M de parametros y peso de 0,3 GB, puede desplegarse en entornos academicos modestos para pruebas de transcripcion sin depender de servicios en la nube.
- Generacion de transcripciones asistidas: en una interfaz de edicion, el modelo ofrece una primera transcripcion que un revisor humano corrige, reduciendo el esfuerzo frente a la transcripcion desde cero.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev, 3 paginas, 108 lineas (contraste estirado, greedy) | 0,2763 |
| WER | Dev, 3 paginas, 108 lineas (contraste estirado, greedy) | 0,7425 |

No se han publicado resultados adicionales de benchmarks ni comparativas con otros modelos HTR en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 87,28 M de parametros, el modelo en fp32 ocupa aproximadamente 0,35 GB de pesos, mas buffers de activacion, por lo que en la practica cabe en cualquier GPU con al menos 2-4 GB de VRAM.
- GPU recomendadas: no hay recomendaciones publicadas; el tamano permite inferencia en tarjetas consumer como GTX 1660, RTX 3060, RTX 4090 o superiores, y en GPUs de centro de datos como A100, H100 o T4.
- Cabe en GPU consumer: si.
- Opciones de despliegue: no se documentan en la model card; al ser un ViT con pesos safetensors, puede inferirse con PyTorch y transformarses a ONNX si el codigo del autor lo soporta. No se menciona integracion con vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para este tipo de modelo de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparativas con otros modelos de HTR, y las especificaciones disponibles no permiten seleccionar alternativas con datos verificables.

## Limitaciones y advertencias
- Licencia CC-BY-NC-SA 4.0: prohibido el uso comercial; cualquier uso derivado debe distribuirse con la misma licencia y reconocimiento.
- El rendimiento reportado es modesto (CER 0,2763, WER 0,7425) y se evalua sobre un conjunto pequeno de 3 paginas; la generalizacion a otros manuscritos, escribanos o periodos no esta verificada.
- El modelo es especifico del corpus Pinkas y del dominio de manuscritos historicos; no es un OCR generico.
- No se documentan sesgos conocidos, aunque al entrenarse sobre una coleccion historica concreta puede heredar sesgos de ese corpus.
- Riesgo de alucinacion tipica de los modelos CTC: sustituciones, omisiones y repeticiones a nivel de caracter, especialmente con imagenes de baja calidad o contraste deficiente.
- Las condiciones de evaluacion (contraste estirado, decodificacion greedy) sugieren sensibilidad al preprocesado; el rendimiento en imagenes sin ese tratamiento no se reporta.
- Idiomas soportados y cobertura linguistica: no disponibles.
- No se publica informacion sobre la arquitectura exacta, datos de entrenamiento completos, ni hiperparametros, lo que limita la reproducibilidad.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k12p-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas (Zenodo 2019): cita en la model card; enlace directo no disponible en la informacion proporcionada.
