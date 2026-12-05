# jjge007/jaaiva-i1

## Resumen

JAAIVA i1 es un modelo de lenguaje de 503 millones de parámetros entrenado desde cero (no es un fine-tune de un modelo existente) en PyTorch por el autor independiente jjge007. Se trata de un GPT clásico con atención causal, normalización pre-LN, QKV fusionado y embeddings atados, pensado como artefacto de investigación y experimentación más que como modelo de producción. La versión publicada aquí es la v2.0.0, distribuida únicamente en formato GGUF f16 para llama.cpp.

El modelo resuelve un problema muy acotado: demostrar que es posible construir un chatbot funcional a pequeña escala partiendo de inicialización aleatoria, con un presupuesto de cómputo modesto (entrenamiento en una única GPU AMD RX 9070 XT bajo ROCm). Su relevancia es educativa y metodológica: documenta de forma transparente el pipeline completo de preentrenamiento y cinco etapas de SFT, incluida una etapa específica de matemáticas elementales.

Las cifras clave son 700.022.784 tokens de preentrenamiento, 25 capas, anchura 1280, 20 cabezas de atención, vocabulario de 8.192 tokens BPE a nivel de byte y una ventana de contexto de solo 1.024 tokens. El autor advierte explícitamente de que el modelo es inestable, alucina y responde con seguridad a preguntas que no sabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (pre-LN, QKV fusionado, MLP con GELU, embeddings atados, posiciones absolutas aprendidas) |
| Parametros totales | 503.377.664 (~503M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | Solo f16 en el repositorio (convertible a otras cuantizaciones GGUF con llama.cpp) |
| Idiomas soportados | Inglés únicamente |
| Licencia | "other" (pesos y código liberados por jjge008; los datasets de entrenamiento tienen licencias propias que deben revisarse) |
| Formato de pesos | GGUF (fichero `jaaiva-i1-503m-f16.gguf`, 0,94 GiB) |
| Capas / cabezas / anchura | 25 / 20 / 1280 |
| Vocabulario | 8.192 tokens (BPE a nivel de byte) |
| Precisión de entrenamiento | bf16 (ROCm en AMD RX 9070 XT) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional de inspiración GPT-2: 25 capas, dimensión de modelo 1280, 20 cabezas de atención, normalización pre-LN, proyección QKV fusionada, MLP con activación GELU, embeddings de entrada y salida atados y codificación posicional absoluta aprendida. El vocabulario es deliberadamente pequeño (8.192 tokens, BPE a nivel de byte), lo que reduce el tamaño de la matriz de embeddings pero limita la eficiencia de tokenización. No incorpora innovaciones como atención lineal, decodificación especulativa ni arquitecturas híbridas SSM.

El preentrenamiento consumió 700.022.784 tokens en 7.121 pasos con batches de 98.304 tokens, optimizador AdamW con decaimiento coseno y precisión bf16. La pérdida de validación final fue 1,4176 (perplejidad 4,13). Sobre esa base se aplicaron cinco etapas de SFT con enmascaramiento de pérdida solo en tokens del asistente: identidad y multi-turno (400 pasos), instrucciones sobre UltraChat y Dolly (2.500 pasos), pulido de identidad (300 pasos), propósito general dirigido sobre 2.643 pares (700 pasos) y una etapa final de matemáticas simples con 4.525 pares generados más repetición de identidad (1.200 pasos). No se aplicó RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con formato de prompt específico basado en tokens especiales (`<|bos|>`, `<|user|>`, `<|assistant|>`, `<|eos|>`, `<|pad|>`).
- Aritmética elemental: sumas y restas de dos dígitos, tablas de multiplicar, divisiones exactas, porcentajes sencillos, conteo de letras, comparaciones y secuencias, dentro de las plantillas vistas en entrenamiento.
- Conversación multi-turno básica, con memoria de identidad (nombre "jaaiva i1" y creador "jjge008").
- Respuestas de conocimiento general limitadas, procedentes de UltraChat, Dolly y otros datasets.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, modo thinking ni system prompt (no existe ranura de sistema en el formato).
- Capacidad multilingüe nula más allá del inglés.

## Casos de uso

- Docencia y divulgación sobre entrenamiento de LLM: el modelo sirve como ejemplo completo y reproducible de un pipeline from-scratch con preentrenamiento y SFT por etapas, útil en cursos y talleres.
- Investigación sobre currículos de SFT: la separación en cinco etapas (identidad, instrucción, pulido, propósito general, matemáticas) permite estudiar cómo cada fase afecta al comportamiento final.
- Experimentos de evaluación de modelos pequeños: su batería fija de 52 prompts y el script `eval_general.py` ofrecen una base para comparar variantes y configuraciones de decodificación.
- Pruebas de integración con llama.cpp y Ollama: al ser un GGUF pequeño (0,94 GiB), es útil para validar pipelines de despliegue, servidores compatibles con la API de OpenAI y flujos de conversión desde checkpoints PyTorch.
- Demostraciones educativas de aritmética elemental: con decodificación greedy y prompts dentro de plantilla, acierta sumas, restas, multiplicaciones y porcentajes simples, lo que sirve para ilustrar límites de generalización.
- Benchmarking de infraestructura en hardware de consumo: su reducido tamaño permite medir latencia y throughput en GPUs modestas o incluso en CPU, sin necesidad de aceleradores de datacenter.
- Prototipado de chatbots de juguete: para entornos controlados donde no se requiere corrección factual y se busca un modelo ligero y autoalojado.

## Benchmarks y rendimiento

El autor publica una batería fija de 52 prompts con decodificación greedy y coincidencia por palabras clave. Los prompts se solapan deliberadamente con los datos de las etapas 4 y 5, por lo que miden capacidad aprendida, no generalización en held-out.

| Categoria | v2.0.0 | v0.2.0 | Base preentrenada |
|---|---|---|---|
| Matemáticas | 9/10 | 1/10 | 1/10 |
| Conocimiento | 8/16 | 7/16 | 2/16 |
| Razonamiento | 1/6 | 1/6 | 1/6 |
| Instrucciones | 4/8 | 4/8 | 1/8 |
| Código | 2/5 | 1/5 | 0/5 |
| Honestidad | 4/7 | 3/7 | 0/7 |
| **Total** | **28/52 (54%)** | 17/52 (33%) | 5/52 (10%) |

Respuestas repetitivas (repetición de trigramas > 20%): 0%. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GiB en f16 (0,94 GiB de pesos más overhead de contexto y KV cache); menos de 0,5 GiB con cuantizaciones de 4 bits generadas por el usuario.
- GPU recomendadas: cualquier GPU con al menos 2 GiB de VRAM; funciona en iGPU y en CPU sin problemas.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050, RTX 4090, así como en Apple Silicon y en Raspberry Pi con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI), Ollama, y cualquier runtime que cargue GGUF. No hay pesos safetensors publicados en este repositorio.
- Latencia y throughput: no se han publicado mediciones concretas en la información disponible; por tamaño, es esperable que supere con holgura los cientos de tokens por segundo en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| JAAIVA i1 (jjge007) | 503M | 1.024 | Inglés | other | GGUF f16 | From-scratch, inestable, sin benchmarks estándar |
| TinyLlama 1.1B | 1.100M | 2.048 | Inglés (principalmente) | Apache 2.0 | safetensors, GGUF | Entrenado sobre 3T tokens, mucho más capaz |
| Qwen2.5-0.5B | 494M | 32.768 | Multilingüe | Apache 2.0 | safetensors, GGUF | Instrucción, tool calling, contexto amplio |
| SmolLM2-360M | 360M | 8.192 | Inglés | Apache 2.0 | safetensors, GGUF | Entrenado con currículo de datos de alta calidad |

