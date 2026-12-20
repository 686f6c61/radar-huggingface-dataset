# Femmes/FemmeSouleAI

## Resumen

FemmeSouleAI es un modelo de lenguaje conversacional publicado en Hugging Face por el usuario Femmes bajo licencia Apache 2.0. El repositorio contiene pesos en formato GGUF con un total de 3.085.938.688 parametros (aproximadamente 3,09 mil millones), lo que lo situa en la categoria de modelos pequenos optimizados para inferencia local. El tamano del repositorio es de 1,9 GB, coherente con pesos cuantizados de un modelo de ~3B.

La model card publicada es practicamente vacia: solo incluye la declaracion de licencia Apache 2.0, sin descripcion de arquitectura, datos de entrenamiento, capacidades ni idiomas soportados. Los metadatos del Hub indican los tags `gguf`, `endpoints_compatible`, `conversational` y `region:us`, lo que sugiere que el modelo esta pensado para conversacion y despliegue mediante endpoints compatibles con la API de Hugging Face.

El modelo registra 0 descargas y 0 likes en el momento de la consulta, y fue creado el 20 de diciembre de 2026. No se ha encontrado informacion tecnica adicional en la busqueda web: los resultados devueltos corresponden a contenidos generales sobre la palabra francesa "femme" y no guardan relacion con el modelo. Por tanto, esta ficha se limita a los datos verificables del repositorio y marca como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. El tag `gguf` y el tamano del repositorio (1,9 GB para ~3,09B parametros) indican que los pesos distribuidos estan cuantizados, pero la model card no especifica si el modelo base es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones de atencion o tipo de tokenizador.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) o innovaciones tecnicas. El tag `conversational` sugiere que el modelo ha sido ajustado para dialogos multi-turno, pero no se documenta el metodo de ajuste ni el formato de prompt esperado.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta orientado a dialogos, aunque no se detallan capacidades concretas.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face.
- Razonamiento, codigo, matematicas, vision y audio: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en los metadatos).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Prototipado de chatbots locales: al ser un modelo de ~3B en GGUF, puede ejecutarse en equipos de consumo con llama.cpp u Ollama para validar flujos conversacionales antes de migrar a modelos mayores. Es adecuado por su tamano reducido y su licencia permisiva, aunque su calidad real no esta documentada.
- Despliegue en entornos con recursos limitados: el formato GGUF permite cuantizacion adicional y ejecucion en CPU o GPU de gama media, lo que facilita pruebas en portatiles o servidores sin aceleradores dedicados.
- Integracion en pipelines de Hugging Face Inference Endpoints: el tag `endpoints_compatible` indica que el autor preve su uso como endpoint gestionado, util para pruebas de concepto de aplicaciones conversacionales.
- Fine-tuning experimental: la licencia Apache 2.0 permite modificar y redistribuir el modelo, por lo que puede servir como base para experimentos academicos de ajuste con datos propios.
- Evaluacion comparativa de modelos pequenos: util como punto de referencia en estudios sobre modelos de ~3B cuantizados en GGUF, siempre que se documenten las limitaciones de la ausencia de benchmarks.
- Educacion y demostraciones: su tamano manejable y su licencia abierta lo hacen apto para talleres o cursos donde se ensena a desplegar modelos GGUF localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano del repositorio (1,9 GB en GGUF) y en los ~3,09B parametros, una cuantizacion de 4 bits ocuparia aproximadamente 2 GB de VRAM, y una de 8 bits en torno a 3,5-4 GB; estos valores son estimaciones generales, no datos del autor.
- GPU recomendadas: no disponible. Por tamano, el modelo podria ejecutarse en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: previsiblemente si, en funcion de la cuantizacion elegida, aunque no esta documentado.
- Opciones de despliegue: llama.cpp y Ollama son compatibles con el formato GGUF; vLLM y TGI no estan confirmados para este repositorio. El tag `endpoints_compatible` sugiere soporte en Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| FemmeSouleAI | ~3,09B | no disponible | Apache 2.0 | GGUF | Hugging Face (0 descargas) |
| Alternativas de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria. El autor no publica benchmarks ni detalles de arquitectura que permitan contrastar el rendimiento con alternativas de ~3B.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card solo contiene la licencia, sin descripcion de arquitectura, datos de entrenamiento, idiomas ni formato de prompt. Esto dificulta su uso en produccion.
- Riesgo de alucinacion: no evaluado por el autor; al no haber benchmarks ni evaluaciones de seguridad, no puede descartarse un comportamiento deficiente en tareas factuales.
- Sesgos conocidos: no disponibles. No se ha publicado ninguna evaluacion de sesgo.
- Limitaciones de contexto e idioma: desconocidas, ya que no se declara longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero el modelo no incluye avisos sobre datos de entrenamiento que puedan afectar a su uso comercial.
- Caveat para produccion: con 0 descargas y 0 likes, el modelo no cuenta con validacion de la comunidad. Se recomienda evaluarlo exhaustivamente antes de cualquier despliegue real.
- Origen incierto: no se indica si el modelo es un fine-tuning de otro modelo base ni quien lo entreno realmente; el usuario "Femmes" no tiene historial verificable en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Femmes/FemmeSouleAI
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos corresponden a contenidos generales sobre la palabra "femme" y no estan relacionados con este repositorio.
