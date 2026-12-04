# harness-hub/LFM3-1.7B-opencode-GGUF

## Resumen

LFM3-1.7B-opencode-GGUF es la version en formato GGUF de un adaptador LoRA sobre el modelo base LiquidAI/LFM3-1.7B, publicado por el usuario harness-hub. El adaptador se ha entrenado con aprendizaje por refuerzo dentro del agente de programacion OpenCode, con el objetivo de mejorar la capacidad del modelo para resolver tareas de codigo mediante el uso de herramientas (tool calling) en entornos de agente. El resultado declarado por el autor es una mejora de 15,3 puntos en tareas resueltas respecto al modelo base, con un 43 % menos de llamadas a herramientas en las tareas que ambos resuelven.

El artefacto publicado no es un modelo completo, sino un adaptador LoRA en precision F16 que debe cargarse sobre un GGUF del modelo base LFM3-1.7B. El repositorio ocupa aproximadamente 0,1 GB. Aunque el nombre del repositorio sugiere un modelo de 1.7B, el dato real de safetensors del adaptador es de 32.937.472 parametros, coherente con un adaptador LoRA de rango bajo sobre un modelo de ese tamano.

La relevancia de esta ficha reside en que ejemplifica una tendencia practica: adaptar modelos pequenos (1,7B) mediante RL para tareas de agente y distribuirlos como LoRA en GGUF para su uso local con llama.cpp, lo que permite ejecutar un agente de codigo en hardware de consumo. La informacion disponible sobre arquitectura del modelo base, contexto nativo, idiomas y benchmarks es limitada; los datos que no constan se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LFM3-1.7B (arquitectura del base no disponible en la informacion proporcionada) |
| Parametros totales | 32.937.472 (adaptador LoRA, dato real de safetensors); base LFM3-1.7B segun nombre |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en el ejemplo de despliegue con llama.cpp (`-c 65536`); contexto nativo del base no disponible |
| Tipos de cuantizacion | Adaptador en F16; base recomendado Q8_0 (otras cuantizaciones del base no verificadas para este adaptador) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license_name: lfm1.0; license: other) |
| Formato de pesos | GGUF (adaptador LoRA en F16, conversion desde PEFT con `convert_lora_to_gguf.py`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se entreno sobre los pesos BF16 de LiquidAI/LFM3-1.7B mediante aprendizaje por refuerzo dentro del agente de codigo OpenCode (version 1.19.5 en entrenamiento y evaluacion). La model card no detalla el rango del LoRA, los modulos objetivo ni la composicion del dataset de RL; esos datos no estan disponibles en la informacion proporcionada. La conversion a GGUF se realizo con `convert_lora_to_gguf.py` de llama.cpp, especificando el directorio de configuracion del modelo base y salida F16.

La innovacion tecnica destacable es el enfoque de entrenamiento: en lugar de ajuste supervisado clasico, se optimiza la politica del modelo dentro de un bucle de agente real, lo que segun el autor reduce el numero de llamadas a herramientas necesarias para completar tareas. El autor advierte que el adaptador se entreno sobre BF16 y que cuanto mas cerca este la base de esos pesos, mas fiel sera el comportamiento entrenado; por ello recomienda Q8_0 como cuantizacion por defecto.

## Capacidades

- Generacion de texto y resolucion de tareas de codigo dentro de un agente (OpenCode).
- Uso de herramientas (tool calling) en bucle de agente multi-paso, con reduccion declarada del 43 % en llamadas a herramientas en tareas resueltas por ambos modelos.
- Mejora declarada de 15,3 puntos en tareas resueltas respecto al modelo base en la evaluacion original.
- Integracion con servidores compatibles con la API de OpenAI (`/v1`) mediante `llama serve`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo local: cargar el adaptador sobre LFM3-1.7B-Q8_0.gguf con `llama serve` y apuntar OpenCode al endpoint local; adecuado porque el adaptador se entreno especificamente en ese bucle de agente y reduce el numero de llamadas a herramientas.
- Asistente de refactorizacion en el editor: el modelo puede encadenar lecturas de ficheros, ediciones y verificaciones mediante tool calling dentro de una sesion de 65.536 tokens de contexto, suficiente para repos pequenos o medianos.
- Automatizacion de tareas de mantenimiento en CI: ejecutar el agente en un runner con llama.cpp para tareas acotadas (actualizar dependencias, corregir lint, generar parches) donde el coste de API externa no es viable.
- Prototipado de agentes en estaciones de trabajo sin GPU dedicada: al ser un modelo de 1,7B en Q8_0, el binomio base mas adaptador es candidato a ejecucion en CPU o GPU de consumo, lo que facilita experimentar con politicas de agente antes de escalar a modelos mayores.
- Evaluacion de adaptadores LoRA en produccion: sirve como caso de referencia para medir como afecta la cuantizacion del base al rendimiento de un adaptador entrenado en BF16, comparando Q8_0 frente a otras cuantizaciones.
- Educacion y divulgacion: demostrar el flujo completo de entrenamiento con RL en un agente, conversion a GGUF y despliegue local con la API compatible de OpenAI, replicable con hardware modesto.

## Benchmarks y rendimiento

La model card solo aporta dos cifras agregadas de la evaluacion original (vLLM, BF16), no una tabla de benchmarks estandar:

| Metrica | Resultado declarado |
|---|---|
| Tareas resueltas frente al base | +15,3 puntos |
| Llamadas a herramientas en tareas resueltas por ambos | -43 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que el fichero GGUF no se ha reevaluado con llama.cpp y que una base cuantizada alterara los resultados.

## Requisitos de hardware

- VRAM estimada: el adaptador F16 ocupa aproximadamente 0,1 GB; el grueso corresponde al base LFM3-1.7B en Q8_0 (del orden de 2 GB de pesos, estimacion por tamano de parametros, no confirmada en la informacion proporcionada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para base Q8_0 con contexto moderado; A100/H100 no son necesarias para este tamano.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4090 y similares; tambien es viable en CPU, aunque con menor throughput.
- Despliegue: llama.cpp mediante `llama serve` con `--lora`, puerto 8080 y alias `lfm3-harbor-opencode`; cliente OpenCode 1.19.5 configurado como proveedor compatible con OpenAI. vLLM y TGI no se mencionan para esta variante GGUF.
- Contexto en el ejemplo de despliegue: `-c 65536`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada para construir una comparativa fiable. La unica referencia cuantitativa es el propio modelo base:

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-opencode (este adaptador) | 1,7B (base) + LoRA | 65.536 en despliegue de ejemplo | +15,3 puntos en tareas resueltas frente al base; -43 % tool calls | lfm1.0 | GGUF (LoRA F16) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | referencia | lfm1.0 | safetensors, GGUF |
| Otros modelos de agente de codigo de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No reevaluado en GGUF: las cifras de la model card provienen de vLLM en BF16; el fichero GGUF no se ha evaluado con llama.cpp y una base cuantizada desplazara los resultados.
- Es un adaptador, no un modelo autonomo: requiere descargar y servir un GGUF del base LFM3-1.7B; sin el, no funciona.
- Dependencia de la cuantizacion del base: el autor recomienda Q8_0 por ser la mas cercana a los pesos BF16 de entrenamiento; otras cuantizaciones pueden degradar el comportamiento aprendido.
- Licencia lfm1.0: es una licencia propia de LiquidAI con condiciones de uso comercial que deben revisarse antes de produccion; el campo `license: other` en los metadatos exige consultar el texto completo.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue mas alla de lo que ofrezca el base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; como modelo pequeno de 1,7B, la fiabilidad en tareas largas o ambiguas es limitada.
- Entrenado para un agente concreto (OpenCode 1.19.5): el comportamiento puede no transferirse a otros frameworks de agente sin reevaluacion.
- Sin datos de benchmarks estandar ni de latencia/throughput: no es posible estimar coste operativo a partir de la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/harness-hub/LFM3-1.7B-opencode-GGUF
- Adaptador original (PEFT): https://huggingface.co/harness-hub/LFM3-1.7B-opencode
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- OpenCode: https://github.com/sst/opencode
- llama.cpp: https://github.com/ggml-org/llama.cpp
