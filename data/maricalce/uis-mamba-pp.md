# Maricalce/UIS-Mamba-PP

## Resumen

UIS-Mamba++ es un modelo de segmentación de instancias subacuáticas publicado en IEEE TPAMI 2026 por Zongji Yu, Hao Fang, Zhiyang Chen, Sam Kwong y Runmin Cong. El repositorio `Maricalce/UIS-Mamba-PP` distribuye los checkpoints preentrenados oficiales del artículo, que combinan un backbone basado en modelos de espacio de estados (Mamba) con dos mecanismos propios: Iterative Graph Scan (IGS) y Hidden State Modulation (HSM). El objetivo es resolver la segmentación de instancias en imágenes submarinas, un dominio donde la turbidez, la baja iluminación, el bajo contraste y la presencia de objetos camuflados degradan gravemente los detectores y segmentadores convencionales.

El modelo se ofrece en tres escalas de backbone (Tiny, Small y Base) con 58M, 78M y 117M parámetros respectivamente, y se publican nueve checkpoints que cubren los conjuntos de datos UIIS, USIS10K y USIS16K. La arquitectura sustituye la atención cuadrática de los transformers por un escaneo selectivo de tipo Mamba, lo que reduce el coste computacional y mejora la robustez frente a artefactos de color y textura típicos del medio acuático. Es relevante ahora porque la segmentación subacuática tiene aplicaciones directas en robótica marina, monitorización de arrecifes, acuicultura e inspección de infraestructuras sumergidas, y porque los modelos Mamba están emergiendo como alternativa eficiente a los transformers en visión por computador.

