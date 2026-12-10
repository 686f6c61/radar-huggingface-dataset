# henry0doll/Sift-3B-GGUF

## Resumen

Sift-3B-GGUF es una distribucion en formato GGUF de un modelo de lenguaje de aproximadamente 3.200 millones de parametros, publicada por el usuario henry0doll en Hugging Face. Por el nombre de los archivos incluidos (`Llama-3.2-3B-Instruct.Q4_K_M.gguf`), se trata de un ajuste fino (finetune) del modelo base Llama-3.2-3B-Instruct de Meta, cuantizado a Q4_K_M y empaquetado para su uso con llama.cpp y Ollama. El autor indica que el ajuste y la conversion se realizaron con Unsloth.

El modelo se presenta como un modelo conversacional (tag `conversational`) orientado a inferencia local y ligera, gracias a su tamano reducido y a su cuantizacion de 4 bits. El repositorio ocupa aproximadamente 2,0 GB, lo que lo hace desplegable en hardware de consumo. No se aportan detalles sobre el dataset de ajuste, el proceso de entrenamiento ni los objetivos concretos del finetune, mas alla de la mencion a Unsloth.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: no hay pipeline declarado, ni licencia, ni idiomas, ni datos de benchmarks. Se trata de un modelo de nicho con cero descargas y cero likes en el momento de la consulta, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama-3.2-3B-Instruct, segun el nombre del archivo) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama-3.2-3B-Instruct soporta 128K tokens, pero no se confirma en esta distribucion) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only, coherente con la familia Llama-3.2-3B-Instruct de Meta, dado el nombre del archivo GGUF incluido (`Llama-3.2-3B-Instruct.Q4_K_M.gguf`). El autor no describe cambios estructurales respecto al modelo base, por lo que se asume que conserva la arquitectura original (atencion con RoPE, GQA y las dimensiones propias de Llama-3.2-3B).

El proceso de ajuste fino se realizo con Unsloth, segun la model card, y posteriormente se convirtio a GGUF. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona unicamente que se ajusto el comportamiento del token BOS para compatibilidad con GGUF, lo que es una modificacion de tokenizacion, no de arquitectura.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio.
- Compatibilidad con llama.cpp y llama-cpp, incluido el flag `--jinja` para plantillas de chat.
- Despliegue sencillo en Ollama mediante el Modelfile incluido.
- Posible soporte de tool calling y plantillas Jinja, heredado del modelo base Llama-3.2-3B-Instruct (no confirmado en esta distribucion).
- Capacidades multilingues: no disponibles.
- Capacidades multimodales: la model card menciona el comando `llama-mtmd-cli` para modelos multimodales, pero no se confirma que este modelo concreto lo sea; el archivo publicado es de texto.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo cabe en 2 GB en cuantizacion Q4_K_M, lo que permite ejecutarlo en portatiles y equipos sin GPU dedicada para pruebas rapidas de prompts y plantillas de chat.
- Chatbot de escritorio integrado en Ollama: el Modelfile incluido facilita el despliegue en un endpoint local compatible con la API de Ollama, util para demos y entornos de desarrollo.
- Generacion de texto asistida en entornos con recursos limitados: al ser un modelo de 3B en 4 bits, puede ejecutarse en CPU con llama.cpp para tareas de redaccion o resumen de baja exigencia.
- Educacion e investigacion sobre finetuning: sirve como ejemplo de pipeline Unsloth + GGUF para estudiar el flujo de ajuste y conversion.
- Pruebas de integracion con llama-cli y llama-mtmd-cli: util para validar plantillas Jinja y el comportamiento del token BOS en herramientas de llama.cpp.
- Evaluacion comparativa de finetunes pequenos: como punto de partida para comparar con otros finetunes de Llama-3.2-3B en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,5 GB en Q4_K_M (tamano del archivo ~2,0 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sift-3B-GGUF | 3.212.749.888 | no disponible | no disponible | GGUF (Q4_K_M) | Hugging Face |
| Llama-3.2-3B-Instruct | ~3.2B | 128K (segun model card oficial) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, Meta |
| Qwen2.5-3B-Instruct | ~3.1B | 32K (128K en variantes Turbo) | Apache 2.0 | safetensors, GGUF | Hugging Face, Alibaba |

La comparativa se limita a modelos de tamano similar; no hay datos de rendimiento de Sift-3B-GGUF que permitan una comparacion cuantitativa. La licencia del modelo no esta declarada, lo que impide confirmar si hereda la licencia de Llama 3.2 o si el autor impone condiciones adicionales.

## Limitaciones y advertencias

- No se declara licencia, lo que impide confirmar el uso comercial y las obligaciones de atribucion.
- No se especifican idiomas soportados; el comportamiento multilingue es incierto.
- No hay datos de benchmarks ni evaluaciones independientes; el rendimiento real es desconocido.
- Al ser un finetune de un modelo de 3B, es probable que presente alucinaciones y limitaciones en razonamiento complejo, aunque no se documenta explicitamente.
- La model card menciona el ajuste del token BOS para compatibilidad con GGUF, lo que puede alterar el comportamiento respecto al modelo base en algunas plantillas.
- El repositorio tiene cero descargas y cero likes, sin senales de validacion por parte de la comunidad.
- No se documenta el dataset de ajuste, por lo que no se pueden evaluar sesgos introducidos durante el finetune.
- La fecha de creacion indicada (2026-12-10) es futura respecto a la fecha actual, lo que sugiere un posible error en los metadatos o una publicacion programada; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/henry0doll/Sift-3B-GGUF
- Unsloth (herramienta de ajuste y conversion): https://github.com/unslothai/unsloth
- Llama-3.2-3B-Instruct (modelo base probable): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
