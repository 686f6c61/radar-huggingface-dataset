# 1rvyn/Decision-Speakers-1.7B-v0.1

## Resumen

Decision Speakers 1.7B v0.1 es un adaptador LoRA publicado por el usuario 1rvyn sobre el modelo base PolyAI/Dialog-DCN-1-1.7B, orientado a la atribución de hablantes en audio. Su tarea principal es puntuar y ordenar candidatos de hablante para un enunciado corto, incluyendo la opción de "sin coincidencia" (no-match), lo que lo convierte en una pieza para sistemas de identificación de voz en dominios concretos como actas parlamentarias, vistas judiciales y reuniones públicas.

El adaptador se entrenó sobre audio en inglés alineado con transcripciones de tribunales, parlamentos y reuniones públicas, e incluye tareas de voice matching, hablantes retenidos (withheld speakers) e identificación temprana de roles. El modelo base es Dialog-DCN-1-1.7B, un modelo de 1.700 millones de parámetros con componente de audio, y el adaptador congela el codificador de audio y ajusta únicamente las proyecciones Q/K/V/O de la atención del componente de lenguaje.

Es relevante como ejemplo de adaptación ligera (LoRA de rango 16) para tareas de speaker attribution sin reentrenar el backbone multimodal. La licencia es estrictamente de investigación y no comercial, y el repositorio no contiene los pesos completos sino solo los del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base multimodal (audio + lenguaje) Dialog-DCN-1-1.7B con adaptador LoRA en proyecciones Q/K/V/O de la atención del lenguaje |
| Parametros totales | 1,7B en el modelo base; el adaptador LoRA no reporta cifra propia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en BF16; el base admite las cuantizaciones que soporte su implementacion) |
| Idiomas soportados | Inglés (audio y transcripciones de entrenamiento en inglés); no se declaran otros idiomas |
| Licencia | research-only (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16, alpha 32 |
| Paso seleccionado | 1600 |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de precisión BF16, rango 16 y alpha 32, aplicado exclusivamente a las proyecciones Q, K, V y O de la atención del componente de lenguaje del modelo base PolyAI/Dialog-DCN-1-1.7B. El codificador de audio permanece congelado durante el entrenamiento, de modo que el adaptador aprende a reordenar y puntuar candidatos de hablante a partir de las representaciones ya extraídas por el backbone.

Los datos de entrenamiento consisten en audio en inglés alineado con transcripciones procedente de tribunales, parlamentos y reuniones públicas. Las tareas cubiertas incluyen voice matching, evaluación con hablantes retenidos y detección temprana de roles. La model card indica explícitamente que no se usaron ejemplos de EARS para el entrenamiento. No se detalla el número de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO; esos datos no están disponibles.

## Capacidades

- Puntuación y ordenación de candidatos de hablante para un enunciado de audio corto.
- Opción explícita de no-match para descartar candidatos cuando ninguno corresponde al hablante.
- Voice matching entre un fragmento de audio y un conjunto de hablantes candidatos.
- Evaluación sobre hablantes retenidos (withheld speakers), es decir, no vistos durante el entrenamiento.
- Identificación temprana de roles a partir de audio corto.
- Integración con el pipeline de inferencia de audio del modelo base Dialog-DCN-1-1.7B.
- No se declaran capacidades de tool calling, agentes, visión, matemáticas ni generación de texto general; el adaptador está especializado en atribución de hablante.

## Casos de uso

- Identificación de hablantes en actas parlamentarias: dado un fragmento de audio de una intervención, el adaptador ordena los diputados candidatos registrados y permite descartar coincidencias, facilitando el etiquetado automático de transcripciones con contexto de reunión pública.
- Anonimización y trazabilidad de vistas judiciales: en grabaciones de audiencias, el modelo puntúa qué interviniente (juez, fiscal, testigo) corresponde a cada turno, lo que permite separar voces antes de aplicar redacción o control de acceso.
- Diarización asistida en reuniones públicas: combinado con un sistema de segmentación de turnos, el adaptador asigna cada segmento a un hablante candidato del censo de participantes, reduciendo la revisión manual en horas de grabación.
- Control de acceso por voz en entornos de investigación: verificación de si un enunciado corto corresponde a un hablante autorizado del conjunto, con opción de rechazo cuando no hay coincidencia.
- Búsqueda de intervenciones por orador: indexación de archivos de audio por hablante para recuperar todas las intervenciones de una persona concreta sin transcripción previa.
- Investigación en atribución de voz: banco de pruebas para comparar estrategias de adaptación LoRA sobre un backbone de audio-lenguaje, validando el efecto del rango y del paso de entrenamiento en hablantes retenidos.
- Detección temprana de roles en flujos de reunión: al inicio de una sesión, el modelo puede inferir el rol probable del primer interviniente a partir de un enunciado corto, útil para inicializar etiquetas en sistemas de actas automáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, el modelo base de 1,7B en BF16 requiere del orden de 3,4 GB solo para pesos, más el codificador de audio y las activaciones; en cuantización de 8 bits o 4 bits el consumo baja sustancialmente, pero el adaptador se distribuye en BF16 y la cuantización del base no está documentada en la ficha.
- GPU recomendadas: no se especifican. Un modelo de 1,7B en BF16 es viable en GPUs consumer con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) siempre que el codificador de audio y el pipeline de inferencia del base quepan en memoria.
- Cabe en GPU consumer: previsiblemente sí, en tarjetas de 8 GB o más con el base en BF16; no confirmado por el autor.
- Opciones de despliegue: la model card solo documenta la carga mediante `peft.PeftModel.from_pretrained` sobre el modelo base siguiendo las instrucciones de inferencia de audio de PolyAI/Dialog-DCN-1-1.7B. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision Speakers 1.7B v0.1 (este) | 1,7B base + LoRA r16 | No disponible | Speaker attribution con no-match | research-only | Adaptador PEFT en Hugging Face |
| PolyAI/Dialog-DCN-1-1.7B | 1,7B | No disponible | Modelo base audio-lenguaje | No disponible en la informacion proporcionada | Hugging Face |
| Alternativas de speaker attribution | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con otros sistemas de atribución de hablante.

## Limitaciones y advertencias

- Licencia research-only: prohibido el uso comercial. Cualquier despliegue en producción requiere autorización expresa del autor.
- El repositorio contiene únicamente los pesos del adaptador; es imprescindible descargar el modelo base PolyAI/Dialog-DCN-1-1.7B en la revisión indicada (014d2986c9a2f305f92824ab85ba97a83eeb9d03) y seguir sus instrucciones de inferencia de audio.
- Las características externas de hablante, la calibración y la cabeza de opciones son opcionales y se han omitido; los scores deben validarse en el audio propio antes de interpretarlos.
- Entrenado solo con audio en inglés de dominios institucionales (tribunales, parlamentos, reuniones públicas); el rendimiento en otros idiomas, acentos o dominios no está documentado.
- Riesgo de alucinación de hablante: el modelo puntúa candidatos pero no garantiza identificación correcta; la opción no-match debe calibrarse por dominio.
- Sesgos potenciales derivados de la composición del dataset (hablantes de instituciones públicas en inglés) no cuantificados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria ni benchmarks publicados.
- No se documentan longitudes máximas de audio de entrada ni de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1rvyn/Decision-Speakers-1.7B-v0.1
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-1.7B
- Revisión del modelo base usada: https://huggingface.co/PolyAI/Dialog-DCN-1-1.7B/tree/014d2986c9a2f305f92824ab85ba97a83eeb9d03
