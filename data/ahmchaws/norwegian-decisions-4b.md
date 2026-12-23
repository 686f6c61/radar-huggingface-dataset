# ahmchaws/norwegian-decisions-4b

## Resumen

Norwegian Decisions 4B es una versión ligera y cuantizada (Q4_K_M) del modelo Borealis Open 4B del National Library of Norway, adaptada por el usuario ahmchaws para realizar decisiones zero-shot sobre texto e imágenes en noruego. A diferencia de un modelo conversacional al uso, el modelo no genera texto libre: recibe una pregunta con opciones (choice, bool o score) y devuelve la opción elegida, una confianza calibrada entre 0 y 1 y una ruta de decisión (`auto` o `review`) que indica si el caso puede automatizarse o debe revisarlo una persona.

El modelo está pensado para ejecutarse en un ordenador corriente sin GPU, con 8 GB de RAM, gracias a su cuantización Q4_K_M y al uso de llama.cpp como motor local. Mantiene las capacidades multimodales del modelo base (texto e imágenes) y soporta bokmål, nynorsk e inglés. Su propuesta diferencial es el enrutado con abstención calibrada: cuando la confianza no supera el umbral (0,91 por defecto), el caso se deriva a revisión humana en lugar de forzar una respuesta.

Es relevante ahora porque cubre un nicho poco atendido: clasificación y enrutado de documentos noruegos con privacidad total (ejecución local), coste mínimo y una interfaz de decisión lista para producción, incluyendo un endpoint compatible con la API de Decisions de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: Borealis Open 4B, familia Gemma 3) |
| Parametros totales | 3.880.263.168 (~3,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Texto de hasta 20.000 caracteres; longitud de contexto en tokens no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 3,3 GB) |
| Idiomas soportados | Noruego bokmål (nb), noruego nynorsk (nn), noruego (no), inglés (en) |
| Licencia | Gemma Terms of Use (uso comercial permitido) |
| Formato de pesos | GGUF (llama.cpp) |
| Pipeline | zero-shot-classification |
| Libreria | norwegian-decisions |
| Tamano del repo | 3,3 GB |

## Arquitectura y entrenamiento

El modelo reutiliza los pesos de Borealis Open 4B del National Library of Norway sin modificar, solo cuantizados a Q4_K_M. La arquitectura subyacente es un transformer multimodal de la familia Gemma 3, con codificador de imagen y decodificación de texto. No se ha realizado un entrenamiento adicional del modelo base según la información disponible; el valor añadido está en la capa de decisión que lo envuelve.

El mecanismo de decisión funciona en tres pasos: primero, Borealis lee el texto y la imagen; después, cada opción se asigna a una letra y se lee la probabilidad del modelo para cada letra, repitiendo el proceso en dos órdenes de opciones para eliminar la dependencia del orden; finalmente, las probabilidades se calibran específicamente para este archivo cuantizado, de modo que una confianza de 0,9 corresponde a acertar aproximadamente 9 de cada 10 veces. El resultado incluye campos como `prediction_set` (opciones que no pueden descartarse), `probabilities` por opción y `expected_score` para preguntas de tipo score. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificación zero-shot de texto e imágenes en noruego (bokmål y nynorsk) e inglés.
- Tres tipos de pregunta: choice (entre 2 y 26 opciones), bool (sí/no) y score (escala ordinal con opciones).
- Confianza calibrada (0–1) por respuesta y probabilidades para cada opción.
- Enrutado automático con abstención: devuelve `auto` o `review` según un umbral configurable (0,91 por defecto), con motivo (`low_confidence`, `truncated`).
- Conjunto de predicción (`prediction_set`) para detectar ambigüedad entre opciones.
- Entrada multimodal: texto (hasta 20.000 caracteres), una imagen o varias (hasta unas 25), o combinación de texto e imagen.
- Procesamiento por lotes (`decide_batch`) con texto e imágenes.
- Independencia del orden de las opciones mediante doble evaluación en órdenes distintos.
- Endpoint HTTP compatible con la API de Decisions de OpenAI (`/v1/decisions`).
- Ejecución local sin GPU mediante llama.cpp; opción de servidor propio llama.cpp o vLLM.
- Modo solo texto (`images=False`) para omitir el codificador de imagen.

## Casos de uso

- Enrutado de correos y formularios de atención al cliente: el modelo recibe el mensaje del usuario y un conjunto de departamentos (por ejemplo, Svindel, Kort, Lån) y devuelve el equipo asignado con confianza; los casos por debajo del umbral se derivan a revisión humana, lo que reduce errores de asignación.
- Clasificación de documentos administrativos noruegos: con hasta 20.000 caracteres de entrada, puede categorizar solicitudes, reclamaciones o expedientes según un conjunto de etiquetas definido por el usuario, sin necesidad de entrenamiento específico.
- Triaje de tickets con preguntas booleanas: preguntas del tipo "¿Es urgente?" o "¿Requiere contacto telefónico?" permiten construir flujos de priorización automática con abstención cuando la confianza es baja.
- Evaluación de severidad con preguntas de tipo score: escalas como lite/noe/svært permiten puntuar incidencias y ordenar colas de trabajo; el campo `expected_score` ofrece una media ponderada por probabilidad.
- Análisis de capturas de pantalla e imágenes: el modelo puede clasificar capturas de errores, formularios o documentos escaneados junto con texto adicional, útil para soporte técnico que recibe imágenes de usuarios.
- Procesamiento por lotes en servidores sin GPU: con ~0,3 s por pregunta en una CPU de 8 núcleos, es viable clasificar miles de casos en máquinas modestas, manteniendo los datos en local por privacidad.
- Detección de ambigüedad en flujos de decisión: el campo `prediction_set` indica qué opciones no pueden descartarse, lo que permite activar revisión humana cuando hay más de una opción plausible aunque la confianza sea alta.
- Despliegue como microservicio interno: el endpoint `/v1/decisions` compatible con OpenAI facilita integrar el modelo en pipelines existentes sin cambiar la interfaz de cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de velocidad y calibración declarada por el autor:

