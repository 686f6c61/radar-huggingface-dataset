# cheeseman182/cheese-1.5-pro

## Resumen

cheese-1.5-pro es un modelo de generacion de texto conversacional de 396,9 millones de parametros entrenado desde cero por el autor independiente cheeseman182. Se trata de un modelo de investigacion de tamano reducido, con arquitectura propia ("Base 3") que no es compatible con `transformers` y que combina capas de atencion con convoluciones causales depthwise como mecanismo alternativo. El modelo esta pensado como experimento academico sobre arquitecturas hibridas y sobre el efecto de un presupuesto de entrenamiento extremadamente limitado.

La relevancia de este modelo es fundamentalmente metodologica: se entreno con aproximadamente 0,39 mil millones de tokens, es decir, cerca de un token por parametro, lo que el propio autor describe como un regimen "starved" (hambriento) que apenas supera a modelos mucho mas pequenos. El modelo base se entreno con JAX sobre un unico chip TPU v5e de Colab, usando FineWeb-Edu para el preentrenamiento y Dolly-15k junto con un pequeno conjunto de personas para el ajuste conversacional.

Se distribuye en formato `.npz` (pesos en NumPy) y en GGUF cuantizado Q8_0 para llama.cpp, con una rama especifica del repositorio de llama.cpp necesaria para cargarlo. La licencia es Apache 2.0, aunque los pesos del ajuste conversacional estan sujetos a CC BY-SA 3.0 por la procedencia de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | "Base 3": hibrida propia con capas alternas de convolucion causal depthwise con compuerta (kernel 4) y atencion grouped-query; MLP con ReLU al cuadrado sin compuerta; RMSNorm; embeddings atados |
| Parametros totales | 396.867.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos completos en `.npz` (float) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 (pesos de chat con obligaciones CC BY-SA 3.0 derivadas de Dolly-15k) |
| Formato de pesos | `.npz` (params.npz), GGUF (Q8_0) |
| Tokenizador | BPE byte-level, vocabulario de 16384 tokens, `<|endoftext|>` = id 0 |
| Contexto de entrenamiento | 2048 tokens |

## Arquitectura y entrenamiento

La arquitectura "Base 3" es completamente personalizada y no es cargable con `transformers`. En lugar de apilar bloques de atencion identicos, alterna cada dos capas: una capa de convolucion causal depthwise con compuerta (kernel de tamano 4) y una capa de atencion grouped-query. Las capas de atencion incorporan QK-norm sin parametros, RoPE en estilo NeoX y un attention sink aprendido de valor cero por cabeza. El MLP usa ReLU al cuadrado sin compuerta, se aplica RMSNorm y los embeddings de entrada y salida estan atados. El tokenizador es un BPE byte-level de 16384 entradas con `<|endoftext|>` en el id 0.

El entrenamiento se realizo en JAX sobre un unico chip TPU v5e de Google Colab. El preentrenamiento uso FineWeb-Edu y el ajuste conversacional (v3) uso Dolly-15k mas un pequeno conjunto de personas y cadenas de personalidad. El presupuesto total de entrenamiento fue de aproximadamente 0,39 mil millones de tokens, lo que equivale a cerca de un token por parametro, un regimen muy por debajo de los 20 tokens por parametro recomendados en la literatura, lo que explica la perdida de validacion de 3,00 reportada por el autor. No se menciona RLHF ni DPO. El autor indica que el codigo fue escrito en su mayoria con asistencia de IA (Claude), mientras que el diseno y los experimentos son propios.

## Capacidades

- Generacion de texto en ingles con formato conversacional (`User: ...\nCheese: ...<|endoftext|>`).
- Conversacion multi-turno: el ajuste v3 maneja aproximadamente 3 o 4 turnos antes de que el modelo derive, segun el autor.
- Manejo de prompts con o sin espacio final.
- Capacidad de seguir cadenas de persona y small talk.
- No soporta system prompts: la plantilla de chat del GGUF los ignora porque el modelo nunca vio uno durante el entrenamiento.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de vision, audio ni modo de razonamiento explicito.
- No dispone de capacidades multilingues: solo ingles.

## Casos de uso

