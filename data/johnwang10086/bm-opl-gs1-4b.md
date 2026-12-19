# JohnWang10086/BM-OPL-GS1-4B

## Resumen

BM-OPL-GS1-4B es un adaptador PEFT (LoRA) publicado por JohnWang10086 sobre el modelo base bigai/GS1-4B (4,7B parámetros, licencia Apache-2.0). A diferencia de un modelo generativo al uso, está especializado en clasificación de texto clínico: recibe una conversación de counseling o de línea de ayuda en salud mental y devuelve directamente probabilidades calibradas para etiquetas clínicas, sin generar texto libre. El repositorio ocupa 0,7 GB y se distribuye en formato safetensors con la librería peft.

El modelo cubre 48 etiquetas supervisadas organizadas en áreas como estado del cliente y emociones, entorno familiar y social, riesgo suicida, calidad de la intervención del consejero y escalas de severidad clínica. Además, permite consultar etiquetas personalizadas descritas en lenguaje natural en tiempo de inferencia. Soporta cinco idiomas (inglés, chino, coreano, japonés y español).

Su relevancia radica en el enfoque de calibración y en el uso de tres tipos de salida diferenciados (elección ternaria Yes/No/Not enough info, probabilidad 0-100% y escala ordinal de severidad), lo que evita falsos negativos cuando un tema no aparece en el diálogo. Está orientado a pipelines de triaje clínico, monitorización de calidad de conversaciones y sistemas de alerta temprana en salud mental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre bigai/GS1-4B (transformer decoder-only) |
| Parametros totales | 4,7B (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (~18,5 GB), 8-bit (~9,5 GB); otras no disponibles |
| Idiomas soportados | en, zh, ko, ja, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); repo de 0,7 GB |

## Arquitectura y entrenamiento

BM-OPL-GS1-4B es un adaptador PEFT entrenado sobre bigai/GS1-4B, un modelo de 4,7B parámetros con arquitectura transformer decoder-only. El adaptador se aplica en modo de clasificación (pipeline text-classification) y produce cabezas de salida calibradas para cada etiqueta clínica en lugar de tokens generativos. La model card menciona el uso de código del repositorio BM-OPL (https://github.com/ZeqiangWangAI/BM-OPL) y la etiqueta "system-one", que sugiere un modo de razonamiento rápido o directo en una sola pasada.

El entrenamiento se realizó sobre 48 etiquetas supervisadas anotadas en corpus de counseling y líneas de ayuda (se citan CBT-BENCH, Psy-Insight, DAIC-WOZ, CrisisTextLine, UMD Suicidality, CPsDD, care_bench, convcounsel y PE-Therapy Simulation). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es el esquema de tres tipos de salida (choice, noul y score) que permite consultar etiquetas personalizadas en inferencia y distinguir entre ausencia de evidencia y negación explícita.

## Capacidades

- Clasificación clínica multi-etiqueta con probabilidades calibradas en una sola pasada, sin generación de texto.
- Tres modalidades de salida: elección ternaria (Yes / No / Not enough info), probabilidad continua 0-100% y escala ordinal de severidad (por ejemplo 0-3 para riesgo suicida).
- 48 etiquetas supervisadas en áreas de estado del cliente, emociones finas (11 clases), distorsiones cognitivas CBT, riesgo suicida, tema de sesión, entorno familiar, calidad de la intervención del consejero y escalas de crisis.
- Consulta de etiquetas personalizadas mediante descripción en lenguaje natural (inglés o chino) en tiempo de inferencia.
- Soporte multilingüe en inglés, chino, coreano, japonés y español.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso; el modelo es de clasificación, no generativo.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Triaje automático en líneas de ayuda: el modelo recibe la transcripción de la conversación y devuelve probabilidades de riesgo suicida (escala 0-3) y de indicadores de riesgo, permitiendo priorizar sesiones para revisión humana sin generar texto.
- Monitorización de calidad de conversaciones de counseling: clasifica si el consejero hizo preguntas abiertas o cerradas, dio consejo o pasó por alto señales de seguridad, con probabilidades 0-100% útiles para auditoría y formación.
- Detección de distorsiones cognitivas en terapia CBT: etiqueta las 10 distorsiones del marco Beck sobre las intervenciones del cliente, sirviendo de apoyo a terapeutas en la anotación de sesiones.
- Investigación clínica y anotación asistida: el modelo puede pre-anotar corpus de conversaciones con las 48 etiquetas supervisadas, reduciendo el coste de anotación manual en estudios de salud mental.
- Sistemas de alerta temprana en plataformas de mensajería: integrado en un pipeline de moderación, marca conversaciones con probabilidad alta de crisis para escalado a servicios de emergencia.
- Análisis de emociones finas en atención al paciente: clasifica emociones como culpa, vergüenza, ansiedad o depresión en las intervenciones del cliente, útil en seguimiento terapéutico y estudios longitudinales.
- Clasificación de temas y dominios vitales: identifica el problema principal de la sesión (depresión, relaciones, autolesión, etc.) para enrutar casos a especialistas o recursos adecuados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18,5 GB en BF16 y ~9,5 GB en 8-bit, según la model card.
- GPU recomendadas: no se especifican modelos concretos; por la VRAM requerida, encajan GPUs de 24 GB o más en BF16 (por ejemplo RTX 4090, A10, L4) y GPUs de 16 GB en 8-bit.
- Cabe en consumer GPU: sí, en 8-bit cabe en GPUs de 16 GB como RTX 4080 o RTX 4090; en BF16 requiere 24 GB.
- Opciones de despliegue: no se mencionan explícitamente; al ser un adaptador PEFT sobre un transformer estándar, es compatible con frameworks de inferencia habituales, pero no hay confirmación en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base bigai/GS1-4B (4,7B, Apache-2.0) es la alternativa directa sin el adaptador clínico, pero no se conocen sus métricas ni las de otros clasificadores clínicos comparables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Especialidad |
|---|---|---|---|---|
| BM-OPL-GS1-4B | 4,7B (base) + adaptador | No disponible | Apache-2.0 | Clasificación clínica calibrada, 48 etiquetas |
| bigai/GS1-4B | 4,7B | No disponible | Apache-2.0 | Modelo base generativo |
| Otros clasificadores clínicos | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre corpus clínicos anotados, puede heredar sesgos de esos datasets.
- Riesgo de alucinación: bajo en el sentido generativo, ya que no produce texto libre, pero las probabilidades calibradas pueden estar mal calibradas en dominios o idiomas poco representados.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte multilingüe se declara para cinco idiomas, pero no hay evaluación por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base bigai/GS1-4B también es Apache-2.0; conviene verificar obligaciones de atribución.
- Caveat para producción: es un modelo de apoyo a la decisión, no un dispositivo médico; no debe usarse como único criterio en decisiones clínicas o de crisis sin supervisión humana.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-GS1-4B
- Modelo base: https://huggingface.co/bigai/GS1-4B
- Repositorio de código BM-OPL: https://github.com/ZeqiangWangAI/BM-OPL
