# C-TOWN-ALL-STAR/Xiaomi-Robotics-U1

## Resumen

Xiaomi-Robotics-U1 es un modelo generativo de 34.000 millones de parámetros desarrollado por Xiaomi Robotics que genera y edita observaciones multivista de un robot (cámara de cabeza y ambas cámaras de muñeca). A diferencia de los modelos de difusión habituales en robótica encarnada, U1 es un modelo puramente autorregresivo: predice tokens visuales mediante next-token prediction, con co-entrenamiento conjunto de generación encarnada, edición, texto-a-imagen (T2I) y X2I bajo un único objetivo autorregresivo.

Es relevante porque cubre dos necesidades críticas en robótica: generar escenas condicionadas por el estado del efector final y editar demostraciones reales (fondo, iluminación, objetos) manteniendo el robot y los objetos de tarea inalterados, de modo que las etiquetas de acción originales siguen siendo válidas. En el informe técnico se reporta que el post-entrenamiento de la política XR-1 con demostraciones editadas por U1 eleva la tasa de éxito promedio fuera de distribución (OOD) en cinco tareas bimanuales del 11,1 % al 82,2 %.

La arquitectura es un transformer autorregresivo unificado basado en la familia Qwen3, con 34,1 mil millones de parámetros totales y una innovación de decodificación llamada ScanAR. Su licencia Apache 2.0 y pesos abiertos lo sitúan como alternativa open source a editores de imagen cerrados como Nano Banana 2.1 o GPT-Image-2.5-Sunburst en la tarea específica de edición multivista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo puro (familia Qwen3), con decodificacion ScanAR |
| Parametros totales | 34.103.460.864 (34,1B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

U1 es un transformer autorregresivo unificado que aplica next-token prediction sobre tokens visuales, sin denoising de difusión específico por tarea. El modelo co-entrena en un mismo objetivo autorregresivo datos de generación encarnada (escenas condicionadas por el estado del robot y una descripción de escena de cuatro campos: espacio de trabajo, objetos, iluminación y fondo), edición guiada por instrucción en cinco tipos (transfer, replace, add, remove, move) y datos generales de T2I y X2I.

La innovación técnica principal es ScanAR (row-parallel decoding): los tokens visuales de una misma fila se generan en paralelo y las filas avanzan de forma autorregresiva, reduciendo la profundidad de decodificación de H×W a H+W, lo que se reporta como 13,1 veces más rápido por imagen de 512×512. Se indica que U1 es el sucesor de Xiaomi-Robotics-U0. No se dispone de datos sobre número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de escenas multivista condicionada por estado: a partir del estado del efector final y una descripción de escena de cuatro campos, produce las vistas de cabeza, muñeca izquierda y muñeca derecha de una misma escena.
- Coherencia entre vistas y poses: la pose de los brazos sigue el estado de entrada y cada vista de muñeca concuerda con la pose del brazo visible en la cámara de cabeza.
- Edición guiada por instrucción en cinco tipos: transfer, replace, add, remove y move, aplicando el cambio en todas las vistas donde es visible y preservando el contenido no editado, incluido el robot.
- Generación general texto-a-imagen (T2I) y X2I, co-entrenada con los datos encarnados.
- Decodificación rápida mediante ScanAR (generación paralela por filas).
- Compatibilidad con el pipeline de transformers (`image-text-to-image`) y con text-generation-inference.
- No se detalla soporte de tool calling, agentes ni capacidades multilingües en la información disponible.

## Casos de uso

- Aumento de datos para entrenamiento de políticas robóticas: U1 edita manteles, iluminación y desorden de demostraciones reales sin alterar el robot ni los objetos de tarea, permitiendo reutilizar las etiquetas de acción; el informe cita mejoras OOD del 11,1 % al 82,2 % en cinco tareas bimanuales con XR-1.
- Simulación de escenas para planificación: dado un estado del efector y una descripción de escena, se generan las tres vistas coherentes para previsualizar configuraciones antes de ejecutar movimientos.
- Edición consistente de conjuntos de datos multivista: cambiar objeto o fondo en todas las vistas visibles con una única instrucción, útil para construir variaciones controladas de un dataset de robótica.
- Evaluación de políticas por contrafactuales: generar variantes de una misma escena (iluminación, obstáculos) y medir la robustez de un modelo de control frente a cada cambio.
- Investigación en generación encarnada: modelo abierto de 34,1B con pesos safetensors para estudiar decodificación autorregresiva de imágenes y consistencia multivista.
- Preentrenamiento de políticas con datos sintéticos: usar escenas generadas desde estados arbitrarios para ampliar la cobertura de estados de la política XR-1 u otras políticas bimanuales.
- Generación general de imagen: el co-entrenamiento T2I/X2I permite usarlo también para síntesis de imágenes fuera del dominio robótico, aunque los benchmarks publicados se centran en edición multivista.

## Benchmarks y rendimiento

### Edición multivista (benchmark de 336 casos y tres vistas; juez Gemini 4 Argon, escala 1-10)

| Modelo | Acceso | IF | OP | MVC | Media |
|---|:-:|:-:|:-:|:-:|:-:|
| Xiaomi-Robotics-U1 | abierto | 6,75 | 6,38 | 6,54 | 6,56 |
| Nano Banana 2.1 | cerrado | 6,68 | 6,74 | 6,15 | 6,52 |
| GPT-Image-2.5-Sunburst | cerrado | 6,61 | 6,49 | 5,95 | 6,35 |
| MiniMax-H3-Image | abierto | 6,44 | 6,15 | 5,77 | 6,12 |
| Qwen-Image-3.0-Pro | cerrado | 6,26 | 5,90 | 5,60 | 5,92 |
| Seedream 5.0 Pro | cerrado | 6,39 | 5,79 | 5,52 | 5,90 |
| FLUX 3 Image Klein | abierto | 5,93 | 5,66 | 5,11 | 5,57 |
| Qwen-Image-2.1 | abierto | 5,39 | 5,98 | 5,00 | 5,46 |
| FIBO 2.0 Dev | abierto | 5,84 | 5,41 | 4,89 | 5,38 |
| HunyuanImage-3.0-Instruct | abierto | 5,70 | 5,28 | 4,83 | 5,27 |

IF: seguimiento de instrucciones. OP: preservación del original. MVC: consistencia multivista. Las puntuaciones proceden de un único juez, por lo que las diferencias pequeñas deben interpretarse con cautela.

### Generalización en robot real con demostraciones editadas (tasa de éxito)

| Tarea | ID, XR-1 | ID, XR-1 + U1 | OOD, XR-1 | OOD, XR-1 + U1 |
|---|:-:|:-:|:-:|:-:|
| Store Condiments | 100 % | 100 % | 0,0 % | 88,9 % |
| Pack Fruit | 66,7 % | 100 % | 0,0 % | 88,9 % |
| Pack Phone | 33,3 % | 66,7 % | 11,1 % | 77,8 % |
| Charge Earbuds | 33,3 % | 66,7 % | 22,2 % | 66,7 % |
| Shelve Book | 100 % | 100 % | 22 % (dato truncado en la fuente) | No disponible |

El promedio OOD agregado reportado pasa de 11,1 % a 82,2 %. La fila de Shelve Book OOD con U1 aparece truncada en la fuente; no se completa el dato.

## Requisitos de hardware

- Pesos: repositorio de 68,2 GB, coherente con 34,1B parámetros en FP16/BF16 (aproximadamente 68 GB solo de pesos).
- VRAM estimada para inferencia: al menos unos 70 GB en BF16 para cargar los pesos; no se detalla en la información disponible el consumo de KV cache ni de tokens visuales. No se publican recetas de cuantización.
- GPU recomendadas: no indicadas en la fuente. Un modelo de 34,1B en BF16 no cabe en una RTX 4090 (24 GB) sin cuantización a menor precisión; requiere GPUs de centro de datos (por ejemplo, A100 80 GB o H100) o particionado en varias GPUs. Nada de esto se confirma en la documentación; son inferencias a partir del tamaño de pesos.
- Despliegue: compatible con transformers (pipeline `image-text-to-image`) y se menciona text-generation-inference; no se indica compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia y throughput: el informe declara 13,1 veces más rápido por imagen de 512×512 con ScanAR frente a la decodificación autorregresiva estándar, pero no se dan valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

Comparación en edición multivista y generación de imagen (puntuaciones del benchmark de 336 casos):

| Modelo | Acceso | Parámetros | Licencia | Media edición | Preservación keyboard (OP) | Consistencia multivista (MVC) |
|---|---|:-:|:-:|:-:|:-:|:-:|
| Xiaomi-Robotics-U1 | abierto | 34,1B | Apache 2.0 | 6,56 | 6,38 | 6,54 |
| Nano Banana 2.1 | cerrado | No disponible | No disponible | 6,52 | 6,74 | 6,15 |
| GPT-Image-2.5-Sunburst | cerrado | No disponible | No disponible | 6,35 | 6,49 | 5,95 |
| MiniMax-H3-Image | abierto | No disponible | No disponible | 6,12 | 6,15 | 5,77 |
| FLUX 3 Image Klein | abierto | No disponible | No disponible | 5,57 | 5,66 | 5,11 |

U1 lidera en seguimiento de instrucciones y consistencia multivista y en la media global, mientras que Nano Banana 2.1 obtiene la mayor preservación del original. Frente a los modelos abiertos de generación de imagen listados, U1 combina además condicionamiento por estado robótico y co-entrenamiento encarnado, capacidades que no se reportan para esos modelos. Los contextos de los modelos comparados no están disponibles.

## Limitaciones y advertencias

- Todos los resultados de edición provienen de un único juez automático (Gemini 4 Argon), por lo que diferencias de pocas décimas no son estadísticamente fiables; el propio model card pide cautela con ellas.
- No se publican datos sobre sesgos, tipos de cuantización, longitud de contexto, idiomas soportados ni composición del dataset de entrenamiento.
- Riesgo de alucinación visual: como modelo autorregresivo de tokens visuales sin denoising, puede mezclar contenido entre vistas o no preservar exactamente el original (OP 6,38, por debajo de Nano Banana 2.1).
- En la tabla de robot real, faltan datos de una tarea (Shelve Book OOD con U1) y la fuente aparece truncada.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías sobre seguridad física en deployments robóticos; las demostraciones editadas solo conservan las etiquetas de acción si el robot y los objetos permanecen invariantes.
- Requisitos de VRAM altos (pesos de 68 GB) que dificultan la inferencia en consumer GPU sin cuantización, y no se han publicado recetas de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/C-TOWN-ALL-STAR/Xiaomi-Robotics-U1
- Collección de modelos de Xiaomi Robotics: https://huggingface.co/collections/XiaomiRobotics/xiaomi-robotics-u1
- Repositorio GitHub: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U1
- Informe técnico (arXiv): https://arxiv.org/pdf/2612.01730
- Página del proyecto: https://robotics.xiaomi.com/xiaomi-robotics-u1.html
- ModelScope: https://modelscope.cn/collections/XiaomiRobotics/Xiaomi-Robotics-U1
- Licencia en GitHub: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U1/blob/main/LICENSE
- Predecesor U0: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U0
- Política XR-1: https://github.com/XiaomiRobotics/Xiaomi-Robotics-1