La licencia Apache-2.0 permite uso comercial y modificación, y los pesos se distribuyen en formato PyTorch (`.pth`) con configuraciones de inferencia compatibles con MMDetection.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state-space model) con Iterative Graph Scan (IGS) y Hidden State Modulation (HSM), integrada en un framework de segmentación de instancias compatible con MMDetection |
| Parametros totales | 58M (Tiny), 78M (Small), 117M (Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pth` (checkpoints de MMDetection); tamaños de 220 MB a 495 MB por checkpoint |

## Arquitectura y entrenamiento

UIS-Mamba++ es una red de segmentación de instancias de un solo escenario construida sobre un backbone de modelos de espacio de estados (Mamba). A diferencia de los transformers de visión, Mamba procesa la secuencia de parches con un escaneo selectivo de coste lineal en el número de tokens, lo que permite manejar resoluciones altas con menor huella de memoria. Sobre ese backbone, el modelo introduce dos innovaciones: Iterative Graph Scan (IGS), que construye y recorre árboles de expansión sobre las características para capturar dependencias de largo alcance entre regiones de la imagen, y Hidden State Modulation (HSM), que modula los estados ocultos del SSM para atenuar la propagación de ruido y artefactos propios de escenas subacuáticas (turbidez, dispersión de color, camuflaje).

El entrenamiento se realiza sobre los conjuntos de datos UIIS, USIS10K y USIS16K, que son referencias habituales en segmentación de instancias subacuáticas. La model card no detalla el número de tokens de entrenamiento, la composición exacta de los datasets ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de visión). Los checkpoints publicados tienen los estados del optimizador y los buffers de entrenamiento eliminados para reducir el tamaño de descarga, y cargan con `strict=True` usando las configuraciones estándar de inferencia del repositorio de código. El artículo se publica en IEEE TPAMI 2026 y tiene una conferencia precursora (UIS-Mamba, ACM Multimedia 2025).

## Capacidades

- Segmentación de instancias en imágenes subacuáticas: detecta y delimita píxel a píxel cada objeto individual del fondo marino.
- Robustez frente a degradaciones acuáticas: turbidez, baja iluminación, bajo contraste, dispersión de color y objetos camuflados.
- Tres escalas de backbone (Tiny, Small, Base) para equilibrar precisión y coste computacional.
- Modelo específico de visión: no soporta generación de texto, razonamiento lingüístico, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no aplicables.
- Visualización de los árboles de expansión IGS-HSM mediante el script `scripts/visualize_multilayer.py` del repositorio.

## Casos de uso

- Monitorización de arrecifes de coral: el modelo permite inventariar y contar colonias de coral y peces en vídeo o imágenes submarinas, usando el checkpoint Base sobre USIS16K para maximizar la precisión en escenas con muchas instancias pequeñas (AP_S = 61,2).
- Acuicultura y control de biomasa: segmentación de peces individuales en jaulas flotantes para estimar densidad y tamaño; el backbone Tiny (58M) es adecuado para despliegue en embarcaciones con GPU de consumo.
- Inspección de infraestructuras sumergidas: detección de corrosión, fisuras y organismos incrustados en pilares de puentes, tuberías y cascos mediante el checkpoint UIIS, entrenado para escenas de baja visibilidad.
- Robótica marina autónoma: integración del modelo en vehículos submarinos no tripulados (AUV) para evitar obstáculos y manipular objetos; el coste lineal de Mamba facilita la inferencia en tiempo real con GPUs embarcadas.
- Conservación y seguimiento de biodiversidad: análisis automatizado de transectos submarinos para contar especies y detectar cambios en la comunidad bentónica a lo largo del tiempo.
- Limpieza de basura marina: segmentación de plásticos y residuos en el fondo para guiar brazos robóticos de recogida; el checkpoint USIS10K ofrece el mejor equilibrio mAP/AP50 (49,0 / 66,1) para objetos de tamaño medio y grande.
- Investigación en visión subacuática: uso de los árboles IGS-HSM visualizados para interpretar qué regiones atiende el modelo, útil en estudios de explicabilidad y en el desarrollo de nuevos métodos.

## Benchmarks y rendimiento

Resultados reportados en el artículo (mAP, AP50, AP75 y AP por tamaño de objeto):

| Dataset | Backbone | Params | mAP | AP50 | AP75 | AP_S | AP_M | AP_L |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| UIIS | UIS-Mamba++-T | 58M | 30,3 | 49,0 | 32,6 | 10,6 | 25,5 | 42,8 |
| UIIS | UIS-Mamba++-S | 78M | 31,5 | 49,8 | 34,4 | 10,9 | 26,2 | 43,2 |
| UIIS | UIS-Mamba++-B | 117M | 32,2 | 50,3 | 35,4 | 11,1 | 26,8 | 46,5 |
| USIS10K | UIS-Mamba++-T | 58M | 45,8 | 63,2 | 51,9 | 18,5 | 38,6 | 58,3 |
| USIS10K | UIS-Mamba++-S | 78M | 47,3 | 65,0 | 53,5 | 19,2 | 39,7 | 59,8 |
| USIS10K | UIS-Mamba++-B | 117M | 49,0 | 66,1 | 54,8 | 20,1 | 41,2 | 62,5 |
| USIS16K | UIS-Mamba++-T | 58M | 84,4 | 97,2 | 90,7 | 60,1 | 78,1 | 84,9 |
| USIS16K | UIS-Mamba++-S | 78M | 85,1 | 97,5 | 91,5 | 61,0 | 79,3 | 85,6 |
| USIS16K | UIS-Mamba++-B | 117M | 85,7 | 97,9 | 92,0 | 61,2 | 80,4 | 86,5 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Como referencia orientativa, un modelo de 58M-117M parámetros en precisión FP32 requiere del orden de 0,2-0,5 GB solo para los pesos, más el coste de activaciones que depende de la resolución de entrada; en FP16 el peso se reduce a la mitad.
- GPU recomendadas: no se especifican en la documentación. Por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder ejecutar los checkpoints Tiny y Small; el Base requiere algo más de margen según la resolución.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido número de parámetros; no se confirma en la información disponible.
- Opciones de despliegue: el repositorio oficial usa MMDetection y scripts de evaluación (`scripts/eval.py`) con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo). Tampoco se menciona exportación a ONNX o TensorRT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP (UIIS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UIS-Mamba++-T | 58M | no disponible | 30,3 | Apache-2.0 | Hugging Face |
| UIS-Mamba++-S | 78M | no disponible | 31,5 | Apache-2.0 | Hugging Face |
| UIS-Mamba++-B | 117M | no disponible | 32,2 | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de modelos comparables de segmentación de instancias subacuáticas (como Mask R-CNN, SOLOv2 o variantes basadas en transformers) para establecer una comparativa cuantitativa. La model card solo reporta los resultados del propio UIS-Mamba++.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente en dominios subacuáticos (UIIS, USIS10K, USIS16K); su rendimiento fuera de ese dominio no está evaluado y probablemente sea pobre.
- Riesgo de alucinación: en segmentación de instancias, el equivalente son falsos positivos y máscaras mal delimitadas en escenas con camuflaje extremo o visibilidad muy reducida; los valores AP_S en UIIS (en torno a 11) indican dificultad notable con objetos pequeños.
- Limitaciones de contexto o idioma: no aplica ventana de contexto textual; el modelo no procesa lenguaje. La resolución de entrada y el número máximo de instancias detectables no se detallan en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Caveats para producción: los checkpoints se publican sin estados del optimizador y sin buffers de entrenamiento; deben cargarse con las configuraciones de inferencia del repositorio de código. No se documentan métricas de latencia ni pruebas de robustez fuera de los datasets de evaluación. La fecha de creación del repositorio (2026) y el hecho de que tenga 0 descargas y 0 likes sugieren un modelo muy reciente y sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Maricalce/UIS-Mamba-PP
- Repositorio de código: https://github.com/Maricalce/UIS-Mamba-PP
- Artículo TPAMI 2026 (citado en la model card): UIS-Mamba++: Iterative Graph Scan and Hidden State Modulation for Robust Underwater Instance Segmentation, Yu, Fang, Chen, Kwong, Cong, IEEE TPAMI, 2026.
- Artículo precursor ACM Multimedia 2025: UIS-Mamba: Exploring Mamba for Underwater Instance Segmentation via Dynamic Tree Scan and Hidden State Weaken, Cong, Yu, Fang, Sun, Kwong, pp. 343-352.
- Checksums de los checkpoints: `SHA256SUMS.txt` dentro del repositorio de Hugging Face.
