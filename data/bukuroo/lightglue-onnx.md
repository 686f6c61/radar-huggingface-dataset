# bukuroo/LightGlue-ONNX

## Resumen

LightGlue-ONNX es una exportación al formato ONNX del modelo LightGlue, un emparejador de características locales (local feature matcher) basado en aprendizaje profundo. Lo publica el usuario bukuroo en Hugging Face bajo licencia Apache 2.0. LightGlue, desarrollado originalmente por Philipp Lindenberger, Paul-Edouard Sarlin y Marc Pollefeys (ETH Zúrich), resuelve el problema de establecer correspondencias entre puntos clave de dos imágenes, sustituyendo a los clásicos algoritmos de matching como el ratio test de Lowe o SuperGlue.

La relevancia de esta ficha radica en su formato de despliegue: al estar exportado a ONNX, el modelo puede ejecutarse en entornos de inferencia ligeros (ONNX Runtime, servidores sin CUDA, navegador mediante WebAssembly) sin depender de PyTorch. Esto facilita su integración en pipelines de visión por computador en producción donde el peso del framework o la portabilidad son críticos.

No obstante, la información disponible en el repositorio es extremadamente escasa: el repo no contiene pesos visibles (tamaño 0.0 GB), no hay pipeline declarado, no se especifican idiomas ni se publican benchmarks. La model card únicamente remite al release original bukuroo/ALIKED-LightGlue-ONNX, lo que sugiere que este repositorio es una variante o enlace derivado de aquel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Emparejador de caracteristicas basado en atencion (LightGlue, transformer de matching) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

LightGlue es un emparejador de puntos clave que, a partir de descriptores de características locales (típicamente extraídos por un detector como SuperPoint o ALIKED), predice correspondencias entre dos imágenes mediante un mecanismo de atención. Su innovación principal frente a SuperGlue es la adaptatividad: el número de capas de atención y el coste computacional se ajustan dinámicamente según la dificultad del par de imágenes, de modo que pares fáciles se resuelven con pocas capas y pares difíciles reciben más cómputo. Esto reduce la latencia en inferencia sin sacrificar precisión.

El modelo original se entrena de forma supervisada sobre pares de imágenes con correspondencias conocidas (por ejemplo, datasets de reconstrucción 3D y homografías). No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de visión de este tipo). La exportación a ONNX conserva la topología de red y los pesos del modelo original, pero no se documenta en este repositorio el proceso de exportación, las opsets utilizadas ni las verificaciones de equivalencia numérica.

## Capacidades

- Emparejamiento de puntos clave entre pares de imágenes (feature matching).
- Extracción de correspondencias densas o dispersas a partir de descriptores de características.
- Integración con detectores de puntos clave como SuperPoint y ALIKED (este último referenciado en el repo original).
- Inferencia portable mediante ONNX Runtime en CPU, GPU y entornos WebAssembly.
- Adaptatividad computacional: ajusta el número de capas de atención según la dificultad del par.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, visión generativa, audio ni modo de razonamiento.

## Casos de uso

- Reconstrucción 3D y fotogrametría: el modelo empareja puntos entre imágenes de una misma escena para estimar la geometría epipolar y alimentar pipelines de structure-from-motion. Su adaptatividad reduce el coste en pares de imágenes con solapamiento alto.
- SLAM visual: en sistemas de localización y mapeo simultáneos, el emparejador establece correspondencias entre fotogramas consecutivos o entre fotograma y mapa; la exportación ONNX permite desplegarlo en robots con hardware embebido sin PyTorch.
- Registro de imágenes (image registration): alineación de imágenes médicas, satelitales o industriales mediante correspondencias de puntos clave, útil en control de calidad y teledetección.
- Despliegue en navegador: al estar en ONNX, puede ejecutarse con ONNX Runtime Web o WebAssembly para aplicaciones de realidad aumentada o edición de imágenes en el cliente, sin backend.
- Servicios de inferencia ligeros: integración en microservicios con ONNX Runtime o Triton Inference Server para tareas de matching bajo demanda, con menor huella de memoria que un despliegue PyTorch.
- Verificación de identidad y autenticación basada en imagen: emparejamiento de puntos clave entre una imagen de referencia y una captura para comprobar coincidencia geométrica, como capa auxiliar en sistemas antifraude.
- Automatización de inspección visual: comparación de imágenes de producto o de superficies para detectar desplazamientos o defectos mediante correspondencias geométricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser un emparejador de características, la huella típica es muy inferior a la de un modelo de lenguaje, pero no se documenta el tamaño de los pesos en este repo (0.0 GB).
- GPU recomendadas: no disponibles. Por la naturaleza del modelo y el formato ONNX, es apto para GPUs de gama media y para ejecución en CPU.
- Cabe en GPU de consumo: previsiblemente sí (modelo de matching, no de lenguaje), pero no se confirma con datos del repositorio.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), ONNX Runtime Web/WebAssembly, Triton Inference Server con backend ONNX. No se documenta soporte para vLLM, llama.cpp ni Ollama (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Contexto / entrada | Disponibilidad |
|---|---|---|---|---|---|
| LightGlue-ONNX (este repo) | Emparejador de características | ONNX | Apache 2.0 | Pares de imágenes | Hugging Face, repo sin pesos visibles |
| SuperGlue | Emparejador de características | PyTorch | Licencia no comercial (uso académico) | Pares de imágenes | Repositorio oficial |
| LightGlue (original) | Emparejador de características | PyTorch | Apache 2.0 | Pares de imágenes | GitHub oficial (cvg/LightGlue) |
| ALIKED-LightGlue-ONNX | Detector + emparejador | ONNX | Apache 2.0 | Pares de imágenes | Hugging Face (bukuroo) |

No se dispone de datos de rendimiento comparativo en la información proporcionada para cuantificar diferencias de precisión o latencia entre estas alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos visibles (tamaño 0.0 GB) ni pipeline declarado, por lo que no se puede verificar que el artefacto ONNX sea funcional ni descargable.
- No se documenta la opset de ONNX, el proceso de exportación ni la equivalencia numérica con el modelo original; existe riesgo de discrepancias en inferencia.
- No se especifican los detectores de puntos clave compatibles ni el formato exacto de entrada/salida del grafo ONNX.
- Al ser un modelo de visión, no procesa lenguaje: no aplican sesgos lingüísticos, pero sí posibles sesgos en los datasets de entrenamiento originales (escenas urbanas, iluminación, dominios concretos).
- Riesgo de fallo en escenas con texturas repetitivas, cambios extremos de iluminación o puntos de vista muy dispares, limitación inherente a los emparejadores de características.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo original LightGlue y del detector asociado (ALIKED/SuperPoint) antes de producción.
- El repositorio parece ser un derivado o enlace del release bukuroo/ALIKED-LightGlue-ONNX; la trazabilidad y el mantenimiento no están garantizados.
- Fecha de creación futura (2026-12-03) en los metadatos, lo que sugiere posible error de marcado o repositorio de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/bukuroo/LightGlue-ONNX
- Release original referenciado: https://huggingface.co/bukuroo/ALIKED-LightGlue-ONNX
- Repositorio oficial de LightGlue (GitHub): https://github.com/cvg/LightGlue
- Página del proyecto LightGlue (ETH Zúrich): https://cvg.github.io/LightGlue/
