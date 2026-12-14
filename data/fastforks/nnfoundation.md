# fastforks/nnfoundation

## Resumen

nnFoundation es una familia de codificadores (encoders) fundacionales en 3D para radiología desarrollada por el DKFZ (Centro Alemán de Investigación del Cáncer), publicada por Harsy et al. en 2026. Se trata de modelos preentrenados de forma auto-supervisada con el framework nnssl sobre 2,1 millones de volúmenes de CT, MRI y PET procedentes de 125 conjuntos de datos institucionales y públicos (Human Radiome Project). El objetivo es proporcionar representaciones genéricas de volúmenes médicos que puedan reutilizarse mediante fine-tuning o en modo congelado para tareas de segmentación y clasificación 3D.

El repositorio `fastforks/nnfoundation` no contiene pesos: es una model card que documenta cómo el paquete fastforks descarga los pesos originales de los repositorios del DKFZ y los verifica contra hashes SHA-256. Ofrece dos variantes: `nnfoundation-cnn`, el encoder de una U-Net ResEnc-L con 6 etapas (32-320 canales, strides de 1 a 32), y `nnfoundation-vit`, un ViT Primus de 40 capas y anchura 1056 con tokens de parche 8³ y entrada fija de 192³.

La relevancia actual radica en que estos encoders evitan entrenar desde cero en imagen médica 3D, un dominio donde los datos etiquetados son escasos y costosos. El modelo devuelve mapas de características del encoder sobre un volumen normalizado con z-score; el decoder MAE no se incluye. La licencia es CC-BY-SA-4.0, con obligación de compartir-al-igual para modelos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (encoder ResEnc-L U-Net) y ViT (Primus, 40 capas, anchura 1056) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada volumétrica de cualquier D x H x W (ViT con rejilla fija de 192³) |
| Tipos de cuantizacion | fp16 y fp32 documentados en benchmarks; otras no disponibles |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | CC-BY-SA-4.0 (pesos); código Apache-2.0 |
| Formato de pesos | checkpoint `.pth` (PyTorch); sin safetensors ni GGUF |
| Pipeline | image-segmentation (volumen 3D) |
| Salida | mapas de características del encoder (no incluye decoder MAE) |
| Backends | portable, kernels |
| Tamano de entrada probado | CNN: 384³ vóxeles; ViT: 192³ vóxeles |

## Arquitectura y entrenamiento

La variante `nnfoundation-cnn` emplea el encoder de una U-Net ResEnc-L con seis etapas y un rango de 32 a 320 canales, con strides que van de 1 a 32. La variante `nnfoundation-vit` es un Vision Transformer Primus de 40 capas y anchura 1056, que tokeniza el volumen en parches de 8³ y opera sobre una rejilla fija de 192³ vóxeles. Ambos se entrenaron de forma auto-supervisada con nnssl (enmascaramiento tipo MAE) sobre 2,1 millones de volúmenes de CT, MRI y PET de 125 conjuntos de datos; la lista detallada de datasets no se publica junto con los pesos.

El modelo entrega únicamente los mapas de características del encoder a partir de un volumen normalizado con z-score, pensado para fine-tuning o uso con características congeladas. El decoder MAE no forma parte del paquete. La entrada es un volumen CT en unidades Hounsfield junto con su espaciado de vóxel en milímetros (la función `volume.read_nifti` lee ambos de un fichero NIfTI), sin remuestreo obligatorio. La salida es un índice de clase por vóxel sobre la rejilla de entrada (0 = fondo) cuando se usa en una tarea de segmentación.

## Capacidades

- Extracción de características 3D de volúmenes de CT, MRI y PET para fine-tuning o uso congelado.
- Segmentación volumétrica por vóxel cuando se acopla a una cabeza de segmentación.
- Procesamiento de volúmenes de tamaño arbitrario D x H x W sin remuestreo en la variante CNN; la ViT opera con rejilla fija de 192³.
- Soporte de lectura directa de NIfTI con espaciado de vóxel.
- Ejecución en fp16 y fp32, con backends portable y kernels optimizados.
- Compatibilidad con torch.compile y exportación a TensorRT/ONNX (con las limitaciones documentadas).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de visión médica, no un LLM.
- Capacidades multilingües no aplicables.

## Casos de uso

