# dipankardev/skyn-v3-onnx

## Resumen

Skyn v3 (`Skyn_v3.onnx`) es un clasificador de imagenes de condiciones cutaneas de 8 clases desarrollado por dipankardev como proyecto prototipo. Se basa en una EfficientNet-B0 de 4,00 M de parametros exportada a un unico fichero ONNX de 15,31 MB (FP32), con entrada `[batch, 3, 224, 224]` normalizada segun ImageNet y salida de probabilidades sobre 8 categorias.

Su relevancia radica en el enfoque edge: el modelo esta pensado para ejecutarse completamente en local en el navegador mediante `onnxruntime-web`, sin subir imagenes a la nube, incluso en moviles de gama baja. Incluye una puerta de confianza a 0,60 que activa una pantalla de coincidencia visual Top-3 cuando la prediccion no supera ese umbral. Los pesos se publican bajo licencia MIT en formato ONNX (opset 17, Softmax integrado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (`efficientnet_b0`) |
| Parametros totales | 3.996.788 (4,00 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; el formato ONNX permite cuantizacion posterior, no documentada por el autor) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX, fichero unico (opset_version=17, Softmax integrado) |

Datos adicionales: tamano de fichero 15,31 MB, entrada `[batch, 3, 224, 224]` normalizada con media y desviacion de ImageNet, salida vector de 8 clases que suma 1,0, umbral de confianza 0,60, SHA-256 `0919a4a0a5a6b41abfff4e479d86c5dc75f44acc9c97ae11568b83b1771ad9d6`.

## Arquitectura y entrenamiento

Red convolucional EfficientNet-B0 de 4,00 M de parametros, exportada mediante el exportador TorchScript ONNX y verificada con `onnx.checker`. La clasificacion cubre 8 clases: `acne_rosacea`, `eczema_dermatitis`, `fungal_ringworm`, `healthy_skin`, `not_skin`, `pigmentation_disorder`, `psoriasis_lichen_planus` y `warts_viral`.

El entrenamiento se realizo en 2 GPU de Kaggle con precision mixta FP16 y dos fases: warmup de 3 epocas con backbone congelado y cabecera a `lr=1e-3` (AdamW), seguido de fine-tuning completo hasta la epoca 30 con learning rates diferenciales (`1e-4` backbone, `5e-4` cabecera), `CosineAnnealingLR`, recorte de gradiente (`max_norm=1.0`), pesos de clase por frecuencia inversa y label smoothing 0,05. Las aumentaciones incluyen `RandomResizedCrop`, volteos horizontal y vertical, rotacion de ±25 grados, `ColorJitter`, `GaussianBlur` y `RandomErasing`. El mejor checkpoint se selecciono por Macro-F1 de validacion (epoca 24 de 30). No se documenta uso de RLHF ni DPO, algo esperable en un clasificador de vision.

El dataset combina 17.479 imagenes unicas (13.977 de entrenamiento y 3.502 de validacion) de 8 clases, con fuentes de Kaggle: `dipankarnandidev/skin-diseases-dataset`, `shubhamgoel27/dermnet`, `shakyadissanayake/oily-dry-and-normal-skin-types-dataset` y `puneet6060/intel-image-classification`. Se aplico deduplicacion exacta entre datasets con hash de 8 KB que elimino 573 ficheros duplicados, y despues una particion estratificada por fuente 80/20.

## Capacidades

- Clasificacion de imagenes de piel en 8 categorias con probabilidades normalizadas.
- Guardrail `not_skin` para rechazar entradas que no contienen piel.
- Salida Top-3 para coincidencia visual cuando la confianza no alcanza 0,60.
- Inferencia 100% local en navegador con `onnxruntime-web` y en Python con `onnxruntime`.
- Entrada estandar de 224x224 RGB normalizada, compatible con ImageNet.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de la vision de clasificacion.

## Casos de uso

- Clasificacion orientativa de afecciones cutaneas en una PWA: el usuario sube o captura una foto y el modelo devuelve las 8 probabilidades sin salir del dispositivo; el tamano de 15,31 MB y la ejecucion en WebAssembly permiten usarlo en moviles de gama baja sin coste de servidor.
- Triage previo a consulta dermatologica: la puerta de confianza a 0,60 y la coincidencia Top-3 pueden orientar al paciente sobre categorias probables, siempre como apoyo y no como diagnostico.
- Filtrado de imagenes en pipelines de datos: la clase `not_skin` permite descartar automaticamente imagenes no cutaneas antes de alimentar un dataset o un sistema de analisis.
- Validacion de calidad en capturas: la salida `healthy_skin` frente a las clases patologicas sirve para comprobar si una imagen cumple los criterios esperados en un formulario de captura.
- Diagnostico de una app de bienestar: al empaquetar el modelo como activo estatico se elimina la dependencia de API externas y se evita el envio de datos sensibles de salud.
- Educacion y demostraciones: el espacio de demo en Hugging Face permite probar el modelo en navegador sin instalacion, util para talleres de IA en el edge.
- Integracion en sistemas embebidos o navegadores sin GPU: `onnxruntime-web` con `CPUExecutionProvider` ofrece una via de despliegue sin infraestructura de inferencia dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Metrica | Conjunto de validacion combinado (3.502 imagenes no vistas) | Validacion propia real (1.650 imagenes) |
|---|---|---|
| Top-1 accuracy | 90,83 % | 98,67 % |
| Top-3 accuracy | 97,60 % | 100,00 % |
| Macro-F1 | 90,38 % | no disponible |

Detalle por clase en el conjunto combinado:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| `acne_rosacea` | 0,994 | 0,981 | 0,987 | 481 |
| `eczema_dermatitis` | 0,857 | 0,819 | 0,837 | 481 |
| `fungal_ringworm` | 0,811 | 0,847 | 0,829 | 391 |
| `healthy_skin` | 0,998 | 0,996 | 0,997 | 481 |
| `not_skin` | 0,986 | 0,998 | 0,992 | 481 |
| `pigmentation_disorder` | 0,890 | 0,894 | 0,892 | 416 |
| `psoriasis_lichen_planus` | 0,867 | 0,800 | 0,832 | 481 |
| `warts_viral` | 0,809 | 0,921 | 0,861 | 290 |
| Media macro | 0,901 | 0,907 | 0,903 | 3.502 |
| Media ponderada | 0,909 | 0,908 | 0,908 | 3.502 |

No se han publicado comparativas con modelos de referencia ni resultados de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por tamano (4,00 M de parametros, 15,31 MB en FP32) el modelo cabe en cualquier GPU consumer y memoria CPU de pocos cientos de MB.
- GPU recomendadas: cualquier GPU de inferencia moderna (A100, H100, RTX 4090) es sobredimensionada; el perfil de despliegue previsto es CPU via WebAssembly u `onnxruntime` CPU.
- Cabe en GPU consumer: si, de forma holgada, aunque el objetivo declarado es ejecucion local en navegador y moviles de gama baja.
- Opciones de despliegue: `onnxruntime-web` (navegador), `onnxruntime` en Python con `CPUExecutionProvider`, y cualquier runtime compatible con ONNX (no se documentan vLLM ni llama.cpp, que no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia; si documenta tiempos de entrenamiento por epoca (unos 120-130 s en 2 GPU de Kaggle en la fase de fine-tuning).

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Como referencias de la misma categoria (clasificadores de imagen eficientes exportables a ONNX) se podrian considerar otras variantes de EfficientNet-B0, pero la model card no ofrece datos comparativos ni identifica alternativas evaluadas.

## Limitaciones y advertencias

- El proyecto se describe explicitamente como "A Prototype Project"; no hay evidencia de validacion clinica ni de uso medico.
- Los datos provienen de datasets publicos de Kaggle y de una validacion propia; la evaluacion en 1.650 imagenes reales (98,67 % Top-1) es notablemente superior a la del conjunto combinado (90,83 %), lo que sugiere diferencias de distribucion que deben considerarse.
- Clases con menor rendimiento: `fungal_ringworm` (F1 0,829), `psoriasis_lichen_planus` (0,832) y `eczema_dermatitis` (0,837); en estas categorias el riesgo de confusion es relevante.
- El modelo solo trabaja con 8 clases discretas y con etiquetas en ingles; no cubre un abanico completo de condiciones dermatologicas.
- Riesgo de alucinacion propio de un clasificador: puede asignar una clase con alta confianza a imagenes atipicas; la puerta de confianza a 0,60 mitiga pero no elimina este riesgo.
- No apto para diagnostico ni para decisiones sanitarias sin supervision profesional.
- Licencia MIT: permite uso comercial y modificaciones con atribucion y copia de la licencia.
- No se documentan sesgos por tono de piel ni evaluacion cruzada por demografia; los datasets de origen pueden introducir sesgos no medidos.
- El clasificador `not_skin` depende de un dataset de clasificacion de escenas (`intel-image-classification`), por lo que puede fallar ante imagenes no cutaneas atipicas.

## Enlaces

- Hugging Face: https://huggingface.co/dipankardev/skyn-v3-onnx
- Demo en navegador: https://huggingface.co/spaces/dipankardev/skyn-v3-demo
- Dataset propio: https://www.kaggle.com/datasets/dipankarnandidev/skin-diseases-dataset
- Dataset DermNet: https://www.kaggle.com/datasets/shubhamgoel27/dermnet
- Dataset de tipos de piel: https://www.kaggle.com/datasets/shakyadissanayake/oily-dry-and-normal-skin-types-dataset
- Dataset de guardrail not-skin: https://www.kaggle.com/datasets/puneet6060/intel-image-classification
