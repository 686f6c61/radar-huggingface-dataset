# decisionmodels/REAX-1.5

## Resumen

REAX 1.5 es un modelo de decisión de pesos abiertos publicado por decisionmodels, entrenado a partir de las entradas ganadoras de la competición de modelos abiertos de Bittensor Subnet 92 y con afinado sobre MachinePulseAI/karpo-decision-31B. No es un modelo de chat generalista: su interfaz es un esquema de "estado" y "preguntas" con opciones y criterios, y devuelve una elección (o campo de decisión) por cada campo solicitado. Está optimizado para latencia y coste por campo decidido, no para generación libre de texto.

Su relevancia inmediata está en dos cifras publicadas por el autor: una mediana de 56,7 ms por petición en una única GPU NVIDIA RTX PRO 6000 de 96 GB (2,47× más rápido que REAX 1.4, que tardaba 140,0 ms) y un coste de 0,055 USD por cada 1.000 campos de decisión frente a 0,122 USD de la versión anterior. La arquitectura no es un transformer monolítico convencional en inferencia, sino una cascada de tres partes cargadas simultáneamente con un mecanismo de confianza por campo (`PF3`).

La licencia es Apache 2.0 y los pesos están en safetensors, con 89,6 GB de repositorio. El modelo declara únicamente inglés como idioma soportado y no publica datos de pipeline ni de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de tres partes con confianza por campo (`PF3`); la etapa 1 (`part-k78`) es un modelo de 31B cuantizado a NVFP4 calibrado |
| Parametros totales | 31B en la etapa 1; total agregado de las tres partes no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 calibrado (etapa 1); otros formatos no disponibles |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 89,6 GB |
| Modelo base | MachinePulseAI/karpo-decision-31B (y ascendencia declarada: perfectdev/rustic-tundra, hogwarts-lab/hogwarts-r2-w3-v1, utopia-lab/utopia-r2-v3, vllm-sr/d3-ultra) |
| Descargas / likes | 182 / 3 |
| Fecha de creacion | 2026-12-13 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

REAX 1.5 sustituye el paso fijo de tres modelos de REAX 1.4 por una cascada de confianza por campo denominada `PF3`. La etapa 1 (`part-k78`, 31B cuantizado a NVFP4 calibrado) evalúa primero todos los campos de decisión con una mediana de unos 35 ms. Si la diferencia entre las dos probabilidades de opción más altas es decisiva, la respuesta se emite sin consultar a las etapas siguientes; solo los casos dudosos pasan a la segunda y tercera parte, que se cargan junto con la primera en una única GPU de 96 GB. El autor afirma que este diseño no sacrifica precisión porque los casos difíciles siguen recibiendo las tres opiniones.

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre detalles de atención o posicionamiento. El modelo se presenta como un afinado derivado de una cadena de modelos base, con procedencia declarada en cinco repositorios distintos, y su origen está vinculado a las entradas ganadoras de una competición de modelos abiertos en Bittensor Subnet 92.

## Capacidades

