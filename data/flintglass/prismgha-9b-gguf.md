# flintglass/PrismGHA-9B-GGUF

## Resumen

PrismGHA-9B-GGUF es la version cuantizada en formato GGUF de PrismGHA-9B, un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B) desarrollado por flintglass y especializado en la generacion de flujos de trabajo de GitHub Actions, configuraciones de CI/CD y ficheros YAML de DevOps. El modelo esta construido sobre una arquitectura de tipo transformer (los detalles concretos de la arquitectura no se especifican en la informacion disponible) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de este modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, se optimiza para tareas de infraestructura como codigo, con un ajuste especifico sobre el dataset propietario PrismGHA-Hard-Corpus. Segun la model card, alcanza un 92,20% de All-Pass@1 en dicho corpus, lo que representa una mejora de 25,20 puntos respecto al modelo base, y un 98,20% en la categoria de seguridad. La version GGUF facilita su despliegue en entornos locales mediante llama.cpp y Ollama, con una unica cuantizacion disponible (Q4_K_M de 5,29 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles especificos no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica disponible en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base PrismGHA-9B mas alla de su naturaleza transformer y su tamano de aproximadamente 9.000 millones de parametros. El modelo fue ajustado sobre el dataset flintglass/PrismGHA-Hard-Corpus, un corpus orientado a tareas de GitHub Actions, CI/CD y DevOps. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal del modelo es su especializacion vertical: la model card reporta una mejora de 25,20 puntos porcentuales en All-Pass@1 respecto al modelo base sobre el corpus de evaluacion, con un rendimiento especialmente alto en la categoria de seguridad (98,20%). La version GGUF se genera mediante llama.cpp y esta optimizada para inferencia local con Ollama o llama.cpp.

## Capacidades

- Generacion de texto especializada en configuraciones de GitHub Actions y flujos de trabajo CI/CD.
- Generacion y edicion de ficheros YAML para pipelines de DevOps.
- Razonamiento sobre tareas de infraestructura y automatizacion.
- Capacidad conversacional (etiqueta conversational en los metadatos).
- Soporte para despliegue local mediante llama.cpp y Ollama.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de workflows de GitHub Actions: el modelo puede producir ficheros YAML completos para pipelines de CI/CD a partir de una descripcion en lenguaje natural, aprovechando su ajuste especifico sobre el corpus de GitHub Actions.
- Revision de seguridad de pipelines: dado su 98,20% en la categoria de seguridad del corpus de evaluacion, es adecuado para auditar workflows existentes y detectar configuraciones inseguras o permisos excesivos.
- Migracion entre plataformas de CI: puede transformar definiciones de pipelines de otras herramientas (Jenkins, GitLab CI) a sintaxis de GitHub Actions, manteniendo la logica de los pasos.
- Asistente de desarrollo en local: al distribuirse en GGUF Q4_K_M (5,29 GB), puede ejecutarse en estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, ofreciendo asistencia offline para tareas de DevOps.
- Automatizacion de tareas repetitivas de infraestructura: generacion de matrices de jobs, definiciones de entornos y configuraciones de despliegue a partir de plantillas o descripciones.
- Integracion en herramientas internas de desarrollo: gracias a la etiqueta endpoints_compatible, puede desplegarse detras de una API compatible con endpoints para integrarse en editores o bots internos de revision de codigo.
- Formacion y documentacion tecnica: generacion de explicaciones y comentarios sobre workflows YAML complejos para equipos de desarrollo.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles provienen de la model card y se refieren al corpus propietario del autor:

| Benchmark | Resultado | Comparativa |
|---|---|---|
| All-Pass@1 (PrismGHA-Hard-Corpus) | 92,20% | +25,20 pts vs modelo base |
| Seguridad (PrismGHA-Hard-Corpus) | 98,20% | No disponible comparativa |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB con cuantizacion Q4_K_M (fichero de 5,29 GB mas overhead de contexto).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100, H100). El modelo cabe holgadamente en GPUs de gama media.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas de VRAM. Tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama (comando documentado: `ollama run hf.co/flintglass/PrismGHA-9B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. La etiqueta endpoints_compatible sugiere compatibilidad con servidores de inferencia tipo API.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoria. El modelo es una especializacion vertical (GitHub Actions/CI-CD) sin equivalentes directos identificados en la informacion proporcionada. Como referencia generica de modelos de ~9B en GGUF con licencia permisiva, podrian considerarse alternativas como Llama 3.1 8B o Qwen 2.5 7B, pero no se dispone de datos comparativos de rendimiento en tareas de CI/CD para incluirlos en una tabla.

| Aspecto | PrismGHA-9B-GGUF | Alternativas generalistas (~8-9B) |
|---|---|---|
| Parametros | ~9B | ~7-9B |
| Contexto | No disponible | Variable |
| Especializacion | GitHub Actions / CI-CD | Generales |
| Licencia | Apache-2.0 | Variable |
| Datos comparativos | No disponibles | No disponibles |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo, puede producir configuraciones YAML sintacticamente validas pero semanticamente incorrectas o inseguras; se recomienda validacion humana en produccion.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que dificulta planificar su uso en workflows muy extensos.
- Limitaciones de idioma: el modelo solo soporta ingles segun los metadatos; las instrucciones o documentacion en castellano pueden degradar la calidad de salida.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero se debe conservar el aviso de licencia y atribucion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad; se recomienda evaluacion propia antes de adoptarlo en entornos criticos. Solo existe una cuantizacion disponible (Q4_K_M), lo que limita el ajuste de precision frente a velocidad.
- El rendimiento reportado (92,20% All-Pass@1) se ha medido sobre un corpus propietario del autor, no sobre benchmarks independientes, por lo que debe interpretarse con cautela.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismGHA-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismGHA-9B
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
