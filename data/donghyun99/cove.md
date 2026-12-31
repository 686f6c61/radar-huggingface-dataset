# Donghyun99/COVE

## Resumen

COVE (Learning to Orchestrate Vision Foundation Models for Multi-Task Dense Prediction) es un modelo de visión por computador desarrollado por Donghyun Han, Yuseok Bae, Jung Uk Kim y Hyung-Il Kim, presentado en AAAI 2027. Su propuesta no es ser un vision foundation model más, sino un orquestador: mantiene congelados tres expertos de propósito general (SAM, DINOv2 y V-JEPA 2.1) y entrena únicamente los módulos que componen y enrutan sus características, por tarea y por token.

El modelo resuelve la predicción densa multi-tarea (segmentación semántica, profundidad, normales de superficie, detección de fronteras, parsing humano y saliencia) a partir de una única entrada de imagen a 512x512, reutilizando representaciones ya aprendidas por los expertos congelados en lugar de entrenar un backbone específico por tarea. Esta estrategia reduce drásticamente el número de parámetros entrenables: 126,1 M en la variante NYUD-v2 y 144,8 M en la de PASCAL-Context.

Los pesos liberados en Hugging Face cubren solo los módulos entrenables (EMA), con los expertos congelados descargados aparte desde sus fuentes originales. El repositorio ocupa 1,1 GB, la licencia es MIT y el pipeline declarado es `image-segmentation`. Es relevante ahora porque ofrece un patrón reproducible para combinar modelos fundacionales de visión en tareas densas sin reentrenarlos, con código de entrenamiento, evaluación e inferencia público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Orquestador multi-tarea sobre expertos congelados (SAM, DINOv2, V-JEPA 2.1) con enrutado por tarea y por token |
| Parametros totales | No disponible (solo se publican los parámetros entrenables: 126,1 M en NYUD-v2 y 144,8 M en PASCAL-Context; los expertos congelados se descargan aparte) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 512x512) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la model card usa bf16 en inferencia) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | MIT (código y pesos COVE; los expertos congelados y los datasets tienen sus propias licencias) |
| Formato de pesos | safetensors (EMA de los módulos entrenables) + `config.json` |

## Arquitectura y entrenamiento

COVE congela SAM, DINOv2 y V-JEPA 2.1 y entrena solo los módulos que componen y enrutan las características de esos expertos, de forma diferenciada por tarea y por token. El modelo combina las salidas de los tres expertos en representaciones densas que alimentan cabezas de predicción específicas para cada tarea: segmentación semántica, estimación de profundidad, normales de superficie, detección de fronteras, parsing humano y detección de saliencia, según la variante.

El entrenamiento usa AdamW (lr 5e-4, weight decay 0,01), batch global de 32, 10 % de warmup y decaimiento coseno hasta 5e-6, con EMA de 0,9998 en precisión bf16 y entrada de 512x512. La variante NYUD-v2 entrena 5.000 pasos y la de PASCAL-Context 31.200 pasos. La innovación destacada es el mecanismo denominado Counterfactual Credit Assignment, con κ = λ_cf = 0,5, que guía el enrutado de características. La model card advierte de que los pesos publicados han sido reentrenados con el código liberado y no son los checkpoints exactos de las tablas del paper; el epoch se seleccionó por rendimiento agregado multi-tarea en la partición de validación.

## Capacidades

