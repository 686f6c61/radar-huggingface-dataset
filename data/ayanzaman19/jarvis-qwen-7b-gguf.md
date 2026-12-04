# AyanZaman19/jarvis-qwen-7b-gguf

## Resumen

JARVIS-Qwen-7B v2 es un ajuste fino (fine-tune) del modelo Qwen2.5-7B-Instruct, desarrollado por AyanZaman19, orientado a funcionar como asistente de escritorio local con una personalidad concreta: mayordomo británico de humor seco que trata al usuario como "Sir". El modelo se distribuye en formato GGUF cuantizado Q4_K_M (unos 4,5 GB) y está pensado para ejecutarse en LM Studio o llama.cpp sobre GPU de consumo, sirviendo de motor al proyecto complementario "The J.A.R.V.I.S Notch", un hub de comandos para Windows inspirado en la Dynamic Island.

Técnicamente parte de `unsloth/Qwen2.5-7B-Instruct-bnb-4bit` y se entrena mediante QLoRA en dos etapas: una primera mezcla de instrucciones generales y código (procedente de FineTome-100k) con el dataset propio del autor, y un pulido final de 25 pasos a learning rate bajo para fijar la persona. Conserva el soporte nativo de function calling compatible con OpenAI, lo que permite integrarlo en pipelines de herramientas (clima, reproducción multimedia, temporizadores, control del PC, búsqueda web).

Su relevancia es acotada pero clara: es un ejemplo de fine-tune pequeño, reproducible y con licencia Apache 2.0 pensado para asistentes de escritorio con latencia baja (el autor reporta 35-70 tok/s en GPU NVIDIA de consumo) y sin sobrecarga de tokens de razonamiento. No es un modelo de propósito general competitivo, sino un artefacto especializado para un producto concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino QLoRA sobre base 4-bit |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico publicado en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 14,0 GB; archivo Q4_K_M de ~4,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-7B-Instruct (transformer decoder-only con atención completa estándar y proyecciones q/k/v/o/gate/up/down). El ajuste se realiza con Unsloth y `SFTTrainer` de Hugging Face `trl` sobre la variante base cuantizada a 4 bits (`bnb-4bit`), aplicando LoRA con r=16, alpha=16 sobre todas las proyecciones lineales de atención y MLP.

El entrenamiento tiene dos etapas. La primera combina 1.000 conversaciones de instrucción y código de `mlabonne/FineTome-100k` con seis repeticiones del dataset propio `AyanZaman19/jarvis-notch-dataset`, durante una época con LR coseno de 1,5e-4. La segunda es un pulido de 25 pasos con LR 5e-5 exclusivamente sobre el dataset de persona, para consolidar el tono británico seco y el tratamiento "Sir" sin degradar razonamiento ni tool calling. No se documentan número total de tokens, composición detallada del dataset propio ni fases de RLHF/DPO. La innovación destacable es de producto, no arquitectónica: un pipeline de dos etapas que separa capacidades generales de estilo conversacional.

## Capacidades

