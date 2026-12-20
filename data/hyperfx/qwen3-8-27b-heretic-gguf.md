# HyperFX/Qwen3.8-27B-Heretic-GGUF

## Resumen

HyperFX/Qwen3.8-27B-Heretic-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.8-27B-Heretic, una derivacion "abliterated" (con los comportamientos de rechazo reducidos o eliminados) del modelo Qwen3.8-27B. Lo publica el usuario HyperFX en Hugging Face y esta pensado para su uso con llama.cpp y llama-cpp, lo que facilita la inferencia local en hardware de consumo. El repositorio incluye pesos en BF16 (proyector multimodal) y Q8_0, con un tamano total de 46,3 GB.

El modelo base tiene 26.895.998.464 parametros (aproximadamente 27B) y se etiqueta como vision-language-model, por lo que admite entrada de imagenes ademas de texto. La licencia declarada es Apache 2.0. El interes practico de esta ficha radica en que permite ejecutar un modelo multimodal de ~27B en local mediante llama.cpp, aunque con las advertencias importantes derivadas de la eliminacion de los mecanismos de seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; vision-language-model segun tags) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y BF16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.8-27B en la informacion proporcionada. Los tags indican que se trata de un modelo de lenguaje y vision (vision-language-model) compatible con llama.cpp y llama-cpp, y que la conversion a GGUF se realizo con Unsloth. El modelo es una derivacion "abliterated" de Qwen3.8-27B-Heretic, es decir, se han modificado los pesos para reducir o eliminar los comportamientos de rechazo del modelo original.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Capacidad multimodal de vision: el repositorio incluye un proyector multimodelo (`Qwen3.8-27B-Heretic.BF16-mmproj.gguf`) y se documenta el uso con `llama-mtmd-cli` para modelos multimodales.
- Ejecucion local mediante llama.cpp y llama-cpp, con soporte de plantillas de chat via `--jinja`.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Comportamiento "uncensored": los mecanismos de rechazo han sido reducidos o eliminados, lo que permite respuestas sin filtros de seguridad.
- No se documenta soporte explicito de tool calling, agentes, modo de razonamiento ni capacidades de audio.

## Casos de uso

- Inferencia local de un modelo multimodal de ~27B: gracias al formato GGUF y a la compatibilidad con llama.cpp, se puede ejecutar en equipos con GPU de consumo o en CPU, usando `llama-cli` para texto y `llama-mtmd-cli` para imagenes.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de tecnicas de "abliteration" y de como la eliminacion de rechazos afecta al comportamiento del modelo.
- Analisis de imagenes en entornos privados: al ejecutarse en local, permite procesar imagenes sin enviar datos a servicios externos, usando el proyector multimodal incluido.
- Prototipado de asistentes conversacionales sin restricciones: util en entornos de investigacion donde se necesita evaluar respuestas sin filtros de seguridad del modelo base.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q8_0 y BF16, lo que permite medir el impacto de la cuantizacion en calidad y rendimiento.
- Despliegue en pipelines de CI/CD o entornos aislados: al ser un archivo GGUF autocontenido y compatible con llama.cpp, se puede integrar en contenedores sin dependencias de servicios en la nube.
- Generacion de texto en castellano u otros idiomas: aunque no se documentan los idiomas soportados, el modelo base Qwen suele ser multilingue; se recomienda validar el rendimiento en el idioma objetivo antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 de un modelo de ~27B requiere aproximadamente 27-30 GB de VRAM para cargar los pesos, mas overhead de contexto; el proyector multimodal BF16 anade varios GB adicionales. El repositorio completo ocupa 46,3 GB.
- GPU recomendadas: para Q8_0 se necesitan GPU con 32 GB o mas (A100 40GB, H100, RTX A6000) o configuraciones multi-GPU. En GPUs de consumo de 24 GB (RTX 4090) no cabe Q8_0 completo; seria necesario usar cuantizaciones menores no incluidas en este repositorio.
- Cabe en consumer GPU: no con los archivos Q8_0/BF16 publicados; se requeriria una cuantizacion Q4 o inferior, que no esta disponible en este repositorio.
- Opciones de despliegue: llama.cpp (`llama-cli` para texto, `llama-mtmd-cli` para multimodal), llama-cpp-python, y servidores compatibles con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| HyperFX/Qwen3.8-27B-Heretic-GGUF | ~27B | no disponible | apache-2.0 | GGUF | Hugging Face |
| HyperFX/Qwen3.8-27B-Heretic (base) | ~27B | no disponible | apache-2.0 | pesos originales | Hugging Face |
| Qwen3.8-27B (modelo original) | ~27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": los comportamientos de rechazo han sido reducidos o eliminados, por lo que puede generar contenido sin filtrar, sensible, ofensivo o inexacto. No es apto para produccion sin capas de moderacion adicionales.
- El autor lo distribuye "as-is", sin garantia, para investigacion y uso personal; el usuario asume toda la responsabilidad sobre los resultados y el cumplimiento legal.
- Riesgo elevado de alucinacion y de respuestas inseguras al haberse alterado los mecanismos de seguridad del modelo base.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que dificulta planificar su uso en produccion.
- La licencia Apache 2.0 se declara en los metadatos, pero el autor indica que los pesos originales y la licencia pertenecen a sus creadores; conviene verificar los terminos del modelo base antes de un uso comercial.
- No se incluyen cuantizaciones por debajo de Q8_0, lo que limita su ejecucion en GPUs de consumo de 24 GB o menos.
- No hay informacion sobre sesgos conocidos ni sobre el impacto de la abliteration en tareas especificas.

## Enlaces

- Hugging Face: https://huggingface.co/HyperFX/Qwen3.8-27B-Heretic-GGUF
- Modelo base: https://huggingface.co/HyperFX/Qwen3.8-27B-Heretic
- Unsloth (herramienta de conversion a GGUF): https://github.com/unslothai/unsloth