- Predicción densa multi-tarea sobre una sola imagen: segmentación semántica, profundidad, normales de superficie y detección de fronteras en ambas variantes (NYUD-v2 y PASCAL-Context).
- Tareas adicionales exclusivas de la variante PASCAL-Context: parsing humano (7 clases) y detección de saliencia; la segmentación semántica cubre 21 clases.
- La variante NYUD-v2 predice 40 clases de segmentación y profundidad en metros, sin salida de parsing humano ni saliencia.
- Enrutado de características por tarea y por token que permite que cada tarea seleccione la evidencia de los expertos congelados que le resulta más útil.
- Inferencia con autocast en bf16 sobre CUDA.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Segmentación semántica para análisis de escenas interiores: la variante NYUD-v2 predice 40 clases y profundidad en metros, lo que permite construir mapas de habitaciones y obstáculos para robótica doméstica.
- Automoción y conducción asistida: la predicción conjunta de profundidad, normales de superficie y fronteras aporta información geométrica y de contornos útil para percepción monocular en el pipeline de visión.
- Análisis de personas en imágenes: la variante PASCAL-Context incluye parsing humano de 7 clases y detección de saliencia, aplicable a moda, análisis de multitudes o recorte automático de sujetos.
- Reconstrucción y edición 3D: las normales de superficie y la profundidad por pixel en metros sirven como base para refinado de mallas o estimación de geometría en herramientas de edición.
- Extracción de objetos prominentes para contenido digital: la saliencia y las fronteras permiten generar recortes y máscaras automáticamente en flujos de diseño gráfico.
- Etiquetado automático de datasets: el modelo puede generar etiquetas densas (segmentación, profundidad, normales, fronteras) para preanotar imágenes antes de revisión humana, usando el checkpoint con validación multi-tarea ya seleccionada.
- Investigación en arquitecturas de orquestación: el código y los pesos entrenables permiten reproducir y sustituir los expertos congelados (SAM, DINOv2, V-JEPA 2.1) para estudiar nuevos enrutados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona tablas del paper (AAAI 2027) con resultados multi-tarea, pero no incluye cifras, y además advierte de que los pesos publicados no corresponden exactamente a los checkpoints de dichas tablas.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; como referencia de magnitud, el repositorio de los módulos entrenables ocupa 1,1 GB y la inferencia se ejecuta en bf16. A ello hay que sumar la memoria de los expertos congelados (SAM, DINOv2, V-JEPA 2.1), cuyos pesos se descargan aparte.
- GPU recomendadas: no disponible. La model card indica ejecución con `torch.autocast("cuda", dtype=torch.bfloat16)`, por lo que se requiere una GPU con soporte de bf16 (generaciones Ampere o superiores en NVIDIA).
- Encaje en GPU de consumo: no disponible, condicionado por la memoria que consuman los expertos congelados simultáneamente.
- Opciones de despliegue: el repositorio proporciona código propio con `uv run`, comandos `cove.predict` y `scripts/evaluate.sh`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son orientativos a texto y aquí no aplican).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COVE | 126,1 M o 144,8 M entrenables (expertos congelados aparte) | Imagen 512x512 | Segmentación, profundidad, normales, fronteras, parsing humano, saliencia | MIT | Hugging Face + GitHub |
| SAM | No disponible en la info | Imagen | Segmentación de prompt | Licencia propia del modelo | Fuente original |
| DINOv2 | No disponible en la info | Imagen | Características visuales auto-supervisadas | Licencia propia del modelo | Fuente original |
| V-JEPA 2.1 | No disponible en la info | Imagen/vídeo | Representaciones auto-supervisadas | Licencia propia del modelo | Fuente original |

No hay datos de rendimiento en la información disponible para comparar métricas entre COVE y los expertos, que además cumplen funciones distintas (COVE es el orquestador; SAM, DINOv2 y V-JEPA son los expertos congelados que consume).

## Limitaciones y advertencias

- Los pesos publicados no son los checkpoints exactos del paper: fueron reentrenados con el código liberado y el epoch se eligió por rendimiento agregado en validación.
- Los expertos congelados (SAM, DINOv2, V-JEPA 2.1) no se incluyen en el repositorio y se descargan de sus fuentes originales, cuyo uso está sujeto a las licencias y términos de cada uno.
- Los datasets de entrenamiento (NYUD-v2 y PASCAL-Context) tienen sus propias licencias y términos, independientes de la licencia MIT de COVE.
- La variante NYUD-v2 no produce parsing humano ni saliencia; la PASCAL-Context es la que ofrece ambas, con un número de clases concreto (21 en segmentación, 7 en parsing).
- Riesgo de alucinación y sesgos: no hay información disponible sobre evaluaciones de sesgo ni de robustez.
- Restringido a tareas densas de visión; no ofrece generación de texto, código ni capacidades multilingües.
- Entrada fijada a 512x512 con transformación de validación incluida en el código; no se documentan otras resoluciones.
- El modelo requiere descargar y ejecutar los tres expertos congelados en inferencia, lo que añade complejidad de despliegue y consumo de recursos frente a un modelo monolítico.

## Enlaces

- Hugging Face: https://huggingface.co/Donghyun99/COVE
- Código: https://github.com/DongHyun99/COVE
- Project page: https://donghyun99.github.io/COVE/
- Paper (AAAI 2027): https://github.com/DongHyun99/COVE/blob/main/assets/paper/COVE_AAAI2027.pdf
- Resultado de búsqueda web encontrado (no relacionado con el modelo): https://www.sba7a.loans/sba-7a-loans-small-business-blog/what-are-the-sba-7a-loan-fees/
