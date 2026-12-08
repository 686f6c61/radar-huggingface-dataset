# JohnWang10086/BM-OPL-GS1-0.8B

## Resumen

BM-OPL-GS1-0.8B es un adaptador PEFT (LoRA) sobre el modelo base bigai/GS1-0.8B, desarrollado por JohnWang10086. No es un modelo generativo: es un clasificador de texto especializado en conversaciones de salud mental y líneas de ayuda (helplines), que devuelve probabilidades calibradas para etiquetas clínicas en una sola pasada, sin generar texto libre. El modelo base GS1-0.8B tiene 0,8 mil millones de parámetros y licencia Apache-2.0.

El modelo aborda un problema concreto: la anotación y triaje automático de diálogos clínicos donde se necesita distinguir entre "no hay evidencia" y "hay evidencia negativa". Para ello emplea tres tipos de salida: etiquetas de elección (Yes / No / Not enough info), probabilidades continuas (0%-100%) y escalas de severidad ordenadas. Soporta etiquetas clínicas personalizadas descritas en lenguaje natural en tiempo de inferencia.

Es relevante para investigación en NLP clínico y para sistemas de apoyo a la decisión en entornos de crisis, donde la calibración de probabilidades y la detección explícita de información insuficiente son más importantes que la fluidez generativa. El adaptador ocupa aproximadamente 0,1 GB y el modelo completo en BF16 requiere unos 3,6 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base GS1-0.8B) con adaptador PEFT/LoRA para clasificación |
| Parametros totales | 0,8 mil millones (modelo base); tamano del adaptador no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | Ingles, chino, coreano, japones, espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (probablemente LoRA) montado sobre bigai/GS1-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. La cabeza de clasificación se entrena para producir directamente distribuciones de probabilidad sobre etiquetas clínicas, en lugar de generar texto. El modelo base GS1 emplea una arquitectura de "system-one" (razonamiento rápido, sin cadena de pensamiento explícita), según las etiquetas de la model card.

El entrenamiento se realizó sobre 48 etiquetas supervisadas extraídas de corpus anotados de consejería y líneas de ayuda: CBT-BENCH (distorsiones cognitivas), Psy-Insight (emociones finas), DAIC-WOZ (mención de condiciones psicológicas), CrisisTextLine (motivo principal), el marco de cuatro familias de indicadores de suicidio de UMD, y taxonomías de temas y dominios vitales de care_bench, convcounsel y CPsDD, entre otros. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO; al tratarse de clasificación supervisada, es probable que el entrenamiento fuera supervisado con pérdida de entropía cruzada sobre las etiquetas. La innovación principal es el esquema de tres tipos de salida que separa "información insuficiente" de "negativo", y la capacidad de definir etiquetas personalizadas en inferencia.

## Capacidades

- Clasificación de conversaciones clínicas de salud mental con probabilidades calibradas en una sola pasada.
- Tres modos de salida: elección ternaria (Yes / No / Not enough info), probabilidad continua (0%-100%) y escala de severidad ordenada (por ejemplo 0-3 o 0-4).
- 48 etiquetas clínicas supervisadas que cubren estados emocionales, distorsiones cognitivas, riesgo de suicidio, temas vitales, ecología familiar y comportamiento del consejero.
- Soporte de etiquetas personalizadas definidas en lenguaje natural (inglés o chino) en tiempo de inferencia.
- Detección explícita de información insuficiente para evitar falsos negativos en temas no mencionados.
- Capacidades multilingües en inglés, chino, coreano, japonés y español (según la model card; el grado de rendimiento por idioma no se especifica).
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso.

## Casos de uso

- Triaje automático en líneas de ayuda: el modelo lee una conversación multi-turno y devuelve la probabilidad de riesgo de suicidio y su severidad (0-3), permitiendo priorizar casos urgentes sin esperar revisión humana.
- Anotación asistida de corpus clínicos: investigadores pueden pre-etiquetar conversaciones con las 48 etiquetas supervisadas y revisar solo los casos de baja confianza, reduciendo el coste de anotación manual.
- Auditoría de calidad de consejeros: la etiqueta de probabilidad de "pregunta abierta vs cerrada" y la de "señal de seguridad omitida" permiten evaluar el estilo de intervención de un consejero a escala.
- Detección de distorsiones cognitivas para terapia CBT: el modelo identifica los 10 tipos de distorsión de Beck sobre las intervenciones del cliente, útil para sistemas de apoyo a terapeutas.
- Monitorización de emociones finas en sesiones: la clasificación de 11 emociones (incluyendo culpa y vergüenza) permite construir líneas temporales emocionales por sesión.
- Investigación en calibración de modelos clínicos: al devolver probabilidades explícitas y una clase "Not enough info", sirve como banco de pruebas para estudiar calibración y abstención en NLP clínico.
- Filtrado previo en pipelines de moderación de contenido: la detección de indicadores de riesgo en texto de foros o redes puede usarse como primera etapa antes de revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,6 GB en BF16 para el modelo completo (adaptador incluido).
- Cabe en GPUs de consumo: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) y cualquier GPU con al menos 4-6 GB de VRAM libre.
- GPU recomendadas para producción: A100, H100 o L4 para despliegues de alto throughput; para uso individual, cualquier GPU consumer moderna es suficiente.
- Opciones de despliegue: la librería es PEFT, por lo que se carga con transformers + peft; también puede convertirse a GGUF para llama.cpp u Ollama, aunque no se documenta oficialmente. vLLM y TGI no soportan directamente adaptadores de clasificación PEFT sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 0,8B y una sola pasada, se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BM-OPL-GS1-0.8B | 0,8B (base) + adaptador | No disponible | Clasificación clínica multi-etiqueta | Apache-2.0 | Hugging Face |
| bigai/GS1-0.8B | 0,8B | No disponible | Generación / razonamiento general | Apache-2.0 | Hugging Face |
| Modelos de clasificación clínica tipo MentalBERT | ~110M | 512 tokens | Clasificación de texto clínico | Apache-2.0 / MIT | Hugging Face |

La comparación con MentalBERT es aproximada: BM-OPL-GS1-0.8B ofrece un esquema de etiquetas mucho más amplio (48 etiquetas y etiquetas personalizadas) y salidas calibradas con clase de abstención, mientras que los clasificadores BERT clínicos suelen limitarse a una o pocas etiquetas y contexto corto. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un dispositivo médico ni sustituye el juicio clínico; cualquier uso en entornos reales de crisis requiere supervisión humana.
- Riesgo de alucinación en el sentido de falsas probabilidades: el modelo puede asignar alta confianza a etiquetas en conversaciones ambiguas; la calibración no está validada externamente en la información disponible.
- Sesgos potenciales derivados de los corpus de entrenamiento (predominantemente en inglés y chino); el rendimiento en español, coreano y japonés no está documentado.
- Longitud de contexto no especificada: conversaciones largas pueden truncarse o degradar la clasificación.
- El adaptador depende del modelo base bigai/GS1-0.8B; cambios o retirada del modelo base afectan a la reproducibilidad.
- Aunque la licencia es Apache-2.0, el uso comercial en salud mental puede estar sujeto a regulación adicional (por ejemplo, clasificación como producto sanitario en la UE).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- No se documentan métricas de evaluación, curvas de calibración ni conjuntos de test, lo que impide verificar la calidad de las probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-GS1-0.8B
- Modelo base: https://huggingface.co/bigai/GS1-0.8B
- Repositorio de código BM-OPL: https://github.com/ZeqiangWangAI/BM-OPL
