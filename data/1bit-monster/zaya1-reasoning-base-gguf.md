# 1bit-MONSTER/ZAYA1-reasoning-base-GGUF

## Resumen

ZAYA1-reasoning-base-GGUF es la conversión a formato GGUF del modelo Zyphra/ZAYA1-reasoning-base, publicada por el usuario 1bit-MONSTER. Se trata de un modelo base de razonamiento con arquitectura MoE (mixture of experts) de aproximadamente 8.840 millones de parámetros totales, según los datos de safetensors del modelo original. La conversión es relevante porque el checkpoint original de Zyphra usa un layout estilo Megatron que transformers no puede cargar, y este repositorio proporciona los tensores mapeados al layout estándar de ZAYA mediante un conversor propio.

El repositorio incluye tres archivos: BF16 (para recuantizar), Q8_0 (recomendado por el autor) y Q4_K_M (más pequeño y con pérdida de calidad). La validación se ha hecho con perplejidad en wikitext-2 y divergencia KL frente al BF16, con resultados documentados. El modelo se ejecuta mediante un fork propio de llama.cpp, ya que el llama.cpp upstream no soporta la arquitectura ZAYA.

La licencia es Apache 2.0, heredada del modelo base. El contexto declarado en la ficha del archivo Q4_K_M es de 32.768 tokens, con 40 capas y 16 expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), layout ZAYA con convolución agrupada |
| Parametros totales | 8.840.233.464 (8,84 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (según ficha del Q4_K_M) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base ZAYA1-reasoning-base emplea una arquitectura MoE con 40 capas y 16 expertos, según los metadatos del archivo Q4_K_M, y utiliza una convolución agrupada cuyos pesos el conversor escribe en orden tap-major para que el grafo de llama.cpp los interprete correctamente. El checkpoint original de Zyphra sigue un layout estilo Megatron que transformers no puede cargar; el conversor de 1bit-MONSTER lo remapea al layout estándar de ZAYA. El autor indica que convertir Zyphra/ZAYA1-8B-legacy por esta vía produce tensores byte-idénticos a los de Zyphra/ZAYA1-8B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El modelo es un base model, no un modelo post-entrenado para chat, aunque el autor señala que responde a prompts de chat con su propia plantilla y razona primero. El rope theta es 1e6.

## Capacidades

- Generación de texto y razonamiento: es un modelo base de razonamiento, orientado a producir cadenas de razonamiento antes de la respuesta.
- Conversación: el autor indica que responde a prompts de chat con su propia plantilla, pensando primero.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidades especiales: no se documentan visión ni audio. El tag "conversational" aparece en los metadatos del repositorio.

## Casos de uso

- Investigación sobre arquitecturas MoE: el repositorio permite cargar un MoE de Zyphra en llama.cpp mediante el fork de 1bit-MONSTER, útil para estudiar el comportamiento de la convolución agrupada y el enrutado de expertos en inferencia cuantizada.
- Generación de cadenas de razonamiento en local: al ser un modelo de razonamiento de 8,84 mil millones de parámetros en Q4_K_M (5,57 GB), puede ejecutarse en equipos con GPU de consumo y usarse para experimentar con razonamiento paso a paso sin depender de APIs.
- Recuantización y ajuste de formatos: el archivo BF16 está pensado explícitamente para recuantizar, lo que permite generar nuevas cuantizaciones y medir su divergencia KL frente a la referencia.
- Evaluación de calidad de cuantización: los datos de KLD y coincidencia top-1 publicados sirven como referencia para comparar pipelines de cuantización propios.
- Prototipado en hardware AMD: el autor ha medido rendimiento en Strix Halo (Ryzen AI Max+ 395, Radeon 8060S) con el motor HRX, lo que lo hace adecuado para probar inferencia en GPUs integradas AMD.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, puede servir de punto de partida para ajustes supervisados en dominios concretos, siempre que se resuelva la compatibilidad de formato con las herramientas estándar.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Sí publica métricas de calidad de cuantización y de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Perplejidad wikitext-2, Q4_K_M, Vulkan (Radeon 8060S) | 10,15 ± 0,22 (60 chunks de 512 tokens) |
| Perplejidad wikitext-2, BF16 (16 ventanas de 512 tokens) | 10,49 |
| Perplejidad wikitext-2, ZAYA1-8B post-entrenado (misma prueba) | 32,13 |
| KLD media Q8_0 vs BF16 | 0,0071 |
| Coincidencia top-1 Q8_0 vs BF16 | 95,3 % |
| KLD media Q4_K_M vs BF16 | 0,1451 |
| Coincidencia top-1 Q4_K_M vs BF16 | 80,3 % |
| Throughput pp512 (Strix Halo, HRX, Q4_K_M) | 2.425 ± 273 tok/s |
| Throughput tg128 (Strix Halo, HRX, Q4_K_M) | 113 ± 11,3 tok/s |
| Decodificación en chat, Vulkan (Radeon 8060S) | 89-91 tok/s |

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 9,49 GB y Q4_K_M 5,57 GB en disco; el BF16 requiere aproximadamente el doble del tamaño de los parámetros en memoria.
- GPU recomendadas: el autor ha validado en AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada) y en Vulkan sobre la misma GPU integrada. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: Q4_K_M (5,57 GB) y Q8_0 (9,49 GB) caben en GPUs de consumo con 8-12 GB de VRAM, aunque no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: llama.cpp mediante el fork de 1bit-MONSTER (rama `1bit/hrx-vulkan-patched`) o el motor 1bit (`1bit serve -m ... --device hrx`). El llama.cpp upstream no soporta ZAYA. No se indica soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: 2.425 tok/s en prefill y 113 tok/s en decodificación sobre Strix Halo con HRX; 89-91 tok/s en decodificación de chat sobre Vulkan. La velocidad del Q8_0 en HRX no está medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1-reasoning-base-GGUF (este) | 8,84 mil millones | 32.768 | Apache 2.0 | GGUF | Requiere fork de llama.cpp |
| Zyphra/ZAYA1-reasoning-base | 8,84 mil millones | no disponible | Apache 2.0 | safetensors (layout Megatron) | No carga en transformers |
| Zyphra/ZAYA1-8B | no disponible | no disponible | no disponible | no disponible | Modelo post-entrenado; perplejidad 32,13 en la misma prueba |

