# flitailabs/flitai-one-1.7b-turbo-mlx

## Resumen

Flitai One 1.7B-Turbo (MLX 8-bit) es un modelo de clasificación de texto y toma de decisiones de un solo paso (System-1) desarrollado por Flitai Labs. No es un modelo generativo de propósito general: es un motor de decisión destilado del modelo mayor Flitai One 30B-A3B (v6.3) mediante destilación Soft-KL con compuerta de corrección (T=1.5) sobre 18.957 muestras multitarea de decisión, desidentificadas y con verificación de permisividad comercial. Su función es resolver tareas acotadas de puntuación de dificultad, clasificación de intención (multiclase y binaria), moderación de contenido bilingüe y predicados de negocio tipo sí/no.

Arquitectura de transformer denso de 28 capas con 1.720.574.976 parámetros, cuantizado a 8 bits en formato MLX (1,71 GiB). Está diseñado específicamente para Apple Silicon y se distribuye como fast-path de baja latencia dentro de una cascada de dos niveles junto al modelo de 30B-A3B. En tráfico de gobernanza en dominio, aproximadamente el 90 % de las consultas se resuelven en este modelo en 26-75 ms, mientras que las inciertas escalan al modelo mayor.

Su relevancia práctica reside en la latencia: 26,4 ms de p50 en SST-2 sobre un M4 Max, con precisión competitiva frente a la cascada completa en varias tareas de enrutamiento y seguridad. La licencia Apache-2.0 y la verificación de datos de entrenamiento lo hacen apto para uso comercial, aunque su alcance está deliberadamente restringido a decisiones estructuradas, no a generación abierta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 28 capas, cabecera de decisión System-1 de un solo paso |
| Parámetros totales | 1.720.574.976 (1,7B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits MLX (Q8); repo de 1,9 GB, pesos de 1,71 GiB |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 28 capas con una cabecera de decisión de un solo paso, sin generación autoregresiva de texto libre. Se obtiene por destilación Soft-KL con compuerta de corrección (temperatura T=1.5) desde Flitai One 30B-A3B (v6.3), usando 18.957 muestras multitarea de decisión desidentificadas y verificadas como comercialmente permisivas. Las cuatro familias de tarea cubiertas son: puntuación de dificultad/complejidad (score, 0-4), clasificación de intención y sesión multiclase y binaria (choice), moderación de contenido bilingüe (modo noul safety) y predicados de negocio generales (modo noul general).

La innovación técnica destacable es el proceso de fusión sin deriva: los deltas LoRA se fusionan con `--dequantize` y posterior cuantización a 8 bits MLX, en lugar de inyectarlos directamente sobre pesos de 4 bits, lo que eliminaba la deriva de recuantización observada en ese caso. El autor publica además temperaturas de calibración recomendadas por tarea, ajustadas sobre 610 muestras de calibración retenidas minimizando NLL/ECE (NOUL=0,95; NOUL_GENERAL=1,0; SCORE=1,0; CHOICE=1,0; CHOICE_BINARY=1,0). No se detalla la composición completa del dataset ni el número total de tokens de entrenamiento.

## Capacidades

- Puntuación de dificultad y complejidad de una consulta en escala 0-4.
- Clasificación de intención y sesión, tanto multiclase como binaria, con etiquetas definidas por el usuario vía API.
- Moderación de contenido bilingüe (chino e inglés) con categorización exacta y control de falsos positivos.
- Evaluación de predicados de negocio tipo sí/no definidos en la petición.
- Salida estructurada de decisiones (score, choice, predicate) en una sola pasada, sin razonamiento multi-paso.
- Soporte de tool calling: no disponible como tal; la interacción es mediante API HTTP `/v1/decisions` y `/v1/systemone`.
- Capacidades de agente: no aplica; el modelo actúa como componente de decisión dentro de una cascada, no como agente autónomo.
- Capacidades multilingües limitadas a zh y en.
- Modo de escalado por pregunta a un modelo mayor dentro de la misma hebra de Metal (cascada dual-track).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica la intención y el departamento destino (por ejemplo, facturación frente a otros) con una precisión de mensaje del 95,9 % en prod_320, suficiente para automatizar el triaje en tiempo real a 26-75 ms por consulta.
- Moderación de contenido en plataformas bilingües zh/en: el modo noul safety alcanza un recall del 98,3 % con una tasa de falsos positivos del 1,7 %, adecuado para filtrado previo a revisión humana.
- Puntuación de dificultad para priorización: asignar un score 0-4 a cada consulta entrante permite decidir qué casos requieren un modelo mayor o intervención humana, reduciendo coste computacional.
- Predicados de negocio en tiempo real: evaluar condiciones tipo sí/no (por ejemplo, "¿es una reclamación?") definidas dinámicamente en la petición, útil en motores de reglas y flujos de decisión.
- Fast-path de una cascada de gobernanza: desplegado junto al modelo de 30B-A3B, resuelve aproximadamente el 90 % del tráfico en dominio y escala solo las consultas inciertas o de alto riesgo, con fallback automático en sobrecarga.
- Clasificación de sesiones de chat: el modelo distingue sesiones con un 99,1 % de acierto en casos no ambiguos, útil para segmentar conversaciones y disparar flujos distintos.
- Despliegue local en Mac: al ser MLX 8-bit y ocupar 1,71 GiB, permite servir estas decisiones en un portátil o estación Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre Apple M4 Max, comparando el modelo aislado con la cascada en proceso (1.7B + 30B-A3B):

| Benchmark | Métrica | 1.7B-Turbo (Q8) | Cascada (1.7B + 30B-A3B) |
|---|---|---|---|
| SST-2 latencia (p50) | Latencia | 26,4 ms | 26,7 ms |
| G512_test (592) | acc3 / hard_bin | 91,1 % / 96,1 % | 91,89 % / no disponible |
| M512_short_test | acc3 / hard_bin | 85,5 % / 91,2 % | no disponible |
| prod_320 enrutamiento de sesión | msg_acc | 95,9 % (nh 99,1 %) | 96,79 % (esc=10,3 %) |
| supportIntent_100 | group / leaf / neg_reject | 96,1 % / 96,1 % / 100 % | 96,1 % / 96,1 % / 100 % |
| customIntents_120 | overall / neg_reject | 99,2 % / 100 % | 100 % / 100 % |
| contentSafety_120 | recall / exact_cat / FPR | 98,3 % / 91,7 % / 1,7 % | 98,3 % / 93,3 % / 0,0 % |
| universal4 zero-shot avg | avg_acc | 79,50 % | 87,75 % (OOD directo) |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es coherente con el diseño del modelo como clasificador de decisión y no como modelo generativo.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: 1,71 GiB de pesos en 8 bits MLX; con overhead de ejecución, el consumo es bajo para los estándares de Apple Silicon.
- GPU recomendadas: Apple Silicon (el autor reporta resultados en M4 Max); no hay soporte CUDA documentado, al ser un formato MLX.
- Cabe holgadamente en cualquier Mac con Apple Silicon; no aplica a GPU de consumidor NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm`, el script `quickstart.py` del autor (modo demo o servidor con endpoints `/v1/decisions` y `/v1/systemone`), y despliegue en cascada con `flitai-one-30b-a3b-mlx` mediante `--cascade-model`.
- Latencia y throughput: p50 de 26,4 ms en SST-2; en tráfico en dominio, 26-75 ms por consulta; las consultas escaladas al modelo de 30B rondan los 100 ms. No se publica throughput agregado (consultas por segundo).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (clasificadores de decisión destilados para Apple Silicon) en la información proporcionada. La única comparación publicada es interna, frente a la cascada con Flitai One 30B-A3B:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Flitai One 1.7B-Turbo (Q8) | 1,7B denso | no disponible | Apache-2.0 | Hugging Face, formato MLX | Fast-path, 26,4 ms p50 |
| Flitai One 30B-A3B (v6.3) | no disponible (MoE, 3B activos por el nombre) | no disponible | no disponible | Hugging Face (referenciado) | Modelo mayor de la cascada, ~100 ms en OOD |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- Alcance restringido: no es un modelo generativo; solo produce decisiones estructuradas (score, choice, predicate) dentro de las cuatro familias de tarea entrenadas.
- Idiomas limitados a chino e inglés; el rendimiento fuera de esos idiomas no está documentado.
- Riesgo de alucinación en sentido estricto bajo, pero riesgo de clasificación errónea en consultas fuera de dominio: el promedio zero-shot en universal4 cae al 79,50 % frente al 87,75 % de la cascada, lo que justifica el escalado al modelo mayor para OOD.
- Dependencia de la plataforma: formato MLX y resultados medidos en Apple Silicon; no hay evidencia de funcionamiento en CUDA u otras plataformas.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que limita la planificación para entradas largas.
- Las temperaturas de calibración recomendadas son específicas por tarea; usarlas fuera de esos valores puede degradar la calibración de probabilidades.
- Licencia Apache-2.0 permite uso comercial, y el autor declara datos de entrenamiento verificados como permisivos, pero no se aporta auditoría independiente de esa verificación.
- Modelo con cero descargas y cero likes en el momento de la consulta: ecosistema y validación externa aún inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Modelo mayor de la cascada (referenciado en la model card): https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Librería de inferencia: https://github.com/ml-explore/mlx-lm
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
