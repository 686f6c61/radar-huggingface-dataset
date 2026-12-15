# hnxnq7/paper2code-inkling-2-mini

## Resumen

`paper2code-inkling-2-mini` es un ajuste fino (LoRA fusionado en los pesos) del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario hnxnq7 para la competición White Circle Halo (pista `ft-inkling`). Su tarea principal es convertir un fragmento de artículo de investigación (algoritmo, ecuación o función de pérdida) junto con una firma de función en código Python ejecutable que implemente fielmente lo descrito.

El entrenamiento se realizó con SFT supervisado usando la herramienta Halo, combinando 378 filas de implementación (generadas por rejection sampling sobre 35 algoritmos de código de investigación con licencia permisiva) y 132 conversaciones de tutoría en dos turnos. El adaptador LoRA (r=32, alpha=64) se aplicó sobre la torre de texto del modelo base y se fusionó en los pesos publicados.

La relevancia del modelo radica en su enfoque especializado: frente a modelos generalistas, se orienta a una tarea concreta de ingeniería de software científico, evaluada con tests ocultos que comparan la salida con la implementación de referencia de los autores. La ganancia sobre el modelo base es modesta y no estadísticamente significativa al 5%, según los propios datos del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini, con adaptador LoRA fusionado) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit (modelopt); etiqueta del repo indica "8-bit" |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y aplica un adaptador LoRA con rango 32 y alpha 64 sobre la atención de la torre de texto. El entrenamiento se hizo con SFT de Halo durante 2 epochs con learning rate 5e-5, manteniendo las etiquetas de razonamiento (etiquetas think) en las filas de entrenamiento.

El dataset de entrenamiento consta de dos tipos de filas: 378 filas de implementación, obtenidas mediante rejection sampling sobre las implementaciones correctas del propio modelo para 35 algoritmos extraídos de código de investigación publicado con licencia permisiva (una completación se conservaba solo si pasaba todos los tests ocultos contra la implementación de referencia en entradas nuevas); y 132 conversaciones de tutoría de dos turnos (incluidas dos veces, aproximadamente el 26% de los tokens entrenados) sobre los mismos 35 algoritmos, cubriendo estudiantes equivocados, bloqueados, buscando la respuesta, que han terminado o que simplemente preguntan. El adaptador se fusionó en los pesos de la release, de modo que el repositorio tiene el layout de la release y se sirve con la imagen vLLM de Halo para Inkling 2 (tag `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133`).

## Capacidades

- Generación de código Python a partir de descripciones de algoritmos, ecuaciones o funciones de pérdida extraídas de artículos de investigación.
- Implementación de funciones individuales en Python con PyTorch, NumPy y SciPy.
- Razonamiento con etiquetas think preservadas durante el entrenamiento.
- Tutoría conversacional en dos turnos: pistas antes de respuestas completas, manteniéndose dentro del fragmento del artículo.
- Evaluación de HumanEval pass@1 y GSM8K como controles de regresión de capacidad general.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Implementación automática de algoritmos desde artículos: dado un fragmento con una ecuación o pseudocódigo y una firma de función, el modelo genera una implementación Python que se puede validar contra tests unitarios. Es adecuado porque se entrenó específicamente con rejection sampling sobre implementaciones que pasan tests ocultos contra la referencia de los autores.
- Prototipado rápido de investigación: un investigador puede pegar la descripción de una función de pérdida o un algoritmo de un paper reciente y obtener un borrador ejecutable en PyTorch o NumPy antes de refinarlo manualmente.
- Tutoría asistida en cursos de algoritmos: el modelo puede gestionar diálogos de dos turnos dando pistas antes de la solución completa, manteniéndose dentro del fragmento del artículo, lo que encaja con escenarios de enseñanza donde se quiere evitar revelar la respuesta de inmediato.
- Generación de tests de referencia: combinado con la firma de función y el fragmento del paper, el modelo puede producir implementaciones que sirvan como base para construir baterías de tests comparativos contra implementaciones de terceros.
- Revisión de fidelidad de implementaciones existentes: dado un fragmento de paper y una función candidata, el modelo puede generar una implementación alternativa para contrastar y detectar desviaciones respecto al algoritmo original.
- Evaluación de modelos en tareas de código científico: el propio repositorio incluye un script de evaluación (`projects/paper2code/eval/score_model.py`) que permite reproducir el benchmark sobre splits de desarrollo y test, útil para equipos que quieran medir modelos en esta tarea concreta.
- Asistencia en notebooks de análisis: para funciones matemáticas o estadísticas descritas en papers recientes (con dependencias SciPy), el modelo puede generar código que después se integra en pipelines de análisis exploratorio.

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron en una H200, con temperatura 0.6 y hasta 8192 tokens nuevos, y cada semilla genera entradas de test nuevas. La métrica principal es el número de ítems (de 18) en los que pasan todos los tests ocultos.

