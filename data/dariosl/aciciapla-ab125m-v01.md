# DarioSL/aciciapla-ab125m-v01

## Resumen

aciciapla-ab125m-v01 es un modelo de lenguaje de 135.285.504 parametros desarrollado por DarioSL como parte de un experimento de investigacion controlado (E-008b) para comparar tokenizers. No es un asistente ni esta pensado para produccion: es una de las ramas de un test A/B en el que la arquitectura y la receta de entrenamiento son identicas y solo cambia el tokenizer, de modo que las diferencias en bits por byte (BPB) puedan atribuirse a este ultimo.

El modelo sigue una arquitectura decoder estilo Llama escrita desde cero, con 768 dimensiones de modelo, 12 capas, 12 cabezas de atencion, contexto de 2048 tokens y un vocabulario de 65.536 tokens. Se entreno durante una pasada sobre aproximadamente 4.000 millones de bytes de texto en polaco (35%), ingles (28%), codigo (25%), trazas de agentes (7%) y matematicas (5%).

Es relevante por su caracter metodologico: publica dos semillas completas y cargables, el checkpoint original de entrenamiento, el codigo que definio el modelo y los resultados por experimento, lo que permite reproducir y auditar la comparacion de tokenizers. No obstante, al ser un modelo pequeno, con entrenamiento breve y sin ajuste por instrucciones ni alineamiento de seguridad, sus salidas pueden ser erroneas, repetitivas u ofensivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (RMSNorm, RoPE, SwiGLU, embeddings atados, sin biases, atencion multi-cabeza sin GQA) |
| Parametros totales | 135.285.504 (84.953.856 fuera de la matriz de embeddings; 50.331.648 compartidos con la capa de salida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (el repo distribuye pesos en safetensors fp32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (LlamaForCausalLM); checkpoint original en final.pt |
| Dimension del modelo (d_model) | 768 |
| Capas | 12 |
| Cabezas de atencion | 12 |
| Dimension feed-forward (d_ff) | 2048 |
| Vocabulario | 65.536 tokens |
| Tokens especiales | `<|bos|>` 65281, `<|eot|>` 65280, `<|pad|>` 65282 |
| Tamano del repo | 2,2 GB |
| Semillas publicadas | 2 (seed 1 en la raiz, seed 2 en subcarpeta seed2/) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer estilo Llama implementado desde cero en `original/model.py`. Emplea RMSNorm con epsilon 1e-5, embeddings rotatorios (RoPE) con theta 10.000, MLP SwiGLU, embeddings de entrada y salida atados y sin terminos de sesgo. La atencion es multi-cabeza clasica (12 cabezas, sin GQA). La conversion a Hugging Face no requirio permutar pesos q/k porque la convencion de rotacion coincide con `rotate_half`; las matrices fusionadas `qkv` y `gate_up` se dividieron en `q_proj/k_proj/v_proj` y `gate_proj/up_proj`. La verificacion en fp32 sobre CPU frente al `LM` original dio una diferencia maxima absoluta de logits de 2,5e-05 (seed 1) y 2,6e-05 (seed 2), con argmax identico en todas las posiciones.

El entrenamiento consistio en una unica pasada sobre 4.000.043.782 bytes de texto, con esta composicion: polaco 35% (FineWeb-2 `pol_Latn` 65% y FinePDFs-edu `pol_Latn` 35%), ingles 28% (FineWeb-Edu), codigo 25% (The Stack smol-xl, 25 lenguajes tras filtro de licencia permisiva y longitud), trazas de agentes 7% (trayectorias de SWE-agent) y matematicas 5% (FineMath 4+). Los documentos se deduplicaron por hash y se filtraron por longitud; el texto de evaluacion (3 MB por dominio) procede de ficheros distintos a los de entrenamiento. Se uso AdamW (betas 0,9/0,95, weight decay 0,1 sin decaimiento en embeddings ni normas), LR pico 6e-4, warmup lineal del 2% y cosine hasta el 10% del pico, clipping de gradiente 1,0, 131.072 tokens por paso (64 secuencias de 2048) y autocast bf16 en A100. Los documentos se empaquetaron como `[BOS] + tokens` sin padding. Resultados: seed 1 con BPB ponderado 1,0513 y seed 2 con 1,0487, ambas con 7096 pasos y 930,1 millones de tokens entrenados por ejecucion, a 4,300 bytes por token sobre el texto de entrenamiento. No se aplico RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva basica en polaco e ingles.
- Modelado de codigo, dado el 25% de codigo en el corpus de entrenamiento (25 lenguajes).
- Exposicion a trazas de agentes (7%) y matematicas (5%), sin que ello implique habilidades de agente o razonamiento matematico fiables.
- Soporte de tool calling / function calling: no disponible (no hay ajuste por instrucciones ni plantilla de chat).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad funcional; solo exposicion a datos de trayectorias durante el preentrenamiento.
- Capacidades multilingues: limitadas a polaco e ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Uso previsto: evaluacion comparativa de tokenizers mediante BPB, no generacion de respuestas utiles.

## Casos de uso

- Comparacion de tokenizers en investigacion: el modelo sirve como rama de un test A/B donde solo cambia el tokenizer, permitiendo atribuir diferencias de BPB a este componente con dos semillas y resultados reproducibles.
- Reproduccion de experimentos de preentrenamiento a pequena escala: con 135M parametros, receta documentada y checkpoints originales, permite replicar el pipeline completo en hardware modesto.
- Estudio de mezclas de datos multilingues (polaco/ingles) y de dominio (codigo, matematicas, trazas de agentes): la composicion exacta del corpus esta documentada con manifiestos y sha256.
- Validacion de conversiones de checkpoints: el repo incluye el `final.pt` original y el codigo de definicion, util para verificar herramientas de conversion a safetensors y a `LlamaForCausalLM`.
- Docencia sobre arquitecturas transformer: al estar escrita desde cero con RMSNorm, RoPE, SwiGLU y embeddings atados, es un ejemplo didactico de implementacion completa.
- Pruebas de infraestructura de inferencia: modelo pequeno y ligero para validar pipelines con transformers o text-generation-inference antes de escalar a modelos mayores.
- Investigacion sobre tokenizacion de codigo y texto polaco: el tokenizer de 64k tokens y su sha256 exacto permiten analizar el impacto del vocabulario en la eficiencia por byte.

## Benchmarks y rendimiento

Los unicos resultados publicados son las metricas de entrenamiento (BPB ponderado) del propio experimento, no benchmarks estandar de capacidad.

| Metrica | Seed 1 | Seed 2 |
|---|---|---|
| BPB ponderado | 1,0513 | 1,0487 |
| Pasos | 7096 | 7096 |
| Tokens entrenados | 930,1 M | 930,1 M |
| Bytes por token (texto de entrenamiento) | 4,300 | 4,300 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 540 MB solo para pesos (135,3M parametros x 4 bytes), mas activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU consumer.
- En bf16/fp16: aproximadamente 270 MB de pesos; en cuantizacion de 8 bits, unos 135 MB (estimaciones teoricas, no publicadas oficialmente).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100 fue la unidad usada en entrenamiento, pero para inferencia basta una GTX 1650, RTX 3060 o superior.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU para pruebas puntuales (la verificacion del autor se hizo en fp32 sobre CPU).
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`); llama.cpp, Ollama o vLLM no se documentan oficialmente, aunque la arquitectura Llama podria requerir conversion manual.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| aciciapla-ab125m-v01 | 135,3 M | 2048 | MIT | Investigacion de tokenizers, sin instrucciones |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2048 | Apache 2.0 | Modelo pequeno de proposito general, con ajuste por instrucciones en variantes |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Preentrenamiento clasico en ingles |
| Pythia-160M (EleutherAI) | 160 M | 2048 | Apache 2.0 | Suite de investigacion con checkpoints intermedios |

La comparacion con estos modelos es solo orientativa: aciciapla-ab125m-v01 no esta disenado para tareas de generacion util, sino para medir el efecto del tokenizer, por lo que no es directamente sustituible por los anteriores en aplicaciones reales. No se dispone de datos de rendimiento comparativo en benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- No es un asistente ni esta pensado para produccion; el propio autor lo indica explicitamente.
- Nunca fue ajustado por instrucciones ni con RLHF/DPO, por lo que no sigue instrucciones de forma fiable.
- No tiene alineamiento de seguridad: las salidas pueden ser erroneas, repetitivas u ofensivas.
- Entrenamiento breve (una pasada, 930,1 M tokens) y tamano reducido (135M), lo que limita severamente la calidad y coherencia del texto.
- Contexto limitado a 2048 tokens.
- Cobertura linguistica restringida a polaco e ingles; no se garantiza comportamiento en castellano.
- Riesgo alto de alucinacion y de degeneracion en generaciones largas.
- Licencia MIT: permite uso comercial segun los terminos, pero el modelo no es adecuado para ello por sus limitaciones tecnicas.
- El tokenizer no anade BOS automaticamente; es necesario prefijar `<|bos|>` manualmente para replicar las condiciones de entrenamiento.
- El `eos_token_id` del config apunta a `<|bos|>` (65281) porque los documentos se separaban con ese token en entrenamiento; el tokenizer mantiene `<|eot|>` como eos, lo que puede generar confusion en pipelines.
- El corpus de entrenamiento no se redistribuye; solo se describen ficheros, revisiones y sha256 en el repo de experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSL/aciciapla-ab125m-v01
- Repositorio de codigo y write-up: https://github.com/DarioRSL/tokenizer-pl-en-4b
- Dataset de resultados de experimentos: https://huggingface.co/datasets/DarioSL/aciciapla-experiments
- FineWeb-2 (corpus polaco): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FinePDFs-edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- The Stack smol-xl: https://huggingface.co/datasets/bigcode/the-stack-smol-xl
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- SWE-agent (trayectorias): https://github.com/SWE-agent/SWE-agent
