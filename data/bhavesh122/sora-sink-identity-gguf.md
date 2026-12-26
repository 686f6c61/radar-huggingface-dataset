# bhavesh122/Sora-Sink-Identity-GGUF

## Resumen

Sora-Sink-Identity-GGUF es un modelo de identidad conversacional de 0,6 mil millones de parametros derivado de Qwen3-0.6B, publicado por el autor bhavesh122 bajo la marca SoraionAI. Se trata de un ajuste fino (fine-tuning) sobre la base Qwen3-0.6B (licencia Apache 2.0) que despues se convirtio a formato GGUF con Unsloth para su ejecucion local con llama.cpp, Ollama o LM Studio. Su proposito no es competir en razonamiento general, sino fijar una identidad concreta: el asistente se presenta como "Sora" y atiende conversaciones en Hinglish (hindi-ingles) y en ingles.

El modelo ocupa un nicho muy especifico: asistentes conversacionales locales de bajo coste computacional que deben mantener una persona definida y responder en dos idiomas. Con unos 596 millones de parametros en los pesos completos y un repositorio de 0,4 GB (que incluye la cuantizacion Q4_K_M), cabe en practicamente cualquier equipo de desarrollo, incluso en CPU.

Su relevancia actual es limitada pero clara para cierto perfil de usuario: sirve como punto de partida para despliegues totalmente locales de un asistente con marca propia, y muestra un flujo de trabajo reproducible (fine-tuning sobre Qwen3-0.6B con Unsloth y conversion a GGUF) que otros pueden replicar. No hay datos publicados sobre evaluacion en benchmarks ni sobre el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B; Qwen3 combina attention clasica y linear attention, aunque la model card no lo detalla) |
| Parametros totales | 596.049.920 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; la base Qwen3-0.6B admite hasta 32.768 tokens, pero el autor no lo confirma para este ajuste) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado: `Qwen3-0.6B.Q4_K_M.gguf`) |
| Idiomas soportados | Ingles y hindi (etiquetas `en`, `hi`; el autor describe un asistente Hinglish + English) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; se incluye un Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer causal decoder-only con aproximadamente 600 millones de parametros y licencia Apache 2.0. El autor realizo un ajuste fino sobre esa base para inculcar una identidad ("Sora", creada por SoraionAI) y reforzar el comportamiento conversacional en Hinglish e ingles. La conversion a GGUF se realizo con Unsloth, que produce pesos cuantizados a Q4_K_M listos para llama.cpp.

No se publica informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO ni tecnicas de alineacion, ni si se utilizo un modo de razonamiento con etiquetas think. Tampoco se indica si el ajuste afecto a la ventana de contexto efectiva o a las capacidades de tool calling de la base. La model card se limita a indicar la base, la herramienta de conversion y los archivos entregados.

## Capacidades

- Generacion de texto conversacional en ingles y hindi/Hinglish, con persona "Sora" y referencias a SoraionAI como creador.
- Capacidad multilingue limitada a dos idiomas: ingles y hindi (con mezcla libre Hinglish).
- Identidad fija: el asistente se presenta como Sora, describe su origen y su proposito sin depender de un prompt de sistema externo.
- Hereda capacidades generales de Qwen3-0.6B (generacion, resumen basico, respuesta a instrucciones), aunque no se documenta su nivel de conservacion tras el ajuste.
- Soporte de tool calling / function calling: no documentado para este ajuste; la plantilla Jinja de la base (`--jinja`) se usa en el ejemplo de llama-cli, pero no hay evidencia publicada de funcionamiento.
- Modo de razonamiento (etiquetas think): no documentado.
- Capacidades de vision o audio: no soportadas.
- Soporte de agentes o razonamiento multi-paso: no documentado.

## Casos de uso

