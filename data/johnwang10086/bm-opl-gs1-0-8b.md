# JohnWang10086/BM-OPL-GS1-0.8B

## Resumen

BM-OPL-GS1-0.8B es un adaptador PEFT (LoRA) sobre el modelo base bigai/GS1-0.8B, desarrollado por el usuario JohnWang10086. Su funcion no es generar texto, sino clasificar conversaciones de counseling y lineas de ayuda en salud mental, devolviendo probabilidades calibradas para etiquetas clinicas en una sola pasada. El modelo esta orientado a la investigacion en NLP clinico y a la evaluacion de riesgo (por ejemplo, suicidalidad o gravedad de sintomas) sin producir respuestas generativas.

El adaptador expone 48 etiquetas supervisadas agrupadas en areas como estado emocional del cliente, entorno familiar y riesgo de suicidio, con tres tipos de salida: eleccion ternaria (Yes/No/Not enough info), probabilidad continua 0-100% y escalas ordinales de gravedad. Ademas permite consultar etiquetas clinicas personalizadas mediante una descripcion en lenguaje natural en el momento de la inferencia.

Con 0,8B parametros y un repositorio de 0,1 GB, el modelo esta pensado para despliegues ligeros (unos 3,6 GB en BF16) y para tareas de cribado y anotacion asistida, no para diagnostico autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre bigai/GS1-0.8B (arquitectura del modelo base no disponible en la informacion proporcionada) |
| Parametros totales | 0,8B en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona ejecucion en BF16, ~3,6 GB) |
| Idiomas soportados | Ingles, chino, coreano, japones y espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT entrenado sobre bigai/GS1-0.8B, un modelo base de 0,8B parametros con licencia Apache-2.0. La model card no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, etc.) ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

El adaptador se ha entrenado de forma supervisada sobre 48 etiquetas clinicas procedentes de corpus anotados de counseling y lineas de ayuda (se citan CBT-BENCH, Psy-Insight, DAIC-WOZ, CrisisTextLine, UMD Suicidality y PE-Therapy Simulation, entre otros). La innovacion principal es el esquema de salida calibrada con tres tipos: eleccion ternaria con categoria "Not enough info" para evitar falsos negativos cuando un tema no aparece en el dialogo, probabilidad continua para comportamientos observables y escalas ordinales para gravedad clinica. El codigo de referencia esta en el repositorio GitHub de BM-OPL.

## Capacidades

- Clasificacion de conversaciones de salud mental con probabilidades calibradas, sin generacion de texto.
- Tres formatos de salida: eleccion ternaria (Yes/No/Not enough info), probabilidad 0-100% y escala ordinal de gravedad.
- 48 etiquetas supervisadas en areas como distorsiones cognitivas (CBT), emociones finas, mencion explicita de condiciones psicologicas, riesgo de suicidio, tema de sesion, trauma y ecologia familiar.
- Soporte de etiquetas personalizadas definidas en tiempo de inferencia mediante descripcion en ingles o chino.
- Capacidad multilingue declarada para ingles, chino, coreano, japones y espanol.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Triaje en lineas de ayuda: el modelo puede procesar el historial de una conversacion y devolver la probabilidad de riesgo de suicidio y su nivel de gravedad, lo que permite priorizar casos en una cola de atencion humana.
- Anotacion asistida de corpus clinicos: los 48 etiquetados supervisados permiten pre-etiquetar transcripciones de sesiones para acelerar la revision manual en proyectos de investigacion.
- Monitorizacion de calidad en servicios de counseling: la salida de probabilidad continua sirve para detectar si el consejero formula preguntas abiertas, da consejo o pasa por alto senales de seguridad.
- Investigacion en NLP clinico: el modelo facilita la reproducibilidad de estudios sobre distorsiones cognitivas, emociones finas o riesgo suicida al ofrecer un clasificador calibrado y ligero.
- Cribado preliminar en aplicaciones de salud digital: con 0,8B parametros y ~3,6 GB en BF16, puede ejecutarse en infraestructura modesta para senalar conversaciones que requieran derivacion profesional.
- Evaluacion de sistemas de simulacion de pacientes: las etiquetas de metadatos de trauma y tema de sesion permiten verificar la coherencia de clientes sinteticos en entornos de formacion.
- Auditoria de seguridad en plataformas de mensajeria: la clasificacion ternaria con categoria "Not enough info" reduce falsos negativos cuando el riesgo no se menciona explicitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,6 GB en BF16 segun la model card; en cuantizaciones menores el consumo seria inferior, aunque no se documentan.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer con 6-8 GB de VRAM o superiores.
- Cabe en GPU consumer: si, dado el tamano de 0,8B y ~3,6 GB en BF16.
- Opciones de despliegue: al ser un adaptador PEFT sobre bigai/GS1-0.8B, se carga con la libreria peft; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo se apoya en bigai/GS1-0.8B (0,8B, Apache-2.0) y se especializa en clasificacion clinica calibrada, una categoria distinta de los modelos generativos de proposito general.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BM-OPL-GS1-0.8B | 0,8B (base) + adaptador PEFT | No disponible | Clasificacion clinica calibrada | Apache-2.0 | Hugging Face |
| bigai/GS1-0.8B | 0,8B | No disponible | Modelo base | Apache-2.0 | Hugging Face |
| Alternativas de clasificacion clinica | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: aunque el modelo no genera texto, las probabilidades calibradas pueden ser erroneas si la conversacion contiene sarcasmo, ironia o referencias culturales fuera del dominio de entrenamiento.
- Sesgos conocidos: no se documentan sesgos especificos, pero los corpus clinicos anotados pueden reflejar sesgos demograficos y culturales de sus fuentes.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el soporte multilingue se declara para cinco idiomas, pero no se detalla el rendimiento por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base tambien es Apache-2.0; deben respetarse las condiciones de ambas licencias.
- Caveat para produccion: el modelo es una herramienta de cribado y anotacion, no un sistema de diagnostico clinico; cualquier uso en entornos reales de salud mental requiere supervision profesional y validacion local.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia publica de uso o validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-GS1-0.8B
- Modelo base: https://huggingface.co/bigai/GS1-0.8B
- Repositorio de codigo: https://github.com/ZeqiangWangAI/BM-OPL
