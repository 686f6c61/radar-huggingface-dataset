# grace-cap/grace-deepfake-models

## Resumen

GRACE (Generalisable, Robust And Concept-Explainable detection) es un sistema de deteccion de deepfakes faciales en video desarrollado como proyecto de fin de grado (capstone PW26_RJ_02) en el Department of CSE de la PES University entre agosto y diciembre de 2026. El modelo aborda la deteccion de manipulaciones faciales (face swaps y reenactment) con un enfoque de IA explicable basado en concept bottleneck: cada cara alineada de 224x224 se puntua en diez conceptos forenses con nombre propio (fuerza de mezcla, desajuste de color, desenfoque, sobre-enfoque, remuestreo, boca editada, ojos editados, cara completa intercambiada, geometria desalineada, frontera irregular), y el logit de falsedad se calcula como suma ponderada de esas puntuaciones mas un residuo penalizado.

El repositorio publica dos releases: v2 (entrenada sobre FF++ completo con los cinco metodos y self-blended images) y v1 (reducida, tres metodos). Incluye un teacher basado en CLIP ViT-L/14 con adaptadores LoRA, una rama DCT, fusion con compuerta y una cabeza de conceptos de 10 pistas, junto con un student EfficientNet-B0 de 4,7 M de parametros destilado en ONNX para inferencia en CPU o navegador. Su relevancia radica en que la explicacion forma parte del calculo, no es un post-hoc, y en que mantiene el rendimiento bajo compresion H.264 donde los baselines caen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Teacher: CLIP ViT-L/14 con LoRA + rama DCT + fusion con compuerta + cabeza de conceptos (10 pistas) + capa de decision. Student: EfficientNet-B0 destilado |
| Parametros totales | No disponible para el teacher (backbone CLIP ViT-L/14 congelado + adaptadores LoRA entrenables). Student: 4,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen, entrada 224x224) |
| Tipos de cuantizacion | No disponible (se distribuye en PyTorch .pth y ONNX) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de texto) |
| Licencia | other |
| Formato de pesos | PyTorch (.pth) y ONNX (.onnx) con JSON de pesos de conceptos y YAML de configuracion |

## Arquitectura y entrenamiento

El teacher parte de un backbone CLIP ViT-L/14 congelado al que se anaden adaptadores LoRA entrenables, una rama DCT, una fusion con compuerta y una cabeza de conceptos de diez pistas forenses, seguida de una capa de decision. El logit de falsedad es una suma ponderada de las puntuaciones de concepto mas un residuo penalizado, de modo que la explicacion es parte de la computacion. Las etiquetas de concepto provienen de la receta de generacion de las falsificaciones self-blended usadas en entrenamiento. Se publican dos variantes del teacher: F1h-full, entrenada con aumento H.264 (mas robusta en video comprimido), y F1-full, sin ese aumento (mejor bajo compresion JPEG y reduccion de escala).

El student S3fh es un EfficientNet-B0 de 4,7 M de parametros destilado de F1h-full con entradas H.264, pensado para CPU o navegador. El entrenamiento v2 usa FF++ c23 con los cinco metodos (Deepfakes, Face2Face, FaceSwap, NeuralTextures, FaceShifter) y split oficial, mas self-blended images; DFD, Celeb-DF v2 y DeeperForensics-1.0 nunca se usan para entrenar. Se incluyen temperatura de calibracion ajustada en validacion de FF++ completo, umbral de decision y checksums SHA256. La v1 se entreno con tres metodos de FF++ c23 mas self-blended images.

## Capacidades

- Clasificacion binaria de imagen facial como real o falsificada (pipeline image-classification).
- Deteccion de manipulaciones faciales en video: face swap y reenactment.
- Explicabilidad por conceptos: devuelve puntuaciones en diez conceptos forenses con nombre (fuerza de mezcla, color, desenfoque, sobre-enfoque, remuestreo, boca, ojos, cara completa, geometria, frontera).
- Robustez ante compresion de video H.264 y JPEG, y ante reduccion de escala.
- Inferencia en CPU o navegador mediante el student ONNX.
- Calibracion de confianza mediante temperatura y umbral de decision publicados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision).

## Casos de uso

- Moderacion de contenido en plataformas: analizar fotogramas extraidos de videos subidos y marcar posibles caras manipuladas antes de revision humana, usando el teacher para maxima precision o el student ONNX para cribado en CPU a escala.
- Verificacion de identidad en video (KYC): comprobar que un video de prueba de vida no contiene face swaps, con la ventaja de que las puntuaciones de concepto permiten justificar el rechazo ante auditoria.
- Analisis forense de medios: un perito puede usar las diez puntuaciones de concepto como evidencia estructurada que acompania al score final, en lugar de un unico numero opaco.
- Deteccion en navegador: el student ONNX de 4,7 M de parametros permite ejecutar la comprobacion en el cliente sin enviar el video a servidor, util para privacidad en apps de mensajeria.
- Monitorizacion de campanas de desinformacion: procesar lotes de videos de figuras publicas con la variante F1h-full, disenada para sobrevivir a la recompresion tipica de redes sociales.
- Investigacion academica en deepfake detection: el codigo y los pesos permiten reproducir los experimentos, comparar contra baselines (CLIP ViT-L/14 + LoRA, Swin-B) y extender el conjunto de conceptos.
- Cribado previo en pipelines de archivo: usar el student como filtro rapido y escalar al teacher solo los fotogramas con score intermedio.