- Generación de texto conversacional en inglés con persona definida (mayordomo británico, humor seco, trato "Sir").
- Razonamiento e instrucciones generales, heredados del fine-tune sobre FineTome-100k.
- Generación de código a nivel de conversación (incluido en la mezcla de entrenamiento).
- Tool calling / function calling compatible con la API de OpenAI: clima en vivo, reproducción en Spotify y multimedia, temporizadores Pomodoro, recordatorios, control del PC y búsqueda web.
- Integración como backend de agente de escritorio a través de LM Studio (servidor local en `http://127.0.0.1:1234/v1`).
- Respuestas sin tokens de razonamiento explícitos, lo que reduce latencia en inferencia local.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Asistente de escritorio en Windows: el modelo actúa como motor de "The J.A.R.V.I.S Notch", gestionando comandos de voz o texto y despachando acciones al sistema mediante function calling.
- Control de reproducción multimedia: interpreta peticiones como reproducir una canción o pausar Spotify y emite la llamada de herramienta correspondiente, gracias al soporte nativo de tool calling.
- Gestión de recordatorios y temporizadores: crea Pomodoros y avisos con parsing de lenguaje natural en inglés, adecuado por su baja latencia en Q4_K_M.
- Consultas de información en vivo: encadena una llamada de búsqueda web o de clima y resume el resultado en una respuesta breve con el tono de la persona.
- Automatización de tareas del PC: traduce instrucciones en lenguaje natural a llamadas de función para abrir aplicaciones, ajustar volumen u otras acciones expuestas por el hub.
- Demo educativa de fine-tuning con QLoRA: sirve como referencia reproducible de un pipeline de dos etapas (capacidades + persona) sobre Qwen2.5-7B con Unsloth.
- Prototipado de asistentes con personalidad: útil para equipos que quieran evaluar cómo un ajuste de estilo afecta a la calidad conversacional sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta throughput aproximado de 35-70 tok/s en GPU NVIDIA de consumo con Q4_K_M vía LM Studio o llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,5 GB de pesos en Q4_K_M más overhead de contexto y KV cache; en la práctica, entre 6 y 8 GB para contextos moderados.
- GPU recomendadas: cualquier NVIDIA con 8 GB o más (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más; también puede ejecutarse en CPU con llama.cpp a menor velocidad.
- Opciones de despliegue: LM Studio (recomendado por el autor), llama.cpp, y cualquier runtime compatible con GGUF; el servidor local de LM Studio expone API compatible con OpenAI.
- Latencia y throughput: 35-70 tok/s según el autor en GPU NVIDIA de consumo; no se especifica la GPU exacta ni el contexto usado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JARVIS-Qwen-7B v2 | 7,6 B | no disponible | Apache 2.0 | GGUF en HF | Fine-tune de persona para asistente de escritorio |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (modelo base de referencia) | Apache 2.0 | safetensors y GGUF en HF | Base generalista; el contexto exacto del fine-tune no se documenta |
| Llama 3.1 8B Instruct | 8 B | 128.000 tokens | Llama 3.1 Community License | safetensors y GGUF en HF | Alternativa generalista con contexto mayor y licencia con restricciones de uso |
| Mistral 7B Instruct | 7,2 B | 32.000 tokens | Apache 2.0 | safetensors y GGUF en HF | Alternativa generalista con licencia permisiva y amplio ecosistema |

La comparación de rendimiento en benchmarks no está disponible para este fine-tune; los datos de los modelos de referencia corresponden a sus model cards públicas y no se han verificado en esta ficha.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; el uso en castellano u otros idiomas no está soportado y degradará la calidad.
- Dataset de persona muy pequeño (seis repeticiones del dataset propio más 25 pasos de pulido), lo que puede producir sobreajuste al estilo y respuestas repetitivas.
- Riesgo de alucinación inherente a un modelo de 7 B, agravado por el tono de confianza que impone la persona.
- El tool calling depende de que el cliente envíe esquemas de funciones correctos; no hay validación documentada de robustez ante herramientas mal definidas.
- No se documentan sesgos evaluados ni filtros de seguridad específicos; hereda los del modelo base Qwen2.5.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset FineTome-100k tienen sus propias condiciones que conviene revisar antes de producción.
- El repositorio pesa 14 GB para un único archivo Q4_K_M de ~4,5 GB, lo que sugiere artefactos adicionales no descritos; conviene verificar qué se descarga.
- Proyecto de autor individual con 768 descargas y 0 likes: sin garantías de mantenimiento, soporte ni actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/AyanZaman19/jarvis-qwen-7b-gguf
- Dataset de persona: https://huggingface.co/datasets/AyanZaman19/jarvis-notch-dataset
- Dataset de instrucciones: https://huggingface.co/datasets/mlabonne/FineTome-100k
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Aplicación complementaria: https://github.com/ayanzaman1818-cell/The-J.A.R.V.I.S-Notch
- Perfil del autor: https://huggingface.co/AyanZaman19
