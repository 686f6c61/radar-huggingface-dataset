# luisagreda-aidev/pwtp-medcontinual-11m-0bp

## Resumen

PWTP-MedContinual 11M es un modelo de visión por computador para imagen médica desarrollado por Luis Eduardo Agreda González (investigador independiente, Caracas, Venezuela) dentro del framework PWTP (Polar-Woodbury Target Propagation) en su versión v0.11.0. Se trata de un ResNet-18 de 11,18 millones de parámetros entrenado con un algoritmo de aprendizaje continuo sin retropropagación (0-BP) y sin repetición de datos (0-Replay), diseñado para recorrer secuencialmente cinco modalidades clínicas de MedMNIST v2 (PathMNIST, BloodMNIST, DermaMNIST, OrganAMNIST y OCTMNIST) sin almacenar imágenes de pacientes.

El modelo aborda el olvido catastrófico en flujos clínicos multi-hospital con restricciones de privacidad: ninguno de los 11.183.335 parámetros tiene `requires_grad=True`, nunca se invoca `loss.backward()` y no se almacena ninguna imagen de paciente (`stored_patient_images = 0`), de modo que solo cruzan fronteras hospitalarias bases ortonormales de subespacio y estadísticas suficientes de Woodbury de segundo orden. La propuesta es relevante porque la consolidación se hace mediante protección de subespacio polar (SP-PE) y cabezas ridge de Woodbury, con un rendimiento final medio de 48,12 % en las cinco modalidades y 37,51 % en Split-PathMNIST sin identificador de tarea.

