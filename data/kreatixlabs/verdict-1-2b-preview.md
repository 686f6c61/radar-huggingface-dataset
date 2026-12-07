# KreatixLabs/verdict-1-2b-preview

## Resumen

Verdict-1 (2B, preview) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por KreatixLabs, que convierte un modelo generativo pequeno en un motor de decision estructurada. Dado un texto de entrada y una pregunta tipada (predicado, eleccion multiple o escala etiquetada), devuelve un veredicto en JSON con probabilidades: una probabilidad binaria para predicados, una opcion con distribucion de probabilidades para elecciones, o una puntuacion con niveles para escalas. El modelo resuelve el problema de obtener decisiones calibradas y parseables a partir de texto libre sin depender de APIs de terceros.

El adaptador se entrena por destilacion de dos modelos de decision alojados (`gemini-decision-1` y `jev-latest`) sobre 14.326 ejemplos sinteticos en ingles que cubren 180 dominios (soporte, incidencias, moderacion, finanzas, operaciones, juegos, deporte y decisiones cotidianas). Es un modelo exclusivamente de texto, con licencia Apache 2.0 y pesos en formato safetensors empaquetados como adaptador PEFT.

Su relevancia actual radica en ofrecer una alternativa local, ligera y de bajo coste para tareas de enrutamiento y clasificacion con salida estructurada, donde un modelo de 2B puede ejecutarse en hardware modesto. Al ser una preview, la calidad esta acotada por el tamano y la naturaleza sintetica del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-2B) con adaptador LoRA (r=16, alpha=32, todas las capas lineales) |
| Parametros totales | 2B en el modelo base; el adaptador LoRA se fusiona con `merge_and_unload()` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite las cuantizaciones del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. El adaptador usa rango r=16, alpha=32 y se aplica a todas las capas lineales; la perdida se calcula unicamente sobre el JSON de respuesta, no sobre el prompt. La inferencia se realiza fusionando el adaptador con el modelo base mediante `merge_and_unload()`, de modo que en produccion se ejecuta un unico modelo denso de 2B.

El entrenamiento se hizo en dos rondas. La primera uso 7.581 ejemplos durante 3 epocas en bf16 sobre una NVIDIA A100 de 80 GB (unos 18 minutos). La segunda ronda, que es este adaptador, continuo desde la primera sobre los 14.326 ejemplos completos, 3 epocas, tasa de aprendizaje 1e-4, precision mixta fp16, en dos NVIDIA T4 en Kaggle (124 minutos), con una perdida media de entrenamiento de 0,077. Los datos son inputs sinteticos escritos por un LLM y veredictos generados por los profesores: 13.487 ejemplos de `jev-latest` y 839 de `gemini-decision-1`. El split se hizo por input, de forma que ningun input de evaluacion aparece en entrenamiento. No se menciona RLHF ni DPO; el metodo es destilacion supervisada.

## Capacidades

- Decision binaria (predicado): devuelve `{"probability": 0..1}` para preguntas de si/no.
- Eleccion multiple tipada: devuelve la opcion elegida, la distribucion de probabilidades por opcion y un valor de confianza.
- Puntuacion en escala etiquetada: devuelve una puntuacion continua, probabilidades por nivel y confianza.
- Salida estructurada en JSON, pensada para parseo directo con `json.JSONDecoder().raw_decode`.
- Clasificacion y enrutamiento por dominio (soporte, incidencias, moderacion, finanzas, operaciones, juegos, deporte).
- Generacion de texto conversacional (pipeline `text-generation`), aunque orientada a la respuesta JSON.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles; el modelo es solo texto y no admite imagen, video ni audio.
- Modo de decodificacion recomendado: greedy (`do_sample=False`) con `max_new_tokens=200`.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket y una pregunta de eleccion con equipos (billing, tech, sales), el modelo devuelve el equipo asignado con probabilidades por opcion. Es adecuado porque la salida es JSON parseable y el coste de inferencia de un 2B es bajo.
- Clasificacion binaria de incidencias: preguntas de tipo predicado como "is_billing" o "is_incident" devuelven una probabilidad directamente utilizable como umbral en un pipeline de triaje.
- Priorizacion por urgencia: con una escala etiquetada (Low, Medium, High) el modelo asigna una puntuacion y una distribucion por nivel, lo que permite ordenar colas de trabajo con un criterio numerico.
- Moderacion de contenido: predicados de si/no sobre textos de usuario para detectar categorias prohibidas, con la probabilidad como senal para revision humana.
- Decisiones operativas y de negocio: preguntas de eleccion sobre acciones a tomar (aprobar, escalar, rechazar) en dominios de operaciones y finanzas cubiertos por el entrenamiento.
- Automatizacion de flujos con salida estructurada: integracion en pipelines donde se necesita un veredicto JSON sin llamar a APIs externas, por ejemplo en entornos con requisitos de privacidad o sin conectividad.
- Evaluacion de decisiones cotidianas o de juego: el conjunto de dominios incluye juegos, deporte y decisiones del dia a dia, por lo que puede usarse en asistentes que necesitan una eleccion razonada con confianza.

