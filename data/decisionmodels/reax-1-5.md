# decisionmodels/REAX-1.5

## Resumen

REAX 1.5 es un modelo de decisión de pesos abiertos (Apache-2.0) desarrollado por decisionmodels, construido a partir de las entradas ganadoras de la competición de modelos abiertos de Bittensor Subnet 92. Está afinado sobre la base MachinePulseAI/karpo-decision-31B y combina cinco checkpoints (karpo-decision-31B, rustic-tundra, hogwarts-r2-w3-v1, utopia-r2-v3 y d3-ultra) en un sistema de cascada de tres etapas. Su propósito es responder preguntas estructuradas de decisión (campos con tipo `choice` y criterios definidos) a partir de un estado textual, en lugar de generar texto libre.

La relevancia principal del modelo es su arquitectura de inferencia adaptativa, denominada cascade PF3 (per-field confidence cascade): la primera etapa evalúa todos los campos de decisión y solo los campos inciertos pasan a una segunda y tercera etapa. Según las mediciones del autor, esto reduce la latencia mediana a 56,7 ms por petición (2,47× más rápido que REAX 1.4) y el coste de GPU a 0,055 USD por 1.000 campos de decisión (55% menos), manteniendo una puntuación de 74,80 ± 0,24 en su evaluación interna congelada Decision Index.

El modelo se distribuye en formato safetensors (repositorio de 89,6 GB) y también mediante una API hospedada en la UE, compatible con el formato de petición/respuesta Jev, con un precio de 0,041 USD por millón de tokens de entrada y tokens de salida gratuitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (cascada de tres etapas de modelos de 31B; los checkpoints base se describen como "calibrated NVFP4") |
| Parametros totales | 31B por etapa (tres etapas cargadas conjuntamente en una GPU de 96 GB); total agregado no disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 calibrado (según la model card para las etapas 1 y 2); no se detallan otras |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 89,6 GB) |

## Arquitectura y entrenamiento

REAX 1.5 es un sistema de decisión estructurada construido sobre cinco modelos base: MachinePulseAI/karpo-decision-31B, perfectdev/rustic-tundra, hogwarts-lab/hogwarts-r2-w3-v1, utopia-lab/utopia-r2-v3 y vllm-sr/d3-ultra. La inferencia se organiza en tres etapas cargadas simultáneamente en una única GPU de 96 GB. La etapa 1 (`part-k78`, 31B en NVFP4 calibrado) evalúa todos los campos de decisión con una latencia mediana de aproximadamente 35 ms; si la incertidumbre definida como `1 - margen` entre las dos opciones más probables es menor o igual a 0,30, el campo se resuelve sin más pasos. La etapa 2 (`part-soup`, 31B en NVFP4 calibrado) se ejecuta solo sobre los campos inciertos y promedia sus probabilidades por opción con las de la etapa 1. La model card describe una tercera etapa para los casos restantes, pero el texto disponible se corta antes de detallar su funcionamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la cascade PF3, que sustituye el paso fijo de tres modelos por petición de REAX 1.4 por un enrutamiento condicional por campo, con el objetivo de reducir latencia y coste computacional sin degradar la precisión en los casos difíciles.

## Capacidades

- Decisión estructurada: responde preguntas de tipo `choice` con opciones y criterios definidos, devolviendo probabilidades por opción en lugar de texto libre.
- Evaluación multi-campo: procesa varias preguntas de decisión sobre un mismo estado textual en una sola petición (el benchmark del autor maneja 2.503 campos de decisión en 1.000 peticiones).
- Enrutamiento adaptativo por confianza: resuelve campos fáciles en una sola pasada y escala los inciertos a etapas adicionales.
- Compatibilidad con API Jev: el formato de petición y respuesta es compatible con Jev (solo a nivel de formato, sin implicar salidas idénticas).
- Soporte de imágenes en la API hospedada: la model card indica que la API alojada también acepta imágenes.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- No se documentan en la información disponible capacidades de generación de texto libre, código, matemáticas, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el estado del caso (por ejemplo, "el cliente informa de un paquete dañado con foto; total del pedido 42 USD") y selecciona entre acciones como reembolso, reemplazo o escalado a revisión de fraude. La cascade PF3 resuelve los casos claros en ~35 ms y solo escala los ambiguos.
- Clasificación de riesgo en pagos: con campos de decisión sobre transacciones, el modelo asigna probabilidades a opciones como aprobar, revisar o bloquear, integrándose en un pipeline de scoring en tiempo real gracias a la latencia mediana de 56,7 ms.
- Moderación de contenido con criterios múltiples: cada petición puede contener varios campos de decisión (categoría, severidad, acción), lo que permite evaluar una pieza de contenido completa en una sola llamada.
- Triage clínico o administrativo asistido: ante un estado textual estructurado, el modelo elige entre rutas predefinidas; su naturaleza de decisión cerrada reduce el riesgo de texto libre inventado, aunque no sustituye validación humana.
- Automatización de flujos de aprobación: en procesos con reglas y excepciones (devoluciones, permisos, reclamaciones), el modelo actúa como clasificador de decisión con umbrales de confianza explícitos (`1 - margen ≤ 0,30`).
- Evaluación comparativa de políticas: al devolver probabilidades por opción, permite analizar la sensibilidad de una política de decisión a cambios en el estado de entrada sin desplegar modelos adicionales.
- Despliegue en la UE con cumplimiento: la API hospedada en la UE con acuerdo de tratamiento de datos (DPA) al registrarse facilita casos con requisitos de residencia de datos.

