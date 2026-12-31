# KawiLM/kawi-100m

## Resumen

Kawi 100M (base) v0.5.0 es un modelo de lenguaje decoder-only de 100,1 millones de parametros entrenado desde cero por KawiLM (Arya Septian Anggara) para tareas de ingenieria de software, programacion e ingenieria informatica. No deriva de ningun modelo ni API previa: tanto la arquitectura como el tokenizer y los pesos son propios, y el entrenamiento cubre 13 lenguajes de programacion, texto tecnico, ingles e indonesio.

El modelo sigue una arquitectura de estilo Llama con 12 capas, dimension 768, 12 cabezas de atencion (4 cabezas KV) y una longitud de contexto de 1024 tokens. Se distribuye como modelo base sin ajuste de instrucciones: su funcion es continuar texto y codigo, no seguir ordenes. Incluye pesos en formato safetensors, exportaciones ONNX (fp32 e int8 dinamica) y soporte de fill-in-the-middle en el tokenizer, lo que permite completar huecos en codigo.

Su relevancia actual es practica para quien trabaja en entornos con recursos limitados o en investigacion reproductible: un modelo pequeno, con licencia Apache 2.0, corpus documentado y evaluacion honesta (loss, bits-per-byte por fuente y pass@1 en HumanEval y MBPP), util como pieza de partida para experimentos de entrenamiento, aprendizaje de tokenizacion de codigo o prototipos en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA) |
| Parametros totales | 100.092.672 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 dinamico (según archivos del repo) |
| Idiomas soportados | code, en, id |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (opset 17 con KV-cache), PyTorch (best.pt) |

Detalles adicionales: 12 capas, dim 768, 12 cabezas de atencion y 4 cabezas KV; tokenizer BPE byte-level de 32.000 tokens con tokens de FIM e interfiles; 10.000 pasos de entrenamiento y 5,24 mil millones de tokens procesados; tamano del repositorio 1,1 GB; 618 descargas y 1 like en el Hub en la fecha de consulta.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con las optimizaciones habituales de la familia Llama: normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU y atencion con query grouping (GQA) con 12 cabezas de query y 4 de clave-valor. El tokenizer BPE byte-level, de 32.000 tokens, se entreno sobre una mezcla de codigo, ingles e indonesio e incorpora tokens especiales para fill-in-the-middle y delimitadores entre archivos; el 50 % de los documentos de codigo se entrenaron con formato FIM.

El corpus de entrenamiento tiene seis componentes documentados: starcoderdata-python-edu con puntuacion educativa >= 3 (18 %), StarCoderData en 12 lenguajes (20 %), commits, issues y notebooks de StarCoderData (7 %), Stack Exchange tecnico y Stack Overflow via Common Pile (15 %), FineWeb-Edu procedente de SmolLM-Corpus (25 %) y FineWeb-2 en indonesio latino mas Wikipedia 20231101.id (15 %). Los datos se decontaminaron frente a HumanEval, MBPP y MMLU de ingenieria mediante coincidencia de 13-gramas. No se menciona uso de RLHF ni DPO: es un modelo base, sin ajuste por preferencias.

## Capacidades

- Continuacion de texto y codigo en 13 lenguajes de programacion, con especial enfasis en Python.
- Fill-in-the-middle (FIM) para completar fragmentos de codigo con huecos, thanks a los tokens dedicados del tokenizer.
- Generacion de texto tecnico y conversacional basico (mencionado en las etiquetas del Hub como "conversational").
- Manejo de contenido de repositorios: commits, issues, notebooks e interfiles.
- Multilingue limitado: ingles e indonesio, ademas de codigo.
- Atencion a contexto corto (1024 tokens) para completar funciones, bloques o fragmentos pequenos.
- No soporta tool calling, function calling ni razonamiento agente en multiples pasos: al ser modelo base no sigue instrucciones ni formatos de llamada.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado de codigo en local: el modelo puede insertar lineas o bloques dentro de un editor o IDE ligero para lenguajes como Python, JavaScript o C, usando el modo FIM y la ventana de 1024 tokens para el fragmento activo.
- Prototipos de asistentes de programacion con recursos muy limitados: con 100 millones de parametros cabe en CPU o en GPUs de 8 GB, de modo que se puede desplegar en portatiles, entornos Raspberry o portatiles de investigacion sin infraestructura externa.
- Generacion de documentacion y comentarios tecnicos en ingles e indonesio: dado un fragmento de codigo o una firma de funcion, el modelo completara con alta probabilidad comentarios y descripciones coherentes con el estilo del corpus.
- Completado de notebooks y analisis de commit/issue: los datos de entrenamiento incluyen commits, issues y notebooks de StarCoderData, por lo que el modelo puede continuar mensajes de issue, fragmentos de diff o celdas de notebook dentro de un flujo de revision.
- Herramienta de investigacion para tokenizacion y entrenamiento reproductible: el repo publica tokenizer, corpus, checkpoints y resultados de evaluacion medidos, lo que permite comparar experimentos de preentrenamiento a pequena escala.
- Filtrado y clasificacion heuristica de texto tecnico: en pipelines de datos se puede usar el modelo base para puntuar o priorizar muestras por perplejidad en bits-per-byte sobre codigo, git, ingles o indonesio, sin necesidad de una API.
- Base para ajuste fino especifico: al ser un checkpoint base con licencia Apache 2.0, es adecuado como punto de partida para un ajuste supervisado por instrucciones (por ejemplo, la version instruct experimental publicada por el autor).

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion del propio autor):

