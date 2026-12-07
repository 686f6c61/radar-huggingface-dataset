# harness-hub/Inkling-2-Mini-dsh-adapted-GGUF

## Resumen

Inkling-2-Mini-dsh-adapted-GGUF es la conversión a formato GGUF de un adaptador LoRA entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo publica el usuario harness-hub en Hugging Face bajo licencia Apache 2.0. El adaptador está diseñado específicamente para integrarse con DeepSeek Harness (dsh), un entorno de agentes, y se distribuye como un fichero LoRA en F16 que se carga sobre una cuantización GGUF del modelo base mediante llama.cpp.

El modelo resuelve el problema de dotar a un modelo base compacto (13,37 millones de parámetros totales según los safetensors del adaptador) de un comportamiento adaptado al harness de agentes, sin necesidad de redistribuir los pesos completos. La relevancia actual radica en que permite desplegar un agente ligero en local con llama.cpp y tool calling, usando el chat template del modelo base con esfuerzo de razonamiento alto, que es la configuración con la que se entrenó y evaluó el adaptador.

La información pública es escasa: el repositorio GGUF no incluye resultados de benchmarks propios y remite a la model card del adaptador para detalles de entrenamiento y evaluación. No se dispone de datos sobre arquitectura interna, longitud de contexto nativa del modelo base ni idiomas soportados más allá de lo que indique la card del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base thinkingmachines/Inkling-2-Mini; el adaptador es un LoRA) |
| Parametros totales | 13.369.344 (según safetensors del adaptador) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de llama-server con `-c 131072`) |
| Tipos de cuantizacion | LoRA en F16; el modelo base se usa en GGUF Q8_0 en el ejemplo oficial |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA F16, `Inkling-2-Mini-dsh-adapted-lora-F16.gguf`) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. Se ha convertido a GGUF con el script `convert_lora_to_gguf.py` de llama.cpp en el commit `33aeb17f85869279e3821f746bc645357139bc2c`. Se carga sobre una cuantización GGUF del modelo base thinkingmachines/Inkling-2-Mini, por lo que la arquitectura subyacente corresponde a la del modelo base, que no se detalla en la información disponible.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están en la información proporcionada; la card remite explícitamente a la model card del adaptador original (harness-hub/Inkling-2-Mini-dsh-adapted) para resultados y detalles de entrenamiento. El adaptador está orientado a agentes y al entorno DeepSeek Harness, y se entrenó y evaluó con el esfuerzo de razonamiento por defecto del chat template (`high`).

## Capacidades

- Generación de texto y razonamiento con el chat template del modelo base, en modo de esfuerzo de razonamiento alto por defecto.
- Tool calling / function calling: requiere el flag `--jinja` en llama-server para habilitar la plantilla de chat con soporte de herramientas.
- Integración con agentes: pensado para apuntar DeepSeek Harness a un endpoint compatible con la API de OpenAI (`/v1`).
- Ejecución local mediante llama.cpp (llama-server).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles en la información proporcionada.

## Casos de uso

- Agente local de código: desplegar llama-server con el modelo base en Q8_0 y el LoRA, apuntar DeepSeek Harness al endpoint y usar el agente para tareas de edición y navegación de repositorios en local, sin depender de APIs externas.
- Automatización de tareas con tool calling: aprovechar `--jinja` para que el modelo emita llamadas a funciones estructuradas en pipelines de automatización (consulta de APIs, ejecución de comandos controlados).
- Prototipado de agentes multi-paso: usar el modo de razonamiento alto con el que se entrenó el adaptador para cadenas de razonamiento y planificación antes de actuar.
- Evaluación de adaptadores LoRA en llama.cpp: servir como ejemplo reproducible de carga de un LoRA GGUF sobre un modelo base cuantizado para comparar comportamiento frente al modelo sin adaptar.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local con llama.cpp, permite procesar datos sensibles sin salir de la máquina.
- Investigación sobre harness de agentes: estudiar cómo un adaptador específico modifica el comportamiento de un modelo base compacto en tareas de agente, usando DeepSeek Harness como banco de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card indica explícitamente que la versión GGUF no ha sido re-evaluada y remite a la model card del adaptador para los resultados originales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; depende del tamaño real del modelo base Inkling-2-Mini y de la cuantización elegida (el ejemplo oficial usa Q8_0).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el ejemplo oficial usa llama.cpp, que permite ejecución en CPU y GPU, pero no se especifican requisitos.
- Opciones de despliegue: llama.cpp (llama-server) con `--lora` y `--jinja`; DeepSeek Harness como cliente apuntando a `http://localhost:8080/v1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio GGUF no ha sido re-evaluado: el rendimiento del adaptador en formato GGUF puede diferir del medido en el adaptador original.
- Requiere descargar por separado el modelo base GGUF (ggml-org/Inkling-2-Mini-GGUF) y cargar el LoRA encima; no es un modelo autónomo.
- El tool calling depende de `--jinja`; sin ese flag, la plantilla de chat con herramientas no se aplica.
- El adaptador se entrenó y evaluó con esfuerzo de razonamiento `high`; cambiar ese parámetro puede degradar el comportamiento esperado.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar también la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-dsh-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Inkling-2-Mini-dsh-adapted
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- DeepSeek Harness (npm): https://www.npmjs.com/package/@deepseek-ai/dsh