## Benchmarks y rendimiento

Datos publicados por el autor (mediciones propias, no puntuaciones oficiales de leaderboard):

| Metrica | REAX 1.5 | Comparacion | Base de medicion |
|---|---|---|---|
| Puntuacion Decision Index congelado | 74,80 ± 0,24 | +0,67 vs REAX 1.4 (IC 95% [+0,41, +0,94]); +1,92 vs Duumvir Decider (IC 95% [+1,53, +2,31]) | Evaluacion interna congelada, 13.440 items emparejados, 166 celdas, 10.000 remuestreos bootstrap |
| Public Decision Index 0.3 (ejecucion propia) | 75,48 | REAX 1.4: 75,63 en el Hugging Face Decision Index (leido el 14 de diciembre de 2026) | Ejecucion propia sobre el conjunto publico 0.3, 140.178 peticiones |
| Latencia (GPU unica) | 56,7 ms mediana; 325,0 ms media; 688,4 ms p95 | 2,47× mas rapido en mediana y 2,23× en media vs REAX 1.4 (140,0 / 723,2 / 1.043,0 ms) | Muestra uniforme de 1.000 peticiones del suite publico Decision Index 0.3, una NVIDIA RTX PRO 6000 96 GB, secuencial, sin carga ni warmup |
| Coste computacional (GPU unica) | 0,055 USD por 1.000 campos de decision | 55% menos vs REAX 1.4 (0,122 USD/1k) | Mismo benchmark: 129,9 GPU-segundos por 1.000 campos (vs 289,0) a 1,51 USD/h en RTX PRO 6000 dedicada; 0,079 USD/1k a 2,19 USD/h en cloud on-demand |

El autor advierte que estas cifras son mediciones propias y que el Hugging Face Decision Index lo ejecuta Hugging Face de forma independiente con conjuntos de test privados, por lo que no garantiza una posición oficial en el ranking.

## Requisitos de hardware

- VRAM estimada: las tres etapas (31B cada una, en NVFP4 calibrado) se cargan conjuntamente en una única GPU de 96 GB, según la model card. El repositorio de pesos ocupa 89,6 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 de 96 GB (la usada en los benchmarks del autor). No se documentan otras configuraciones.
- GPU de consumo: no hay información sobre si el modelo cabe en GPUs de consumo (RTX 4090, etc.); el requisito declarado de 96 GB para las tres etapas lo hace improbable en una sola tarjeta de consumo.
- Opciones de despliegue: API hospedada en decisionmodels.io (compatible con Jev, región UE mediante cabecera `S1-Region: eu`); autoalojamiento en una GPU según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 56,7 ms mediana, 325,0 ms media y 688,4 ms p95 por petición en una RTX PRO 6000 96 GB, secuencial; 129,9 GPU-segundos por 1.000 campos de decisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Decision Index) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAX 1.5 | 31B por etapa (3 etapas) | No disponible | 74,80 ± 0,24 (evaluacion interna congelada); 75,48 en ejecucion propia del public 0.3 | Apache-2.0 | Pesos en Hugging Face + API hospedada UE |
| REAX 1.4 | No disponible | No disponible | 75,63 en Hugging Face Decision Index (14 dic 2026); 140,0 ms mediana | No disponible en la informacion | Modelo previo de decisionmodels |
| Duumvir Decider | No disponible | No disponible | Mejor modelo externo en el Hugging Face Decision Index (snapshot 13 dic 2026); REAX 1.5 le supera en +1,92 puntos en la evaluacion interna del autor | No disponible en la informacion | No disponible |

No se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo está diseñado para decidir entre opciones predefinidas con probabilidades, lo que reduce la generación libre, pero no se documentan evaluaciones de calibración ni de errores en casos fuera de distribución.
- Idioma: solo inglés según la etiqueta de idioma; no se garantiza funcionamiento en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no está disponible, lo que impide evaluar su idoneidad para estados de entrada largos.
- Licencia: Apache-2.0 permite uso comercial de los pesos, pero la API hospedada requiere los Términos 1.7.0 y el precio indicado (0,041 USD por millón de tokens de entrada antes de impuestos).
- Caveat de benchmarks: todas las cifras de rendimiento son mediciones propias del autor; el Hugging Face Decision Index incluye conjuntos privados que el autor no puede medir, y no se garantiza posición oficial.
- Compatibilidad Jev: la model card aclara que "Jev-compatible" describe solo el formato de petición y respuesta, sin implicar respaldo ni salidas idénticas.
- Hardware: el despliegue autoalojado requiere una GPU de 96 GB para las tres etapas, lo que limita su uso fuera de infraestructura profesional.
- Información incompleta: la model card disponible se corta durante la descripción de la etapa 3 de la cascade, y no se detallan datos de entrenamiento, contexto ni cuantizaciones alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decisionmodels/REAX-1.5
- Página del modelo en la API hospedada: https://decisionmodels.io/models/reax-1.5
- Precios de la API: https://decisionmodels.io/pricing
- Modelo base principal: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Otros modelos base citados: https://huggingface.co/perfectdev/rustic-tundra, https://huggingface.co/hogwarts-lab/hogwarts-r2-w3-v1, https://huggingface.co/utopia-lab/utopia-r2-v3, https://huggingface.co/vllm-sr/d3-ultra
