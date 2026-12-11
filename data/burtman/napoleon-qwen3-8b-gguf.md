# burtman/napoleon-qwen3-8b-gguf

## Resumen

Napoleon-qwen3-8b-gguf es un ajuste fino del modelo Qwen/Qwen3-8B realizado por el usuario burtman, orientado a encarnar la persona histórica de Napoleón Bonaparte. El modelo se ha entrenado en dos etapas, SFT y DPO (con beta=0.1), sobre escritos franceses de dominio público del propio Napoleón, y se distribuye cuantizado en formato GGUF Q4_K_M (aproximadamente 5 GB) para inferencia local en Apple Silicon y Ollama.

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros totales, y conserva la licencia Apache 2.0 del modelo base. Su relevancia es acotada: se trata de un experimento de personificación histórica más que de un modelo de propósito general, pensado para conversaciones con una voz y un registro napoleónicos.

La ficha se basa únicamente en los metadatos de Hugging Face y la model card del autor; no se han publicado detalles sobre composición del dataset, hiperparámetros de entrenamiento ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada) |
| Idiomas soportados | no disponible (el ajuste se centra en francés histórico) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5.0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de aproximadamente 8.200 millones de parámetros. Sobre esa base, el autor aplica un ajuste fino en dos fases: primero SFT (supervised fine-tuning) y después DPO (direct preference optimization) con beta=0.1, sobre escritos franceses de dominio público de Napoleón Bonaparte. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset, la mezcla de datos de preferencia ni los hiperparámetros de la fase SFT.

La innovación técnica es limitada: se trata de un ajuste de personalidad estándar sobre un modelo base ya existente, seguido de cuantización Q4_K_M para reducir el peso a unos 5 GB y facilitar la ejecución local. No se documentan técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional con una persona histórica concreta (Napoleón Bonaparte), a partir de un prompt de sistema recomendado incluido en el Modelfile.
- Estilo y registro inspirados en los escritos franceses del personaje, presumiblemente con mezcla de francés e inglés según el prompt.
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite desplegarlo tras una API compatible con el formato de Hugging Face.
- Capacidades heredadas del modelo base Qwen3-8B (razonamiento, código, matemáticas, tool calling) no están verificadas en esta variante y pueden haberse degradado por el ajuste de persona.
- No se documentan capacidades de visión, audio ni modo thinking específico.

## Casos de uso

- Recreación histórica interactiva: el modelo puede mantener conversaciones multi-turno en las que responde como Napoleón, útil para museos, material educativo o experiencias de divulgación histórica.
- Prototipos de chatbots de personaje: sirve como base para aplicaciones de rol conversacional desplegadas localmente con Ollama, sin depender de APIs externas.
- Generación de texto en estilo napoleónico: redacción de discursos, proclamas o correspondencia ficticia con un registro histórico verosímil.
- Experimentación académica sobre personificación: permite estudiar cómo el SFT + DPO moldea el estilo y los sesgos de un modelo base de 8B.
- Demos locales en Apple Silicon: al caber en unos 5 GB en Q4_K_M, puede ejecutarse en un portátil con memoria unificada suficiente para talleres y pruebas sin GPU dedicada.
- Pruebas de alineación y seguridad: útil para analizar cómo un ajuste de persona puede introducir sesgos históricos o afirmaciones no verificadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en Q4_K_M (el repo pesa 5.0 GB); el modelo base sin cuantizar requeriría del orden de 16 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M; RTX 3060/4060 en adelante. Para FP16 haría falta una GPU de 16-24 GB (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en Q4_K_M con 8 GB o más; también en Apple Silicon con memoria unificada de 8-16 GB.
- Opciones de despliegue: Ollama (soporte explícito en la model card), llama.cpp y cualquier runtime compatible con GGUF. vLLM y TGI requerirían pesos en safetensors, no incluidos en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| burtman/napoleon-qwen3-8b-gguf | 8.19B | no disponible | Persona histórica (SFT+DPO) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3-8B | ~8.2B | no disponible | Modelo generalista | Apache 2.0 | safetensors y GGUF en HF |
| Modelos de personaje sobre Llama 3 8B | ~8B | no disponible | Persona / rol | Licencia Llama | múltiples repos en HF |

La comparación con alternativas de personificación es cualitativa: no hay benchmarks publicados que permitan contrastar rendimiento frente a otros ajustes de personaje.

## Limitaciones y advertencias

- Riesgo de alucinación histórica: al ser un ajuste de persona, puede atribuir a Napoleón afirmaciones, citas o hechos no documentados.
- Sesgos del personaje y del corpus: los escritos históricos pueden contener visiones políticas, coloniales o de género problemáticas que el modelo reproduzca.
- Idiomas: no se declaran idiomas soportados; el ajuste se basa en francés histórico, por lo que el rendimiento en castellano u otros idiomas no está verificado.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre derechos de terceros en el corpus de entrenamiento.
- Producción: al ser un experimento con 136 descargas y sin evaluación publicada, no es recomendable para despliegues críticos sin validación previa.
- Solo se distribuye en GGUF Q4_K_M; no hay pesos en safetensors ni otras cuantizaciones en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burtman/napoleon-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