| Metrica | Valor |
|---|---|
| Velocidad en CPU (8 nucleos, textos cortos) | ~0,3 s por pregunta |
| Velocidad en GPU (RTX 5070 Ti, textos cortos) | ~0,03 s por pregunta |
| Imagen grande en CPU (8 nucleos) | ~6 s |
| Imagen grande con GPU | <1 s |
| Calibracion declarada | confianza 0,9 ≈ acierto 9 de cada 10 |
| Umbral por defecto para `auto` | 0,91 |

## Requisitos de hardware

- VRAM/RAM estimada: ~4 GB de memoria para el modelo cuantizado Q4_K_M; funciona en equipos con 8 GB de RAM.
- GPU: no es necesaria; el modelo está diseñado para CPU. Con GPU (por ejemplo, RTX 5070 Ti) la latencia baja de ~0,3 s a ~0,03 s por pregunta en textos cortos.
- Cabe en GPU de consumo: sí, aunque el caso de uso principal es CPU; no se especifican modelos concretos de GPU de consumo más allá de la RTX 5070 Ti mencionada en la model card.
- Opciones de despliegue: llama.cpp (motor por defecto, descargado automáticamente en la primera ejecución), servidor propio llama.cpp o vLLM mediante la opción `server="http://..."`, y CLI `norwegian-decisions serve` para exponer el endpoint `/v1/decisions`.
- Latencia y throughput: ~0,3 s por pregunta en CPU de 8 núcleos (textos cortos); ~0,03 s en RTX 5070 Ti; ~6 s por imagen grande en CPU y menos de 1 s con GPU. Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Entrada | Ejecucion local | Uso comercial |
|---|---|---|---|---|
| norwegian-decisions-4b | 4B | Texto, imagenes | Si, CPU suficiente (~4 GB) | Si (Gemma Terms) |
| norwegian-decisions-12b | 12B | Texto, imagenes | Si, GPU recomendada (~10 GB) | Si (Gemma Terms) |
| Borealis Open 4B (NbAiLab) | 4B | Texto, imagenes | Si | Segun licencia del modelo base (Gemma Terms) |

El 4B es más económico de ejecutar pero menos confiado que el 12B, por lo que envía más casos a `review`. El 12B tarda ~1 s por pregunta en CPU de 8 núcleos y requiere ~10 GB de memoria (equipo de 16 GB). Borealis Open 4B es el modelo base sin la capa de decisión: cargar el GGUF directamente en una app de chat da conversación plana, sin confianza ni enrutado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar basado en un modelo del National Library of Norway orientado a noruego, el rendimiento fuera de ese dominio lingüístico puede degradarse.
- Riesgo de alucinación: el modelo no genera texto libre en el modo de decisión, pero la selección de opciones puede ser incorrecta; la calibración declarada (0,9 ≈ 90 % de acierto) es una afirmación del autor y no se acompaña de benchmarks públicos verificables.
- Límite de contexto: truncado a 20.000 caracteres; cuando se supera, la ruta se marca como `review` con motivo `truncated`. El límite en tokens no está documentado.
- Idiomas: solo bokmål, nynorsk, noruego e inglés; no hay soporte declarado para castellano ni otras lenguas.
- Licencia: Gemma Terms of Use; el uso comercial está permitido según la model card, pero conviene revisar las condiciones completas del archivo LICENSE-GEMMA.md antes de producción.
- Caveats para producción: el umbral de confianza (0,91 por defecto) debe ajustarse según el coste de los errores frente al coste de la revisión humana; el modelo 4B es menos confiado que el 12B y deriva más casos a revisión. Las imágenes grandes tardan ~6 s en CPU. Cargar el GGUF directamente en una app de chat no proporciona las funciones de decisión ni la confianza.
- El repositorio tiene 0 likes y 1627 descargas en el momento de la consulta; es un proyecto de autor individual, no un lanzamiento oficial de una organización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- Modelo base (Borealis Open 4B, NbAiLab): https://huggingface.co/NbAiLab/borealis-open-4b
- Version 12B: https://huggingface.co/ahmchaws/norwegian-decisions-12b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Rueda de instalacion (whl): https://huggingface.co/ahmchaws/norwegian-decisions-4b/resolve/main/norwegian_decisions-2.4.1-py3-none-any.whl
- Licencia Gemma: https://huggingface.co/ahmchaws/norwegian-decisions-4b/blob/main/LICENSE-GEMMA.md