| Metrica | Valor | Notas |
|---|---|---|
| val loss | 2,3367 | split de validacion propio |
| val ppl | 10,35 | split de validacion propio |
| val bpb | 0,8909 | tokens de validacion: 2.001.920 |
| bpb code | 0,5976 | bits-per-byte sobre codigo |
| bpb py | 0,624 | bits-per-byte sobre Python |
| bpb git | 0,757 | bits-per-byte sobre datos git |
| bpb en | 1,1286 | bits-per-byte sobre ingles |
| bpb id | 1,0198 | bits-per-byte sobre indonesio |
| bpb tech | 1,0155 | bits-per-byte sobre texto tecnico |
| HumanEval pass@1 | 0,0 | greedy, no supera ningun test |
| MBPP pass@1 | 0,0039 | greedy |
| MMLU-eng acc_norm | 0,2618 | campo de ingenieria, azar = 0,25 |

Los datos no incluyen comparativas con otros modelos publicados. La interpretacion tecnica es directa: el modelo es competente en continuacion de codigo pero, al ser base y muy pequeno, no resuelve tareas de evaluacion instruccionales como HumanEval o MBPP, cuyos resultados estan esencialmente a nivel de azar.

## Requisitos de hardware

- VRAM para inferencia en fp16: alrededor de 0,2 GB de pesos mas la cache KV para 1024 tokens; el consumo realista con el runtime de Transformers esta en el orden de 0,5-1 GB.
- VRAM en ONNX int8 dinamico: inferior a 0,2 GB de pesos, ejecutable en CPU sin GPU.
- GPU recomendadas: ninguna en particular; el modelo entra en cualquier GPU consumer (RTX 3060/4070/4090) y funciona tambien en CPU. Para entrenamiento o ajuste fino, una GPU con 8-16 GB es suficiente.
- Entornos de despliegue: Transformers, ONNX Runtime (gracias a los archivos onnx/), text-generation-inference y endpoints compatibles (etiquetas del Hub); llama.cpp u Ollama no estan verificados en la informacion disponible.
- Latencia y throughput: no se han publicado medidas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Datos publicados |
|---|---|---|---|---|---|
| Kawi 100M base v0.5.0 | 100.092.672 | 1024 | Apache 2.0 | Codigo multi-lenguaje, en, id, desde cero | loss, bpb, pass@1 |
| Kawi 100M instruct v1.0.0 | no disponible | no disponible | no disponible | Version instruct experimental del mismo autor | no disponible |
| SmolLM-135M | no disponible | no disponible | no disponible | Generico multilingue ligero | no disponible |
| StarCoder2-0.4B / otros code LLM pequenos | no disponible | no disponible | no disponible | Codigo en multiples lenguajes | no disponible |

La informacion proporcionada solo recoge datos detallados del propio Kawi 100M; los modelos comparables no aparecen con cifras en el material de partida y no se inventan aqui. La diferencia principal de Kawi 100M es su enfoque desde cero, con corpus propio de codigo en 13 lenguajes, y su uso de FIM y de evaluación por bits-per-byte por fuente.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no responde a preguntas ni sigue formatos de prompt; solo continua texto y codigo.
- Tamano muy reducido (100 millones de parametros) y entrenamiento con computacion gratuita: el propio autor advierte de errores factuales frecuentes, repeticiones en la generacion y calidad limitada.
- Contexto de solo 1024 tokens, insuficiente para tareas de repositorio completo o conversaciones largas.
- Rendimiento practico en evaluacion de programacion casi nulo (HumanEval pass@1 = 0,0; MBPP pass@1 = 0,0039) y MMLU-eng en el nivel del azar (0,26 frente a 0,25), por lo que no debe usarse para decisiones tecnicas criticas ni como evaluador.
- Idiomas limitados a codigo, ingles e indonesio; no hay cobertura evaluada de castellano ni de otros idiomas.
- Sesgos y alucinaciones potenciales derivados de los corpus publicos usados (StarCoderData, FineWeb-Edu, FineWeb-2, Wikipedia, Stack Exchange); no se documenta un analisis de sesgos.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero los datos derivados de StarCoderData quedan sujetos a los terminos de uso de The Stack y los de Stack Exchange a CC BY-SA, lo que puede imponer obligaciones segun el uso.
- Los archivos de evaluacion (eval.json, summary.json) proceden del propio autor y no estan verificados de forma independiente; los bits-per-byte se calculan sobre su propio split de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KawiLM/kawi-100m
- Version instruct experimental: https://huggingface.co/KawiLM/kawi-100m-instruct
- Corpus de entrenamiento: https://huggingface.co/datasets/KawiLM/kawi-corpus
- Tokenizer: https://huggingface.co/KawiLM/kawi-tokenizer
- Codigo del proyecto: https://github.com/aryasep-a/Kawi
- Perfil del autor en GitHub: https://github.com/aryasep-a
- Perfil del autor en Hugging Face: https://huggingface.co/aryasptn-a
- Portfolio del autor: https://aryaseptian.my.id
- Datasets citados: https://huggingface.co/datasets/bigcode/starcoderdata, https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu, https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus, https://huggingface.co/datasets/common-pile/stackexchange_filtered, https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/wikimedia/wikipedia