Es un prototipo de investigación, no un dispositivo clínico: la propia model card advierte que no debe usarse para diagnóstico. Su interés para desarrolladores e investigadores reside en la combinación de entrenamiento sin backpropagation, ausencia de replay y velocidad de entrenamiento (549,8 img/s en 2× Tesla T4).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PWTP-MedResNet-12M: ResNet-18 con Stateless Parameterless GroupNorm (`affine=False`), Safe SiLU y 21 capas Conv2d, sin BatchNorm |
| Parámetros totales | 11.183.335 (11,18 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada 64×64 RGB) |
| Tipos de cuantización | no disponible (checkpoints en FP16, 0 pasos descartados por desbordamiento FP16) |
| Idiomas soportados | no disponible (modelo de imagen; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch `.pt` (`pwtp_medcontinual_11m_5mod_0bp.pt`, 189,4 MB; `pwtp_medcontinual_splitpath_0bp.pt`, 174,3 MB); librería `pwtp` |

## Arquitectura y entrenamiento

El modelo es un ResNet-18 de 11,18 M de parámetros con GroupNorm sin parámetros afines (`affine=False`) y activación Safe SiLU, lo que elimina la deriva de BatchNorm en aprendizaje continuo. El entrenamiento emplea PWTP v0.11.0 (Polar-Woodbury Target Propagation): crédito Adaptive-λ con Group-GN, Subspace-Protected Polar Express (SP-PE), consolidación en espacio nulo ortogonal (`Q_cons`) y una cabeza ridge de Woodbury sensible a la privacidad. Todos los parámetros mantienen `requires_grad=False`, nunca se llama a `loss.backward()` y el coseno máximo crédito-gradiente es 0,9406 (límite 0,975) en las 21 capas convolucionales y cabezas.

El flujo clínico principal cubre cinco modalidades oficiales de MedMNIST v2 a 64×64 RGB, con 39 clases y 31.384 imágenes de test no vistas: PathMNIST (9 clases) → BloodMNIST (8) → DermaMNIST/HAM10000 (7) → OrganAMNIST (11) → OCTMNIST (4). Se entrenaron 750 pasos por modalidad con `B_global=128` en 2× NVIDIA Tesla T4 (15,64 GB). El segundo experimento es una tarea de aprendizaje incremental por clases sin identificador de tarea sobre Split-PathMNIST (3 fases de 3 clases, 9 clases en una cabeza unificada, 7.180 parches de test). No se almacena ninguna imagen de paciente (`stored_patient_images = 0`).

## Capacidades

- Clasificación de imágenes médicas en cinco modalidades: patología (PathMNIST), sangre (BloodMNIST), dermatología (DermaMNIST/HAM10000), órganos en TC (OrganAMNIST) y OCT retiniana (OCTMNIST).
- Aprendizaje continuo entre modalidades sin repetición de datos y sin retropropagación.
- Aprendizaje incremental por clases (CIL) sin identificador de tarea sobre Split-PathMNIST.
- Diseño que preserva la privacidad: no almacena imágenes de pacientes; solo cruzan fronteras bases de subespacio ortonormales y estadísticas suficientes de Woodbury.
- Inferencia y entrenamiento con parámetros congelados (`requires_grad=False`), sin `loss.backward()`.
- Capacidades de texto, tool calling, agentes, visión general, audio o razonamiento multi-paso declaradas en la model card: no disponibles.

## Casos de uso

- Clasificación de muestras de patología en un flujo hospitalario con datos que no pueden salir del centro: el modelo predice las 9 clases de PathMNIST sobre parches de 64×64 RGB con una exactitud de un solo dominio del 88,18 %.
- Triaje de frotis sanguíneos: BloodMNIST alcanza el 98,07 % de exactitud en el dominio, la mejor cifra de su comparativa, lo que lo hace útil para una primera clasificación de 8 tipos celulares.
- Apoyo a la dermatología en atención primaria: DermaMNIST/HAM10000 presenta 78,30 % de exactitud (7 clases), el mejor resultado de su comparativa, adecuado para cribado no diagnóstico.
- Análisis de imágenes de OCT retiniana: 77,90 % de exactitud en 4 clases dentro del flujo continuo, con 31.384 imágenes de test no vistas.
- Clasificación de órganos en TC: OrganAMNIST con 90,94 % de exactitud en el dominio y 11 clases, útil para etiquetado automático de cortes.
- Aprendizaje federado o multi-hospital sin intercambio de imágenes: el diseño de 0 replay y 0 imágenes almacenadas permite consolidar modelos entre centros compartiendo solo subespacios `Q_cons` y estadísticas de Woodbury.
- Investigación en aprendizaje sin retropropagación: sirve como referencia reproducible con haz de inicialización idéntico (`seed=42`) para comparar PWTP frente a AdamW, LwF o EWC en 2× Tesla T4.

## Benchmarks y rendimiento

Los resultados publicados pertenecen a la propia model card y comparan variantes entrenadas por el autor sobre el mismo flujo de cinco modalidades (750 lotes por modalidad, 31.384 imágenes de test):

| Método | Throughput en 2× T4 | VRAM pico GPU0 | Exactitud media final (↑) | Olvido medio (↓) |
|---|---:|---:|---:|---:|
| Backprop AdamW Joint Oracle (agrupa 66.966 imágenes) | 511,6 img/s | 959 MB | 83,76 % | 0,00 % |
| Backprop AdamW + LwF (0-Replay) | 342,0 img/s | 2.205 MB | 53,22 % | 40,55 % |
| **0-BP PWTP-MedContinual v0.11.0 (0 backprop, 0-Replay)** | **549,8 img/s** | **1.817 MB** | **48,12 %** | **48,20 %** |
| Backprop AdamW (secuencial ingenuo, 0-Replay) | 511,9 img/s | 2.565 MB | 40,16 % | 57,92 % |
| Backprop AdamW + Online EWC (0-Replay) | 501,5 img/s | 1.012 MB | 39,09 % | 58,24 % |
| Backprop Muon-5NS (secuencial ingenuo, 0-Replay) | 435,3 img/s | 924 MB | 38,21 % | 62,95 % |

Exactitudes por modalidad del modelo PWTP tras el flujo continuo: PathMNIST 18,2 %, BloodMNIST 47,2 % (mejor de la comparativa), DermaMNIST 62,4 %, OrganAMNIST 34,9 % y OCTMNIST 77,9 %. Exactitudes de un solo dominio: PathMNIST 88,18 %, BloodMNIST 98,07 %, DermaMNIST 78,30 %, OrganAMNIST 90,94 % y OCTMNIST 77,90 %.

Split-PathMNIST CIL sin identificador de tarea (9 clases, cabeza unificada, 7.180 parches de test):

| Método | Exactitud unificada de 9 clases (↑) | Fase 1 (0–2) | Fase 2 (3–5) | Fase 3 (6–8) |
|---|---:|---:|---:|---:|
| Backprop AdamW Joint Oracle (9 clases agrupadas) | 87,31 % | 96,8 % | 81,6 % | 82,7 % |
| Backprop AdamW + LwF (0-Replay) | 48,93 % | 77,7 % | 45,0 % | 22,4 % |
| **0-BP PWTP-MedContinual + Privacy-Safe Woodbury** | **37,51 %** | 11,3 % | 7,6 % | **93,4 %** |
| Backprop AdamW (CIL ingenua, 0-Replay) | 31,06 % | 0,0 % | 0,0 % | 93,1 % |
| Backprop AdamW + Online EWC (0-Replay) | 30,59 % | 0,0 % | 0,0 % | 91,7 % |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Entrenamiento reportado: 2× NVIDIA Tesla T4 (15,64 GB) con un pico de VRAM en GPU0 de 1.817 MB y 549,8 img/s en el flujo de cinco modalidades.
- Requisito de memoria para inferencia: no disponible de forma explícita; el checkpoint del flujo de cinco modalidades ocupa 189,4 MB en disco y el de Split-PathMNIST 174,3 MB.
- GPU recomendadas: no disponibles como lista oficial; el entrenamiento se validó en Tesla T4.
- Encaje en GPU de consumo: por el tamaño de los pesos (189,4 MB), el modelo cabe con holgura en cualquier GPU de consumo con al menos unos pocos GB de VRAM; el dato exacto de VRAM para inferencia no está publicado.
- Opciones de despliegue: la model card indica la librería `pwtp` (v0.11.0) y checkpoints `.pt` de PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 549,8 img/s en 2× Tesla T4 durante el entrenamiento continuo; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo / método | Parámetros | Contexto / entrada | Exactitud media 5 modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWTP-MedContinual 11M (este modelo) | 11,18 M | 64×64 RGB | 48,12 % | MIT | Hugging Face, repo 0,4 GB |
| Backprop AdamW + LwF | ResNet-18-GN 11,18 M (misma inicialización) | 64×64 RGB | 53,22 % | no disponible | solo resultados en la model card |
| Backprop AdamW + Online EWC | ResNet-18-GN 11,18 M | 64×64 RGB | 39,09 % | no disponible | solo resultados en la model card |
| Backprop AdamW Joint Oracle (cota superior) | ResNet-18-GN 11,18 M | 64×64 RGB | 83,76 % | no disponible | solo resultados en la model card |

Fuera del marco PWTP no se identifican en la información disponible modelos comparables publicados para este flujo de imagen médica.

## Limitaciones y advertencias

- La model card marca explícitamente el modelo como prototipo de investigación y excluye su uso para diagnóstico clínico.
- Brecha frente a LwF: 48,12 % frente a 53,22 % de exactitud media final (−5,10 puntos); el umbral de energía por capa de 0,92 deja un 8 % de varianza sin proteger por capa a lo largo de 20 capas residuales, con un 18,9 % teórico de supervivencia frente al 18,2 % observado en PathMNIST.
- Olvido elevado en la primera modalidad: 18,2 % en PathMNIST y 34,9 % en OrganAMNIST tras el flujo continuo.
- En Split-PathMNIST CIL, las fases 1 y 2 caen a 11,3 % y 7,6 %, con una exactitud unificada de 37,51 % frente al 48,93 % de LwF y el 31,06 % de AdamW ingenuo.
- No se importa texto ni idiomas: el modelo solo procesa imágenes de 64×64 RGB; no tiene capacidad de generación de lenguaje, tool calling ni agentes.
- Riesgo de alucinación en clasificación: al ser un clasificador de imagen, el error se manifiesta como etiquetas incorrectas con alta confianza; no hay calibración publicada.
- No se informan sesgos conocidos ni evaluación fuera de MedMNIST; los resultados son sobre conjuntos de test estándar de 64×64 y no garantizan generalización a imágenes clínicas de resolución completa.
- Licencia MIT: permite uso comercial sin restricciones, pero las restricciones de uso clínico proceden de la advertencia de la model card, no de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay paper revisado por pares: la evidencia se limita a un preprint con concepto DOI de Zenodo.
- La longitud de contexto y las capacidades multilingües no aplican; cualquier integración debe asumir un clasificador de imagen fijo con `requires_grad=False`.

## Enlaces

- Hugging Face: https://huggingface.co/luisagreda-aidev/pwtp-medcontinual-11m-0bp
- Framework PWTP: https://github.com/luisagreda-aidev/pwtp
- Preprint (concept DOI): https://doi.org/10.5281/zenodo.25641480
- ORCID del autor: https://orcid.org/0009-0005-0761-9337
- Dataset MedMNIST: https://medmnist.com/
