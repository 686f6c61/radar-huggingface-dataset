# amcentag/inkling-2-mini-jlens

## Resumen

J-lens for Inkling 2 Mini es un artefacto de interpretabilidad publicado por el usuario amcentag en Hugging Face, no un modelo generativo en sentido estricto. Se trata de un conjunto de lentes de logit basadas en jacobianos (Jacobian lens) ajustadas sobre el modelo base thinkingmachines/Inkling-2-Mini, con el objetivo de leer las representaciones internas de cada visita de capa y proyectarlas al espacio de vocabulario. El paquete contiene 48 matrices float32 de 2304 × 2304, una por cada visita de capa del modelo base.

El interés de este artefacto radica en que Inkling-2-Mini emplea una arquitectura con capas repetidas: de sus 24 capas, las capas 6 a 17 se ejecutan tres veces, de modo que un token atraviesa 48 visitas numeradas de 0 a 47. La lente permite inspeccionar qué token predice el modelo en cada una de esas visitas intermedias, lo que resulta útil para estudiar cómo se forma la predicción final a lo largo del cómputo recurrente.

El artefacto se publicó en el contexto del Looped Lens Challenge y está pensado para su uso con la infraestructura NDIF. Su relevancia es, por tanto, para investigadores en interpretabilidad mecanística que trabajen con modelos de capas repetidas, no para despliegues de inferencia en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de logit basada en jacobianos (Jacobian lens) sobre un modelo transformer con capas repetidas |
| Parametros totales | no disponible (el artefacto contiene 48 matrices de 2304 × 2304 en float32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en float32 y bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (jlens.safetensors y jlens-starter-visits-bf16.safetensors) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de forma convencional, sino un conjunto de matrices jacobianas medias. Para cada visita de capa v, la matriz J_v se define como la media, sobre prompts y posiciones, del jacobiano del estado oculto final (antes de la normalización final) respecto al estado que entra en la visita v. La lectura para un estado h que entra en la visita v se calcula como lm_head(norm(J_v @ h)), reutilizando la normalización final y el unembedding del propio modelo base.

El ajuste se realizó con el estimador exacto, que requiere 288 pasadas hacia atrás por prompt, sobre 100 prompts de 128 tokens: un 40 % en formato de chat y un 60 % procedente de WikiText. El proceso completo de ajuste tardó 2,1 horas en una única GPU H100 NVL. El modelo base Inkling-2-Mini tiene 24 capas, de las cuales las capas 6 a 17 se ejecutan tres veces, generando las 48 visitas numeradas de 0 a 47 que cubre la lente.

## Capacidades

- Lectura de predicciones intermedias: permite proyectar el estado oculto de cada una de las 48 visitas de capa al espacio de vocabulario mediante la fórmula lm_head(norm(J_v @ h)).
- Inspección de cómputo recurrente: facilita el estudio de cómo evoluciona la predicción a lo largo de las tres pasadas por las capas 6 a 17.
- Subconjunto optimizado para el reto: el archivo jlens-starter-visits-bf16.safetensors incluye 10 matrices en bfloat16 (106 MB) para las visitas 12, 24, 34, 35, 36, 43, 44, 45, 46 y 47, las que lee el starter del Looped Lens Challenge.
- Integración con NDIF: una entrada del Looped Lens Challenge descarga automáticamente el archivo bf16 desde NDIF.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües propias: hereda únicamente las del modelo base, que no se documentan en la información disponible.

## Casos de uso

- Investigación en interpretabilidad mecanística: permite analizar en qué visita de capa el modelo base empieza a asignar probabilidad al token correcto, lo que ayuda a entender el papel de las capas repetidas en la formación de la predicción.
- Diagnóstico de modelos con capas repetidas: al disponer de una lente por visita, se puede comparar la evolución de la representación entre la primera, segunda y tercera pasada por las capas 6 a 17 y detectar si el cómputo recurrente refina o degrada la señal.
- Reproducción de experimentos del Looped Lens Challenge: el subconjunto bf16 de 10 matrices permite ejecutar entradas del reto sin descargar el paquete completo de 1,1 GB.
- Análisis de sesgos en etapas intermedias: la lectura por visita facilita estudiar si ciertos sesgos aparecen en capas tempranas o se amplifican en las pasadas sucesivas.
- Estudio de la dinámica de prompts de chat frente a texto de WikiText: el ajuste mezcla ambos formatos, de modo que se pueden comparar las lentes resultantes en dominios conversacionales y enciclopédicos.
- Docencia y divulgación sobre interpretabilidad: el artefacto sirve como ejemplo práctico de lente de logit con estimador exacto y de su coste computacional (288 pasadas hacia atrás por prompt).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El artefacto completo ocupa 1,1 GB en el repositorio; el subconjunto bf16 ocupa 106 MB.
- Para aplicar la lente es necesario ejecutar el modelo base Inkling-2-Mini, cuyos requisitos de VRAM no se documentan en la información disponible.
- El ajuste de las matrices se realizó en una GPU H100 NVL durante 2,1 horas, lo que da una referencia del coste de regeneración.
- No se dispone de datos sobre si el modelo base cabe en GPU de consumo (RTX 4090 u otras).
- Opciones de despliegue: no disponible; la información solo menciona la integración con NDIF para el reto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Numero de matrices | Formato | Licencia |
|---|---|---|---|---|
| J-lens for Inkling 2 Mini | thinkingmachines/Inkling-2-Mini | 48 (float32) + 10 (bfloat16) | safetensors | MIT |
| Otras lentes de logit del Looped Lens Challenge | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otras lentes de logit comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El artefacto es una herramienta de interpretabilidad, no un modelo para generar texto ni para tareas de producción.
- Las matrices son medias sobre prompts y posiciones; pueden no capturar comportamientos específicos de dominios distintos a los del ajuste (40 % chat, 60 % WikiText).
- El estimador exacto requiere 288 pasadas hacia atrás por prompt, lo que limita su reajuste a entornos con GPU de gama alta.
- El subconjunto bf16 solo cubre 10 de las 48 visitas, por lo que no permite un análisis completo de todas las capas.
- La licencia MIT del artefacto no exime de comprobar la licencia del modelo base thinkingmachines/Inkling-2-Mini para uso comercial.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas propias; cualquier caveat de este tipo corresponde al modelo base, del que no se aporta información.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/amcentag/inkling-2-mini-jlens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge: no disponible (no se proporciona URL en la información)
- NDIF: no disponible (no se proporciona URL en la información)
