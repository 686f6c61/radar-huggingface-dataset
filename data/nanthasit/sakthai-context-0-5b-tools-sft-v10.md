# Nanthasit/sakthai-context-0.5b-tools-sft-v10

## Resumen

SakThai Context 0.5B Tools SFT v10 es un adaptador LoRA de la familia SakThai, desarrollado por Nanthasit (House of Sak), especializado en tool calling (llamada a funciones) y construido sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su propósito es dotar a un modelo de 0,5B parámetros de capacidades fiables de invocación de herramientas mediante ajuste supervisado (SFT) con LoRA, un caso de uso crítico para agentes ligeros y despliegues en el borde (edge).

El modelo se distribuye como adaptador PEFT (no como pesos completos), lo que implica que debe cargarse junto al modelo base Qwen2.5-0.5B-Instruct. La familia SakThai publica puntuaciones externas de BFCL v3 AST (1.240 filas) para comparar versiones; este adaptador concreto v10 no tiene puntuación propia publicada en la información disponible, aunque la versión adyacente 0.5b-tools-sft-v8 registra un 47,6 % en BFCL v3 AST y un 84,4 % en bench-v2 selection.

Es relevante porque demuestra que es posible obtener capacidades de tool calling funcionales en modelos de menos de 1 GB de huella, orientados a entornos con recursos muy limitados donde no caben modelos de 3B o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependerian del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante SFT (Supervised Fine-Tuning) con la libreria TRL sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Al ser un adaptador, no modifica los pesos originales del modelo base, sino que añade matrices de bajo rango que se combinan con ellos en tiempo de inferencia. La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención completa y RoPE.

El entrenamiento se realizó sobre el dataset Nanthasit/sakthai-cycle-suite-v1, un conjunto de datos propio del autor orientado a ciclos de tool calling. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas adicionales como RLHF o DPO. La familia SakThai emplea una nomenclatura de versiones (v1 a v10) con evaluaciones iterativas en BFCL v3 AST y bench-v2, lo que sugiere un proceso de ajuste iterativo guiado por benchmarks, aunque los detalles concretos de cada iteración no están publicados.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling: capacidad principal del adaptador, entrenado específicamente para invocar herramientas y estructurar llamadas a funciones.
- Soporte de agentes y razonamiento multi-paso: orientado a ciclos de invocación de herramientas, aunque la profundidad de razonamiento está limitada por el tamaño de 0,5B.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Agentes ligeros en el borde (edge): el modelo cabe en aproximadamente 1 GB (según la familia, para la versión merged), lo que permite desplegar un agente de tool calling en dispositivos con poca memoria, como Raspberry Pi o móviles, para tareas de automatización doméstica o IoT.
- Enrutamiento de llamadas a APIs en pipelines de bajo coste: el adaptador puede decidir qué función invocar y con qué argumentos en un flujo de automatización, reduciendo el coste frente a modelos de mayor tamaño cuando la tarea es acotada.
- Asistentes de consulta a bases de datos locales: integrado con un esquema de herramientas SQL, el modelo puede generar llamadas estructuradas para recuperar información en aplicaciones de escritorio sin conexión.
- Prototipado rápido de agentes: al ser un adaptador LoRA, permite experimentar con tool calling en un modelo de 0,5B antes de escalar a versiones de 1,5B o 3B de la misma familia, manteniendo el mismo formato de entrenamiento.
- Automatización de tareas de calendario y recordatorios: el modelo puede interpretar instrucciones en inglés y emitir llamadas a funciones de creación de eventos, con latencia muy baja en hardware consumer.
- Filtrado y clasificación con salida estructurada: uso del tool calling para forzar salidas JSON con esquemas definidos en tareas de extracción de información en entornos con restricciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para este adaptador v10 en la información disponible. La familia SakThai publica puntuaciones de BFCL v3 AST (evaluación externa de 1.240 filas) y bench-v2 para otras versiones:

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v4 | 0,5B | Pesos completos | 48,1 % | 83,2 % | 29,3 % |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | 32,0 % |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B | Adaptador LoRA | 47,6 % | 84,4 % | 32,0 % |
| sakthai-context-0.5b-tools-sft-v9 | 0,5B | Adaptador LoRA | 44,2 % | 83,8 % | 30,7 % |
| sakthai-context-0.5b-merged-v9 | 0,5B | Pesos completos | 44,2 % | 83,8 % | 30,7 % |
| sakthai-context-0.5b-tools-sft-v10 (este) | 0,5B | Adaptador LoRA | No disponible | No disponible | No disponible |

Como referencia de la familia, la versión flagship 3b-merged-v6 alcanza un 77,3 % en BFCL v3 AST y un 89,4 % en bench-v2 selection.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el modelo base en cuantización de 4 bits, más el pequeño overhead del adaptador LoRA (el tamaño del repo del adaptador es de 0,0 GB, es decir, unos pocos MB).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3050, GTX 1650 o incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; para producción, fusionar el adaptador con el modelo base (merge) y desplegar con vLLM, llama.cpp u Ollama tras convertir a GGUF. El modelo base Qwen2.5-0.5B-Instruct tiene soporte amplio en estas herramientas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño de 0,5B se espera latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v10 (este) | 0,5B (adaptador LoRA) | No disponible | No disponible | Apache 2.0 | Hugging Face, adaptador PEFT |
| SakThai Context 0.5B Merged v8 | 0,5B | No disponible | 47,6 % | Apache 2.0 | Hugging Face, pesos completos + GGUF |
| SakThai Context 1.5B Tools SFT v7 | 1,5B (adaptador LoRA) | No disponible | 65,6 % | Apache 2.0 | Hugging Face, adaptador PEFT |
| SakThai Context 3B Merged v6 | 3B | No disponible | 77,3 % | Apache 2.0 | Hugging Face, pesos completos + GGUF |

Dentro de la misma familia, el salto de 0,5B a 1,5B supone una mejora de aproximadamente 18 puntos en BFCL v3 AST (47,6 % a 65,6 %), y de 1,5B a 3B otros 11,7 puntos. Este adaptador v10 se sitúa en la gama de 0,5B, orientada a despliegues con menos de 1 GB de memoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado solo en inglés, el rendimiento en otros idiomas será degradado.
- Riesgo de alucinación: elevado en un modelo de 0,5B, especialmente en tool calling con esquemas complejos o argumentos ambiguos; se recomienda validar las llamadas generadas.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto efectiva del adaptador no está confirmada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen2.5-0.5B-Instruct, cuya licencia también debe respetarse.
- Caveats para producción: al ser un adaptador LoRA, requiere cargar el modelo base y aplicar el adaptador; para despliegue con vLLM, llama.cpp u Ollama es necesario fusionar los pesos primero. El repo tiene 16 descargas y 0 likes, lo que indica que es un modelo experimental con poca validación externa. No hay puntuación publicada para la versión v10, por lo que su rendimiento real frente a v8 o v9 no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
- Version merged recomendada de 0,5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Version 1,5B recomendada: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