## Benchmarks y rendimiento

Resultados v2 (AUC de video, media de semillas 42 / 1 / 2):

| Modelo | FF++ test | DFD | Celeb-DF | DeeperForensics | Celeb-DF H.264 CRF 34 | DFD H.264 CRF 34 |
|---|---|---|---|---|---|---|
| F1h-full (`grace_teacher.pth`) | 0,993 | 0,937 | 0,949 | 0,989 | 0,860 | 0,790 |
| F1-full (`grace_teacher_f1.pth`) | 0,995 | 0,942 | 0,952 | 0,986 | 0,852 | 0,751 |
| S3fh student (`grace_student.onnx`) | 0,988 | 0,853 | 0,817 | 0,841 | 0,712 | 0,668 |
| Baseline CLIP ViT-L/14 + LoRA | 0,996 | 0,954 | 0,955 | 0,983 | no disponible | no disponible |
| Baseline Swin-B | 0,995 | 0,903 | 0,857 | 0,883 | no disponible | no disponible |

Resultados v1 (AUC de video, tres semillas, antes del cambio a la lista oficial de Celeb-DF): FF++ 0,997, DFD 0,951, Celeb-DF 0,901 (conjunto interino de 518 videos). Los resultados sobre la lista oficial de test de Celeb-DF estan en el repositorio de GitHub.

## Requisitos de hardware

- Student ONNX (4,7 M de parametros): inferencia en CPU sin GPU; tamano de repo 0,2 GB, cabe en cualquier equipo y en navegador.
- Teacher CLIP ViT-L/14 con LoRA: requiere descargar el backbone CLIP ViT-L/14 via timm; VRAM estimada no disponible en la informacion, pero por tamano del backbone es apto para GPU consumer de gama alta (RTX 4090, 24 GB) y para A100/H100 en servidor.
- Despliegue: PyTorch para el teacher; ONNX Runtime para el student (CPU o navegador). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de preprocesado: recorte de cara con detector SFD, alineacion, redimensionado a 224x224 y RGB en [0, 1]; un tamano de recorte distinto cambia las puntuaciones (ver `app/pipeline.py` en el repositorio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRACE F1h-full | No disponible (CLIP ViT-L/14 + LoRA) | Imagen 224x224 | FF++ 0,993, Celeb-DF 0,949, DFD 0,937 | other | Hugging Face, pesos .pth |
| GRACE S3fh student | 4,7 M | Imagen 224x224 | FF++ 0,988, Celeb-DF 0,817, DFD 0,853 | other | Hugging Face, ONNX |
| CLIP ViT-L/14 + LoRA (baseline) | No disponible | Imagen 224x224 | FF++ 0,996, Celeb-DF 0,955, DFD 0,954 | no disponible | baseline del mismo estudio |
| Swin-B (baseline) | No disponible | Imagen 224x224 | FF++ 0,995, Celeb-DF 0,857, DFD 0,903 | no disponible | baseline del mismo estudio |

GRACE esta a la par de los baselines en video limpio y por delante bajo compresion (las diez degradaciones se detallan en el repositorio de GitHub); su diferencia principal es la explicabilidad por conceptos integrada en el calculo.

## Limitaciones y advertencias

- Deteccion visual basada en fotogramas de face swaps: puede ser enganada por generadores nuevos, por ejemplo caras generadas con difusion.
- Falla con compresion de video muy fuerte (H.264 CRF 40) y con poses de cabeza extremas.
- El resultado debe usarse como evidencia, no como prueba.
- Sensible al preprocesado: un recorte de cara distinto al de entrenamiento (SFD, alineado, 224x224) altera las puntuaciones.
- La demo en vivo sigue usando los archivos v1 hasta que su recorte de cara se iguale al de entrenamiento de v2.
- Licencia "other": las condiciones exactas de uso comercial no estan detalladas en la informacion disponible; hay que consultar el repositorio.
- Los datasets de entrenamiento no se redistribuyen.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica directamente (clasificador), pero si riesgo de falsos positivos y negativos en dominios no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/grace-cap/grace-deepfake-models
- Codigo, resultados e informe: https://github.com/pes1ug23cs178/CAPSTONE_PW_26_RJ_02
- Demo en vivo: https://huggingface.co/spaces/grace-cap/grace-deepfake-check
