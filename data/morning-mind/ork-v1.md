# morning-mind/ork-v1

## Resumen

ORK v1 es un modelo de clasificación de texto desarrollado por morning-mind que actúa como enrutador de decisiones: lee un mensaje y determina qué experto debería responderlo (Ethics, Medical, Finance, Insurance o General). Además, permite formular preguntas propias de opción múltiple, sí/no o puntuación sobre un texto, devolviendo siempre probabilidades por opción en lugar de generar texto libre.

Se construye sobre el encoder multilingüe mmBERT-base de JHU CLSP, al que se añade una cabeza de decisión de 9,5 millones de parámetros entrenada desde cero. El conjunto total ronda los 317 millones de pesos, con los embeddings de palabra congelados durante el ajuste fino. El entrenamiento se realizó en 3.000 pasos con 16 preguntas por paso sobre una Apple M2 Pro.

Su relevancia radica en cubrir un nicho poco habitual: enrutamiento multilingüe para inglés, hinglish y 12 idiomas indios, con capacidad de definir expertos personalizados mediante descripciones en lenguaje natural sin reentrenar. No obstante, el propio autor advierte de limitaciones importantes en idiomas como assamés y bengalí, y de que los mensajes de entrenamiento son sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder mmBERT-base con cabeza de decisión personalizada |
| Parametros totales | Aproximadamente 317 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés, hindi, bengalí, maratí, telugu, tamil, guyaratí, canarés, malabar, panyabí, odia, assamés, urdu y hinglish |
| Licencia | No disponible en la ficha de Hugging Face; el modelo base mmBERT-base es MIT |
| Formato de pesos | Pesos PyTorch con código propio (`model.py`) |

## Arquitectura y entrenamiento

El modelo emplea un encoder mmBERT-base preentrenado que procesa en una sola pasada el mensaje, la pregunta y todas las opciones. Sobre esa representación se aplica una cabeza de decisión de 9,5 millones de parámetros, entrenada desde cero, que puntúa cada opción y devuelve una distribución de probabilidad. El ajuste fino del encoder se hizo con los embeddings de palabra congelados.

El entrenamiento consistió en 3.000 pasos con 16 preguntas por paso, ejecutado en una Apple M2 Pro. Los datos proceden de varias fuentes: mensajes sintéticos de enrutamiento en inglés y hinglish del dataset `morning-mind/ork-routing`, mensajes en idiomas indios, MASSIVE (hindi, bengalí, tamil, telugu, malabar, canarés y urdu, CC BY 4.0), CLINC150 (CC BY 3.0), Banking77 (MIT), Dolly 15k y BoolQ (CC BY-SA 3.0), HelpSteer2 (CC BY 4.0) y MultiNLI (licencia mixta). La arquitectura es personalizada, por lo que `AutoModel` y el widget de inferencia alojado no pueden cargarla; es necesario descargar el repositorio y usar la clase `Decider` incluida.

## Capacidades

- Enrutamiento de mensajes hacia un experto entre Ethics, Medical, Finance, Insurance y General (siempre presente como opción por defecto).
- Definición de expertos personalizados mediante descripciones en lenguaje natural, sin reentrenamiento.
- Preguntas de opción múltiple, sí/no y puntuación por niveles sobre un texto, con salida de probabilidades por opción.
- Procesamiento multilingüe en inglés, hinglish y 12 idiomas indios.
- No genera texto libre: únicamente devuelve probabilidades y etiquetas seleccionadas.
- No dispone de tool calling, modo de razonamiento extendido ni capacidades de visión o audio.

## Casos de uso