- Segmentación de órganos en CT abdominal: usar el encoder congelado y entrenar una cabeza de segmentación ligera sobre un conjunto etiquetado propio, aprovechando las representaciones preentrenadas en 2,1 M de volúmenes para reducir la necesidad de anotaciones.
- Detección de lesiones en PET/CT: extraer características del encoder sobre volúmenes PET y CT emparejados y alimentar un clasificador para cribado de lesiones, beneficiándose de la exposición del preentrenamiento a modalidades PET.
- Preprocesado en pipelines de radiómica: sustituir descriptores手工 por mapas de características del encoder como entrada a modelos de predicción de respuesta a tratamiento.
- Fine-tuning con pocas muestras en dominios institucionales: adaptar el encoder a la distribución de un hospital concreto con datasets pequeños, ya que el preentrenamiento multi-dominio reduce el sobreajuste.
- Investigación en representaciones 3D: usar los mapas de características como base para estudiar transferibilidad entre modalidades (CT a MRI) y entre tareas (segmentación a clasificación).
- Segmentación de estructuras anatómicas en MRI: emplear la variante CNN sobre volúmenes MRI con espaciado variable, sin remuestreo, para tareas de delineación de órganos.
- Benchmarking de encoders fundacionales: comparar el rendimiento de nnFoundation frente a entrenamiento desde cero en tareas de segmentación con conjuntos públicos como TotalSegmentator.

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad y memoria sobre una RTX 5060 Ti de 16 GB (sm_120), pero no resultados de precisión numéricos completos. La sección de accuracy menciona una evaluación sobre un subconjunto de casos CT reales de TotalSegmentator con Dice medio por clase, pero el texto proporcionado se corta antes de mostrar los valores.

Tabla de velocidad y memoria (entrada sintética, tiempos en ms):

| Modelo | Entrada | Original fp32 | Portable | Kernels | Memoria pico portable (MiB) |
|---|---|---|---|---|---|
| nnfoundation-cnn | 200x200 | 501 | 274 | 232 | 2368 / 3330 |
| nnfoundation-vit | 192x192 | OOM | 1930 | 1699 | 1510 / 1564 |

Tabla de arranque y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Primera llamada portable (s) |
|---|---|---|---|
| nnfoundation-cnn | 1,18 | 0,56 | 0,27 |
| nnfoundation-vit | 9,54 | 1,24 | 1,87 |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: CNN con entrada 384³ en fp16 alcanza 14,2 GiB pico asignados (14,8 reservados) en RTX 5060 Ti 16 GB; ViT con 192³ requiere 1,6 GiB pico (1,8 reservados).
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), A100, H100 para volúmenes grandes o lotes; RTX 4090 viable para entradas medianas.
- Cabe en GPU de consumo: sí, la ViT en 192³ con holgura; la CNN en 384³ requiere al menos 16 GB.
- Opciones de despliegue: paquete fastforks (backends portable y kernels), PyTorch nativo, torch.compile, exportación a ONNX y TensorRT (con caveats de memoria y precisión documentados).
- Latencia: CNN 232-274 ms por volumen 200x200; ViT 1699-1930 ms por volumen 192x192. torch.compile reduce la CNN a 170 ms y la ViT a 1440 ms. TensorRT en la ViT resulta más lento (7024 ms en fp32) según la tabla.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| nnFoundation (este) | CNN ResEnc-L y ViT Primus | Volumen arbitrario (CNN) / 192³ fijo (ViT) | CC-BY-SA-4.0 | Pesos en MIC-DKFZ, card en fastforks |
| nnU-Net v2 | U-Net especializada por tarea | Volumen arbitrario | Apache-2.0 | Código y pesos públicos |
| Modelos fundacionales médicos 3D comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo la model card; la descarga y verificación de pesos depende de los enlaces del DKFZ y del paquete fastforks.
- No incluye el decoder MAE; solo se obtienen mapas de características del encoder.
- La licencia CC-BY-SA-4.0 impone compartir-al-igual: los modelos afinados a partir de estos pesos son material adaptado y deben distribuirse bajo la misma licencia.
- La lista de datasets de entrenamiento no se publica, lo que limita la auditoría de sesgos y de dominio.
- Riesgo de sesgo por la composición de los 125 datasets (posible sobrerrepresentación de ciertas poblaciones y modalidades).
- Riesgo de alucinación en el sentido de segmentaciones erróneas en dominios fuera de distribución; no es un modelo generativo de texto.
- La ViT tiene rejilla fija de 192³, lo que limita volúmenes grandes sin estrategias de parcheo.
- TensorRT en la ViT mostró latencias peores que portable en la configuración documentada.
- Uso comercial permitido según la card, pero conviene revisar las cadenas de licencia originales antes de producción.
- Tier experimental: no recomendado para uso clínico sin validación adicional.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/nnfoundation
- Pesos CNN del DKFZ: https://huggingface.co/MIC-DKFZ/nnFoundationCNN
- Pesos ViT del DKFZ: https://huggingface.co/MIC-DKFZ/nnFoundationViT
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original nnssl: https://github.com/MIC-DKFZ/nnssl
- Licencia de dynamic-network-architectures: https://github.com/MIC-DKFZ/dynamic-network-architectures/blob/main/LICENSE
- Benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Configuración de la card: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/volume/models/nnfoundation/card.toml
