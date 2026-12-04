# harness-hub/LFM3-1.7B-hermes-GGUF

## Resumen

El repositorio `harness-hub/LFM3-1.7B-hermes-GGUF` contiene un adaptador LoRA en formato GGUF (F16) para el modelo base `LiquidAI/LFM3-1.7B`, entrenado mediante aprendizaje por refuerzo dentro del entorno Hermes Agent de NousResearch. El adaptador está diseñado específicamente para tareas de agentes que requieren uso de herramientas (tool calling) y razonamiento multi-paso, y se distribuye como un fichero LoRA que debe aplicarse sobre una cuantización GGUF del modelo base para funcionar con llama.cpp.

La relevancia del adaptador reside en su mejora medida sobre el modelo base: según la model card, resuelve 16,0 puntos porcentuales más de tareas y realiza un 38 % menos de llamadas a herramientas en las tareas que ambos resuelven. Esto lo convierte en una opción interesante para desplegar agentes ligeros en local con llama.cpp, siempre que se respete el requisito de contexto mínimo de 64.000 tokens que impone Hermes.

El adaptador no incluye pesos completos del modelo: el fichero GGUF es únicamente el delta LoRA en F16. El modelo base LFM3-1.7B pertenece a la familia LFM3 de LiquidAI y se distribuye bajo licencia LFM Open License v1.0, que el autor del adaptador replica como licencia del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer LFM3-1.7B; formato GGUF para llama.cpp |
| Parametros totales | 32.937.472 (dato del adaptador en safetensors; no incluye los pesos del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en el comando de ejemplo de `llama serve`; Hermes requiere al menos 64.000 tokens |
| Tipos de cuantizacion | Adaptador en F16; el modelo base debe servirse en GGUF (se recomienda Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`), heredada del modelo base |
| Formato de pesos | GGUF (adaptador LoRA en F16); el modelo base en GGUF (Q8_0 recomendado) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre el modelo LFM3-1.7B de LiquidAI. Según la model card, fue entrenado con aprendizaje por refuerzo (RL) dentro del entorno Hermes Agent de NousResearch, orientado a tareas de agente con uso de herramientas. No se especifican en la información disponible el rango del LoRA, el número de pasos de entrenamiento, la composición del dataset ni los hiperparámetros del RL.

La conversión a GGUF se realizó con `convert_lora_to_gguf.py` de llama.cpp a partir del adaptador PEFT original, en precisión F16. El adaptador fue entrenado sobre los pesos BF16 del modelo base, por lo que la model card recomienda usar una cuantización cercana a BF16 (Q8_0 como opción por defecto) para acercarse al comportamiento entrenado. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Razonamiento multi-paso orientado a agentes: el adaptador está entrenado específicamente para resolver tareas dentro del bucle de un agente.
- Uso de herramientas (tool calling / function calling): capacidad central del entrenamiento, con reducción del 38 % de llamadas a herramientas en las tareas que el modelo base también resuelve.
- Integración con Hermes Agent: compatible con el protocolo de servidor OpenAI expuesto por `llama serve` (`/v1`).
- Ejecución local con llama.cpp: el adaptador se aplica sobre un GGUF del modelo base mediante el flag `--lora`.
- Gestión de contexto largo: el ejemplo de despliegue configura 65.536 tokens de contexto, suficiente para tareas de agente que acumulan historial y resultados de herramientas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible.

## Casos de uso

- Agentes de automatización local: el adaptador se sirve con `llama serve` y se conecta a Hermes Agent mediante una configuración de proveedor `custom` apuntando a `http://localhost:8080/v1`; adecuado para entornos sin acceso a APIs en la nube.
- Análisis de datos con herramientas: el ejemplo de la model card (`hermes chat -q "Which region had the highest revenue growth in sales.csv?"`) muestra el uso para consultas sobre ficheros CSV mediante herramientas de lectura y cálculo, con contexto suficiente para mantener el historial de la sesión.
- Reducción de coste en llamadas a herramientas: al realizar un 38 % menos de llamadas en tareas compartidas con el modelo base, es adecuado para pipelines de agentes donde cada invocación de herramienta tiene coste o latencia.
- Prototipado de agentes en hardware de consumo: al ser un adaptador de 1,7B en GGUF, permite iterar sobre flujos de agente en una máquina local antes de escalar a modelos mayores.
- Evaluación comparativa de adaptadores: útil para investigadores que quieran medir el efecto del RL en entornos de agente frente al modelo base LFM3-1.7B sin adaptador.
- Despliegue de asistentes con contexto largo: con 65.536 tokens de ventana, puede mantener conversaciones multi-turno con resultados de herramientas acumulados en tareas de investigación o extracción de información.

## Benchmarks y rendimiento

La model card reporta dos métricas relativas al modelo base, pero no publica una tabla de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Resultado |
|---|---|
| Tareas resueltas frente al modelo base | +16,0 puntos |
| Llamadas a herramientas en tareas resueltas por ambos | -38 % |

Advertencia de la model card: estas puntuaciones proceden de la evaluación del adaptador original con vLLM en BF16 y no han sido re-evaluadas a través de llama.cpp; una base cuantizada puede alejar los resultados de los reportados. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador en F16 ocupa del orden de decenas de MB (el repo completo pesa 0,1 GB), y el modelo base de 1,7B en Q8_0 requiere aproximadamente 2 GB, por lo que el conjunto cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en Q8_0; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: sí, cabe en tarjetas de gama media y alta con suficiente VRAM para el GGUF del modelo base; también es viable en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama serve` con `--lora`), Hermes Agent como cliente; no se documenta soporte para vLLM, TGI u Ollama en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-hermes (este adaptador) | 32,9 M (adaptador LoRA) sobre base 1,7B | 65.536 tokens en el ejemplo de despliegue | Agentes y tool calling con RL en Hermes | LFM Open License v1.0 | GGUF en Hugging Face |
| LFM3-1.7B (base) | 1,7B | no disponible | Modelo generalista de LiquidAI | LFM Open License v1.0 | Hugging Face (incluye GGUF) |
| Alternativas de 1-2B para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no ha sido re-evaluado en GGUF: las métricas de la model card provienen de vLLM en BF16, y una base cuantizada puede alterar los resultados.
- El fichero GGUF contiene solo el delta LoRA; no es un modelo autónomo y requiere descargar y servir el GGUF del modelo base LFM3-1.7B.
- Requiere al menos 64.000 tokens de contexto para funcionar con Hermes Agent, lo que limita su uso en configuraciones con ventanas menores.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; conviene revisar el texto completo antes de desplegar en producción.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática en la información disponible.
- El adaptador está especializado en tareas de agente con herramientas; su rendimiento en tareas generales de texto puede no superar al del modelo base.
- El repo tiene un volumen de descargas bajo (600) y pocos likes (11), por lo que la validación comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face del adaptador GGUF: https://huggingface.co/harness-hub/LFM3-1.7B-hermes-GGUF
- Adaptador original (PEFT): https://huggingface.co/harness-hub/LFM3-1.7B-hermes
- Modelo base LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Hermes Agent (NousResearch): https://github.com/NousResearch/hermes-agent
- llama.cpp: https://github.com/ggml-org/llama.cpp
