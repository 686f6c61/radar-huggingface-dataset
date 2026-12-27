# Berk/prefslate-311m-en

## Resumen
PrefSlate 311M (research preview) es un modelo de extraccion de preferencias desarrollado por Berk, afinado sobre el modelo de embeddings Granite Embedding 311M Multilingual R2 de IBM. Su funcion es leer un texto en ingles (listas, descripciones personales, registros) e identificar cuales de 106 gustos y disgustos fijos aparecen, devolviendo una confianza y las palabras que sustentan cada deteccion. No genera texto: es exclusivamente un clasificador de tokens con tareas de extraccion.

La relevancia practica del modelo reside en su enfoque de cabezas de salida independientes por preferencia, lo que permite reentrenarlo para otras listas de eleccion con ejemplos etiquetados, y en su empaquetado en ONNX a 8 bits (346 MB), que facilita el despliegue en CPU o GPU sin infraestructura pesada. Es la version por defecto de la familia, con una alternativa mas pequena de 97M aproximadamente tres veces mas rapida. El contexto maximo es de 8192 tokens, aunque el consumo de memoria crece de forma cuadratica por la arquitectura del encoder subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (Granite Embedding 311M Multilingual R2) con cabezas de clasificacion de tokens por preferencia |
| Parametros totales | 311M en el modelo base, almacenados en 8 bits (346 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Ingles (el modelo base es multilingue, pero el afinado es solo en ingles) |
| Licencia | apache-2.0-and-gemma-terms (Apache 2.0 y Gemma Terms of Use) |
| Formato de pesos | ONNX con cuantizacion int8 |

## Arquitectura y entrenamiento
El modelo parte de Granite Embedding 311M Multilingual R2 de IBM, un encoder basado en ModernBERT, y lo afina para token classification. Sobre la representacion del encoder se anaden cabezas pequenas independientes por cada una de las 106 preferencias fijas, lo que permite detectar polaridades (gusto o disgusto) y devolver las palabras evidencia junto a una puntuacion de confianza. Esta arquitectura es la que habilita el reentrenamiento para otras listas de preferencias sin tocar el resto del modelo.

Los datos de entrenamiento combinan textos generados por plantillas disenadas para el proyecto y autodescripciones de PersonaChat (Zhang et al., 2018, via ParlAI, CC BY 4.0), a las que se anadieron etiquetas. No se indica uso de RLHF ni DPO; es un afinamiento supervisado sobre tareas de extraccion. El modelo base conserva la mayoria de sus pesos potencialmente modificados durante el afinamiento, segun la propia model card.

## Capacidades
- Extraccion de preferencias en ingles sobre 106 gustos y disgustos fijos a partir de texto libre, listas o registros.
- Devolucion de polaridad (gusto o disgusto), confianza numerica y palabras evidencia para cada deteccion.
- Clasificacion de tokens orientada a explicabilidad, con localizacion de los terminos que motivan cada preferencia.
- Capacidad de reentrenamiento de las cabezas para otras listas de preferencias con ejemplos etiquetados.
- No genera texto: es un modelo de extraccion puro, no un generador.
- Soporte de tool calling y funcion calling: no disponible.
- Soporte de agentes y razonamiento multietapa: no disponible en la model card.
- Capacidades multilingues del modelo base no se transfieren al afinado: solo ingles.

## Casos de uso
- Segmentacion de usuarios en recomendacion: el modelo lee descripciones o historiales de un usuario y devuelve las preferencias activas con palabras evidencia, lo que permite construir perfiles interpretables para sistemas de recomendacion.
- Personalizacion de asistentes conversacionales: al inicio de una conversacion, el sistema extrae gustos y aversiones del mensaje del usuario y los inyecta como restricciones en el prompt del generador.
- Analisis de encuestas abiertas: se procesan respuestas de texto libre y se agregan las 106 preferencias detectadas para obtener estadisticas por segmento con trazabilidad de las palabras que las justifican.
- Enriquecimiento de perfiles en CRM: a partir de notas de atencion o correos, se etiquetan preferencias de clientes para personalizar campanas y comunicaciones.
- Moderacion y etiquetado de contenido en investigacion social: se identifican gustos y aversiones declarados en publicaciones para estudios de opinion, con evidencia textual auditable.
- Preprocesado para sistemas RAG: el modelo filtra y etiqueta fragmentos de texto segun preferencias antes de construir indices o prompts personalizados.
- Extraccion de requisitos en feedback de producto: se identifica que caracteristicas el usuario valora o rechaza en resenas y tickets de soporte.

## Benchmarks y rendimiento

Los resultados publicados se basan en textos de 100 personas reales no usadas en entrenamiento, etiquetados por dos modelos de IA de distinto fabricante, contando solo las etiquetas en las que ambos coincidieron y sin verificacion humana. Solo se presentan resultados para gustos (likes), con muy pocos ejemplos de disgustos.

| Modelo | Likes correctos | Likes encontrados | F1 |
|---|---|---|---|
| PrefSlate 311M | 84% | 83% | 0.84 |
| Coincidencia por palabras clave | 86% | 80% | 0.83 |

En las frases sinteticas de tipo similar generadas por el proyecto (mas de 1000 textos a partir de 36 frases distintas), el F1 reportado es de 0.93 frente a 0.43 por palabras clave. No se ha ejecutado una prueba final independiente. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 346 MB para el modelo en int8 (ONNX). El consumo de memoria crece de forma cuadratica con la longitud de la entrada, por lo que textos largos (hasta 8192 tokens) pueden requerir varios GB.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre para secuencias cortas; GPU de 8 GB o superiores (RTX 3060, RTX 4070, RTX 4090) son mas que suficientes para cualquier longitud.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien puede ejecutarse en CPU con onnxruntime.
- Opciones de despliegue: el repositorio incluye script de inferencia con `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`; tambien hay demo web en el navegador.
- Latencia y throughput: no disponible (no publicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrefSlate 311M | 311M (8 bits, 346 MB) | 8192 tokens | Ingles | apache-2.0-and-gemma-terms | Hugging Face (repo Berk/prefslate-311m-en) |
| PrefSlate 97M | ~97M (no disponible en detalle) | no disponible | Ingles | no disponible en esta ficha | Hugging Face (repo Berk/prefslate-97m-en) |
| Coincidencia por palabras clave | No aplica | No aplica | Ingles | No aplica | Baselines propios |
| Granite Embedding 311M Multilingual R2 | 311M | no disponible | Multilingue | Apache-2.0 | Hugging Face (ibm-granite) |

La comparativa se limita a modelos de la misma categoria (extraccion de preferencias) o al encoder base; no se dispone de datos de otros modelos equivalentes de extraccion de preferencias.

## Limitaciones y advertencias
- Solo funciona en ingles, aunque el modelo base sea multilingue.
- Solo detecta las 106 preferencias listadas en `preferences.json`; la mayoria de las pruebas en texto real se centran en comidas, viajes y autodescripciones.
- Confunde preferencias parecidas ("uvas rojas" como vino) y puede interpretar enfermedad o precio como disgusto.
- La confianza no esta calibrada: un 80% no implica que acierte el 80% de las veces.
- No recomendado para decisiones sobre credito, empleo, vivienda, seguros o salud, ni para perfilar personas sin su conocimiento.
- Entrenamiento con etiquetas generadas por modelos de IA y por plantillas; riesgo de sesgos y de sobreajuste a dominios del dataset.
- El uso del tokenizer base puede estar sujeto a las Gemma Terms of Use; revisar el archivo NOTICE de la licencia.
- Version de investigacion: no se ha ejecutado prueba final independiente.

## Enlaces
- Hugging Face: https://huggingface.co/Berk/prefslate-311m-en
- Demo web: https://berkgokden.com/prefslate-demo/
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Version 97M: https://huggingface.co/Berk/prefslate-97m-en
- PersonaChat (paper): https://arxiv.org/abs/1801.07243
- ParlAI (repo): https://github.com/facebookresearch/ParlAI
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- NOTICE de licencia: https://huggingface.co/Berk/prefslate-311m-en/blob/main/NOTICE
