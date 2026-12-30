# cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43-seed44

## Resumen

`exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43-seed44` es un modelo de vision por computador desarrollado por `cyttic` para lectura de texto manuscrito (OCR) sobre lineas del corpus Pinkas. Se trata de un ViT (Vision Transformer) con cabeza CTC entrenado en modo "reader": recibe una imagen de linea manuscrita y emite la transcripcion de caracteres. Tiene 88.496.664 parametros y un repositorio de 0,4 GB en formato safetensors.

Es la variante finetuneada del checkpoint base `exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43` con semilla 44, entrenada sobre 108 lineas reales de Pinkas repartidas en 3 paginas de adaptacion. El modelo reporta CER 0,1682 y WER 0,5471 en el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy). Es relevante como resultado experimental acotado en reconstruccion de manuscritos historicos, no como modelo generalista de OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabeza CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con salida CTC, pensado como "reader" end-to-end de lineas de texto manuscrito. La arquitectura exacta (profundidad, dimensiones, resolucion de entrada) no se detalla en la model card; solo consta el encuadre como ViT CTC reader y el recuento de 88,5 M de parametros.

El entrenamiento es un finetune del checkpoint `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43`, con semilla 44 y 108 lineas reales de Pinkas de 3 paginas de adaptacion. Se activo augmentacion en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y se aplico un fold 0 de rotacion A1. Las paginas retenidas son pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. No consta uso de RLHF, DPO ni datos sinteticos en esta etapa.

## Capacidades

- Lectura OCR de lineas de texto manuscrito (transcripcion caracter a caracter) con salida CTC.
- Generacion de transcripciones en modo greedy sobre imagenes preprocesadas con contraste estirado.
- Robustez limitada a la variacion introducida por la augmentacion de entrenamiento (rotacion A1).
- No consta soporte de tool calling, function calling ni razonamiento multi-paso.
- No consta soporte multilingue declarado ni idiomas especificados.
- No consta vision generativa (descripcion de imagenes), VQA, audio ni thinking mode.

## Casos de uso

- Digitalizacion de manuscritos historicos del corpus Pinkas: el modelo transcribe lineas ya segmentadas y preprocesadas con contraste estirado, con un CER de 0,1682 en el conjunto de desarrollo.
- Pipeline de investigacion sobre el Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): lectura automatica de paginas para generar transcripciones preliminares que el paleografo revisa y corrige.
- Evaluacion comparativa de estrategias de finetune sobre corpus pequenos (108 lineas): sirve como baseline reproducible con semilla 44 y fold de rotacion A1.
- Analisis de sensibilidad a la augmentation: permite comparar la misma configuracion con y sin rotacion A1 o con distintas semillas.
- Prototipado de OCR historico para investigacion: su tamano (88,5 M de parametros, 0,4 GB) permite iterar rapidamente en GPU de investigacion.
- Validacion de metodologia en conjuntos de bajo recurso: la combinacion pretrain + finetune sobre 3 paginas + validacion en paginas retenidas sirve como plantilla experimental.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1682 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,5471 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No constan comparativas con otros modelos OCR ni resultados de MMLU, HumanEval, GSM8K (no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada: no disponible como dato oficial. Con 88,5 M de parametros en FP32 son unos 354 MB de pesos; en FP16 unos 177 MB; en int8 unos 89 MB. Sumando activaciones y el ViT de entrada, la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 2-4 GB de VRAM libre deberia bastar.
- GPU consumer: si, cabe en RTX 3050, RTX 3060, RTX 4060 y superiores, y en GPUs integradas con soporte CUDA/ROCm o incluso en CPU.
- Opciones de despliegue: no consta configuracion para vLLM, llama.cpp, Ollama o TGI. Al ser un ViT con cabeza CTC, el despliegue habitual seria via PyTorch o TorchScript con un script de inferencia propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43-seed44 | 88,5 M | OCR linea (ViT+CTC) | no disponible | MIT | Hugging Face |
| cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43 | no disponible | OCR linea (ViT+CTC, base) | no disponible | no disponible | Hugging Face |
| Otros modelos OCR de linea (TrOCR, Kraken, Calamari) | no disponible | OCR linea | no disponible | no disponible | no disponible |

No se dispone de resultados comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no consta validacion fuera del conjunto de desarrollo de 3 paginas y 108 lineas.
- El WER de 0,5471 indica que, pese al CER bajo, la tasa de errores por palabra es alta: apropiado para transcripcion asistida, no para transcripcion final sin revision.
- Solo se evalua con preprocesado especifico (contraste estirado) y decodificacion greedy; el comportamiento con otras condiciones es desconocido.
- Dominio muy acotado: lineas manuscritas del corpus Pinkas; no hay evidencia de generalizacion a otros corpus o idiomas.
- No constan sesgos evaluados ni analisis de robustez frente a ruido o rotaciones distintas de la A1 aplicada en entrenamiento.
- Riesgo de alucinacion de caracteres en lineas atipicas del CTC no cuantificado.
- Licencia MIT: permite uso comercial, pero el dataset Pinkas es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana), por lo que cualquier uso derivado debe respetar la atribucion del corpus.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; no hay comunidad ni soporte conocidos.
- No hay documentacion de interoperabilidad con herramientas de despliegue estandar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la informacion proporcionada.