- Enrutamiento en atención al cliente: el modelo clasifica cada mensaje entrante en el área adecuada (por ejemplo, Insurance frente a Medical) con una probabilidad asociada, lo que permite dirigir la conversación al equipo o al modelo especializado correspondiente.
- Triaje previo en sistemas de salud digital: ante consultas en hindi, hinglish u otros idiomas indios, se identifica si el mensaje es de índole médica para activar el flujo adecuado, siempre con supervisión humana en casos urgentes.
- Moderación de contenido en plataformas multilingües: se pueden definir expertos personalizados como "contenido sensible" y "contenido general" mediante descripciones, y usar el modelo como primera capa de filtrado.
- Análisis de tickets de soporte: se combinan preguntas de tipo choice, yesno y score para extraer intención, urgencia y nivel de enfado en una sola llamada, lo que simplifica pipelines de análisis de quejas.
- Clasificación de consultas financieras o de seguros: el modelo distingue entre consultas de Finance e Insurance con probabilidades calibradas, útil para enrutar a agentes especializados o a documentación relevante.
- Investigación sociolingüística o de evaluación multilingüe: al soportar 12 idiomas indios y hinglish, sirve como herramienta de anotación asistida para estudiar la distribución de temas en corpus multilingües.
- Prototipado de asistentes con múltiples expertos: la posibilidad de definir expertos por descripción permite experimentar con nuevas taxonomías sin reentrenar, lo que acelera la validación de ideas antes de invertir en un modelo dedicado.

## Benchmarks y rendimiento

Los resultados publicados por el autor se obtuvieron con preguntas de test no vistas durante el entrenamiento. Las pruebas de decisión general usan menos opciones que los benchmarks originales, por lo que no son comparables con cifras publicadas.

| Prueba | Acierto | Línea base (siempre General) |
|---|---|---|
| Preguntas del router (mayoría General) | 167 / 180 (92,8 %) | 78,3 % |
| Preguntas de experto | 56 / 66 (84,8 %) | 27,3 % |
| Idiomas indios | 102 / 154 (66,2 %) | 27,3 % |

Desglose por tema en preguntas de experto: Ethics 11/12, Finance 11/12, Medical 10/12, Insurance 8/12, General 16/18.

Desglose por idioma (11 preguntas por idioma): inglés 10/11, hindi 9/11, hinglish 9/11, maratí 8/11, tamil 8/11, telugu 8/11, urdu 8/11, canarés 7/11, malabar 7/11, odia 7/11, guyaratí 6/11, panyabí 6/11, bengalí 5/11, assamés 4/11.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,3 GB en disco; con pesos en fp32 el modelo ronda los 1,3 GB de memoria, y en fp16 aproximadamente 650 MB. No se han publicado cifras oficiales de VRAM.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 2 GB de VRAM debería poder cargarlo en fp16.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la arquitectura es personalizada (`model.py`), por lo que no es compatible con `AutoModel`, vLLM, TGI ni llama.cpp de forma directa. El autor proporciona la clase `Decider` y un `playground.py` para pruebas en navegador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ORK v1 | ~317 M | No disponible | Inglés, hinglish y 12 idiomas indios | No disponible (base MIT) | Enrutador de decisiones con expertos personalizables |
| mmBERT-base | No disponible en la ficha | No disponible | Multilingüe | MIT | Modelo base sobre el que se construye ORK v1 |
| Clasificadores de intención tipo CLINC150/Banking77 | Variable | No disponible | Principalmente inglés | Según modelo | Enfoque clásico de clasificación de intenciones; sin enrutamiento multilingüe |

No se dispone de comparativas publicadas con modelos equivalentes de enrutamiento multilingüe en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede mostrarse seguro y equivocarse: con un umbral de confianza de 0,70 solo se detectaron 14 de las 52 respuestas incorrectas en la prueba de idiomas indios. No conviene confiar únicamente en la confianza.
- Algunos idiomas son débiles, especialmente assamés y bengalí.
- Las frases en idiomas indios fueron generadas por máquina y no han sido revisadas por hablantes nativos.
- Los mensajes de enrutamiento usados en entrenamiento son sintéticos; los mensajes reales probablemente sean más difíciles.
- Las preguntas de experto y de idioma fueron escritas por el mismo autor que el material de entrenamiento, lo que favorece al modelo.
- El modelo elige un único experto aunque el mensaje requiera dos.
- Solo enruta mensajes: no ofrece consejo médico, financiero, de seguros ni ético, y no debe decidir por sí solo en casos urgentes o de alto riesgo.
- La licencia del modelo no está indicada en la ficha de Hugging Face; conviene verificarla antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/morning-mind/ork-v1
- Dataset de enrutamiento: https://huggingface.co/datasets/morning-mind/ork-routing
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