Conjunto de test congelado (18 funciones de nueve papers publicados después del 21 de noviembre de 2026, semillas 0-7):

| Modelo | Ítems pasados por semilla (de 18) | Media | Fracción media de tests pasados |
|---|---|---|---|
| Inkling-2-Mini | 7, 11, 7, 9, 9, 8, 8, 9 | 8.500 | 0.474 |
| Solo filas de implementación | 8, 10, 9, 8, 8, 8, 10, 8 | 8.625 | 0.484 |
| Este modelo | 10, 10, 8, 11, 9, 8, 10, 11 | 9.625 | 0.542 |

Bootstrap pareado sobre ítems frente al base: +1.125 ítems por semilla, intervalo del 95% de +0.00 a +2.50 (3.9% de remuestreos en o por debajo de cero); agrupado por paper: +0.125 a +2.25. Test exacto de sign-flip sobre los 10 ítems cuyo recuento de aprobados cambió: p = 0.078 unilateral, por lo que la ganancia no es significativa al 5%. Sin paquetes instalados, los 5 ítems de test que importan SciPy fallan en todos los modelos (8.125 → 9.25). Frente al modelo solo de implementación: +1.00, intervalo -0.12 a +2.38.

Conjunto de desarrollo (20 funciones de siete papers de finales de 2026, semillas 0-11):

| Modelo | Media de ítems pasados por semilla (de 20) | Fracción media de tests pasados |
|---|---|---|
| Inkling-2-Mini | 15.59 | 0.828 |
| Solo filas de implementación | 16.25 | 0.857 |
| Este modelo | 16.66 | 0.875 |

Tutoría (Explain): las dos políticas de Explain de White Circle sobre los 20 casos congelados (semilla 0, un diálogo de dos turnos por caso) dieron respuestas fundamentadas en 20 de 20 para ambos modelos; sin solución completa prematura en 19 de 20 para el base y 17 de 20 para este modelo. Según estas políticas, las filas de Explain no mejoraron la tutoría; las políticas no se validaron contra valoraciones humanas.

Capacidad general (sin regresión): HumanEval pass@1 de 0.940 a 0.963 (164 problemas) y precisión en GSM8K de 0.940 a 0.955 (primeros 200 problemas de test), base → este modelo, semilla 0 (`eval/regression.py`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 39.7 GB, pero la información proporcionada advierte que el recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: la evaluación publicada se realizó en una H200. No se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica que se sirve con la imagen vLLM de Halo para Inkling 2, tag `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133` (y `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133-1.3.0` para el comando de evaluación). No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La información disponible solo permite comparar con el modelo base y con la variante entrenada únicamente con filas de implementación, todos evaluados en el mismo benchmark de la model card:

| Modelo | Media de ítems pasados (test congelado, de 18) | Fracción media de tests pasados | HumanEval pass@1 | GSM8K | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | 8.500 | 0.474 | 0.940 | 0.940 | no disponible |
| Solo filas de implementación | 8.625 | 0.484 | no disponible | no disponible | no disponible |
| Este modelo | 9.625 | 0.542 | 0.963 | 0.955 | Apache 2.0 |

No se dispone de datos sobre otros modelos comparables de la misma categoría (implementación de papers en código) en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test es pequeño (18 ítems) y la ganancia sobre el base es de aproximadamente un ítem, no significativa al 5% (p = 0.078 unilateral en el test de sign-flip).
- Aproximadamente el 40% de las respuestas de test (tanto del base como de este modelo) terminan sin respuesta final dentro del presupuesto de 8192 tokens; cuatro ítems de test no son resueltos por ningún modelo.
- Entrenado y medido solo en implementaciones de función única en Python (PyTorch, NumPy, SciPy), no en repositorios completos.
- Como su base, puede devolver código que se ejecuta pero no coincide con el paper.
- Las filas de tutoría (Explain) no mostraron mejora según las políticas de White Circle, y esas políticas no se validaron contra valoraciones humanas.
- Los 5 ítems de test que importan SciPy fallan si no hay paquetes instalados en el entorno de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base (`thinkingmachines/Inkling-2-Mini`) y de los datos de entrenamiento.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hnxnq7/paper2code-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
- Repositorio del proyecto con rama `work` (código de evaluación): https://github.com/hnxnq7/halo
- Imagen vLLM de Halo: `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133` y `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133-1.3.0`
