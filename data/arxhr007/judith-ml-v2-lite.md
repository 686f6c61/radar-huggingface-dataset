# arxhr007/judith-ml-v2-lite

## Resumen

Judith-ml-v2-lite es la variante cuantizada a 8 bits de judith-ml-v2, un modelo de decisión y clasificación zero-shot orientado a enrutamiento (routing), triaje y guardrails, desarrollado por Aaron Thomas (arxhr007). Su propósito es asignar textos cortos a una de varias categorías definidas mediante criterios en lenguaje natural, sin entrenamiento específico para la tarea, y devolver una opción con su nivel de confianza. Está pensado para ejecutarse exclusivamente en CPU, sin PyTorch, mediante el runtime ONNX y la librería `judith`.

La versión "lite" reduce el peso del modelo a un archivo de 515 MB y unos 0,7 GB de memoria en uso para textos cortos, frente a los 2,1 GB del modelo completo. Según la model card, mantiene las mismas respuestas que el modelo completo en el 98,1 % de 800 casos de 123 conjuntos de prueba, con una precisión de 66,9 % frente a 67,1 % del modelo completo. El modelo base cubre 23 idiomas, entre ellos español, inglés, alemán, francés, chino, árabe o hindi.

Es relevante para desarrolladores que necesitan un componente ligero de clasificación y enrutamiento desplegable en entornos sin GPU, con API simple y calibración de confianza, aunque no está recomendado para documentos largos ni para uso con tarjeta gráfica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de decisión/clasificación; runtime ONNX) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (pesos en 8 bits) |
| Idiomas soportados | 23: ar, bg, zh, nl, en, fr, de, el, hi, id, it, ja, ko, pl, pt, ru, es, sw, ta, th, tr, ur, vi |
| Licencia | Apache-2.0 (los datos de entrenamiento del modelo base incluyen términos no comerciales) |
| Formato de pesos | ONNX (archivo de modelo de 515 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo, más allá de indicar que es un modelo de decisión para clasificación zero-shot con pesos cuantizados a int8 y ejecución vía ONNX. El modelo se carga con la librería `judith` (`pip install "judith[onnx]>=0.2"`) y expone una API `predict` que recibe un mensaje y una definición de pregunta con opciones y criterios en lenguaje natural, devolviendo la opción elegida y su confianza.

No se entrenó nada específicamente para esta versión: es una cuantización del modelo base judith-ml-v2, por lo que hereda sus datos de entrenamiento, que incluyen parte con términos no comerciales (la model card remite a la sección correspondiente del modelo base). El orden de las opciones no afecta al resultado, igual que en el modelo completo. Las diferencias de respuesta respecto al modelo completo solo aparecieron en casos con confianza igual o inferior a 0,55.

## Capacidades

- Clasificación zero-shot de textos cortos en categorías definidas mediante criterios en lenguaje natural.
- Enrutamiento (routing) de mensajes hacia equipos o flujos (por ejemplo, facturación, soporte técnico, ventas).
- Triaje de incidencias y guardrails en pipelines de decisión.
- Predicción con nivel de confianza, útil para calibrar umbrales de automatización.
- Independencia del orden de las opciones presentadas.
- Soporte multilingüe en 23 idiomas.
- Soporte de cabezales personalizados (`fit`) y umbrales de corte (`check`) generados con esta misma versión del modelo.
- No se indican capacidades de generación libre, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar mensajes entrantes en equipos (facturación, soporte técnico, ventas) definiendo los criterios en lenguaje natural, y usar la confianza devuelta para derivar a revisión humana los casos por debajo de un umbral.
- Triaje en un servicio de atención al cliente: ejecutar en CPU el modelo en el mismo servidor de aplicaciones, con ~120 ms por texto corto en un núcleo, para preclasificar antes de asignar agentes.
- Guardrails en un pipeline generativo: etiquetar entradas o salidas como permitidas, sensibles o bloqueadas según criterios definidos por el equipo, funcionando como filtro previo o posterior a un LLM.
- Clasificación de formularios y mensajes en entornos sin GPU: usar el modelo en contenedores o portátiles con 0,7 GB de memoria, sin dependencia de PyTorch.
- Calibración de automatización: ejecutar `check` con ejemplos propios para determinar cuánto del flujo puede automatizarse antes de fijar umbrales de confianza.
- Clasificación multilingüe en un mismo servicio: procesar mensajes en español, inglés, alemán, árabe u otros de los 23 idiomas soportados con el mismo modelo.
- Enrutamiento en aplicaciones de bajo presupuesto: sustituir reglas basadas en palabras clave por criterios semánticos con un coste de memoria y latencia reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos proporcionados son comparaciones internas con el modelo completo judith-ml-v2 en textos cortos de sus conjuntos de prueba, sobre un portátil con Ryzen 9 270:

| Métrica | judith-ml-v2-lite | judith-ml-v2 (completo) |
|---|---|---|
| Mismas respuestas que el modelo completo | 98,1 % de 800 casos (123 conjuntos de prueba) | — |
| Precisión | 66,9 % | 67,1 % |
| Memoria en uso | 0,7 GB | 2,1 GB |
| Latencia de texto corto en un núcleo de CPU | ~120 ms | No disponible en esta ficha |

## Requisitos de hardware

- Inferencia solo en CPU: la model card indica explícitamente que, con tarjeta gráfica, se use judith-ml-v2.
- Memoria en uso: aproximadamente 0,7 GB para textos cortos; los documentos largos requieren más memoria.
- Tamaño del archivo de pesos: 515 MB (repo de 0,5 GB).
- GPU recomendadas: ninguna; el modelo no está pensado para GPU.
- Cabe en cualquier equipamiento con ~1 GB de RAM libre y un núcleo de CPU; el ejemplo de la model card usa un Ryzen 9 270.
- Despliegue: librería `judith` con extra `onnx` (`pip install "judith[onnx]>=0.2"`), sin PyTorch. El modelo usa su propio runtime ONNX; la model card no menciona vLLM, llama.cpp ni Ollama.
- Latencia estimada: ~120 ms por texto corto en un núcleo de CPU; los textos largos son más lentos que con el modelo completo.

## Comparativa con modelos similares

La información disponible no incluye referencias a modelos comparables. Los únicos datos de comparación son frente a judith-ml-v2 (misma familia y model card):

| Modelo | Formato | Memoria en uso | Precisión en pruebas propias | Licencia | Uso recomendado |
|---|---|---|---|---|---|
| judith-ml-v2-lite | ONNX int8 | 0,7 GB | 66,9 % | Apache-2.0 (con datos de entrenamiento parcialmente no comerciales) | CPU |
| judith-ml-v2 | No disponible | 2,1 GB | 67,1 % | Apache-2.0 (con datos de entrenamiento parcialmente no comerciales) | GPU |

Para el resto de alternativas de la categoría de clasificación zero-shot: no disponible.

## Limitaciones y advertencias

- Uso solo en CPU: no está recomendado para GPU; en ese caso debe usarse judith-ml-v2.
- Los documentos largos son lentos (más que con el modelo completo) y consumen más memoria.
- Puede mostrar exceso de confianza en tipos de texto nuevos, igual que el modelo completo; la model card recomienda ejecutar `check` con ejemplos propios antes de automatizar decisiones.
- Los cabezales creados con `fit` y los umbrales de `check` deben generarse con esta versión lite, no con el modelo completo.
- Los datos de entrenamiento del modelo base incluyen parte con términos no comerciales, aunque los pesos y el código son Apache-2.0; revisar la sección de datos de entrenamiento del modelo base antes de un uso comercial.
- Requiere atribución a Aaron Thomas (arxhr007), según LICENSE y NOTICE.
- Sesgos conocidos, riesgo de alucinación, longitud máxima de contexto y detalles arquitectónicos: no disponibles en la información proporcionada.
- Uso previsto como clasificador de textos cortos; la model card no declara capacidades generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arxhr007/judith-ml-v2-lite
- Modelo base: https://huggingface.co/arxhr007/judith-ml-v2
- Versión en inglés: https://huggingface.co/arxhr007/judith-v2-lite
- Repositorio de código y guía: https://github.com/arxhr007/judith
- Documentación sobre `check`: https://github.com/arxhr007/judith/blob/main/docs/questions.md#how-much-can-be-automated
