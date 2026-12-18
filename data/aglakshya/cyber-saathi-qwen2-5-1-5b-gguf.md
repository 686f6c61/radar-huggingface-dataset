# AgLakshya/cyber-saathi-qwen2.5-1.5b-gguf

## Resumen

cyber-saathi-qwen2.5-1.5b-gguf es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario AgLakshya en Hugging Face. Se distribuye exclusivamente en formato GGUF, el formato de pesos optimizado para llama.cpp y sus derivados, lo que permite ejecutarlo en hardware modesto, incluida CPU o GPU de consumo con cuantizacion de 4 bits.

El modelo conserva la arquitectura transformer de Qwen2.5-1.5B, con 1.543.714.304 parametros totales segun los metadatos del Hub. El ajuste se realizo con Unsloth, una libreria de entrenamiento optimizada que acelera el fine-tuning y la conversion a GGUF. El nombre del repositorio sugiere una especializacion en ciberseguridad ("cyber-saathi"), aunque la model card no detalla el dataset ni la naturaleza exacta del ajuste.

Es relevante como ejemplo de modelo pequeno y cuantizado orientado a despliegue local: 1 GB de repositorio, una unica variante Q4_K_M y un Modelfile de Ollama incluido. No obstante, la informacion publicada es muy escasa: no se especifican licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-1.5B-Instruct como base) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de la familia Qwen2.5 de Alibaba. El ajuste fino y la conversion a GGUF se realizaron con Unsloth, segun indica la model card. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar en el ajuste.

La unica innovacion tecnica documentada es el uso de Unsloth para acelerar el entrenamiento (la model card afirma "trained 2x faster with Unsloth") y la conversion a GGUF. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones especificas del ajuste.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento y matematicas basicas propias de un modelo de 1.5B.
- Generacion de codigo, limitada por el tamano del modelo.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; la model card no las detalla.
- Capacidades especiales (modo thinking, vision, audio): no disponibles. La model card menciona un comando para modelos multimodales, pero el modelo base es de texto.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada, gracias a la cuantizacion Q4_K_M y al tamano de 1 GB, para prototipos de chatbot en entornos de desarrollo.
- Educacion en ciberseguridad: por el nombre "cyber-saathi", puede emplearse como asistente de consulta sobre conceptos basicos de seguridad, siempre que se valide su calidad con pruebas propias, dado que no hay benchmarks publicados.
- Integracion en pipelines de CI/CD para tareas de texto: al ser GGUF y compatible con llama.cpp, puede invocarse desde scripts para resumir logs o generar documentacion tecnica en entornos con recursos limitados.
- Despliegue en edge o dispositivos con poca memoria: con 1.5B parametros en Q4_K_M, cabe en Raspberry Pi o mini-PC, util para asistentes offline.
- Prototipado rapido con Ollama: la inclusion de un Modelfile facilita levantar un endpoint local para pruebas de concepto.
- Filtrado o clasificacion de texto en local: su tamano permite procesar volumenes moderados de texto en CPU sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1.5 GB en Q4_K_M (el archivo pesa alrededor de 1 GB; el repositorio completo ocupa 1.0 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en GTX 1050 Ti, RTX 3050, RTX 4060 y superiores; tambien en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli -hf AgLakshya/cyber-saathi-qwen2.5-1.5b-gguf --jinja`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio, etc.).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cyber-saathi-qwen2.5-1.5b-gguf | 1.54B | No disponible | No disponible | GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.54B | No disponible en esta ficha | No disponible en esta ficha | Safetensors, GGUF | Hugging Face |
| Llama 3.2 1B Instruct | 1.24B | No disponible en esta ficha | No disponible en esta ficha | Safetensors, GGUF | Hugging Face |

La comparativa se limita a modelos de tamano similar; no hay datos de rendimiento del modelo ajustado para comparar objetivamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de 1.5B; sin benchmarks no se puede cuantificar.
- Limitaciones de contexto o idioma: no disponibles; el modelo base Qwen2.5 tiene contexto amplio, pero no se confirma en esta ficha.
- Restricciones de licencia para uso comercial: la licencia no esta indicada en el repositorio, lo que impide confirmar si el uso comercial es permitido.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin evaluaciones publicas; la model card no documenta el dataset de ajuste ni la tarea especifica, por lo que no se recomienda su uso en produccion sin validacion previa.
- Unica cuantizacion disponible (Q4_K_M); no hay variantes Q5, Q8 ni FP16 en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AgLakshya/cyber-saathi-qwen2.5-1.5b-gguf
- Unsloth (repositorio): https://github.com/unslothai/unsloth
