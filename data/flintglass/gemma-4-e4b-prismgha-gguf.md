# flintglass/Gemma-4-E4B-PrismGHA-GGUF

## Resumen

`flintglass/Gemma-4-E4B-PrismGHA-GGUF` es una version cuantizada en formato GGUF del modelo `flintglass/Gemma-4-E4B-PrismGHA`, un ajuste fino de la familia Gemma-4-E4B especializado en tareas de CI/CD, GitHub Actions, DevOps y generacion de YAML. Lo publica el usuario flintglass bajo licencia Apache-2.0 y esta pensado para su uso con llama.cpp y Ollama.

El modelo base ha sido entrenado sobre el dataset `flintglass/PrismGHA-Hard-Corpus` y, segun la model card, alcanza un 87,60 % de All-Pass@1 en dicho corpus, lo que supone una mejora de 36,40 puntos respecto al modelo base, con un 98,20 % en la metrica de seguridad. El repositorio GGUF ocupa 5,3 GB y contiene una unica cuantizacion Q4_K_M de 4,94 GB.

Por su enfoque vertical (automatizacion de pipelines y ficheros YAML) y su empaquetado listo para ejecucion local, resulta relevante para equipos de plataforma que quieran integrar asistencia de generacion y revision de configuraciones CI/CD en entornos sin acceso a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma-4-E4B; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (`flintglass/Gemma-4-E4B-PrismGHA`), mas alla de pertenecer a la familia Gemma-4-E4B. El repositorio GGUF es una conversion cuantizada de ese modelo base mediante llama.cpp, con una unica variante Q4_K_M de 4,94 GB.

El ajuste fino se ha realizado sobre el dataset `flintglass/PrismGHA-Hard-Corpus`, orientado a tareas de GitHub Actions, CI/CD, DevOps y YAML. La model card reporta un All-Pass@1 del 87,60 % en ese corpus (36,40 puntos por encima del modelo base) y un 98,20 % en la metrica de seguridad. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a configuraciones de CI/CD y ficheros YAML de GitHub Actions.
- Generacion y revision de workflows de GitHub Actions, con enfasis en buenas practicas de seguridad (98,20 % en la metrica de seguridad reportada).
- Soporte de conversacion multi-turno (tag `conversational` en el Hub).
- Ejecucion local mediante llama.cpp y Ollama, sin dependencia de APIs externas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de workflows de GitHub Actions: el modelo puede producir ficheros YAML completos para pipelines de build, test y despliegue, aprovechando su entrenamiento especifico en el dominio y su metrica de seguridad del 98,20 % para reducir configuraciones inseguras.
- Revision automatizada de YAML en pull requests: integrado como paso de CI, puede analizar cambios en ficheros de workflow y senalar patrones inseguros o incorrectos antes del merge.
- Asistente local para equipos de plataforma: al ejecutarse con Ollama o llama.cpp en una estacion de trabajo, permite consultar sintaxis y patrones de GitHub Actions sin enviar codigo a servicios externos.
- Generacion de plantillas de pipelines reutilizables: el modelo puede crear esqueletos de workflows parametrizados para distintos lenguajes y frameworks, acelerando el onboarding de nuevos repositorios.
- Migracion de configuraciones CI: puede transformar definiciones de otros sistemas (por ejemplo, Jenkins o GitLab CI) a sintaxis de GitHub Actions, aunque la validacion final debe ser humana.
- Documentacion tecnica de pipelines: generacion de comentarios y descripciones en YAML y Markdown explicando el proposito de cada job y step.
- Formacion interna: uso como ejemplo practico en talleres de DevOps para mostrar como un modelo local puede asistir en la escritura de automatizaciones.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| All-Pass@1 (PrismGHA-Hard-Corpus) | 87,60 % | +36,40 pts vs modelo base |
| Seguridad (PrismGHA-Hard-Corpus) | 98,20 % | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (4,94 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Tambien puede ejecutarse en CPU mediante llama.cpp, con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismGHA-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismGHA-GGUF | 7.463.013.674 | no disponible | CI/CD, GitHub Actions, YAML | apache-2.0 | GGUF |
| flintglass/Gemma-4-E4B-PrismGHA | no disponible | no disponible | CI/CD, GitHub Actions, YAML | no disponible | safetensors (presumible) |
| Modelos Gemma-4-E4B genericos | no disponible | no disponible | Proposito general | no disponible | varios |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; no se garantiza calidad en castellano u otros idiomas.
- Es un ajuste fino vertical sobre un dataset especifico (`PrismGHA-Hard-Corpus`); su rendimiento fuera del dominio CI/CD y YAML puede degradarse respecto al modelo base.
- Los benchmarks reportados provienen del propio autor y del dataset de entrenamiento, por lo que pueden no reflejar generalizacion en entornos reales.
- Riesgo de alucinacion en sintaxis de GitHub Actions, nombres de acciones o parametros inexistentes; se recomienda validacion con `actionlint` u otras herramientas antes de aplicar cambios en produccion.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo original en safetensors; no se han publicado comparativas de degradacion.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar las condiciones del modelo base Gemma-4-E4B del que deriva, ya que pueden aplicar terminos adicionales segun la politica de Google para la familia Gemma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion comunitaria independiente.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar su uso en pipelines con ficheros YAML extensos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGHA-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGHA
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
