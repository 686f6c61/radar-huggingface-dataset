# bahaztariq/qwen2.5-1.5b-customer-support-lora-gguf

## Resumen

El modelo `bahaztariq/qwen2.5-1.5b-customer-support-lora-gguf` es una adaptación mediante LoRA del modelo base Qwen2.5-1.5B-Instruct, especializada en tareas de atención al cliente y distribuida en formato GGUF para su uso con llama.cpp. Lo publica el usuario bahaztariq en Hugging Face, y la conversión a GGUF se ha realizado con la herramienta Unsloth. El modelo cuenta con 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) y un repositorio de 1,0 GB que contiene una única cuantización Q4_K_M.

La relevancia de esta ficha es limitada: se trata de un modelo derivado de un modelo abierto conocido (Qwen2.5-1.5B), con un ajuste fino orientado a un dominio concreto (soporte al cliente) y empaquetado para inferencia local. No hay información publicada sobre el dataset de ajuste, el proceso de entrenamiento, los idiomas soportados ni la licencia, lo que condiciona cualquier evaluación rigurosa.

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención por ventanas deslizantes y contexto nativo de 32.768 tokens, según la documentación pública del modelo base de Alibaba Qwen. Esta ficha distingue explícitamente entre los datos heredados del modelo base y los datos propios del autor, que son escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (dato real de safetensors) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct declara 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el modelo base Qwen2.5 se distribuye bajo Apache 2.0, pero el autor no declara licencia para este derivado) |
| Formato de pesos | GGUF (archivo `Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y ventanas deslizantes en parte de las capas, y un vocabulario de aproximadamente 151.000 tokens. El autor no documenta ningún cambio estructural: el modelo es un ajuste fino mediante LoRA sobre dicho base, posteriormente fusionado y convertido a GGUF con Unsloth.

No se dispone de información sobre el dataset de ajuste, el número de tokens de entrenamiento, la composición de los datos de soporte al cliente, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica el rango del adaptador LoRA, la tasa de aprendizaje ni el número de épocas. La única innovación documentada es la conversión a GGUF con Unsloth, que permite ejecutar el modelo en llama.cpp con soporte de plantilla Jinja (`--jinja`).

## Capacidades

- Generación de texto conversacional orientada a atención al cliente, según el nombre del modelo.
- Razonamiento básico y respuesta a preguntas, heredado del modelo base Qwen2.5-1.5B-Instruct.
- Generación de código y matemáticas a nivel de modelo pequeño (capacidad limitada por el tamaño).
- Soporte de plantilla de chat Jinja en llama.cpp, lo que permite conversaciones multi-turno.
- Capacidades multilingües: no documentadas para este derivado; el modelo base Qwen2.5 soporta varios idiomas, pero el ajuste LoRA puede haber reducido esa cobertura.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la model card.
- No se documenta visión ni audio.

## Casos de uso

- Prototipado de chatbots de soporte al cliente en local: el modelo puede gestionar conversaciones multi-turno con la plantilla Jinja de llama.cpp, adecuado para demos y pruebas de concepto sin depender de la nube.
- Clasificación y enrutamiento de tickets: con un ajuste específico en soporte, puede etiquetar consultas por categoría o urgencia en pipelines internos de bajo coste.
- Respuestas FAQ automatizadas: para preguntas frecuentes con respuestas acotadas, el tamaño de 1,5B permite inferencia rápida en CPU o GPU de gama baja.
- Asistencia a agentes humanos: generación de borradores de respuesta que un operador revisa antes de enviar, aprovechando el ajuste al dominio.
- Despliegue en entornos con recursos limitados: el archivo Q4_K_M de aproximadamente 1 GB cabe en dispositivos con poca memoria, útil para pruebas en portátiles o Raspberry Pi.
- Investigación sobre ajuste fino LoRA: sirve como ejemplo de pipeline Unsloth → GGUF para estudiar cómo se comporta un LoRA de dominio en un modelo pequeño.
- Generación de respuestas en español: solo si se valida empíricamente, ya que la model card no declara idiomas y el ajuste pudo haberse hecho en otro idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de soporte al cliente, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,3 GB con la cuantización Q4_K_M publicada, más overhead del contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3050, RTX 4060, GTX 1660 o superiores son suficientes. Para mayor throughput, A10G o L4.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más; también en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (tras importar el GGUF), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para este archivo.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del contexto. En CPU moderna se espera un throughput de decenas de tokens por segundo para un modelo de 1,5B en Q4_K_M, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bahaztariq/qwen2.5-1.5b-customer-support-lora-gguf | 1,54B | no disponible (base: 32.768) | GGUF Q4_K_M | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | safetensors, GGUF | Apache 2.0 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 131.072 | safetensors, GGUF | Llama 3.2 Community License | Hugging Face |
| google/gemma-2-2b-it | 2,61B | 8.192 | safetensors, GGUF | Gemma Terms of Use | Hugging Face |

El modelo de bahaztariq no aporta métricas que permitan comparar rendimiento; su única ventaja diferencial es el ajuste a soporte al cliente, no verificado. Frente al Qwen2.5-1.5B-Instruct original, este derivado pierde la licencia clara y la documentación, y gana un ajuste de dominio no evaluado.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin verificar los términos; el modelo base es Apache 2.0, pero el autor no confirma la licencia del derivado.
- Sin información sobre el dataset de ajuste: riesgo de sesgos desconocidos y de sobreajuste al dominio de soporte al cliente.
- Riesgo de alucinación inherente a un modelo de 1,5B, especialmente en consultas fuera del dominio de ajuste.
- Idiomas no documentados: no se puede garantizar un rendimiento correcto en castellano sin evaluación previa.
- Contexto no confirmado para este derivado: aunque el base declara 32.768 tokens, el ajuste LoRA y la cuantización pueden alterar el comportamiento en contextos largos.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- La model card contiene un ejemplo de uso con un identificador distinto (`Moussa-Mohammed/...`), lo que sugiere una plantilla copiada y falta de revisión; conviene verificar el comando antes de usarlo.
- Solo se publica una cuantización Q4_K_M; no hay versiones Q8_0, Q5_K_M ni F16 para comparar pérdida de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bahaztariq/qwen2.5-1.5b-customer-support-lora-gguf
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- Repositorio de llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
