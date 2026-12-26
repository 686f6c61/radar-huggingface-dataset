# Nanthasit/sakthai-coder-browser

## Resumen

SakThai Coder Browser es un experimento de ajuste fino (fine-tuning) sobre Qwen2.5-Coder-1.5B-Instruct orientado a ensenar al modelo a emitir acciones de navegador como llamadas a herramientas (tool calling). Lo desarrolla Nanthasit, autor de la familia SakThai, y se publica como pesos fusionados en formato safetensors. El modelo cuenta con 1.543.714.304 parametros y hereda el contexto de Qwen2.5-Coder-1.5B-Instruct (32K tokens segun la documentacion del modelo base, aunque no se explicita en la ficha). La licencia es Apache 2.0 y el unico idioma declarado es ingles.

La relevancia practica de esta ficha es sobre todo de advertencia: el propio autor marca el modelo como roto ("Broken. Do not use") tras comprobar el 31 de julio de 2026 que, en todas las pruebas, producia respuestas vacias o en blanco y ninguna llamada a herramienta valida. La causa del fallo se desconoce; la model card retira explicitamente la hipotesis anterior sobre valores `bias` no nulos en las capas de atencion, que resulto ser incorrecta.

El repositorio incluye datos de entrenamiento, adaptador LoRA y una version GGUF, todos relacionados con este mismo experimento. Para un modelo funcional, el autor remite a SakThai 3B v8.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5, segun tag `qwen2`) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la ficha (existe version GGUF del autor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un ajuste fino de Qwen2.5-Coder-1.5B-Instruct mediante adaptador LoRA (el propio autor referencia `Nanthasit/sakthai-coder-browser-lora` como "la parte que se entreno") y posterior fusion en los pesos base. La tarea de entrenamiento consiste en generar acciones de navegador como llamadas a herramientas (browser-automation, tool-calling). El dataset asociado es `Nanthasit/sakthai-coder-browser`, complementado con `Nanthasit/sakthai-irrelevance-supplement`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los registros de evaluacion se publican en el directorio `.eval_results/` del repositorio, pero no se reflejan cifras concretas en la ficha. El fallo detectado (respuestas vacias y ausencia de tool calls validos) impide considerar el resultado de este pipeline como funcional; el autor sugiere depurar cargando el adaptador directamente sobre Qwen2.5-Coder-1.5B-Instruct y fusionarlo de nuevo con `merge_and_unload()` de PEFT.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Intentos de tool calling / function calling para automatizacion de navegador: **no funcional segun el autor** (ninguna llamada a herramienta valida en las pruebas).
- Mencion explicita de capacidades de browser-automation y tool-calling en los tags, pero sin evidencia funcional en las pruebas del 31 de julio de 2026.
- Idiomas: solo ingles declarado.
- No se documentan capacidades de vision, audio, razonamiento con modo think ni multi-step agentic fuera del tool calling previsto.

## Casos de uso

- **Ninguno en produccion**: el autor indica explicitamente "Broken. Do not use", tras comprobar respuestas vacias y ausencia de tool calls validos en todas las pruebas.
- **Debug de pipelines de fusión LoRA**: el repositorio permite reproducir el flujo de carga de adaptador sobre Qwen2.5-Coder-1.5B-Instruct y comparar respuestas antes y despues de `merge_and_unload()`, lo que resulta util para diagnosticar fallos de fusion.
- **Referencia para datasets de tool calling**: el dataset `Nanthasit/sakthai-coder-browser` y el suplemento de irrelevancia pueden reutilizarse para entrenar otros modelos de automatizacion de navegador, sin depender de estos pesos rotos.
- **Validacion de hipotesis de depuracion**: la correccion de la model card (retirar la atribucion a valores `bias` no nulos) sirve como caso practico para evitar diagnosticos erroneos en modelos Qwen2.5; se documenta el valor medio de la primera capa (~27.7) como referencia para comparar pesos sanos.
- **Base para reentrenamiento**: al ser un fine-tune pequeno (1.5B) sobre una licencia Apache 2.0, es un punto de partida economico para experimentos propios de tool calling; se recomienda partir del adaptador y no de los pesos fusionados.
- **Evaluacion comparativa de modelos rotos**: util como ejemplo de buenas practicas (etiquetado de fallo, registro de evaluaciones, retractacion documentada) en proyectos de investigacion abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor senala que existen registros de evaluacion en `.eval_results/`, pero sin cifras publicadas en la ficha; el unico resultado cualitativo conocidos es que el modelo devolvio sistematicamente respuestas vacias o en blanco y ninguna llamada a herramienta valida en las pruebas del 31 de julio de 2026.

## Requisitos de hardware

- Modelo de ~1.5B parametros en safetensors: el repositorio pesa 6.2 GB.
- VRAM estimada de inferencia (referencia general para 1.5B, no documentada por el autor): aproximadamente 3-4 GB en FP16/BF16; en torno a 1-2 GB con cuantizacion de 4 bits, aunque el modelo **no es funcional**, por lo que estas cifras solo tienen referencia estructural.
- GPU recomendadas: no disponible en la ficha; por tamano cabria en GPUs de consumo tipo RTX 3060 12 GB, RTX 4070, RTX 4090, y en profesionales A100/H100.
- Despliegue: el repo esta etiquetado como compatible con text-generation-inference y endpoints; el autor publico tambien una version GGUF (`Nanthasit/sakthai-coder-browser-gguf`), igualmente rota, para uso con llama.cpp u Ollama.
- Latencia y throughput: no disponibles; no tiene sentido medirlos en un modelo no funcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Coder Browser 1.5B | 1.5B | No disponible en la ficha | Roto: respuestas vacias, sin tool calls validos | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | 1.5B | 32K (segun documentacion del modelo base) | Modelo sano de referencia | Apache 2.0 | Hugging Face |
| SakThai 3B v8.1 (`sakthai-context-3b-merged-v8.1`) | ~3B | No disponible en la ficha | Senalado por el autor como modelo funcional | No disponible en la ficha | Hugging Face |
| SkyReels/Qwen2.5-Coder-1.5B-Instruct finetunes con tool calling | 1.5B | Variable | No evaluado en esta ficha | Segun autor | Hugging Face |

El modelo base Qwen2.5-Coder-1.5B-Instruct y la version funcional SakThai 3B v8.1 son las alternativas directas. No hay benchmarks publicados en la ficha que permitan una comparativa numerica fiable.

## Limitaciones y advertencias

- **Modelo roto**: el autor lo etiqueta con el tag `broken` y advierte "Broken. Do not use" tras comprobar respuestas vacias y ausencia total de tool calls validos.
- **Causa desconocida**: se retira la hipotesis previa sobre valores `bias` en las capas de atencion; se advierte explicitamente de no poner a cero esos valores, ya que el propio Qwen los usa y hacerlo danaria un modelo sano.
- **Idioma**: solo ingles declarado; no se debe asumir soporte multilingue.
- **Riesgo de alucinacion**: no evaluado; no aplica por el estado roto del modelo.
- **Sesgos**: no evaluados.
- **Licencia**: Apache 2.0 permite uso comercial, pero la recomendacion expresa del autor es no desplegarlo en produccion en su estado actual.
- **Versiones relacionadas**: el adaptador (`sakthai-coder-browser-lora`) y la version GGUF (`sakthai-coder-browser-gguf`) comparten el mismo fallo; conviene verificarlo antes de reutilizarlos como base de un nuevo entrenamiento.
- **Contexto y cuantizaciones**: no documentados en la ficha; si se repara el modelo habra que revalidar rendimiento y comportamiento de tool calling antes de integrarlo.

## Enlaces

- Repositorio principal: https://huggingface.co/Nanthasit/sakthai-coder-browser
- Adaptador LoRA: https://huggingface.co/Nanthasit/sakthai-coder-browser-lora
- Version GGUF: https://huggingface.co/Nanthasit/sakthai-coder-browser-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-coder-browser
- Dataset complementario: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo funcional SakThai 3B v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
