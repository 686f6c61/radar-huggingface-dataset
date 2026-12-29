# ashraf-mahmoud/butterfly-mri-classifier

## Resumen

`ashraf-mahmoud/butterfly-mri-classifier` es un repositorio de Hugging Face que empaqueta dos clasificadores de imagen distintos, ambos exportados a ONNX cuantizado en int8 para inferencia en navegador con ONNX Runtime Web. El primero es Swin Tiny con backbone congelado y cabeza entrenada para clasificar 100 especies de mariposas y polillas (93,6 % de accuracy en test); el segundo es un ViT-Base ajustado para clasificar cuatro clases de resonancia magnética cerebral (glioma, meningioma, notumor y pituitary), con un 94,25 % de accuracy global y un 79,5 % en la clase glioma.

Lo relevante no es tanto el rendimiento como el formato y el tamaño: el repositorio ocupa aproximadamente 0,1 GB, la licencia es MIT y los pesos ya están cuantizados a int8 y exportados a un grafo de inferencia estándar, lo que permite ejecutar la clasificación localmente o en el navegador sin GPU. No incluye pesos en safetensors ni código de entrenamiento visible; el uso previsto es demostrativo y educativo.

Ambos modelos comparten el mismo contrato de entrada —tensor `float32` en formato NCHW de dimensiones `1x3x224x224`— pero con preprocesado distinto, lo que exige mantener pipelines separados. El repositorio no documenta idiomas, parámetros totales ni contexto textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos independientes: Swin Tiny (butterfly) y ViT-Base (MRI) |
| Parametros totales | No disponible (Swin Tiny y ViT-Base como referencias de arquitectura; el repo no declara recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de clasificación de imagen, sin contexto textual) |
| Tipos de cuantizacion | int8 (exportado a ONNX) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | ONNX cuantizado int8 (`butterfly_quantized.onnx`, `mri_quantized.onnx`) |
| Entrada | Tensor float32 NCHW `1x3x224x224` |
| Salida | Clasificación (100 clases butterfly, 4 clases MRI) |
| Preprocesado butterfly | Resize lado corto 256, center-crop 224, `/255`, normalización ImageNet |
| Preprocesado MRI | Resize directo a 224x224, `/255`, sin normalización |
| Ficheros auxiliares | `metrics.json`, `*_classes.json` |
| Tamano del repo | 0,1 GB |
| Descargas / likes | 0 / 0 (a fecha de la informacion) |

## Arquitectura y entrenamiento

El repositorio contiene dos arquitecturas separadas. El clasificador de mariposas se basa en Swin Tiny, un transformer de visión jerárquico con ventanas desplazadas: según la model card, el backbone está congelado y solo se ha entrenado la cabeza de clasificación sobre 100 clases de especies de mariposas y polillas. El clasificador de MRI utiliza ViT-Base, un vision transformer estándar con patch embedding de resolución fija 224x224, ajustado con fine-tuning para las cuatro clases glioma, meningioma, notumor y pituitary.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, la aplicación de RLHF/DPO (no aplica en clasificación) ni técnicas de optimización adicionales más allá de la propia cuantización a int8 para la exportación ONNX. Tampoco se especifica el código de entrenamiento ni los hiperparámetros. El único dato cuantitativo de evaluación es el de test reportado en la model card y recogido de `metrics.json`: 93,6 % de accuracy para butterfly y 94,25 % global para MRI (79,5 % en glioma).

## Capacidades

- Clasificación de imagen multi-clase en dos dominios separados: 100 especies de mariposas y polillas, y 4 clases de resonancia magnética cerebral.
- Inferencia en navegador mediante ONNX Runtime Web al estar exportados a ONNX int8.
- Ejecución local sin GPU (candidato a CPU o WebAssembly).
- Entrada estandarizada de imagen RGB 224x224 en tensor NCHW float32.
- Etiquetas explícitas cargables desde `*_classes.json`.
- No soporta generación de texto, tool calling, agentes, multi-turno, visión generativa, audio ni capacidades multilingües.
- No hay modo thinking ni etiquetas think.

## Casos de uso