- Investigacion sobre arquitecturas hibridas: el modelo sirve como banco de pruebas para estudiar el intercambio entre capas de atencion y convoluciones causales depthwise en modelos de menos de 500 M de parametros, con codigo de entrenamiento publico en JAX.
- Experimentos de eficiencia en entrenamiento: permite reproducir el regimen de un token por parametro y medir su impacto en la perdida de validacion y en la calidad conversacional, util para calibrar expectativas sobre presupuestos de computo minimos.
- Prototipado de inferencia en CPU sin GPU: el script `cheese15.py` permite ejecutar el modelo en NumPy puro, lo que lo hace adecuado para entornos educativos o de validacion sin acelerador.
- Evaluacion de tokenizadores BPE pequenos: con 16384 entradas y tokenizacion byte-level, es un caso de estudio para medir el efecto del tamano de vocabulario en modelos pequenos.
- Demostraciones de ajuste conversacional de bajo coste: el pipeline Dolly-15k mas personas es reproducible en un solo chip TPU de Colab, util como tutorial de fine-tuning.
- Pruebas de cuantizacion Q8_0 en llama.cpp: el GGUF permite comparar la degradacion de calidad frente a los pesos completos en `.npz` y validar la rama `cheese-arch` del fork de llama.cpp.
- Generacion de texto creativo o de relleno en ingles para tareas no criticas: dado su caracter de modelo de investigacion, puede usarse en demos y pruebas internas donde la precision factual no sea requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es una perdida de validacion de 3,00 tras 0,39 mil millones de tokens de entrenamiento, junto con la observacion cualitativa de que el modelo "apenas supera a flash" (en referencia a un modelo de comparacion no identificado en la ficha).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en pesos completos en float32 (396,9 M de parametros), alrededor de 0,8 GB en float16 y en torno a 0,4-0,5 GB con la cuantizacion Q8_0 del GGUF.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque no aprovecha su capacidad.
- Cabe en GPU consumer y tambien en CPU: el script oficial `cheese15.py` funciona en NumPy puro sin GPU.
- Opciones de despliegue: llama.cpp o LM Studio con la rama `cheese-arch` del fork del autor (no compatible con upstream); inferencia directa con `cheese15.py` en NumPy. No es compatible con vLLM, TGI ni `transformers` por su arquitectura personalizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ajustes de muestreo recomendados por el autor: temperature 0,6-0,7, top-k 40, top-p 0,9, repeat penalty 1,1 y prompt de sistema vacio. Con temperature 1 sin top-p el modelo entra en bucles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad | Notas |
|---|---|---|---|---|---|
| cheese-1.5-pro | 396,9 M | 2048 | Apache 2.0 (chat con CC BY-SA 3.0) | Solo llama.cpp fork `cheese-arch` y NumPy | Arquitectura hibrida propia, 0,39 B tokens de entrenamiento |
| Qwen2.5-0.5B | 494 M | 32 768 | Apache 2.0 | `transformers`, llama.cpp, vLLM, Ollama | Arquitectura transformer estandar, entrenado con billones de tokens |
| SmolLM2-360M | 362 M | 8192 | Apache 2.0 | `transformers`, llama.cpp, vLLM, Ollama | Transformer estandar, entrenado con ~4 T tokens |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | `transformers`, llama.cpp, vLLM, Ollama | Transformer estandar, 3 T tokens de entrenamiento |

La diferencia principal frente a los modelos comparables es doble: la arquitectura no estandar (que impide usar el ecosistema `transformers` y las herramientas de despliegue habituales) y el presupuesto de entrenamiento, dos o tres ordenes de magnitud inferior al de los modelos de tamano similar. En consecuencia, la calidad esperada en tareas abiertas es sustancialmente menor que la de Qwen2.5-0.5B o SmolLM2-360M, aunque el modelo es relevante como objeto de estudio de arquitecturas alternativas.

## Limitaciones y advertencias

- El modelo fue entrenado con solo 0,39 mil millones de tokens, un regimen "starved" que el propio autor reconoce; la perdida de validacion de 3,00 indica una calidad limitada.
- El ajuste conversacional se degrada tras aproximadamente 3 o 4 turnos de conversacion.
- El autor senala explicitamente que el modelo no produce respuestas de "no lo se" a proposito, por lo que alucina con confianza; no es apto para aplicaciones donde la precision factual sea critica.
- Solo soporta ingles; no hay capacidades multilingues.
- No soporta system prompts: la plantilla de chat los ignora porque el modelo nunca vio uno.
- La arquitectura personalizada impide cargarlo con `transformers`, vLLM o TGI; el GGUF requiere una rama especifica del fork de llama.cpp del autor (`cheese-arch`), no la version upstream.
- Los pesos del ajuste conversacional estan sujetos a CC BY-SA 3.0 por derivar de Dolly-15k, lo que puede imponer obligaciones de atribucion y share-alike en obras derivadas, pese a que la licencia declarada del repositorio sea Apache 2.0.
- Con temperature 1 y sin top-p el modelo entra en bucles; es necesario usar los ajustes de muestreo recomendados.
- El codigo fue escrito en su mayoria con asistencia de IA, segun el autor; conviene revisarlo antes de reutilizarlo en produccion.
- No se han publicado benchmarks estandar, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cheeseman182/cheese-1.5-pro
- Repositorio de codigo (entrenamiento e inferencia): https://github.com/thecheesman1/cheese
- Fork de llama.cpp con soporte de la arquitectura `cheese`: https://github.com/thecheesman1/llama.cpp/tree/cheese-arch
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste conversacional: https://huggingface.co/datasets/databricks/databricks-dolly-15k
