# ilhamfp/Pasal-Muse-Glimmer-30B-Evidence

## Resumen

Pasal-Muse-Glimmer-30B-Evidence es un adaptador LoRA (PEFT) sobre el modelo base meta-models/Muse-Glimmer-30B, desarrollado por ilhamfp para la competición White Circle Halo. No es un modelo completo, sino un conjunto de pesos de ajuste fino (0,2 GB) que se acopla al modelo base cargado en BF16 para especializarlo en una tarea muy concreta: responder consultas de evidencia jurídica en indonesio con citas mínimas y abstención cuando falta la prueba.

El problema que aborda es la eficiencia en la generación de respuestas citadas dentro de un presupuesto de tokens limitado (512 tokens). Según la model card, el modelo base sin ajustar agotaba ese límite en 59 de 816 generaciones, mientras que el adaptador no agotó el límite en ninguna y redujo la mediana de tokens generados de unos 255-275 a 14 por prompt, manteniendo respuestas en formato JSON legible por máquina.

El modelo está orientado al dominio legal indonesio (idioma `id`) y su relevancia es acotada: sirve como demostración de ajuste fino eficiente con LoRA sobre un modelo de 30B, con un conjunto de evaluación pequeño (40 sentencias judiciales) y resultados con intervalos de confianza amplios. La licencia es Apache 2.0, aunque los pesos del modelo base subyacente tienen sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer meta-models/Muse-Glimmer-30B |
| Parametros totales | no disponible (adaptador de 0,2 GB; el base es de 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (presupuesto de generación de 512 tokens en la evaluación) |
| Tipos de cuantizacion | no disponible (el autor indica cargar el base en BF16) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base meta-models/Muse-Glimmer-30B en una revisión concreta (`1297fd7dfeac4598948a5d15886968435c81c2b7`). El método es LoRA mediante PEFT: se congelan los pesos del base y se ajustan matrices de bajo rango. El entrenamiento consistió en 256 conversaciones, incluyendo ejemplos emparejados de eliminación de evidencia y 32 peticiones de herramientas, durante 32 actualizaciones del optimizador sobre una GPU Modal H200.

El currículo de entrenamiento proviene de la release pública Pasal (dataset ilhamfp/Pasal-Evidence-Tool-Training-ID). Los datos de desarrollo son 40 sentencias judiciales (20 por tribunal) con cuatro vistas cada una, separadas de las familias de entrenamiento. Las fuentes y los conjuntos de prueba mínimos fueron revisados por IA. La comparación se realizó con decodificación BF16 eager, batch uno, temperatura 0,2, top-p 0,95, top-k 64 y techo de 512 tokens. No se documenta RLHF ni DPO; el ajuste es supervisado sobre conversaciones.

## Capacidades

- Generación de respuestas de evidencia jurídica en indonesio con citas mínimas a pasajes concretos.
- Salida estructurada en JSON con etiquetas como `{"label":"didukung","evidence":["3"]}`.
- Abstención explícita cuando la prueba requerida ha sido eliminada o es insuficiente.
- Soporte de tool calling / function calling (32 peticiones de herramientas en entrenamiento; 96/96 respuestas JSON válidas en la evaluación).
- Razonamiento de un solo paso orientado a decisión, no multi-step extenso.
- Capacidad multilingüe: limitada al indonesio según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificación de citas en resoluciones judiciales: el adaptador devuelve el pasaje exacto que sustenta una afirmación, lo que permite a un revisor humano comprobar la sentencia sin leer el documento completo.
- Asistencia a abogados en derecho indonesio: dado un extracto de una sentencia, el modelo indica si una pretensión está respaldada y con qué pasaje, reduciendo el tiempo de búsqueda manual.
- Detección de afirmaciones sin prueba: cuando se elimina el pasaje de respaldo, el adaptador se abstiene en 48 de 360 casos, lo que sirve como filtro de alucinaciones en pipelines de revisión.
- Generación de respuestas JSON para integración en sistemas de gestión documental: la salida estructurada y la mediana de 14 tokens facilitan el parseo y reducen el coste de inferencia.
- Evaluación comparativa de adaptadores LoRA: el repositorio incluye scripts de reproducción (`run_entry.py`) que permiten replicar la comparación base vs. ajustado sobre el dataset público.
- Control de coste en despliegues de 30B: al reducir la longitud de salida de ~260 a 14 tokens, disminuye el coste por consulta en servicios con tarificación por token generado.
- Investigación sobre abstención selectiva: el conjunto de ejemplos con evidencia eliminada sirve para estudiar el equilibrio entre cobertura y precisión en modelos jurídicos.

## Benchmarks y rendimiento

Resultados de la model card sobre 40 sentencias (120 pares de evidencia, tres semillas de decodificación):

| Medida | Muse sin ajustar | Adaptador Halo |
|---|---:|---:|
| Pares de evidencia completos | 99/120 | 102/120 |
| Las cuatro vistas de evidencia correctas | 78/120 | 95/120 |
| Afirmaciones respaldadas con citas exactas | 96/120 | 111/120 |
| Abstención pese a evidencia suficiente (menor es mejor) | 0/360 | 48/360 |
| Salidas que alcanzan el límite de 512 tokens | 59/816 | 0/816 |
| Herramientas JSON en bruto | 93/96 | 96/96 |
| Controles generales | 228/240 | 197/240 |

La diferencia estricta en pares completos fue de +2,50 puntos porcentuales, con intervalo de confianza del 95% (bootstrap estratificado por tribunal) de -5,83 a +10,83. La mediana de tokens generados fue de 255,5, 261,5 y 275 para el base y de 14, 14 y 14 para el adaptador en las semillas 42, 43 y 44. En el subconjunto de 100 pares donde ambos modelos completaron ambas respuestas, el base resolvió 99 y el adaptador 94. El autor señala que la pérdida en controles generales y el exceso de abstenciones activaron la parada de desarrollo predeclarada.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero requiere cargar el modelo base de 30B en BF16, lo que implica aproximadamente 60 GB de VRAM para los pesos en precisión completa.
- GPU recomendadas: H200 (usada en el entrenamiento y la evaluación), A100 80 GB, H100 80 GB.
- No cabe en GPU de consumo convencionales en BF16; requeriría cuantización del base, no documentada por el autor.
- Despliegue: PEFT sobre transformers; el autor menciona una imagen Halo fijada y scripts `run_entry.py` para generar y puntuar. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor registra 3,37 horas-H200 de generación acumulada para 1.632 generaciones nativas entre ambos modelos, excluyendo carga de modelo y entrenamiento; no se publican métricas de latencia bajo carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal-Muse-Glimmer-30B-Evidence | Adaptador sobre base de 30B | no disponible | Evidencia jurídica en indonesio con abstención | Apache 2.0 | Hugging Face (0 descargas) |
| meta-models/Muse-Glimmer-30B (base) | 30B | no disponible | Modelo general | no disponible | Hugging Face |
| Adaptadores LoRA jurídicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores de la misma competición ni sobre modelos jurídicos indonesios comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El intervalo de confianza de la mejora principal (-5,83 a +10,83 puntos) cruza cero, por lo que la ventaja no es estadísticamente concluyente.
- El adaptador aumenta las abstenciones incluso con evidencia suficiente (48/360), lo que puede degradar la cobertura en producción.
- Pérdida en controles generales: 197/240 frente a 228/240 del base, lo que indica olvido catastrófico parcial.
- El conjunto de evaluación es pequeño (40 sentencias, 120 pares) y las semillas posteriores se ejecutaron sobre preguntas de desarrollo ya expuestas.
- El modelo está limitado al indonesio y al dominio jurídico; no se documentan capacidades generales ni multilingües.
- Riesgo de alucinación en citas si el pasaje no está en el contexto proporcionado; el adaptador mitiga parcialmente con abstención, pero no elimina el riesgo.
- La licencia Apache 2.0 se aplica al adaptador; el uso comercial del modelo base subyacente depende de las condiciones de meta-models/Muse-Glimmer-30B, no detalladas.
- No se publican datos de latencia, throughput bajo carga ni comportamiento con contextos superiores a 512 tokens.
- El repositorio tiene 0 descargas y 0 likes, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ilhamfp/Pasal-Muse-Glimmer-30B-Evidence
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/ilhamfp/Pasal-Evidence-Tool-Training-ID
- Repositorio Halo: https://github.com/whitecircle/halo
- Fuente judicial citada (Corte Suprema de Indonesia): https://putusan3.mahkamahagung.go.id/direktori/download_file/11f0fdab64d019168f25313431353032/pdf/11f0fdab64ce5ae0c022313431353032
