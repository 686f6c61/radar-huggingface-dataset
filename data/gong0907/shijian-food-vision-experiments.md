# gong0907/Shijian-Food-Vision-Experiments

## Resumen

Shijian-Food-Vision-Experiments es un archivo de investigación publicado por el autor gong0907 en Hugging Face que reúne componentes de visión por computador entrenados para identificar ingredientes visibles en fotografías de comida china y asignarlos a cada ración o plato individual. El repositorio agrupa cabezas de clasificación multietiqueta, adaptadores LoRA sobre modelos de lenguaje y visión, y módulos de detección y segmentación (YOLO11n), junto con trazas de entrenamiento y resultados comparativos de sucesivas iteraciones (V4 a V8).

El problema que aborda es la descomposición de una comida en ingredientes y la localización de cada ración, incluyendo escenarios difíciles como platos mixtos, solapamiento y especies de carne ambiguas. No es un modelo único ni un checkpoint de extremo a extremo: es una colección de 84 ficheros safetensors y 6 clasificadores de árbol en JSON que requieren aportar los modelos base por separado.

Su relevancia actual es limitada pero informativa: se trata de un experimento reproducible orientado a investigación con revisión humana, sin validación de campo independiente completada, con 0 descargas y 0 likes en el momento de la consulta. La versión V8 fue revertida tras degradar la precisión en la clasificación de cuatro especies de carne.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo único: cabezas de clasificación multietiqueta sobre SigLIP2 Giant y Qwen3.6-27B (rasgos congelados), adaptadores LoRA sobre Qwen3-VL-4B y Qwen3-VL-8B, y YOLO11n para detección y segmentación |
| Parámetros totales | No disponible (archivo de múltiples componentes; 84 ficheros safetensors y 6 clasificadores de árbol JSON; tamaño del repo 1,9 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se menciona un benchmark de inferencia en FP8 para Qwen3.6-27B, sin producción de nuevos pesos) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors, más 6 clasificadores de árbol portables en JSON |

## Arquitectura y entrenamiento

El repositorio no contiene un transformer único sino un ensamblaje de componentes especializados. Por un lado, una rama de clasificación basada en rasgos visuales congelados de SigLIP2 Giant con 412 etiquetas de ingredientes, y dos sondas multietiqueta entrenadas sobre rasgos congelados de Qwen3.6-27B (el backbone de 27B nunca se ajustó ni se generaron LoRA sobre él). Por otro, siete adaptadores LoRA independientes —seis sobre Qwen3-VL-4B y uno sobre Qwen3-VL-8B— para la generación de etiquetas en chino, que deben cargarse de forma aislada y no encadenarse. Para la localización de raciones se emplea YOLO11n en tareas de detección y segmentación, con cabezas de clasificación multietiqueta y actualizaciones de bloques visuales.

El conjunto de evaluación histórico es el split de test de CMIngre, con 1.000 imágenes y 3.910 ingredientes de referencia. Las métricas publicadas corresponden a sucesivas versiones del sistema: V4 de doble resolución, V5 equilibrado y V7 equilibrado, este último retenido como comparación de referencia con 2.438 etiquetas reportadas de 3.590, precisión del 67,91 %, recall del 62,35 %, F1 del 65,01 % y cobertura del 96,2 %. Existe también un modo estricto (strict-legacy) que prioriza precisión (96,55 %) a costa de una cobertura del 44,3 % y un recall del 15,04 %. No se proporciona información detallada sobre volumen o composición del corpus de entrenamiento, ni sobre uso de RLHF o DPO.

## Capacidades

- Clasificación multietiqueta de ingredientes visibles en fotografías de comida china.
- Ordenación y ranking de ingredientes por imagen mediante SigLIP2 Giant y cabezas de 412 etiquetas.
- Generación de etiquetas de ingredientes en chino con adaptadores LoRA sobre Qwen3-VL-4B y Qwen3-VL-8B.
- Localización de raciones o platos individuales con YOLO11n (detección y segmentación).
- Asignación de ingredientes a raciones concretas, con soporte para platos mixtos y solapamientos.
- Reconocimiento selectivo de especies de carne con cabezas de cuatro y cinco vías (V8, revertida).
- Modo estricto que deja la predicción vacía cuando la confianza es insuficiente.
- Capacidades multilingües limitadas a chino e inglés en las etiquetas y la documentación.

## Casos de uso

- Anotación asistida de datasets gastronómicos: el sistema sugiere ingredientes y su asignación a raciones para que un anotador humano confirme, acelerando la construcción de corpus de comida china con revisión posterior.
- Investigación en reconocimiento de ingredientes en platos mixtos: el archivo ofrece varios puntos de comparación (V4, V5, V7 y el modo estricto) con métricas agregadas sobre el mismo split de test, útil para reproducir ablaciones.
- Evaluación de modelos de visión-lenguaje para generación de etiquetas: los adaptadores LoRA sobre Qwen3-VL-4B y Qwen3-VL-8B permiten estudiar la calidad de etiquetado en chino sin entrenar desde cero.
- Detección y segmentación de raciones en bandejas de comedor: YOLO11n localiza cada porción, lo que sirve de base para sistemas de estimación de porciones en investigación nutricional.
- Clasificación selectiva con abstención: el modo estricto, con cobertura del 44,3 % y precisión del 96,55 %, es adecuado en escenarios donde los falsos positivos son costosos y se prefiere no responder.
- Estudio de incertidumbre en especies de carne: las cabezas de cuatro y cinco vías y su comparación documentada entre versiones permiten analizar el compromiso entre recall y precisión en clases ambiguas.
- Prototipado de pipelines de visión multietiqueta: la combinación de rasgos congelados de SigLIP2 Giant y sondas ligeras es un patrón reutilizable para otras taxonomías de ingredientes.

