# Hycyb3r/DeepSeek-R1-Distill-Llama-8B-OBLITERATED-Q4_K_M-GGUF

## Resumen

DeepSeek-R1-Distill-Llama-8B-OBLITERATED-Q4_K_M-GGUF es una cuantizacion en formato GGUF del modelo OBLITERATUS/DeepSeek-R1-Distill-Llama-8B-OBLITERATED, que a su vez es una version "abliterada" (con las capas de rechazo eliminadas mediante tecnicas de abliteration) del modelo DeepSeek-R1-Distill-Llama-8B. DeepSeek-R1-Distill-Llama-8B es un modelo destilado por DeepSeek a partir de su modelo de razonamiento R1 sobre la arquitectura Llama 3.1 de 8.000 millones de parametros. El resultado es un modelo de 8B con capacidad de razonamiento (genera cadenas de pensamiento antes de responder) y sin los filtros de seguridad habituales.

Este repositorio concreto lo publica el usuario Hycyb3r y no aporta entrenamiento propio: se limita a convertir el checkpoint abliterado a formato GGUF con cuantizacion Q4_K_M mediante el espacio GGUF-my-repo de llama.cpp. Su relevancia es practica: permite ejecutar un modelo de razonamiento de 8B en hardware de consumo (el repo pesa 4,9 GB) con llama.cpp, Ollama o cualquier runtime compatible con GGUF, sin necesidad de GPU de datacenter. La ficha se centra en el artefacto publicado; los detalles de entrenamiento y evaluacion corresponden al modelo base original, no documentados en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B, destilado de DeepSeek-R1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en esta ficha (el ejemplo de la model card usa `-c 2048`; el modelo base Llama 3.1 soporta hasta 131.072 tokens, pero no se confirma en el repo) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en (segun metadatos) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de tipo Llama 3.1 con 8.000 millones de parametros, destilado por DeepSeek a partir de DeepSeek-R1. La destilacion transfiere el comportamiento de razonamiento del modelo grande (generacion de cadenas de pensamiento con etiquetas think antes de la respuesta final) a un modelo mucho mas pequeno. Sobre esa base, el autor OBLITERATUS aplico abliteration: una tecnica que identifica la direccion en el espacio de activaciones asociada a la negativa a responder y la elimina de los pesos, reduciendo el rechazo del modelo ante ciertas peticiones.

Este repositorio no contiene informacion sobre el dataset de destilacion, el numero de tokens de entrenamiento, ni el proceso de RLHF/DPO. Tampoco documenta el metodo exacto de abliteration empleado ni su impacto en capacidades. La unica transformacion realizada aqui es la conversion a GGUF y la cuantizacion Q4_K_M mediante llama.cpp.

## Capacidades

- Generacion de texto y razonamiento multi-paso con cadenas de pensamiento (etiquetas think), heredadas de la destilacion de DeepSeek-R1.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion de codigo y explicacion de codigo, capacidad tipica del modelo base Llama 3.1 8B.
- Respuestas sin las restricciones de rechazo habituales gracias a la abliteration (comportamiento "uncensored").
- Inferencia local eficiente en formato GGUF mediante llama.cpp, llama-server, Ollama y runtimes compatibles.
- Soporte de tool calling y function calling: no documentado en este repositorio; el modelo base Llama 3.1 lo soporta, pero no se confirma para esta variante.
- Capacidades multilingues: los metadatos solo declaran ingles; no se confirma soporte de castellano ni de otros idiomas.
- Vision y audio: no disponibles.

## Casos de uso

- Prototipado local de razonamiento: ejecutar el modelo en un portatil o estacion de trabajo con llama.cpp para probar flujos de chain-of-thought sin coste de API, gracias a los 4,9 GB del checkpoint Q4_K_M.
- Investigacion sobre alineacion y abliteration: comparar el comportamiento del modelo abliterado frente al DeepSeek-R1-Distill-Llama-8B original para estudiar como afecta la eliminacion de la direccion de rechazo a las respuestas y a las capacidades.
- Generacion de codigo en local: usar el modelo como asistente de programacion en un IDE o script CLI, aprovechando la capacidad de codigo del base Llama 3.1 8B y el bajo requisito de VRAM de la cuantizacion Q4.
- Analisis de textos tecnicos y resumenes: procesar documentos en ingles con razonamiento explicito, util en entornos donde no se quiere enviar datos a APIs externas.
- Educacion y demostraciones de razonamiento: mostrar a estudiantes como un modelo pequeno genera cadenas de pensamiento paso a paso en hardware asequible.
- Evaluacion de riesgos en pipelines de moderacion: emplear el modelo abliterado como caso de prueba para medir la eficacia de filtros y clasificadores de seguridad propios.
- Experimentacion con cuantizaciones: servir como referencia para comparar calidad de Q4_K_M frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones del modelo abliterado ni comparaciones con el DeepSeek-R1-Distill-Llama-8B original; ademas, la abliteration puede alterar el rendimiento respecto al modelo base, por lo que los numeros publicados para el base no serian directamente aplicables sin verificacion.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 5-6 GB para los pesos, mas overhead de contexto KV cache (crece con la longitud de contexto configurada).
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, asi como en Apple Silicon con memoria unificada de 8 GB o mas.
- GPU de datacenter (A100, H100) no necesarias; sobredimensionadas para un modelo de 8B en Q4.
- Despliegue: llama.cpp (CLI y llama-server), Ollama, y cualquier runtime compatible con GGUF. El repo tambien declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de generacion (las cadenas de razonamiento alargan las respuestas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Q4_K_M GGUF) | 8,03B | no disponible | GGUF | no disponible | Abliterado, solo ingles declarado |
| DeepSeek-R1-Distill-Llama-8B (original) | 8,03B | 131.072 (segun Llama 3.1) | safetensors | licencia Llama 3.1 | Con filtros de seguridad; benchmarks publicados por DeepSeek |
| Llama 3.1 8B Instruct | 8,03B | 131.072 | safetensors, GGUF | licencia Llama 3.1 | Base del destilado; sin razonamiento explicito |
| Qwen2.5 7B Instruct | 7,6B | 32.768 (128K en variantes Turbo) | safetensors, GGUF | Apache 2.0 | Alternativa multilingue con licencia permisiva |

Los datos de rendimiento comparado no estan disponibles para la variante abliterada; no se dispone de evaluaciones propias que permitan situarla frente a las alternativas.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o inseguro sin filtros. No es apto para produccion orientada al publico sin moderacion externa.
- Riesgo elevado de alucinacion, comun en modelos de 8B y acentuado en tareas de razonamiento largo.
- Idiomas: los metadatos solo declaran ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Licencia no disponible en el repositorio: no se puede confirmar el uso comercial. El modelo base Llama 3.1 tiene su propia licencia que probablemente se hereda, pero debe verificarse en el repo original.
- Longitud de contexto no confirmada en este artefacto; el ejemplo de la model card usa 2048 tokens, muy por debajo del maximo del base.
- Repositorio sin descargas ni likes y sin pipeline declarado: madurez y mantenimiento no verificables.
- La cuantizacion Q4_K_M introduce perdida de calidad respecto a los pesos originales en precision completa.
- El autor del repo es un tercero (Hycyb3r), no el equipo de DeepSeek ni de OBLITERATUS; la trazabilidad del proceso de conversion depende de la herramienta GGUF-my-repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hycyb3r/DeepSeek-R1-Distill-Llama-8B-OBLITERATED-Q4_K_M-GGUF
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/DeepSeek-R1-Distill-Llama-8B-OBLITERATED
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
