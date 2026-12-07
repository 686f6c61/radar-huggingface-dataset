# liz171309/classification-large78-2023

## Resumen

`liz171309/classification-large78-2023` es un repositorio experimental de clasificación de imágenes construido sobre una implementación propia de MobileViT en escala "small". Lo publica el usuario `liz171309` en Hugging Face con licencia MIT y la model card lo describe explícitamente como un esqueleto de código para inspeccionar cambios de arquitectura antes de lanzar un entrenamiento completo, no como un modelo entrenado y evaluado.

El repositorio contiene el código de entrenamiento (`train.py`), una configuración de arquitectura (`config.json`), una receta de experimento por defecto (`training_args.json`) y un checkpoint de inicialización (`model.safetensors`) válido para pruebas de humo. El autor declara de forma explícita que no se reclama ninguna puntuación de benchmark y que el checkpoint no ha sido entrenado ni auditado en robustez, equidad o transferencia de dominio.

Su relevancia es, por tanto, la de un punto de partida reproducible para experimentación con arquitecturas híbridas convolucionales-transformer ligeras, no la de un modelo listo para producción. El dato de parámetros registrado en safetensors (16.576) es anómalamente bajo para una MobileViT y sugiere que el fichero corresponde a una inicialización parcial o a una configuración mínima de prueba, no a un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileViT (implementación propia), escala "small" |
| Parametros totales | 16.576 (según safetensors; valor anómalo, ver advertencias) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (solo safetensors en FP32/BF16 presumiblemente) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

Detalles adicionales de arquitectura declarados en la model card: atención con *grouped query*, fusión *co-attention*, activación Mish y normalización InstanceNorm.

## Arquitectura y entrenamiento

MobileViT es una familia de arquitecturas híbridas que combinan convoluciones (para extracción local eficiente) con bloques de atención tipo transformer (para modelar dependencias globales) manteniendo un coste computacional bajo, pensado para despliegue en dispositivos móviles y entornos con recursos limitados. En esta implementación concreta, el autor indica atención con *grouped query* y fusión mediante *co-attention*, con activación Mish e InstanceNorm, lo que se aparta de la configuración canónica de MobileViT (que usa SiLU y BatchNorm) y refuerza el carácter experimental del código.

No hay información sobre volumen de datos de entrenamiento, composición del dataset, número de tokens o imágenes procesadas, ni sobre etapas de RLHF/DPO (no aplicables a clasificación de imágenes). La receta por defecto usa el optimizador Adafactor con un schedule de *linear warmup*, pero el propio autor aclara que son valores iniciales del script y no evidencia de un entrenamiento completado. No se documenta ninguna innovación técnica adicional más allá de la combinación de los componentes citados.

## Capacidades

- Clasificación de imágenes: la arquitectura está diseñada para tareas de *image classification*, aunque el checkpoint incluido no ha sido entrenado.
- Extracción de características visuales: al ser una MobileViT, puede emplearse como *backbone* para tareas de visión por computador previo ajuste fino.
- Inferencia en dispositivos con recursos limitados: la escala "small" está pensada para despliegue en móvil o *edge*.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo *thinking*, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación visual.

## Casos de uso

- Pruebas de humo de arquitectura: usar `train.py` para verificar que la implementación compila y ejecuta un *forward pass* antes de invertir en un entrenamiento completo. Es el uso que el propio autor documenta.
- Base para experimentación académica: punto de partida para comparar variantes de MobileViT (atención agrupada, co-attention, Mish frente a SiLU) bajo un mismo presupuesto de cómputo y semillas.
- Clasificación de imágenes en *edge*: tras un entrenamiento real con un dataset etiquetado, la escala "small" permitiría desplegar en dispositivos móviles o Raspberry Pi.
- Prototipado de *backbones* para visión: integrar la implementación como extractor de características en pipelines propios y evaluar su comportamiento frente a MobileViT oficial de `timm` o `transformers`.
- Reproducción de recetas de entrenamiento: el `training_args.json` permite replicar la configuración por defecto (Adafactor, warmup lineal) y medir su impacto frente a alternativas como AdamW.
- Docencia y formación: repositorio didáctico para ilustrar cómo se estructura un proyecto de clasificación con separación entre código, configuración y checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna puntuación y que el checkpoint es solo de inicialización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con fiabilidad, dado que el recuento de parámetros (16.576) no corresponde a una MobileViT "small" completa. Si se tratase de una MobileViT-S real (del orden de 5-6 M de parámetros), cabría en cualquier GPU consumer con menos de 1 GB de VRAM en FP32.
- GPU recomendadas: cualquier GPU moderna (RTX 3060 en adelante) sería suficiente para un modelo de esta escala; A100/H100 solo tendrían sentido para entrenamiento a gran escala.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque no verificable con los datos aportados.
- Opciones de despliegue: PyTorch nativo (el autor advierte que las APIs genéricas de carga automática requieren un adaptador explícito); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Entrenado |
|---|---|---|---|---|---|
| liz171309/classification-large78-2023 | 16.576 (según safetensors) | no aplica | MIT | Hugging Face | No (checkpoint de inicialización) |
| apple/mobilevit-small (oficial) | ~5,6 M | no aplica | Apple Sample Code License | Hugging Face / timm | Sí (ImageNet-1k) |
| google/mobilenet_v3_small | ~2,5 M | no aplica | Apache 2.0 | Hugging Face / timm | Sí (ImageNet-1k) |
| microsoft/resnet-18 | ~11,7 M | no aplica | Apache 2.0 | Hugging Face / timm | Sí (ImageNet-1k) |

La comparación relevante es que las alternativas oficiales están entrenadas y evaluadas en ImageNet, mientras que este repositorio es un esqueleto sin entrenamiento. Para uso práctico se recomienda partir de las implementaciones de `timm` o `transformers`.

## Limitaciones y advertencias

- El checkpoint `model.safetensors` es una inicialización para pruebas de humo, no un modelo entrenado; no produce predicciones útiles.
- El recuento de parámetros (16.576) es incoherente con una MobileViT "small" real, lo que sugiere una configuración truncada o un fichero incompleto; conviene verificarlo antes de cualquier uso.
- No hay evaluación de robustez, equidad ni transferencia de dominio; el autor lo declara explícitamente.
- No se documentan sesgos conocidos, pero al no haber entrenamiento tampoco hay análisis posible.
- Riesgo de alucinación no aplicable (no es un modelo generativo de texto), pero sí riesgo de resultados sin sentido si se usa sin reentrenar.
- Las APIs genéricas de carga automática (`from_pretrained` estándar) requieren un adaptador explícito por ser una implementación propia.
- La licencia MIT permite uso comercial del código, pero deben revisarse por separado los términos de los datasets externos que se utilicen.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado; no hay señales de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/liz171309/classification-large78-2023
- Paper original de MobileViT (Apple): https://arxiv.org/abs/2110.02178
- Implementación oficial en `timm`: https://github.com/huggingface/pytorch-image-models
- Documentación de MobileViT en `transformers`: https://huggingface.co/docs/transformers/model_doc/mobilevit
