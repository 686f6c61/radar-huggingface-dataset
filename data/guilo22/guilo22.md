# Guilo22/Guilo22

## Resumen

Guilo22 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B-Instruct, convertido a formato GGUF para su ejecucion con llama.cpp y Ollama. Lo publica el usuario Guilo22 en Hugging Face y, segun la model card, el entrenamiento y la conversion se realizaron con la libreria Unsloth.

El problema que resuelve es la necesidad de un modelo de codigo de tamano medio (7B) ejecutable en hardware de consumo mediante cuantizacion GGUF, manteniendo la compatibilidad con el ecosistema llama.cpp. El repositorio incluye un unico archivo de pesos cuantizado en Q4_K_M (4,7 GB) y un Modelfile de Ollama, lo que facilita el despliegue local.

Es relevante porque el modelo base (Qwen2.5-Coder-7B-Instruct) tiene una arquitectura Qwen2, pero el ajuste especifico, los datos de entrenamiento y la licencia del resultado no estan documentados en la informacion disponible. La ficha se redacta con los datos publicados y marca como "no disponible" todo lo que la model card no detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun tags "qwen2") |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `Qwen2.5-Coder-7B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-Coder-7B-Instruct (familia Qwen2), un transformer decoder-only de 7,6 mil millones de parametros. El autor indica que fue ajustado y convertido a GGUF usando Unsloth, lo que sugiere un proceso de fine-tuning eficiente en memoria antes de la cuantizacion a Q4_K_M.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni los hiperparametros del ajuste. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio proceso de conversion con Unsloth. La model card menciona soporte para `llama-cli --jinja` y `llama-mtmd-cli --jinja`, lo que indica compatibilidad con plantillas de chat Jinja en llama.cpp, pero no se describe ninguna capacidad multimodal del modelo en si.

## Capacidades

- Generacion de texto y codigo (hereda las capacidades de Qwen2.5-Coder-7B-Instruct, aunque no se detallan en la model card).
- Ejecucion local con llama.cpp y Ollama mediante el Modelfile incluido.
- Compatibilidad con plantillas de chat Jinja (`--jinja`).
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicamente.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentados.

## Casos de uso

- Asistente de codigo en local: ejecutar el modelo con `llama-cli -hf Guilo22 --jinja` o mediante Ollama para autocompletado y explicacion de codigo sin conexion, aprovechando la cuantizacion Q4_K_M (4,7 GB) que cabe en GPU de consumo.
- Generacion de codigo en pipelines de desarrollo: integrar el modelo via llama.cpp o Ollama en flujos locales de revision o generacion de fragmentos, manteniendo los datos en la maquina del desarrollador.
- Prototipado de chatbots de programacion: usar el Modelfile de Ollama incluido para levantar una API local compatible con endpoints y probar asistentes conversacionales de codigo.
- Educacion y aprendizaje: desplegar el modelo en equipos portatiles para explicar conceptos de programacion y generar ejercicios, dado su tamano moderado y formato GGUF.
- Evaluacion de ajustes finos: servir como punto de partida para investigadores que quieran comparar el comportamiento de un fine-tuning de Qwen2.5-Coder-7B frente al modelo original en tareas de codigo.
- Despliegue en entornos con restricciones de red: al estar disponible como GGUF y con Modelfile, puede copiarse manualmente a maquinas aisladas para asistencia de codigo sin acceso a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 4,7 GB en disco; se estima un consumo de VRAM en torno a 5-6 GB contando la ventana de contexto, aunque no hay mediciones oficiales publicadas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para la cuantizacion Q4_K_M; en modelos de mayor capacidad (A100, H100) el modelo cabe sobradamente pero no se proporcionan datos de throughput.
- GPU de consumo: cabe en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Guilo22 --jinja`), Ollama (Modelfile incluido) y cualquier runtime compatible con GGUF; no se documenta soporte de vLLM o TGI para este repositorio.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Guilo22 (este modelo) | 7,6B | no disponible | no disponible | GGUF Q4_K_M | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6B | no disponible en esta ficha | Apache 2.0 segun el modelo base original (no verificable aqui) | safetensors, GGUF | Ampliamente disponible en Hugging Face |
| Otros fine-tunes GGUF de Qwen2.5-Coder-7B | 7,6B | segun base | variable | GGUF | Hugging Face |

No se dispone de datos de benchmarks ni de documentacion del ajuste que permitan una comparativa cuantitativa frente al modelo base u otras alternativas. Los valores del modelo base se indican solo como referencia general y no estan confirmados en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del ajuste ni se confirma la del modelo base, por lo que el uso comercial presenta incertidumbre legal y debe verificarse antes de producción.
- Sin documentacion del fine-tuning: se desconoce el dataset, el objetivo del ajuste y si este introduce regresiones respecto al modelo base.
- Idiomas no declarados: no hay informacion sobre el soporte multilingue del ajuste.
- Riesgo de alucinacion: al ser un modelo de codigo de 7B, puede generar APIs o fragmentos inexistentes; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Contexto no documentado: se desconoce la longitud de contexto efectiva del repositorio.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- Sin benchmarks: no existen resultados publicados que permitan comparar su rendimiento con el modelo original.
- Unico archivo cuantizado (Q4_K_M): no se ofrecen otras cuantizaciones (Q5, Q8, FP16) para elegir segun el equilibrio precision/memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Guilo22/Guilo22
- Unsloth (herramienta citada en la model card): https://github.com/unslothai/unsloth