- Asistente conversacional local con marca propia: el modelo mantiene una identidad fija ("Sora") en un despliegue de una sola GPU o incluso CPU, lo que lo hace util para prototipos de productos de chat sin costes de API ni limites de cuota.
- Atencion a usuarios hindiparlantes: responde en Hinglish o hindi dado que el ajuste prioriza esos idiomas, adecuado para demos de soporte bilingue con equipos de bajo presupuesto.
- Desarrollo de pipelines de personalizacion: sirve como ejemplo reproducible de fine-tuning sobre Qwen3-0.6B con Unsloth y exportacion a GGUF, util para articular un flujo de trabajo de modelos conversacionales propios.
- Pruebas de integracion con llama.cpp y Ollama: el repositorio incluye un Modelfile y un ejemplo de `llama-cli -hf ... --jinja`, por lo que funciona como caso de laboratorio para validar herramientas de inferencia local.
- Evaluacion de cuantizacion: el unico archivo publicado es Q4_K_M, y el modelo sirve para medir la degradacion de calidad de ese nivel de cuantizacion en tareas de dialogo breve.
- Educacion y divulgacion sobre LLM pequeños: con 0,6B de parametros y 0,4 GB de repositorio, es asequible para talleres o entornos de formacion donde se busca un asistente con identidad definida en lugar de un modelo generalista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K, ni evaluaciones especificas de calidad de conversacion o de fidelidad de la identidad.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3-0,5 GB con la cuantizacion Q4_K_M publicada (unos 596 millones de parametros en 4 bits, aproximadamente 300-400 MB de pesos). El repositorio completo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; en la practica funciona en GPU integradas, RTX 3060/4060, y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente todas (RTX 40xx, 30xx, incluso dedicadas antiguas y Apple Silicon).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (Modelfile incluido), LM Studio, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles (no hay datos publicados); con 0,6B de parametros en Q4_K_M se espera una generacion por encima de las decenas de tokens por segundo en GPU de consumo y de un orden similar en CPU moderno, aunque el autor no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| Sora-Sink-Identity-GGUF (bhavesh122) | ~596M | no disponible | en, hi (Hinglish) | Apache 2.0 | GGUF (Q4_K_M) | Ajuste de identidad sobre Qwen3-0.6B |
| Qwen3-0.6B (base) | ~600M | hasta 32.768 tokens segun documentacion de la base | multilingue (incluye en, zh, etc.) | Apache 2.0 | safetensors, GGUF | Modelo generalista sin persona fija |
| Qwen3-1.7B | ~1.700M | hasta 32.768 tokens segun documentacion de la base | multilingue | Apache 2.0 | safetensors, GGUF | Mas capacidad con ~3x parametros |
| Llama 3.2 1B | ~1.200M | 128.000 tokens | multilingue | Llama 3.2 Community License | safetensors, GGUF | Requiere comprobar terminos para uso comercial |

La comparativa se limita a modelos de la misma clase (pequeños de 0,6-1,7B) porque no hay otros ajustes de identidad publicados comparables en la informacion disponible. El valor diferencial de Sora-Sink-Identity-GGUF frente a Qwen3-0.6B es unicamente la identidad y el enfoque Hinglish; frente al resto, el menor tamano.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un ajuste sobre 0,6B de parametros, la fiabilidad factual es baja y no hay evaluaciones que la acoten.
- Sesgos conocidos: no documentados; el entrenamiento en Hinglish puede introducir sesgos linguisticos y culturales propios de los datos utilizados, que no se publican.
- Contexto: no se especifica la ventana efectiva tras el ajuste; si el autor no verifico la conservacion de la ventana heredada de Qwen3-0.6B, puede ser menor de lo esperado.
- Idiomas: fuera de ingles e hindi/Hinglish no hay garantia de calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, siempre que se conserve el aviso de licencia; la base Qwen3-0.6B tambien es Apache 2.0, pero conviene revisar las condiciones de la marca "SoraionAI" si se reutiliza la identidad.
- Caveats para produccion: el modelo tiene 60 descargas y 0 likes, sin evaluaciones independientes ni datos de entrenamiento publicos; no debe usarse como componente critico sin validacion propia.
- El ejemplo de `llama-cli` apunta a un repositorio `SoraionAI/...` distinto del repositorio real (`bhavesh122/...`), por lo que la ruta del comando puede no funcionar tal cual.
- Solo se publica una cuantizacion (Q4_K_M); no hay FP16 ni otras variantes para comparar calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bhavesh122/Sora-Sink-Identity-GGUF
- Sitio web del autor/marca: https://www.soraionai.in
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
