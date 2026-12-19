# Nanthasit/sakthai-coder-browser-lora

## Resumen

`sakthai-coder-browser-lora` es un adaptador LoRA (PEFT) desarrollado por Nanthasit que especializa a `Qwen/Qwen2.5-Coder-1.5B-Instruct` como agente de automatización de navegador. El adaptador enseña al modelo base a emitir llamadas a herramientas estructuradas para tareas de navegación web: clic, scroll, búsqueda, extracción de contenido e interacción con formularios. No incluye los pesos del modelo base: debe fusionarse sobre Qwen2.5-Coder-1.5B-Instruct antes de la inferencia.

El repositorio ocupa 292,8 MB y se distribuye bajo licencia Apache 2.0. Según la propia model card, el repositorio está **archivado y obsoleto** (deprecated), sustituido por la versión fusionada `sakthai-coder-browser`, y se conserva únicamente por reproducibilidad. Forma parte de la colección SakThai Model Family, orientada a modelos pequeños especializados en tool calling y agentes.

Su relevancia práctica es acotada pero concreta: demuestra cómo un adaptador ligero sobre un modelo de 1.5B parámetros puede especializarse en un dominio de agentes web con un coste de almacenamiento inferior a 300 MB, lo que permite desplegarlo en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1.5B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); requiere fusion con el modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros orientado a generacion de codigo e instrucciones. El entrenamiento del adaptador se realizo mediante SFT (supervised fine-tuning) con la libreria TRL, segun las etiquetas del repositorio.

Los datos de entrenamiento declarados son cuatro datasets del propio autor: `Nanthasit/sakthai-combined-v8`, `Nanthasit/sakthai-combined-v11`, `Nanthasit/sakthai-irrelevance-supplement` y `Nanthasit/cycle-bench`. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el adaptador ensena al modelo a emitir llamadas a herramientas estructuradas para acciones de navegador (click, scroll, search, extract, form interaction), pero no detalla el rango de LoRA, la tasa de aprendizaje ni la configuracion de entrenamiento.

## Capacidades

- Generacion de texto y codigo sobre el modelo base Qwen2.5-Coder-1.5B-Instruct.
- Tool calling y function calling con salidas estructuradas para acciones de navegador.
- Automatizacion web: clic, scroll, busqueda, extraccion de contenido e interaccion con formularios.
- Comportamiento de agente web en un solo paso o en cadenas cortas de acciones.
- Conversacional en ingles.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso extendido.

## Casos de uso

- **Agentes de automatizacion de navegador en entornos controlados**: el adaptador emite llamadas estructuradas a herramientas de navegacion, adecuado para prototipos de scraping guiado o tareas repetitivas de formularios.
- **Prototipado rapido de agentes web en hardware modesto**: al ser un adaptador de 292,8 MB sobre un modelo de 1.5B, permite iterar en GPU de consumo o incluso CPU con cuantizacion.
- **Generacion de scripts de automatizacion**: el modelo puede producir codigo de automatizacion web gracias a su base Qwen2.5-Coder, combinado con las llamadas a herramientas aprendidas.
- **Evaluacion de pipelines de tool calling**: util como caso de estudio para medir precision de llamadas a herramientas con datasets propios como `cycle-bench`.
- **Integracion en flujos de extraccion de datos web**: el modelo puede emitir acciones de extraccion sobre paginas estructuradas en pipelines internos.
- **Investigacion sobre fine-tuning ligero**: sirve como referencia reproducible de SFT con LoRA sobre modelos de codigo pequenos para tareas de agentes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index:

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| tool-calling | cycle-bench | tool-calling-accuracy | 1.0 | Si (segun model-index) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, BFCL, etc.) en la informacion disponible. La model card menciona una tabla comparativa de la familia SakThai con puntuaciones BFCL v3 AST para otros modelos (`3b-merged-v3` con 74,3%, `1.5b-tools-sft-v3` con 61,4%, `0.5b-merged-v8` con 47,6%), pero no asigna una puntuacion BFCL a este adaptador concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 1.5B en precision completa se situa en torno a 3-4 GB, y en cuantizacion de 4 bits alrededor de 1-2 GB (estimacion basada en el tamano del modelo base, no en datos del repositorio).
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en cuantizacion.
- Opciones de despliegue: el adaptador requiere fusion con el modelo base antes de la inferencia; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `sakthai-coder-browser-lora` | 1.5B (base) | LoRA adaptador | No disponible | Apache 2.0 | Archivado / obsoleto |
| `sakthai-context-1.5b-tools-sft-v3` | 1.5B | LoRA adaptador | No disponible | No disponible | Activo (familia SakThai) |
| `sakthai-context-0.5b-merged-v8` | 0.5B | Pesos completos | No disponible | No disponible | Activo (familia SakThai) |
| `Qwen/Qwen2.5-Coder-1.5B-Instruct` | 1.5B | Pesos completos | No disponible | Apache 2.0 | Modelo base |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada, salvo las puntuaciones BFCL v3 AST de la familia SakThai mencionadas en la model card (que no incluyen a este adaptador).

## Limitaciones y advertencias

- **Repositorio obsoleto**: la model card indica explicitamente que esta archivado y sustituido por `sakthai-coder-browser` (fusionado); se mantiene solo por reproducibilidad.
- **Requiere fusion**: no es un modelo autonomo; hay que fusionar el adaptador con Qwen2.5-Coder-1.5B-Instruct antes de usarlo.
- **Solo ingles**: el modelo esta etiquetado unicamente para ingles.
- **Riesgo de alucinacion**: como modelo de 1.5B especializado en tool calling, puede emitir llamadas a herramientas inexistentes o con parametros incorrectos fuera del dominio de entrenamiento.
- **Benchmark limitado**: el unico resultado declarado (1.0 en cycle-bench) procede de un dataset del propio autor y no esta contrastado con benchmarks externos como BFCL.
- **Sesgos**: no se documentan analisis de sesgos en la informacion disponible.
- **Uso comercial**: la licencia Apache 2.0 permite uso comercial, pero el estado de archivado desaconseja su uso en produccion frente a la version fusionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-coder-browser-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v8
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v11
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/cycle-bench