- Decisión estructurada sobre esquemas de preguntas de tipo elección, con opciones definidas y criterios de desempate proporcionados por el llamante.
- Salida de campos de decisión múltiples por petición (la evaluación pública registra 2.503 campos en 1.000 peticiones).
- Gestión de casos ambiguos mediante consulta a etapas adicionales de la cascada cuando la confianza de la etapa 1 es baja.
- Compatibilidad de API con el formato Jev en la versión alojada; el autor aclara que esto describe solo el formato de petición y respuesta y no implica respaldo ni salidas idénticas.
- Procesamiento de texto e imágenes en la API alojada (el autor indica que la API hospedada acepta imágenes).
- Ejecución autocontenida en una sola GPU, con un único punto de entrada por petición.
- No se describen capacidades de generación de texto libre, ni de conversación multi-turno, ni de tool calling genérico. Tampoco se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Clasificación de acciones de soporte al cliente: el caso de ejemplo del autor envía un estado textual (cliente reporta paquete dañado con foto, importe de 42 USD) y pide elegir entre reembolso, reemplazo o escalado a revisión de fraude. Encaja porque la tarea es una elección entre opciones explícitas y la latencia mediana de 56,7 ms permite usarla de forma interactiva.
- Enrutado y triaje de tickets a alta cadencia: con una mediana de 56,7 ms y un coste de 0,055 USD por 1.000 campos, el modelo es adecuado para seleccionar cola, prioridad o departamento en miles de peticiones diarias, donde el coste por campo domina.
- Moderación y política de contenido: la interfaz de criterios con opciones excusadas permite evaluar una pieza frente a varias categorías de política y devolver la etiqueta con menor coste computacional que un modelo generativo, porque no produce texto explicativo.
- Validación de formularios y expedientes: cuando un flujo necesita comprobar si un caso cumple los requisitos de una regla o de otra, el esquema de "questions" y "criteria" encaja mejor que un prompt abierto y evita la parsing de texto libre.
- Detección de casos que requieren revisión humana: la cascada usa la brecha entre las dos probabilidades principales como señal de confianza, de modo que las decisiones dudosas activan las etapas adicionales y sirven de criterio operativo para escalar al revisor.
- Extracción de decisiones en pipelines de datos a escala: con el formato Jev de la API se puede integrar como una etapa más en una tubería ETL o de back-office, con un precio de 0,041 USD por millón de tokens de entrada y salida gratuita en la oferta alojada.
- Documentación de soporte con evidencia visual: la API alojada acepta imágenes, lo que permite usar el modelo en la misma petición en la que se clasifica un caso que incluye una captura, sin paso intermedio de transcripción.

## Benchmarks y rendimiento

Los datos provienen de mediciones propias del autor, no de líderes oficiales.

| Metrica | REAX 1.5 | Comparacion | Base de medida |
|---|---|---|---|
| Frozen Decision Index | 74,80 ± 0,24 | +0,67 vs REAX 1.4 (IC 95% [+0,41, +0,94]); +1,92 vs Duumvir Decider (IC 95% [+1,53, +2,31]) | Evaluacion interna congelada, 13.440 pares, 166 celdas, 10.000 remuestreos bootstrap por celdas |
| Public Decision Index 0.3 (ejecucion propia) | 75,48 | REAX 1.4: 75,63 en el Hugging Face Decision Index (leido el 14 de diciembre de 2026) | Ejecucion propia del 0.3 publico, 140.178 peticiones |
| Latencia en una GPU (mediana) | 56,7 ms | 140,0 ms en REAX 1.4 (2,47×) | Muestra uniforme de 1.000 peticiones del 0.3, 1.000/1.000 respondidas, 2.503 campos, RTX PRO 6000 de 96 GB, secuencial |
| Latencia en una GPU (media) | 325,0 ms | 723,2 ms en REAX 1.4 (2,23×) | Misma muestra |
| Latencia en una GPU (p95) | 688,4 ms | 1.043,0 ms en REAX 1.4 | Misma muestra |
| Coste computacional | 0,055 USD / 1.000 campos | 0,122 USD en REAX 1.4 (-55%) | 129,9 segundos de GPU por 1.000 campos, a 1,51 USD/h de referencia dedicada (0,079 USD a 2,19 USD/h bajo demanda) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generales en la información disponible. El autor advierte de que el Hugging Face Decision Index lo ejecuta Hugging Face de forma independiente e incluye conjuntos privados que no puede medir, por lo que no garantiza una posición oficial.

## Requisitos de hardware

