# iaac-maai/2627-t1-aim1-g07-concrete-crack-classifier

## Resumen

El modelo `2627-t1-aim1-g07-concrete-crack-classifier` es un clasificador de imágenes binario que distingue entre fotografías de superficies de hormigón que muestran una grieta y superficies intactas. Lo desarrollan los alumnos Ugo, Alvaro y Sneha Shenoy en el marco del curso AI Methods I del programa MaAI del IAAC (2026/27), y se publica como entregable académico bajo licencia MIT. Resuelve un problema concreto de inspección de edificios: priorizar grandes volúmenes de fotografías de inspección para que un técnico revise primero las que probablemente contienen una grieta.

Técnicamente es una ResNet18 (11.177.538 parámetros, de los cuales solo 1.026 son entrenables) preentrenada en ImageNet, con el backbone congelado y una nueva capa final `nn.Linear(512, 2)` entrenada sobre 2.800 imágenes del dataset METU Concrete Crack. La entrada es una imagen RGB de 224 × 224 tras redimensionar a 256 y recorte central, normalizada con las estadísticas de ImageNet. La salida son dos logits que, tras softmax, dan P(crack) y P(no_crack).

Su relevancia es acotada pero clara: demuestra que un ajuste mínimo de una CNN pequeña basta para obtener un rendimiento casi perfecto en un dominio visual estrecho (parches cenitales de hormigón con grietas anchas y oscuras), y sirve como referencia reproducible de un pipeline de clasificación de defectos en el entorno construido. No es un modelo de lenguaje ni un modelo fundacional: es un clasificador de visión de propósito muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (torchvision, `ResNet18_Weights.DEFAULT`) con nueva capa final `nn.Linear(512, 2)` |
| Parametros totales | 11.177.538 (1.026 entrenables; resto congelado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 px) |
| Tipos de cuantizacion | no disponible (solo se publica `model.pt`, 44,8 MB) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict de PyTorch) |
| Tarea | Clasificación de imágenes, 2 clases (`crack`, `no_crack`) |
| Entrada | Imagen RGB, resize a 256, center crop 224 × 224, normalización ImageNet |
| Salida | Dos logits; softmax para P(crack) y P(no_crack); umbral recomendado 0,5 |
| Versiones | Python 3.11, torch 2.15.0, torchvision 0.29.2 |

## Arquitectura y entrenamiento

La arquitectura es una ResNet18 estándar de torchvision preentrenada en ImageNet. Se congelaron todas las capas convolucionales y se sustituyó la cabeza clasificadora por una capa lineal de 512 a 2 salidas. Durante el entrenamiento se mantuvo BatchNorm en modo evaluación. La única experimentación adicional documentada, un ajuste fino de `layer4` con learning rate 1e-4, empeoró la validación (99,5 % de accuracy y 99,3 % de recall de grieta frente a 99,7 % y 100 %) y se descartó.

El entrenamiento usó Adam con learning rate 1e-3 aplicado solo a la capa nueva, batch size 32, pérdida de entropía cruzada y hasta 15 épocas con early stopping sobre la pérdida de validación (paciencia 3). La aumentación incluyó random resized crop (escala 0,7–1,0), volteos horizontal y vertical, rotaciones de 0/90/180/270 grados y jitter de brillo y contraste. Se ejecutó en un MacBook Pro con Apple Silicon (`mps`) en 2,7 minutos. Los datos provienen del dataset Concrete Crack Images for Classification (METU, Özgenel 2019, licencia CC BY 4.0): una muestra aleatoria de 4.000 de las 40.000 imágenes (2.000 por clase), dividida de forma estratificada en 2.800 de entrenamiento, 600 de validación y 600 de test con `random_state=42`. Los parches de 227 × 227 px proceden de 458 fotos de superficies de hormigón de edificios del campus de la METU en Ankara.

## Capacidades

- Clasificación binaria de imágenes de hormigón en `crack` / `no_crack` con probabilidad asociada.
- Ordenación (ranking) de un lote de fotos por P(crack) para priorizar la revisión humana.
- Detección de grietas anchas, oscuras y de alto contraste que ocupan buena parte del parche.
- Inferencia rápida en CPU o GPU de gama baja por el tamaño reducido del modelo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni procesa texto.
- No tiene modo de razonamiento (thinking mode), visión general, audio ni otras modalidades.
- No localiza la grieta en la imagen ni estima su gravedad.

## Casos de uso

- Triaje de inspecciones de fachada: dado un lote de fotos cenitales de hormigón tomadas por un técnico, el modelo las ordena por P(crack) para que el ingeniero revise primero las más sospechosas, reduciendo el tiempo de revisión manual.
- Mantenimiento preventivo de instalaciones: un facility manager puede pasar lotes periódicos de fotos de forjados, pilares o muros de hormigón y obtener una lista priorizada de parches a inspeccionar in situ.
- Prefiltrado en pipelines de inspección asistida por dron (solo si las imágenes se recortan a parches cenitales comparables a las del dataset; las fotos aéreas de fachada completa están fuera de alcance).
- Etiquetado asistido de datasets: usar las predicciones de alta confianza como preetiquetas para acelerar la anotación de nuevos conjuntos de grietas en hormigón.
- Control de calidad en obra: verificar lotes de fotos de elementos prefabricados de hormigón antes de su aceptación, descartando los parches con probable grieta para revisión experta.
- Docencia y reproducibilidad: servir como referencia mínima de transferencia de aprendizaje con backbone congelado en cursos de visión por computador aplicada al entorno construido.
- Prototipado rápido en dispositivos modestos: al ser una ResNet18 de 44,8 MB, puede ejecutarse en CPU o en GPUs de consumo para demos y pruebas de concepto.

