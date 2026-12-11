# David-MRI-ORG/mednext-3dconvnext-baseline-breast

## Resumen

mednext-3dconvnext-baseline-breast es un modelo de segmentación de imágenes médicas en 3D desarrollado por David-MRI-ORG. Se trata de un baseline que combina la arquitectura MedNeXt (una familia de redes convolucionales 3D diseñadas específicamente para imágenes médicas) con bloques ConvNeXt 3D, aplicado a la segmentación de estructuras en resonancia magnética de mama. El modelo está publicado en Hugging Face bajo licencia MIT y acceso restringido (gated).

El modelo resuelve la tarea de segmentación volumétrica (voxel-wise) en imágenes de MRI, un problema central en oncología radiológica para delimitar lesiones y tejidos. Con 8.073.219 parámetros totales, es un modelo compacto orientado a servir como referencia (baseline) frente al cual comparar variantes más elaboradas dentro de la misma línea de investigación.

Su relevancia actual radica en la escasez de baselines reproducibles y abiertos para segmentación 3D de mama, y en que adopta una arquitectura híbrida MedNeXt/ConvNeXt 3D que ha demostrado buen rendimiento en tareas de segmentación médica volumétrica. El repositorio es pequeño (0,3 GB) y los pesos están en formato safetensors, lo que facilita su integración en pipelines de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MedNeXt con bloques ConvNeXt 3D (CNN 3D) |
| Parametros totales | 8.073.219 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo convolucional, no basado en atención) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red convolucional 3D pura (sin mecanismos de atención global), construida sobre el diseño MedNeXt e incorporando bloques ConvNeXt 3D. MedNeXt propone un diseño de CNN 3D con up/down-sampling y bloques residuales optimizados para volúmenes médicos, y ConvNeXt aporta un diseño modernizado de bloque convolucional (convoluciones depthwise de kernel grande, normalización LayerNorm y activaciones GELU). La combinación da lugar a una arquitectura encoder-decoder orientada a segmentación densa voxel a voxel.

Los tags del repositorio mencionan tanto breast-cancer/mri como brats/brats2023/brain-tumor-segmentation, lo que sugiere que el autor reutiliza un pipeline de entrenamiento originalmente pensado para BraTS 2023 y lo adapta al dominio de mama. No se dispone de información sobre el número de tokens/volúmenes de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de aumento de datos específicas, RLHF/DPO (no aplicables aquí) o estrategias de decodificación. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura híbrida.

## Capacidades

- Segmentación semántica 3D voxel a voxel de volúmenes de resonancia magnética.
- Procesamiento de imágenes médicas volumétricas (entrada 3D, salida de máscaras 3D).
- Especialización en tejido mamario y lesiones en MRI de mama.
- Reutilización potencial del pipeline para otras tareas de segmentación (p. ej., tumores cerebrales, según los tags brats/brats2023).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión 2D natural, audio ni otras modalidades fuera de imagen médica 3D.

## Casos de uso

- Delimitación automática de lesiones mamarias en MRI: el modelo genera máscaras volumétricas que pueden asistir al radiólogo en la medición y el seguimiento de tumores, reduciendo el tiempo de delineación manual.
- Baseline de referencia en investigación: al ser un modelo compacto y abierto, sirve para comparar el rendimiento de variantes MedNeXt/ConvNeXt 3D más grandes o con cambios arquitectónicos en experimentos de segmentación mamaria.
- Preprocesamiento en pipelines de radiómica: las máscaras generadas pueden alimentar la extracción de características radiómicas (textura, forma, intensidad) sobre la región de interés.
- Control de calidad de segmentaciones manuales: el modelo puede señalar discrepancias entre la máscara predicha y la anotación humana, ayudando a detectar errores en bases de datos de entrenamiento.
- Adaptación a otras modalidades o anatomías: gracias a su naturaleza convolucional 3D y a su tamaño reducido, es viable hacer fine-tuning con datasets pequeños en entornos con recursos limitados.
- Despliegue en entornos con GPU de gama media: con 8 millones de parámetros, puede ejecutarse en GPUs consumer para inferencia sobre volúmenes individuales, lo que facilita prototipado clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 8,07 M de parámetros y pesos en fp32, el modelo ocupa aproximadamente 32 MB, por lo que la VRAM vendrá dominada por el tamaño del volumen de entrada y las activaciones intermedias (típicamente unos pocos GB para volúmenes 3D completos).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para volúmenes completos; A100/H100 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 o superiores, siempre que el volumen se procese por parches o con batch pequeño.
- Opciones de despliegue: PyTorch nativo (librería declarada), exportación a ONNX/TorchScript no documentada; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mednext-3dconvnext-baseline-breast | 8,07 M | no aplica | Segmentación MRI mama 3D | MIT | Gated en HF |
| nnU-Net (referencia) | variable (decenas de M) | no aplica | Segmentación médica 3D genérica | Apache 2.0 | Abierto |
| MedNeXt original | variable (M/L) | no aplica | Segmentación médica 3D | MIT (según repo) | Abierto |
| MONAI Generative / SegResNet | variable | no aplica | Segmentación médica 3D | Apache 2.0 | Abierto |

No se dispone de datos de rendimiento comparativo publicados para este modelo concreto, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigación: no está validado clínicamente ni cuenta con marcado CE/FDA; no debe usarse para diagnóstico autónomo.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento, por lo que pueden existir sesgos de población, equipo de adquisición o protocolo de imagen.
- Riesgo de alucinación de segmentación: como toda red de segmentación, puede generar máscaras plausibles pero incorrectas en volúmenes fuera de distribución.
- Dominio limitado: aunque los tags mencionan BraTS, el modelo está etiquetado como baseline de mama; su generalización a otras anatomías no está garantizada sin fine-tuning.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad inmediata.
- Sin información sobre cuantización ni despliegue en producción: no hay guías oficiales para exportación, optimización ni inferencia a gran escala.
- Licencia MIT: permite uso comercial, pero la responsabilidad legal y regulatoria en contexto clínico recae en el integrador.

## Enlaces

- Hugging Face: https://huggingface.co/David-MRI-ORG/mednext-3dconvnext-baseline-breast
- DOI: https://doi.org/10.57967/hf/10872
- Repositorio MedNeXt (referencia arquitectónica): no disponible en la información proporcionada
- Paper MedNeXt: no disponible en la información proporcionada
- Paper ConvNeXt: no disponible en la información proporcionada
- Dataset BraTS 2023: no disponible en la información proporcionada
