# chay48/machineone

## Resumen

MachineOne es un modelo de lenguaje experimental de 5.001.696 parámetros publicado por el usuario chay48 bajo licencia MIT. Se trata de un decoder transformer con un esquema de bloques "looped" (reutilización de bloques en varias pasadas) entrenado desde cero dentro del proyecto de investigación Hermes. El autor lo describe explícitamente como "uno de los modelos más tontos de su clase": no es un asistente de propósito general, sino un experimento que documenta qué puede y qué no puede hacer un modelo de escala micro.

El repositorio contiene únicamente la exportación ONNX (unos 25,3 MB) y el tokenizer byte-level BPE de 4.096 tokens. El checkpoint original de PyTorch, los datos de entrenamiento, los checkpoints intermedios y los logs de evaluación no se incluyen. La arquitectura emplea atención causal con grouped-query attention (8 cabezas de query, 2 de KV), RMSNorm, SwiGLU, embeddings atados y un modo de residual que acumula atención sobre el historial de profundidad.

Su relevancia es fundamentalmente didáctica y de investigación: demuestra el ciclo completo de entrenamiento, exportación a ONNX y despliegue en navegador con WebGPU/WASM sin servidor. No compite con modelos de producción ni se recomienda para tareas reales de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer "looped" (Prelude → Core A/B alternados ×3 → Coda), atención causal GQA |
| Parametros totales | 5.001.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (solo se publica el grafo ONNX en float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (phase7.onnx, ~25,3 MB); tokenizer.json |

Otros parámetros de configuración: ancho oculto 288, dimensión de cabeza 36, ancho feed-forward 768, vocabulario 4.096 tokens byte-BPE, dropout 0, pesos de entrada y salida atados, 3 pasadas del núcleo.

## Arquitectura y entrenamiento

MachineOne usa un schedule de decoder "looped": un bloque Prelude, seguido de tres pasadas que alternan Core A y Core B (A-B-A-B-A-B) y un bloque Coda final. Solo existen cuatro bloques distintos que se reutilizan a lo largo de las tres pasadas del núcleo, lo que reduce el número de parámetros manteniendo profundidad efectiva. La atención es causal con grouped-query attention (8 cabezas de query, 2 de KV, dimensión 36), con attention gate habilitado y RMSNorm. El feed-forward es SwiGLU y el residual opera en "full attention over depth history", una variante que acumula información a través de las pasadas del núcleo.

El entrenamiento se realizó en el marco del proyecto Hermes sobre un corpus mixto que combinaba texto inglés estilo TinyStories, WikiText-2, conversaciones, papers de IA/ML, código y tareas sintéticas de razonamiento. La model card indica que el experimento partió de ese corpus mixto, pero el texto se corta y no detalla el número de tokens, la composición exacta ni si hubo RLHF o DPO. La exportación ONNX se generó con el exportador legacy TorchScript (opset 18) y se verificó contra PyTorch con una diferencia máxima absoluta de logits de 6,68e-06 y coincidencia token a token en una continuación greedy de diez tokens. La perplejidad reportada es de 8,4910.

## Capacidades

- Generación de texto corto en inglés con estilo conversacional básico.
- Resolución de algunas tareas sintéticas de razonamiento simples.
- Relleno de máscaras (pipeline declarado: fill-mask).
- Inferencia en navegador mediante ONNX Runtime con WebGPU y fallback a WebAssembly.
- Generación autoregresiva greedy (sin muestreo configurado en el demo, tope de 40 tokens).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fiable.
- Multilingüe: no, únicamente inglés.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Demostración educativa de inferencia en navegador: cargar `phase7.onnx` y `tokenizer.json` en una página estática y ejecutar generación greedy sin servidor, API key ni subida de prompts, útil para enseñar cómo funciona un transformer por dentro.
- Prototipado de pipelines ONNX: servir como caso de prueba mínimo para validar exportadores, opset 18 y comparación de logits entre PyTorch y ONNX Runtime.
- Benchmark de WebGPU frente a WASM: medir latencia de ejecución del mismo grafo en ambos execution providers en distintos navegadores.
- Experimentos de arquitecturas looped: base para estudiar el efecto de reutilizar bloques y del residual sobre el historial de profundidad en modelos de escala micro.
- Generación de texto de relleno en tests: producir continuaciones cortas y deterministas para pruebas de integración de interfaces de chat.
- Docencia sobre tokenización byte-level BPE: usar el tokenizer de 4.096 tokens para ilustrar cómo se segmenta texto inglés en un vocabulario pequeño.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad | 8,4910 |
| Diferencia maxima de logits ONNX vs PyTorch | 6,67572021484375e-06 |
| Coincidencia greedy (10 tokens) | token a token con PyTorch |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 (grafo de ~25,3 MB más activaciones para secuencias de hasta 256 tokens).
- GPU recomendadas: cualquier GPU integrada o dedicada moderna sirve; el demo prioriza WebGPU.
- Cabe en cualquier GPU de consumo y también en CPU; el despliegue principal es el navegador.
- Opciones de despliegue: ONNX Runtime (WebGPU o WebAssembly), servidor estático con `python -m http.server`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El grafo recalcula el prefijo completo en cada token (sin KV cache), por lo que el coste crece con la longitud de la conversación y está limitado a 256 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MachineOne | 5.001.696 | 256 | MIT | ONNX en HF |
| TinyStories-1M (roneneldan) | ~1M | 512 típico | MIT | Pesos en HF |
| TinyLlama-1.1B | 1.100M | 2.048 | Apache 2.0 | Pesos en HF |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Pesos en HF |

La comparación con estos modelos es orientativa por categoría (modelos pequeños), no por rendimiento: no hay benchmarks comunes publicados para MachineOne que permitan una comparación cuantitativa. MachineOne es entre 20 y 200 veces menor que las alternativas citadas y su contexto es mucho más corto.

## Limitaciones y advertencias

- Modelo deliberadamente diminuto: no es un asistente de propósito general y fallará en preguntas de conocimiento, matemáticas o código no triviales.
- Riesgo alto de alucinación y de respuestas incoherentes fuera de los patrones vistos en entrenamiento.
- Contexto máximo de 256 tokens, insuficiente para conversaciones o documentos largos.
- Solo inglés; no hay soporte multilingüe.
- Sin KV cache: el coste de generación crece cuadráticamente con la longitud del prefijo.
- El repositorio no incluye checkpoint de PyTorch, datos de entrenamiento, checkpoints intermedios ni logs de evaluación, lo que impide reproducir el entrenamiento.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías y el modelo no es apto para producción.
- No se documentan sesgos específicos, pero al entrenarse con corpus mixto (TinyStories, WikiText-2, papers, código) puede reflejar los sesgos de esas fuentes.
- El pipeline declarado es fill-mask, aunque el uso documentado es generación autoregresiva; conviene verificar la integración con pipelines estándar de Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chay48/machineone
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