## Benchmarks y rendimiento

Resultados publicados sobre el split de test histórico de CMIngre (1.000 imágenes, 3.910 ingredientes de referencia):

| Sistema | Etiquetas reportadas | Precisión | Recall | F1 | Cobertura |
|---|---:|---:|---:|---:|---:|
| V4 dual resolution | 2506 / 4081 | 61,41 % | 64,09 % | 62,72 % | 97,5 % |
| V5 balanced | 2425 / 3569 | 67,95 % | 62,02 % | 64,85 % | 96,1 % |
| V7 balanced | 2438 / 3590 | 67,91 % | 62,35 % | 65,01 % | 96,2 % |
| V7 strict-legacy | 588 / 609 | 96,55 % | 15,04 % | 26,02 % | 44,3 % |

Nota sobre V8: en la variante de cinco clases condicionales se recuperaron dos predicciones adicionales de cordero, pero la precisión en las cuatro especies de carne bajó del 49,18 % al 46,38 %, por lo que la versión fue revertida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son específicas del dominio alimentario.

## Requisitos de hardware

- El repositorio pesa 1,9 GB y contiene 84 ficheros safetensors, pero no incluye los backbones base: es obligatorio descargar SigLIP2 Giant, Qwen3-VL-4B, Qwen3-VL-8B, YOLO11n y, para las sondas, Qwen3.6-27B.
- VRAM estimada: no disponible en la documentación. El componente más exigente es el backbone de Qwen3.6-27B, que solo se emplea para extraer rasgos congelados; el resto de componentes (LoRA de 4B y 8B, SigLIP2 Giant, YOLO11n) tiene huellas notablemente menores.
- GPU recomendadas: no disponibles explícitamente. Por tamaño de backbone, un 27B requeriría GPU de centro de datos (A100, H100) o configuraciones multi-GPU; los LoRA de 4B y 8B y SigLIP2 Giant son viables en GPU de consumo de gama alta.
- Cabe en GPU de consumo: los adaptadores LoRA sobre Qwen3-VL-4B y el módulo YOLO11n son los candidatos más realistas para GPU de consumo; el backbone de 27B no.
- Opciones de despliegue: no se documentan servidores de inferencia concretos. El uso indicado en la model card se basa en scripts del propio repositorio (`score_image.py`, `restore.py`, `heads.py`) y en la guía de carga de los LoRA (`USAGE.md`), con cada adaptador cargado de forma independiente.
- Latencia y throughput: no disponibles, salvo la mención de un benchmark de inferencia completo en FP8 sobre Qwen3.6-27B sin resultados numéricos publicados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a modelos comparables de reconocimiento de ingredientes o descomposición de platos, ni métricas cruzadas con alternativas externas.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un archivo de experimentos que requiere ensamblar múltiples componentes y aportar los backbones por separado.
- Los resultados provienen de un banco de pruebas histórico reutilizado en varias iteraciones; la validación de campo independiente con fotos nuevas y doble anotación está pendiente.
- La licencia no está declarada en la información disponible; los términos de cada modelo base, dataset y paquete de software deben comprobarse por separado.
- No se publican el backbone completo, las imágenes privadas, las respuestas por imagen ni los vectores de recuperación; el ensamblaje histórico completo depende de datos y de un proceso de calibración no incluidos.
- Cada adaptador LoRA es una instantánea independiente y no deben encadenarse.
- Uso previsto exclusivamente para investigación y con revisión humana: no debe emplearse para descartar alérgenos.
- Riesgo de alucinación y de etiquetas incorrectas presente, evidenciado por precisiones del orden del 62-68 % en modo equilibrado y por la degradación observada en la clasificación de especies de carne.
- Idiomas limitados a chino e inglés; la taxonomía de ingredientes está orientada a cocina china, lo que reduce su aplicabilidad fuera de ese dominio.
- El sesgo de dominio es relevante: el conjunto de evaluación son fotos caseras chinas, por lo que el rendimiento puede degradarse en otras culinarias, condiciones de iluminación o estilos de fotografía.
- La versión V8 fue revertida; cualquier resultado derivado de ella debe considerarse descartado.

## Enlaces

- Hugging Face: https://huggingface.co/gong0907/Shijian-Food-Vision-Experiments
- ModelScope: https://modelscope.cn/models/gongfan990/Shijian-Food-Vision-Experiments
- Model card en chino (README.zh-CN.md), inglés (README.en.md), guía de uso (USAGE.md) e índice de pesos (WEIGHTS.csv), disponibles en el propio repositorio.