- Referencia del autor: una única NVIDIA RTX PRO 6000 de 96 GB ejecuta las tres partes de la cascada cargadas a la vez.
- El tamaño del repositorio es de 89,6 GB y la etapa 1 usa 31B en NVFP4 calibrado; las etapas 2 y 3 no publican su tamaño, por lo que la VRAM total de inferencia exacta no está disponible.
- Viabilidad en GPU de consumo: con 89,6 GB de repo, no cabe en tarjetas de 24 GB (RTX 4090) ni de 48 GB sin cuantización adicional no documentada. En tarjetas de 80 GB el margen es de unos 10 GB menos que el repo completo, por lo que no está confirmada su ejecución en A100 de 80 GB.
- Opciones de despliegue: la migración a vLLM, llama.cpp, Ollama o TGI no está documentada; el autor solo describe la API alojada tipo Jev y la ejecución autocontenida en una GPU.
- Latencia medida: mediana de 56,7 ms, media de 325,0 ms y p95 de 688,4 ms por petición en la muestra de 1.000 peticiones. No se publica throughput agregado (requisitos por segundo).
- Latencia de la etapa 1 aislada: unos 35 ms de mediana, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAX 1.5 | 31B en la etapa 1; agregado no disponible | no disponible | Frozen Decision Index 74,80 ± 0,24; 56,7 ms medianos por petición | Apache 2.0 | Pesos en Hugging Face (safetensors) y API alojada en la UE |
| REAX 1.4 | no disponible | no disponible | Frozen Decision Index ~74,13 (diferencia de -0,67 reportada); 140,0 ms medianos por petición; 0,122 USD / 1.000 campos | no disponible | Primera posición en el Hugging Face Decision Index (instantánea del 13 de diciembre de 2026) |
| Duumvir Decider | no disponible | no disponible | Frozen Decision Index ~72,88 (diferencia de -1,92 reportada); mejor modelo externo en el Hugging Face Decision Index | no disponible | no disponible |
| MachinePulseAI/karpo-decision-31B | 31B (modelo base) | no disponible | No se reportan métricas comparables en esta ficha | no disponible | Hugging Face |

La comparativa se limita a los tres competidores citados por el autor; no se dispone de datos de otros modelos de decisión de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Todos los números de la sección de benchmarks son mediciones propias del autor, no puntuaciones oficiales de un líder; la ventaja de 0,67 puntos sobre REAX 1.4 se compara con una lectura del índice de Hugging Face de otra ejecución (75,63 frente a 75,48 en la ejecución propia), lo que impide una comparación estricta.
- La evaluación se centra en el Decision Index; no hay medidas de razonamiento general, matemáticas, código ni generación de texto, por lo que el rendimiento fuera de tareas de decisión estructurada es desconocido.
- El modelo solo declara inglés; no hay soporte documentado de castellano ni de otros idiomas.
- No se describe ningún mecanismo de mitigación de sesgos; los datos de entrenamiento y su composición no se publican, por lo que no se puede auditar la representatividad de las decisiones.
- No hay documentación sobre tasa de alucinación, calibración de probabilidades más allá de la brecha de confianza usada internamente, ni sobre cómo se comporta en dominios fuera del índice de evaluación.
- La licencia Apache 2.0 permite uso comercial y modificación, pero la API alojada tiene sus propias condiciones: requiere Términos 1.7.0, se sirve en la UE sobre hardware TEE atestiguado y el precio de 0,041 USD por millón de tokens de entrada es antes de impuestos.
- La compatibilidad con el formato Jev se refiere solo a la estructura de petición y respuesta; el autor niega explícitamente que implique respaldo o salidas idénticas.
- La API alojada acepta imágenes, pero no se aclara si el modelo de pesos abiertos soporta visión al ejecutarse localmente; conviene no asumirlo.
- El modelo es un afinado sobre una cadena de cinco repositorios base; la trazabilidad y las obligaciones de cada uno de los modelos antecesores no se detallan.
- El tamaño de 89,6 GB del repositorio, frente a una sola GPU de 96 GB, deja poco margen y no se especifica si la cuantización NVFP4 requiere hardware con soporte nativo de FP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decisionmodels/REAX-1.5
- Página del modelo y API: https://decisionmodels.io/models/reax-1.5
- Precios de la API: https://decisionmodels.io/pricing
- Estado de hardware TEE: https://decisionmodels.io/tee
- Modelo base: MachinePulseAI/karpo-decision-31B (referencia declarada en la model card; no se proporciona URL directa)
- Modelos antecesores declarados: perfectdev/rustic-tundra, hogwarts-lab/hogwarts-r2-w3-v1, utopia-lab/utopia-r2-v3, vllm-sr/d3-ultra (sin URL directa en la información proporcionada)
- Paper técnico: no disponible
- Repositorio de código: no disponible
- Demo: no disponible más allá de la API alojada