- Demostración en navegador de clasificación de especies: integrar `butterfly_quantized.onnx` con ONNX Runtime Web en una aplicación de identificación fotográfica de mariposas para usuarios finales, aprovechando el tamaño reducido y la ausencia de backend.
- Herramienta educativa de anatomía y patología radiológica: usar `mri_quantized.onnx` en una interfaz que explique a estudiantes qué categoría predice el modelo sobre una imagen de ejemplo, siempre con el aviso de que no es diagnóstico.
- Clasificación offline en dispositivos con recursos limitados: al ser int8 ONNX, el modelo puede ejecutarse en portátiles, móviles o en un proceso WASM sin depender de servidores.
- Investigación reproducibilidad y benchmarking de cuantización: comparar la precisión int8 reportada (93,6 % butterfly, 94,25 % MRI) con la versión float32 y evaluar el coste de la cuantización en vision transformers.
- Pipeline de pre-clasificación de datasets de imagen: filtrar y organizar grandes colecciones de fotografías por dominio (lepidópteros o MRI) antes de una revisión manual o un reentrenamiento.
- Prototipado docente con Hugging Face y ONNX: usar el repositorio como ejemplo mínimo de exportación de modelos de visión a ONNX int8 y consumo desde Web o Python.
- Validación de integridad de pipelines de preprocesado: sirve como caso de prueba para verificar que se aplican correctamente dos pipelines distintos (normalización ImageNet en butterfly, sin normalización en MRI).

## Benchmarks y rendimiento

| Modelo | Tarea | Accuracy en test | Metrica por clase destacada |
|---|---|---|---|
| `butterfly_quantized.onnx` (Swin Tiny, backbone congelado) | 100 especies | 93,6 % | No disponible |
| `mri_quantized.onnx` (ViT-Base fine-tuned) | 4 clases MRI | 94,25 % | Glioma: 79,5 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El detalle completo está en `metrics.json` del repositorio, no incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,1 GB y los modelos están en int8, lo que los sitúa en el rango de decenas a bajos cientos de megabytes en inferencia.
- GPU recomendadas: no disponibles; al ser ONNX int8 y estar orientados a navegador, el objetivo es CPU/WASM.
- Consumo en GPU de consumo: previsiblemente cabe en cualquier GPU moderna o integrada por el tamaño reducido, aunque no hay cifras oficiales.
- Despliegue: ONNX Runtime Web (navegador) y ONNX Runtime (Python/C++); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son modelos de lenguaje.
- Latencia y throughput: no disponibles.
- Requisito de entrada: tensor `1x3x224x224` float32, con preprocesado diferenciado por modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Formato |
|---|---|---|---|---|---|
| `ashraf-mahmoud/butterfly-mri-classifier` (Swin Tiny int8) | No disponible | No aplica | 93,6 % accuracy (100 clases) | MIT | ONNX int8 |
| `ashraf-mahmoud/butterfly-mri-classifier` (ViT-Base int8) | No disponible | No aplica | 94,25 % accuracy (4 clases MRI) | MIT | ONNX int8 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que es un demo educativo y que el modelo de MRI no constituye diagnóstico médico; debe consultarse a un profesional sanitario cualificado.
- La clase glioma rinde bastante peor que el resto (79,5 % frente al 94,25 % global), lo que supone un riesgo relevante de falsos negativos y positivos en la clase clínicamente más sensible.
- Al estar cuantizados a int8, la precisión real puede variar respecto a la versión float32 no incluida.
- Los modelos solo clasifican entre sus clases cerradas (100 especies o 4 categorías); cualquier imagen fuera de dominio se asignará a una etiqueta con potencial de falsos positivos.
- No hay información sobre sesgos, composición del dataset ni distribución geográfica del mismo.
- No se documentan idiomas ni capacidades textuales; no es un modelo de lenguaje.
- Licencia MIT: permite uso comercial y modificación, sin garantía. Aun así, el uso clínico o productivo en salud queda fuera del alcance declarado por el autor.
- El repositorio no incluye código de entrenamiento, cartas de datos ni evaluación de robustez ante imágenes adversarias, rotaciones o cambios de iluminación.
- Repositorio con 0 descargas y 0 likes: sin comunidad que haya validado el comportamiento más allá de la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/ashraf-mahmoud/butterfly-mri-classifier
- Model card del repositorio (incluida en la información proporcionada, sin URL separada)
- Ficheros referenciados en el repo: `butterfly_quantized.onnx`, `mri_quantized.onnx`, `metrics.json`, `*_classes.json`
- Otros enlaces (papers, blogs, repos, demos): no disponibles
