# finanfa-tech/finanfa-benin-base-finance

## Resumen

Benin-Finance es un ajuste fino de Qwen3.5-4B desarrollado por Finanfa Tech, una empresa beninesa, orientado a la contabilidad, la fiscalidad y las finanzas de Benín. El modelo tiene 4.659.865.088 parámetros (4,66 mil millones) y se ha obtenido mediante un ajuste LoRA fusionado en los pesos, por lo que el repositorio contiene el modelo completo y es utilizable directamente con `transformers`. La licencia es Apache 2.0 y el único idioma declarado es el francés.

La característica definitoria del modelo es que está diseñado como un "lector", no como una memoria: se ha entrenado para responder únicamente a partir de extractos de textos legales que se le proporcionan (Código General de Impuestos, leyes de finanzas, doctrina de la DGI, actos uniformes OHADA), citando el acto y el artículo, y para abstenerse cuando los extractos no contienen la respuesta. Sin recuperación aumentada (RAG), el modelo no conoce de forma fiable tipos impositivos, umbrales ni números de artículo.

Es relevante ahora porque aplica explícitamente la ley de finanzas 2026 de Benín (ley n.º 2025-22 de 8 de diciembre de 2025) cuando sus artículos modifican el CGI, y porque incorpora comportamientos de corrección de premisas falsas y de rechazo de preguntas sobre fiscalidad de otros países. Se trata, sin embargo, de un prototipo no validado por juristas ni expertos fiscales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B), ajuste LoRA fusionado |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 9,5 GB) |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4,66 mil millones de parámetros, y se ha ajustado con LoRA sobre un corpus no detallado en la información disponible. El adaptador LoRA se ha fusionado en los pesos, de modo que el repositorio distribuye el modelo completo en safetensors y no requiere cargar adaptadores por separado. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no es arquitectónica sino de comportamiento: el modelo se ha entrenado con un mensaje de sistema concreto (incluido en el repositorio como `SYSTEME_RAG.txt`), con un bloque de reflexión vacío (etiquetas think desactivadas mediante `enable_thinking=False`) y con un formato de entrada que separa extractos numerados y pregunta. Se recomienda generación determinista (`do_sample=False`). El entrenamiento incluye ejemplos de abstención, corrección de premisas falsas y rechazo de consultas fuera de ámbito.

## Capacidades

- Respuesta a preguntas fiscales y contables beninesas a partir de extractos proporcionados, con cita del acto y del artículo.
- Aplicación de la ley de finanzas 2026 (ley n.º 2025-22) cuando modifica el CGI, señalando el cambio (por ejemplo, el suelo del impuesto mínimo sobre beneficios de negocios, art. 64 §3 a) del CGI, que pasa de 500.000 a 250.000 FCFA por el artículo 14 de la ley de finanzas 2026).
- Abstención explícita cuando los extractos no contienen la respuesta, en lugar de inventar tipos, umbrales o artículos.
- Corrección de premisas falsas (por ejemplo, aclarar que el IVA es del 18 %, art. 241 del CGI, frente a una premisa errónea del 16 %).
- Rechazo de preguntas sobre fiscalidad de otros países y presentación de su propio ámbito (nombre, creador, alcance).
- Detección de números de artículo inexistentes (el CGI consolidado de 2025 llega hasta el artículo 659).
- Soporte de conversación multi-turno mediante plantilla de chat de transformers.
- No se declaran capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente fiscal con RAG sobre el CGI: se indexa el Código General de Impuestos actualizado, las leyes de finanzas y la doctrina de la DGI en un motor híbrido (búsqueda densa con `bge-m3` + BM25 + búsqueda exacta de "article N"); el modelo responde citando el artículo recuperado. En las pruebas del autor, el motor encontraba el artículo útil entre los 5 primeros resultados aproximadamente el 93 % de las veces.
- Consulta de contabilidad OHADA: se proporcionan como extractos los actos uniformes OHADA relevantes y el modelo responde sobre tratamiento contable citando el acto y el artículo correspondiente.
- Verificación de premisas en atención al contribuyente: el modelo corrige afirmaciones erróneas sobre tipos y umbrales (por ejemplo, IVA del 18 % frente al 16 %) siempre que se le entregue el extracto del artículo aplicable.
- Actualización normativa con búsqueda web: para tipos, umbrales, plazos de declaración y calendarios fiscales que cambian, se recupera la fuente oficial reciente (DGI, Journal officiel, Secrétariat général du gouvernement) y se pasa como extracto al modelo, que cita y señala lo que debe reconfirmarse.
- Formación interna de asesores: se usa como componente de un sistema de preguntas y respuestas que exige citar la norma y abstenerse cuando no hay respaldo documental, lo que permite revisar la trazabilidad de cada respuesta.
- Filtrado de consultas fuera de ámbito: el modelo rechaza preguntas sobre fiscalidad de otros países y se presenta con su alcance, útil como primera capa en un chatbot especializado en Benín.
- Detección de referencias inválidas: al comprobar si un número de artículo existe (el CGI consolidado de 2025 termina en el artículo 659), sirve para validar citas generadas por otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es que un motor de búsqueda híbrido (denso `bge-m3` + BM25 + búsqueda exacta de artículo) recuperaba el artículo útil entre los 5 primeros resultados aproximadamente el 93 % de las veces en sus pruebas, y que cuando la búsqueda falla el modelo se abstiene.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4,66 mil millones de parámetros, en bfloat16 los pesos ocupan aproximadamente 9,3 GB, por lo que se necesita una GPU con al menos 12-16 GB de VRAM para inferencia cómoda; en cuantización de 8 bits bajaría a unos 5 GB y en 4 bits a unos 2,5-3 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en RTX 4090 (24 GB), RTX 4080 (16 GB) y A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 16 GB o más en bfloat16; en 8 GB requeriría cuantización, no publicada en el repositorio.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`). No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Enfoque |
|---|---|---|---|---|---|
| finanfa-benin-base-finance | 4,66 mil millones | no disponible | francés | Apache 2.0 | Fiscalidad y contabilidad de Benín con RAG |
| Qwen/Qwen3.5-4B (modelo base) | 4 mil millones (aprox.) | no disponible | multilingüe | no disponible en la información | Modelo generalista |
| Alternativas especializadas en fiscalidad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con el de su base ni con otras alternativas especializadas en fiscalidad.

## Limitaciones y advertencias

- Prototipo no validado por juristas, fiscalistas ni expertos contables; sus respuestas no constituyen asesoramiento jurídico, fiscal ni contable.
- Sin RAG, el modelo no conoce de forma fiable tipos, umbrales ni números de artículo y puede equivocarse.
- Solo conoce los textos de referencia con los que fue entrenado; cualquier norma posterior le es desconocida, por lo que los datos temporales requieren búsqueda web y fuente oficial reciente.
- La calidad de la respuesta depende de la calidad de la recuperación: si el motor de búsqueda no encuentra el artículo, el modelo se abstiene.
- Idioma limitado al francés; no se declara soporte de otros idiomas.
- Riesgo de alucinación mitigado por diseño (abstención), pero no eliminado.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías sobre la exactitud normativa; en producción debe reconfirmarse siempre sobre el texto oficial o con la administración fiscal.
- Formato de entrada rígido: requiere el mensaje de sistema `SYSTEME_RAG.txt`, extractos numerados y reflexión desactivada; usarlo fuera de ese formato puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finanfa-tech/finanfa-benin-base-finance
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Fichero de mensaje de sistema: https://huggingface.co/finanfa-tech/finanfa-benin-base-finance/blob/main/SYSTEME_RAG.txt
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