No se dispone de datos de benchmarks de tareas para comparar con modelos de la misma categoría (por ejemplo, otros MoE de ~8B). La comparación se limita a las variantes del propio modelo ZAYA1.

## Limitaciones y advertencias

- El modelo es un base model: no está post-entrenado para seguir instrucciones ni para diálogo, aunque el autor indique que responde a prompts de chat con su plantilla.
- La cuantización Q4_K_M presenta una pérdida notable: KLD media de 0,1451 y solo 80,3 % de coincidencia top-1 frente al BF16, por debajo del umbral de calidad del propio autor (KLD ≤ 0,03 y top-1 ≥ 95 %). El autor la describe como "claramente con pérdida".
- Solo el Q8_0 cumple el umbral de calidad declarado por el autor.
- Requiere un fork específico de llama.cpp; el llama.cpp upstream no soporta la arquitectura ZAYA. Esto limita la portabilidad y el soporte de herramientas estándar.
- Los GGUFs deben generarse con el conversor del autor: escribe los pesos de la convolución agrupada en orden tap-major, que es lo que espera el grafo. Conversiones con otras herramientas pueden producir resultados incorrectos.
- Idiomas soportados no declarados; no hay evaluación multilingüe.
- No se han publicado evaluaciones de sesgos, alucinación ni seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del modelo original.
- El modelo tiene 0 likes y 2.061 descargas en el momento de la consulta; es una conversión de terceros, no oficial de Zyphra.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/ZAYA1-reasoning-base-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-reasoning-base
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Pull request del conversor: https://github.com/1bit-MONSTER/llama.cpp/pull/14
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
