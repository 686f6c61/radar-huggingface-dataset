# adhikariraju38/quantum-bottleneck-brain-tumor-segmentation

## Resumen

`quantum-bottleneck-brain-tumor-segmentation` es un conjunto de pesos entrenados para segmentación de tumores cerebrales en resonancia magnética (MRI) axial, publicados por el autor de Hugging Face `adhikariraju38` como material de reproducción del artículo "Investigating Quantum Bottleneck Effects in Transfer Learning for MRI Brain Tumor Segmentation" (Gautam, Sah, Yadav, Sthapit y Raut, *International Journal of Computing and Digital Systems*, 2026, aceptado condicionalmente). El modelo es una U-Net con encoder VGG16 congelado preentrenado en ImageNet y un cuello de botella que puede ser clásico, cuántico (4 qubits, 2 capas) o inexistente, según la ejecución.

La entrada es un corte axial de 128×128 píxeles con tres canales (FLAIR, T1 y T1ce), cada uno normalizado min-max a [0, 1], y la salida son logits de tumor completo (whole-tumour). El repositorio ocupa 2,4 GB e incluye los pesos finales de cada ejecución de entrenamiento, no los del encoder VGG16 congelado, que se reconstruye desde torchvision.

Su relevancia es metodológica: permite reproducir y comparar variantes cuánticas frente a clásicas en un mismo pipeline de transfer learning médico, además de reproducir los defectos estudiados en el artículo (ejecuciones sin skip connections, con partición por slice o con circuito cuántico aleatorio congelado). No es un modelo de propósito general ni un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder VGG16 congelado (ImageNet) y cuello de botella configurable: cuántico (4 qubits, 2 capas), clásico de anchura 4 o inexistente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 128×128 píxeles, 3 canales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (diccionario con claves `cfg` y `model`), un `runs/<run>/final.pt` por ejecución |

## Arquitectura y entrenamiento

La arquitectura es una U-Net cuya rama codificadora es una VGG16 preentrenada en ImageNet y mantenida congelada durante el entrenamiento; el cuello de botella entre encoder y decoder varía entre ejecuciones: `q4l2` (circuito cuántico de 4 qubits y 2 capas), `q4l2fix` (circuito cuántico con parámetros aleatorios congelados, como control), `c4` (cuello clásico de anchura 4) y `none` (sin cuello de botella). El decoder produce logits de tumor completo a partir de la entrada de 128×128 con canales FLAIR, T1 y T1ce normalizados min-max a [0, 1].

Los datos de entrenamiento proceden de BraTS 2020 (con 74 pacientes de test fijos, prefijo `B_`) y de TCGA-LGG por folds (prefijo `L<k>_`). Las ejecuciones se etiquetan además con `skip`/`noskip`, `pat`/`slc` (partición por paciente o por slice) y `s<seed>` (semilla). Las variantes `noskip`, `slc` y `fix` reproducen defectos estudiados en el artículo y no están pensadas para uso real. No se dispone de número de tokens, composición detallada del dataset ni información sobre RLHF/DPO, por no tratarse de un modelo de lenguaje. Falta la ejecución `L0_q4l2_skip_pat_s0` (LGG fold 0, cuántico, semilla 0): sus pesos finales no se guardaron durante el entrenamiento, aunque sus resultados están en el repositorio de GitHub.

## Capacidades

- Segmentación de tumor cerebral completo (whole-tumour) en cortes axiales de MRI de 128×128 píxeles con canales FLAIR, T1 y T1ce.
- Salida en forma de logits por píxel, apta para umbralización y cálculo de métricas de solapamiento.
- Variantes de cuello de botella comparables entre sí (cuántico, cuántico congelado, clásico e inexistente) para estudios de ablación.
- Ejecuciones con partición por paciente o por slice, y con o sin skip connections, para reproducir los experimentos del artículo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (etiquetas think), visión general, audio ni otras modalidades fuera de la MRI descrita.

## Casos de uso

