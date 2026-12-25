# mohsinakh/laya-multilingual-routing

## Resumen

Laya Multilingual Routing es un ajuste fino (fine-tuning) del modelo base `convaiinnovations/laya-multilingual`, desarrollado por el usuario mohsinakh. Está diseñado para una tarea concreta: clasificar mensajes de chat y decidir qué acción de un bot pequeño debe ejecutarse, o si conviene derivar la petición a un LLM. El objetivo es minimizar las llamadas al modelo grande en aplicaciones de escritorio que construyen bots ligeros.

El modelo cuenta con 321.908.998 parámetros y está orientado a clasificación de texto (pipeline `text-classification`), con soporte para 12 idiomas: inglés, hindi, alemán, francés, español, portugués, ruso, árabe, urdu, bengalí, tamil e indonesio. Se entrenó con datos de conjuntos públicos como MASSIVE, CLINC150, Hinglish-TOP y Banking77, además de filas sintéticas generadas por modelos de lenguaje.

Su relevancia radica en que permite enrutar intenciones en aplicaciones multilingües con latencias bajas (unos 11 ms por mensaje con el clasificador solo en un Mac con M1 y 8 GB), reduciendo la dependencia de un LLM en cada interacción. La licencia Apache-2.0 facilita su uso comercial y su integración en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT, según etiquetas del modelo) |
| Parámetros totales | 321.908.998 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors en media precisión) |
| Idiomas soportados | en, hi, de, fr, es, pt, ru, ar, ur, bn, ta, id |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya-multilingual`, un encoder multilingüe de tipo mmBERT con 22 capas de encoder. El ajuste fino se realizó mediante LoRA de rango 16 aplicado a las 22 capas del encoder y a la cabeza de clasificación, en tres ejecuciones de 2.050 pasos en total. Los pesos finales son la media de las dos últimas ejecuciones, fusionados y guardados en media precisión.

El entrenamiento combinó dos enfoques: aprender un clasificador pequeño a partir de ejemplos de un bot (entre 10 y 50 mensajes por acción) y responder directamente preguntas de tipo `choice` con dos o tres ejemplos por opción. Se utilizaron 77.501 mensajes reales de los cuatro conjuntos públicos (77.463 tras eliminar diez frases cotidianas presentes en los tests) y 5.298 filas sintéticas generadas por Claude, gpt-oss y Qwen para 59 bots y seis tipos adicionales de decisiones. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Clasificación de intenciones y enrutamiento de mensajes de chat hacia acciones concretas de un bot.
- Decisión sobre si un mensaje debe ser respondido por un LLM o por una acción predefinida.
- Soporte multilingüe en 12 idiomas, con especial énfasis en inglés e Hinglish.
- Modo de pregunta tipo `choice` con opciones y criterios definidos por el usuario.
- Capacidad de integrarse en aplicaciones de escritorio mediante el paquete `laya`.
- Funcionamiento con ejemplos por acción (few-shot) para adaptarse a bots nuevos.
- No se documentan capacidades de generación de texto, tool calling, agentes autónomos, visión ni audio.

## Casos de uso

- Enrutamiento de mensajes en bots de correo: el modelo decide si el usuario quiere ver correo nuevo, borrar un correo o recibir una respuesta conversacional, permitiendo que el bot ejecute la acción sin invocar a un LLM.
- Atención al cliente multilingüe: clasificar consultas entrantes en español, hindi, árabe o indonesio para dirigirlas al flujo adecuado (reembolso, información, queja) con latencias de milisegundos.
- Asistentes de escritorio con recursos limitados: en un Mac con M1 y 8 GB, el clasificador resuelve decisiones en 11 ms, lo que permite mantener la interactividad sin depender de la nube.
- Filtrado previo antes de un LLM: reducir el número de llamadas a modelos grandes derivando solo los mensajes que realmente requieren generación de texto, con una tasa de acierto del 80 % en mensajes reales según las pruebas del autor.
- Clasificación de intenciones en banca: usando datos de Banking77, el modelo puede etiquetar consultas bancarias en varios idiomas para desviarlas al departamento correspondiente.
- Enrutamiento en aplicaciones de voz o chat con Hinglish: al haberse entrenado con Hinglish-TOP, puede gestionar mensajes mezclados hindi-inglés habituales en mercados como la India.
- Detección de small talk: identificar saludos y conversación trivial para responder con plantillas y reservar el LLM para consultas complejas.

## Benchmarks y rendimiento

El autor publica resultados propios en bots no vistos durante el entrenamiento, medidos el 25 de diciembre de 2026:

| Configuración | Seis bots, 1.347 mensajes reales | Ocho bots, 448 mensajes generados por LLM | Tres bots antiguos, 177 mensajes |
|---|---|---|---|
| Pesos originales | 71,4 % | 65,4 % | 89,3 % |
| + segundo conjunto de ejemplos (app) | 75,6 % | 71,7 % | 91,5 % |
| + estos pesos | 78,0 % | 82,1 % | 91,5 % |
| + respuesta de Laya y fórmula de certeza | 80,0 % | 83,7 % | 91,5 % |

Sin la app, usando el paquete `laya` directamente y sin mensajes de ejemplo:

| Configuración | Seis bots, mensajes reales | Ocho bots, mensajes generados por LLM |
|---|---|---|
| Original | 61,2 % | 43,8 % |
| Ajustado | 75,9 % | 71,4 % |

Decisiones tomadas sin LLM y porcentaje de acierto:

| Configuración | Mensajes reales | Mensajes generados por LLM | Bots antiguos |
|---|---|---|---|
| Pesos originales | 43,1 %, 91,0 % acierto | 58,0 %, 78,5 % acierto | 72,9 %, 96,9 % acierto |
| Todo combinado | 54,0 %, 93,7 % acierto | 50,7 %, 97,4 % acierto | 63,3 %, 100 % acierto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 321,9 millones de parámetros en media precisión, el peso del modelo ronda los 0,64 GB, por lo que la inferencia cabe en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: no se especifican; el autor lo ejecutó en un Mac con M1 y 8 GB de memoria unificada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.), aunque no se han publicado pruebas específicas.
- Opciones de despliegue: paquete `laya`, transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11 ms por mensaje con el clasificador solo en un Mac con M1 y 8 GB; aproximadamente 0,3 segundos cuando se combina con la respuesta propia de Laya.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de enrutamiento multilingüe en la información proporcionada. El único punto de comparación documentado es el modelo base `convaiinnovations/laya-multilingual`, frente al cual este ajuste fino mejora entre 2,4 y 10,4 puntos porcentuales según el conjunto de pruebas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mohsinakh/laya-multilingual-routing | 321,9 M | No disponible | Apache-2.0 | Hugging Face |
| convaiinnovations/laya-multilingual | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los tests con mensajes reales provienen de los mismos conjuntos públicos que el entrenamiento, por lo que la mejora esperada con mensajes propios del usuario será menor.
- El entrenamiento se centró en preguntas de tipo `choice`; las de tipo `score` y `noul` (verdadero o falso) no se midieron y su rendimiento puede diferir del modelo original.
- Las pruebas se realizaron mayoritariamente en inglés e Hinglish; los otros diez idiomas se entrenaron pero no se evaluaron individualmente, y los idiomas fuera de la lista no se consideraron.
- El modelo puede mostrarse seguro y equivocarse; se recomienda pedir confirmación al usuario antes de ejecutar acciones que modifiquen o eliminen datos.
- Diez frases cotidianas presentes en los tests también aparecían en los conjuntos públicos; no se contabilizan en los resultados de la app.
- El archivo `decide.json` solo es útil para la aplicación del autor; el paquete `laya` no lo lee.
- Para usar el modelo desde una carpeta local es necesario descargar el repositorio completo, no solo `model.safetensors`.
- No es un lanzamiento oficial de Laya.

## Enlaces

- Hugging Face: https://huggingface.co/mohsinakh/laya-multilingual-routing
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio de código: https://github.com/mohsinakh/laya-multilingual-routing
- MASSIVE 1.1: https://github.com/alexa/massive
- SLURP: https://github.com/pswietojanski/slurp
- CLINC150: https://github.com/clinc/oos-eval
- Hinglish-TOP: no disponible (el enlace aparece truncado en la model card)
