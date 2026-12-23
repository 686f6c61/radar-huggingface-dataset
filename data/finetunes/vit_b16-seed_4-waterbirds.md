# finetunes/vit_b16-seed_4-waterbirds

## Resumen

`finetunes/vit_b16-seed_4-waterbirds` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos Waterbirds, con dos clases (ave terrestre y ave acuatica). Lo publica la organizacion `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, cuyo unico cambio es la semilla de afinado. El objetivo es estudiar la multiplicidad predictiva: como modelos con rendimiento agregado casi identico pueden discrepar en ejemplos concretos.

El modelo parte de `google/vit-base-patch16-224-in21k` con un ajuste completo y una nueva cabeza de clasificacion. Cuenta con 85.800.194 parametros, procesa entradas de 224 px y se distribuye en formato safetensors (0,3 GB). Es relevante para investigacion en robustez, sesgos de correlacion espuria y reproducibilidad, no como clasificador de aves de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada 224 px |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Se trata de un ViT-B/16 estandar con parches de 16x16 y resolucion de entrada de 224 px, inicializado desde `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`). El afinado es completo, con nueva cabeza de clasificacion para dos clases. El conjunto de datos es `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando sobre `train` y evaluando sobre `test`.

El entrenamiento usa aumentos RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimensionado a 256 y recorte central. Se realizaron 10 epocas con batch 32, AdamW con lr 3e-05, weight decay 0.05 (sin aplicar a sesgos ni normas), 10% de warmup seguido de decaimiento coseno, clipping de gradiente 1.0 y autocast bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento duro 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de afinado (inicializacion de cabeza, aumentos, dropout y orden de datos) es 4. El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en orden del dataset.

## Capacidades

- Clasificacion de imagenes binaria en dos clases (ave terrestre / ave acuatica) sobre imagenes de 224 px.
- Inferencia mediante `transformers` con el pipeline `image-classification`.
- Reproducibilidad bit a bit en el mismo hardware y pila de software (algoritmos deterministas activados).
- Suministro de logits por ejemplo para analisis de multiplicidad predictiva y estudio de discrepancias entre semillas.
- Sin soporte de texto, codigo, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- Sin modo de vision generativo ni salida de texto: solo etiquetas y puntuaciones de clase.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de `eval_logits.npy` con los de las semillas 0 a 3 para medir en que ejemplos discrepan modelos con precision agregada casi identica.
- Investigacion de correlacion espuria en Waterbirds: analizar la precision por grupo (terrestre/terrestre, terrestre/acuatico, acuatico/terrestre, acuatico/acuatico) y su relacion con el fondo de la imagen.
- Validacion de pipelines de reproducibilidad: usar el repositorio como referencia para comprobar que un entorno concreto (torch 2.16.0, transformers 5.27.1, CUDA 13.2) reproduce los resultados declarados.
- Docencia y experimentacion con ViT: ejemplo compacto (0,3 GB, 2,7 minutos de entrenamiento) para ensenar ajuste completo de un backbone preentrenado con nueva cabeza.
- Pruebas de integracion de `transformers` y del kernel GELU de Hub: verificar el comportamiento del kernel `kernels-community/activation` frente a `torch.nn.functional.gelu`.
- Analisis de calibracion y umbrales: al disponer de logits por ejemplo, ajustar umbrales de decision y estudiar curvas de precision-recall en el split de test.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `grodino/waterbirds`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9239 |
| Macro F1 | 0,8948 |
| Worst-group accuracy | 0,8209 |
| Accuracy, landbird/land | 0,9978 |
| Accuracy, landbird/water | 0,8647 |
| Accuracy, waterbird/land | 0,8209 |
| Accuracy, waterbird/water | 0,9751 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en fp16/bf16 para los 85,8 M de parametros, mas el overhead de activaciones y del pipeline (del orden de 1 GB en total con batch pequeno).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una NVIDIA GeForce RTX 5070 Ti (2,7 minutos para 10 epocas).
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras; tambien en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de `transformers`, exportacion a ONNX o TorchScript no documentada en la informacion disponible; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_4-waterbirds` | 85,8 M | imagen 224x224 px | Accuracy 0,9239; worst-group 0,8209 | apache-2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | ~86 M | imagen 224x224 px | No es clasificador de Waterbirds (preentrenado en ImageNet-21k) | apache-2.0 | Hugging Face |
| Otras semillas de la serie (`seed_0` a `seed_3`) | 85,8 M | imagen 224x224 px | No disponible en la informacion proporcionada | apache-2.0 | Hugging Face (misma organizacion) |

No se dispone de datos de benchmarks de las otras semillas ni de otros clasificadores ViT afinados en Waterbirds en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta afinado exclusivamente en dos clases de Waterbirds; no es un clasificador de aves de proposito general ni sirve para otras tareas de vision.
- La precision por grupo muestra una brecha notable: 0,9978 en landbird/land frente a 0,8209 en waterbird/land, indicativa de dependencia del fondo y de correlacion espuria propia del dataset.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- La reproduccion bit a bit solo se garantiza en el mismo modelo de GPU y pila de software; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente por el kernel GELU.
- La revision del kernel GELU usada (`6064191d675bef0616c20c22cc66a24bf7a800f1`) no quedo registrada en la procedencia; la revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` produce resultados identicos bit a bit.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, lo que puede no ser el mejor punto de la curva de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo carece de utilidad practica fuera de investigacion sobre sesgos y reproducibilidad.
- No hay informacion sobre cuantizacion, latencia ni sesgos mas alla de los grupos evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_4-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU de Hub: https://huggingface.co/kernels-community/activation