La comparativa es desfavorable para JAAIVA i1 en todos los ejes salvo en el interés didáctico de su construcción from-scratch. Frente a modelos de tamaño similar con licencias permisivas y decenas de miles de millones de tokens de entrenamiento, la diferencia en capacidad es de órdenes de magnitud.

## Limitaciones y advertencias

- El propio autor califica el modelo como inacabado e inestable; alucina y responde con seguridad a preguntas erróneas.
- La aritmética fuera de las plantillas simples falla; los problemas verbales largos o novedosos no se resuelven.
- La etapa de matemáticas se generó por plantillas y se solapa con la batería de evaluación, por lo que las puntuaciones publicadas sobreestiman la capacidad real en preguntas nuevas.
- La inferencia GGUF es greedy y en f16, por lo que respuestas aritméticas casi empatadas pueden diferir en una unidad respecto al checkpoint en PyTorch.
- Sin system prompt, sin herramientas, sin recuperación, sin ajuste de seguridad y sin RLHF.
- Solo inglés, contexto de 1.024 tokens y vocabulario de 8.192 tokens, lo que limita la eficiencia y la calidad de la tokenización.
- La licencia "other" exige revisar los términos de los datasets de entrenamiento (UltraChat, Dolly, DailyDialog, PersonaChat, EmpatheticDialogues, BlendedSkillTalk, SODA, WikiText-103, TinyStories, Wikipedia CC BY-SA y FineWeb-Edu ODC-By) antes de cualquier uso comercial.
- No apto para producción ni para aplicaciones donde la corrección factual sea requisito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjge007/jaaiva-i1
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Dataset UltraChat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset Databricks Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