## Benchmarks y rendimiento

| Métrica (test, n = 600) | Baseline (siempre `crack`) | Este modelo |
|---|---|---|
| Accuracy | 50,0 % | 99,7 % |
| Precisión de `crack` | 50,0 % | 99,7 % |
| Recall de `crack` | 100,0 % | 99,7 % |

| Clase | Precisión | Recall | F1 |
|---|---|---|---|
| `crack` | 0,997 | 0,997 | 0,997 |
| `no_crack` | 0,997 | 0,997 | 0,997 |

| Conjunto | Accuracy | Recall de `crack` | Precisión de `crack` |
|---|---|---|---|
| Test (600 imágenes) | 99,7 % | 99,7 % | 99,7 % |
| 21 imágenes nuevas de la web | 86 % | 80 % | 100 % |

En el test el modelo acierta 598 de 600 imágenes. En las 21 imágenes externas encuentra todas las grietas anchas y no marca ninguna superficie lisa, pero falla en 3 grietas finas (cabello) en fotos más amplias. Los errores del test corresponden a una grieta fina de bajo contraste junto a un agujero oscuro (clasificada como `no_crack` con 75 %) y a un arañazo tenue (clasificado como `crack` con 62 %). En validación marcó como grieta un cable sobre la superficie (97 %).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32; el checkpoint ocupa 44,8 MB y la ResNet18 es de 11,2 M de parámetros.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de memoria; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque el modelo es demasiado pequeño para aprovecharlas.
- Cabe en cualquier GPU de consumo e incluso en CPU; también en Apple Silicon vía `mps`.
- Opciones de despliegue: PyTorch nativo (carga de `model.pt` con `torch.load` y `state_dict`), TorchServe, ONNX Runtime tras exportación, o FastAPI con torchvision para servir la inferencia.
- Latencia y throughput: no se publican cifras medidas; el entrenamiento completo tardó 2,7 minutos en un MacBook Pro con `mps`, lo que da idea de la ligereza del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ResNet18 ajustada) | 11,2 M (1.026 entrenables) | 224 × 224 px | 99,7 % accuracy en test METU; 86 % en 21 imágenes web | MIT | Hugging Face, `model.pt` |
| ResNet50 preentrenada en ImageNet (sin ajuste específico) | 25,6 M | 224 × 224 px | no disponible para esta tarea | BSD-3 (torchvision) | torchvision |
| Modelos de segmentación de grietas tipo U-Net | no disponible | variable | no disponible | variable | repositorios académicos |
| Detectores genéricos tipo YOLO preentrenados en COCO | variable | variable | no disponible para grietas en hormigón | GPL/AGPL según versión | Ultralytics |

No se dispone de comparaciones publicadas frente a otros clasificadores de grietas en la información proporcionada; los datos de las alternativas no están verificados en esta ficha.

## Limitaciones y advertencias

- Solo funciona con parches cenitales de hormigón de 227 × 227 px aproximadamente; no está pensado para fachadas completas, fotos aéreas o de dron.
- No debe usarse para decisiones de seguridad estructural sin un ingeniero; no evalúa gravedad ni peligrosidad de la grieta.
- No localiza la grieta en la imagen: solo da una probabilidad a nivel de imagen completa.
- No aplica a otros materiales (ladrillo, yeso, azulejo, superficies pintadas).
- Los errores se concentran en grietas finas y de bajo contraste; en imágenes externas el rendimiento cae del 99,7 % al 86 % de accuracy y al 80 % de recall.
- Puede dar falsos positivos ante elementos lineales sobre la superficie, como un cable (detectado con 97 % en validación).
- El modelo se entrenó con una muestra de 4.000 imágenes de un único dataset (METU, Ankara); el sesgo de dominio y de iluminación es probable.
- No se documentan sesgos demográficos ni de otro tipo porque el modelo no procesa personas ni texto.
- La licencia MIT permite uso comercial, pero el dataset de origen es CC BY 4.0 y conviene respetar la atribución correspondiente.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K); no aplican a este modelo.
- Es un entregable académico sin mantenimiento declarado ni versionado posterior; la fecha de creación registrada (2026-11-13) y el tamaño del repo (0,0 GB) sugieren que los pesos podrían no estar subidos al repositorio, solo el `state_dict` referenciado.

## Enlaces

- Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g07-concrete-crack-classifier
- Repositorio GitHub del pipeline: https://github.com/iaac-maai/group7_day4_assignment
- Dataset METU Concrete Crack (Mendeley Data, DOI 10.17632/5y9wdsg2zt.2): https://data.mendeley.com/datasets/5y9wdsg2zt
- Mirror en Kaggle: https://www.kaggle.com/datasets/arunrk7/surface-crack-detection
- Imagen de predicciones: https://huggingface.co/iaac-maai/day4-group7-crack-classifier/resolve/main/predictions.png
- Imagen de imágenes nuevas: https://huggingface.co/iaac-maai/day4-group7-crack-classifier/resolve/main/own_photos_ranking.png
- Curvas de entrenamiento: https://huggingface.co/iaac-maai/day4-group7-crack-classifier/resolve/main/training_curves.png
- Matriz de confusión: https://huggingface.co/iaac-maai/day4-group7-crack-classifier/resolve/main/confusion_matrix.png
- Modelo frente a baseline: https://huggingface.co/iaac-maai/day4-group7-crack-classifier/resolve/main/model_vs_baseline.png