## Benchmarks y rendimiento

Los resultados miden la concordancia con los modelos profesores sobre 1.519 ejemplos retenidos, no la precision frente a etiquetas humanas. Entre parentesis, el adaptador anterior (7.581 ejemplos de entrenamiento) evaluado sobre los mismos ejemplos.

| Metrica | Todos | 80 dominios nuevos | 100 dominios anteriores |
|---|---|---|---|
| Ejemplos retenidos | 1.519 | 677 | 842 |
| Respuestas validas | 99,6% (99,9%) | 99,7% (100,0%) | 99,5% (99,8%) |
| Si/no del mismo lado que el profesor | 93,0% (92,4%) | 92,7% (90,6%) | 93,2% (93,8%) |
| Error absoluto medio de probabilidad si/no | 0,064 (0,076) | 0,065 (0,095) | 0,063 (0,060) |
| Eleccion coincide con el profesor | 80,6% (76,2%) | 70,5% (63,6%) | 88,1% (85,6%) |
| Puntuacion al mismo nivel que el profesor | 82,1% (81,0%) | 82,3% (78,5%) | 81,9% (82,9%) |
| Error absoluto medio de puntuacion | 0,177 (0,195) | 0,184 (0,241) | 0,172 (0,161) |
| Baseline si/no (siempre la respuesta mayoritaria) | 62,5% | 66,5% | 59,3% |

Desglose por profesor: `jev-latest` con 1.439 ejemplos (si/no 93,0%, eleccion 78,1%, nivel de puntuacion 82,2%); `gemini-decision-1` con 80 ejemplos (si/no 90,3%, eleccion 96,4%, nivel de puntuacion 81,0%). Las 6 respuestas invalidas comenzaron con un JSON correcto y siguieron generando texto; el codigo de uso lee el primer objeto JSON, lo que resuelve el caso. Los informes completos estan en `eval_report.json` y `eval_report_previous_adapter.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en bf16 requiere aproximadamente 4-5 GB; con cuantizacion de 8 bits, unos 2,5-3 GB; en 4 bits, aproximadamente 1,5-2 GB. Estas cifras son estimaciones por tamano, no datos publicados en la informacion disponible.
- GPU recomendadas: A100 80 GB (usada en la ronda 1 de entrenamiento), T4 (usadas en la ronda 2); para inferencia, cualquier GPU con al menos 4-6 GB de VRAM en bf16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, siempre que se disponga de memoria suficiente para el modelo base en bf16 o cuantizado.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` y `merge_and_unload`); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas en la informacion proporcionada, aunque al fusionarse en un modelo denso de 2B podrian ser viables.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion recomendada es greedy con `max_new_tokens=200`.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos alternativos de decision estructurada. Como referencia, el propio adaptador anterior del mismo repositorio (7.581 ejemplos) sirve de linea base interna: el adaptador actual mejora en concordancia de eleccion (80,6% frente a 76,2%), error de probabilidad si/no (0,064 frente a 0,076) y error de puntuacion (0,177 frente a 0,195). Para el resto de alternativas (clasificadores dedicados, modelos generativos con salida JSON), no hay datos disponibles.

## Limitaciones y advertencias

- Calidad de preview: conjunto de entrenamiento pequeno, sintetico y en ingles; se esperan resultados mas debiles en entradas largas, otros idiomas y dominios alejados del entrenamiento.
- Fuera de los dominios de entrenamiento puede dar respuestas erroneas con alta confianza.
- Las probabilidades se aprenden de los profesores y no estan calibradas frente a resultados reales.
- No apto para decisiones de alto riesgo (medico, legal, credito, contratacion) sin revision humana.
- Solo texto: no admite imagen, video ni audio.
- Solo ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Las metricas miden concordancia con los profesores, no precision frente a etiquetas humanas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Las 6 respuestas invalidas detectadas requieren que el codigo de integracion lea el primer objeto JSON de la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KreatixLabs/verdict-1-2b-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