- Reproducción del artículo: cargar cada `runs/<run>/final.pt` con `build_model`, reconstruir el VGG16 desde torchvision y evaluar las métricas sobre los 74 pacientes fijos de BraTS 2020 y los folds de TCGA-LGG, para verificar los resultados publicados.
- Estudio de ablación cuántico frente a clásico: comparar `q4l2`, `q4l2fix`, `c4` y `none` bajo el mismo pipeline y la misma partición por paciente, aislando el efecto del cuello de botella cuántico.
- Análisis de defectos de entrenamiento: usar las ejecuciones `noskip`, `slc` y `fix` como controles negativos para estudiar cómo degradan la segmentación la ausencia de skip connections, la partición por slice (fuga de información entre train y test) y un circuito cuántico aleatorio congelado.
- Docencia e investigación en computación cuántica aplicada: emplear el repositorio como ejemplo reproducible de integración de un circuito cuántico de 4 qubits dentro de una U-Net de segmentación médica.
- Punto de partida para transfer learning en MRI: reutilizar el encoder VGG16 congelado y el pipeline de normalización min-max de FLAIR, T1 y T1ce como base para experimentos propios con otros cuellos de botella o resoluciones.
- Validación de infraestructura de inferencia médica: servir el modelo con PyTorch para comprobar latencias y flujos de carga de pesos antes de integrarlo en un entorno de investigación, sin uso clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub para los resultados por ejecución y al artículo para las métricas comparativas, pero no incluye cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 2,4 GB y cada ejecución guarda solo los pesos del decoder y del cuello de botella (el encoder VGG16 se reconstruye desde torchvision), por lo que el peso en memoria de una ejecución individual es menor que el tamaño total del repo.
- GPU recomendadas: no disponible; al tratarse de una U-Net con VGG16 a 128×128, cualquier GPU con soporte CUDA es suficiente en principio, pero no hay datos publicados de VRAM ni de latencia.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño de entrada (128×128) y la naturaleza del modelo, es previsible que quepa en GPU de consumo, aunque no se confirma en la documentación.
- Opciones de despliegue: PyTorch con `build_model` y torchvision para el encoder; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia cualitativa de la misma categoría (segmentación de tumores cerebrales en BraTS con encoder preentrenado), cabría comparar con U-Net y nnU-Net estándar sobre BraTS, pero no hay cifras publicadas en la información disponible para establecer la comparación.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quantum-bottleneck-brain-tumor-segmentation | no disponible | 128×128×3 (FLAIR, T1, T1ce) | no disponible | CC BY 4.0 | Hugging Face (0 descargas, 1 like) |
| Alternativas de segmentación BraTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: la model card indica explícitamente que no debe usarse para diagnóstico ni para decisiones de tratamiento.
- Uso previsto restringido a investigación y reproducción del artículo; no hay validación clínica publicada.
- Entrada fija de 128×128 píxeles y tres canales concretos (FLAIR, T1, T1ce) normalizados min-max a [0, 1]; cualquier otra modalidad, resolución o normalización queda fuera de lo entrenado.
- Las ejecuciones `noskip`, `slc` y `fix` reproducen defectos del estudio y no están pensadas para uso real; usarlas como modelo operativo daría resultados degradados.
- Falta la ejecución `L0_q4l2_skip_pat_s0` (pesos no guardados), lo que impide reproducir completamente ese punto del artículo solo con los pesos del repositorio.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el uso debe respetar además los términos de BraTS 2020 y TCGA-LGG, que pueden imponer condiciones adicionales sobre los datos y los modelos derivados.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y falsos negativos en la segmentación, sin métricas publicadas en la información disponible para cuantificarlo.
- Sesgos conocidos: no disponibles; el entrenamiento se limita a BraTS 2020 y TCGA-LGG, por lo que la generalización a otras poblaciones, equipos o protocolos de adquisición no está documentada.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/adhikariraju38/quantum-bottleneck-brain-tumor-segmentation
- GitHub (código, resultados por ejecución y ejemplo de carga): https://github.com/adhikariraju38/quantum-bottleneck-brain-tumor-segmentation
- Artículo de referencia: G. Gautam, S. S. Sah, R. K. Yadav, B. Sthapit y J. Raut, "Investigating Quantum Bottleneck Effects in Transfer Learning for MRI Brain Tumor Segmentation", *International Journal of Computing and Digital Systems*, 2026 (aceptado condicionalmente; versión revisada en revisión). No se proporciona URL directa en la información disponible.
