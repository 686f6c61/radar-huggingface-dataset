# Aitherium/AitherGale-422B-PTQ1_0

## Resumen
AitherGale-422B-PTQ1_0 es una cuantización experimental del modelo Mistral 5 Flash (NemoChonk-Flash-422B-A24B-Preview) publicada por Aitherium dentro de su familia Aither. Se trata de un modelo MoE de 422.100 millones de parámetros totales con 24.100 millones activos, 512 expertos enrutados y 1 millón de tokens de contexto, con capacidad nativa de visión. El objetivo de esta variante es reducir el peso del modelo a 101,105 GiB (108.561.018.048 bytes en 9 shards) para que quepa en hardware de 128 GB como un DGX Spark o un Mac Studio de 128 GB.

La relevancia de esta ficha radica en que es un artefacto de investigación sin calibrar: aplica cuantización ternaria RTN uniforme de 1,75 bits por peso a los 512 expertos enrutados sin rotación de Hadamard ni calibración Hessian/imatrix, y no ha superado todavía la validación KLD en vivo. El propio autor advierte de que la variante hermana AitherGale-95B con el mismo esquema degradó tareas de código y razonamiento con un RMSE de entre el 44 % y el 47,5 % en los expertos enrutados. Por tanto, debe considerarse una pieza de investigación, no un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención, capas SSM e Hyper-Connections (arquitectura nemochonk heredada de Mistral 5 Flash) |
| Parametros totales | 422,1 B |
| Parametros activos | 24,1 B |
| Longitud de contexto | 1 M tokens |
| Tipos de cuantizacion | Ternaria 1,75 bpw RTN (TYPE_PTQ1_0) en expertos enrutados; Q8_0 en proyecciones de atención/GDP/shared/latent; Q6_K en token_embd y output; F32 en normas, router gates, Hyper-Connections y parámetros SSM |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (9 shards, 101,105 GiB) + proyector de visión GGUF Q8_0 (1,729 GiB) |

## Arquitectura y entrenamiento
El modelo base es mistralai/NemoChonk-Flash-422B-A24B-Preview, un MoE con 37 bloques y 512 expertos enrutados, 422,1 B de parámetros totales y 24,1 B activos por token. La arquitectura combina atención 2D con proyecciones GDP, shared y latent, parámetros SSM y Hyper-Connections (hc_*), con soporte nativo de visión mediante un proyector multimodal. El contexto declarado es de 1 millón de tokens.

Esta variante PTQ1_0 no ha sido reentrenada: es una cuantización post-entrenamiento aplicada con el script deepseek_v4_quantizer.py (modo ptq1_0) sobre el GGUF de ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF, con un tiempo de proceso de 1809,54 s en CUDA. La cuantización ternaria uniforme de 1,75 bpw se aplica a los 512 expertos enrutados sin rotación de Hadamard ni calibración Hessian/imatrix; el tronco protegido (proyecciones de atención, router gates, normas, Hyper-Connections y SSM) se mantiene en Q8_0, Q6_K o F32 según el tensor. El resultado es un cuerpo de 101,105 GiB, 49,15 GB más pequeño que el IQ2_M upstream (157,71 GB) y frente a los 255 GB del MXFP4 original.

## Capacidades
- Generación de texto y razonamiento de nivel frontera heredados del modelo base Mistral 5 Flash, sujetos a la degradación introducida por la cuantización ternaria sin calibrar.
- Capacidad multimodal de imagen a texto mediante el proyector AitherGale-422B-mmproj-Q8_0.gguf.
- Contexto de 1 millón de tokens, adecuado para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en esta variante).
- Razonamiento multi-paso y uso como agente, condicionado a la calidad efectiva tras la cuantización.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Integridad verificada: los 9 shards GGUF, el SHA-256 reensamblado y las cabeceras de tensores están verificados bit a bit.

## Casos de uso
- Investigación en cuantización extrema: sirve como banco de pruebas para medir el impacto de la cuantización ternaria RTN de 1,75 bpw en un MoE de 422 B, comparando KLD y precisión frente a variantes como MixedV3-Hadamard o PTQ2_0.
- Evaluación de hardware de 128 GB: permite validar el despliegue de un MoE de 422 B en un DGX Spark o Mac Studio de 128 GB, un escenario que con MXFP4 (255 GB) o IQ2_M (158 GB) no cabe en una sola máquina.
- Experimentos de visión a texto: con el proyector mmproj Q8_0 se pueden probar tareas de descripción de imágenes y VQA en entornos de investigación, siempre que se acepte la degradación de calidad.
- Benchmarking de runtime: útil para probar la rama ggml-org/llama.cpp#35028 (grafo nemochonk) y el runtime personalizado PTQ1_0/LB2_BIN, midiendo tok/s en decodificación batch=1.
- Docencia y divulgación: ejemplo práctico de compromisos entre tamaño, precisión y calibración en modelos MoE masivos.
- Prototipado interno no crítico: tareas de generación de texto o resumen en las que el coste de un error de calidad sea bajo y se priorice la huella de memoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica que la validación KLD en vivo y las métricas de decodificación batch=1 están pendientes de integrar la rama ggml-org/llama.cpp#35028 en su runtime personalizado. Como referencia cualitativa, la variante hermana AitherGale-95B con el mismo esquema PTQ1_0 sin calibrar mostró un RMSE del 44–47,5 % en expertos enrutados y degradó código y razonamiento.

## Requisitos de hardware
- VRAM/RAM estimada: 101,105 GiB para los pesos GGUF en 9 shards, más 1,729 GiB del proyector de visión Q8_0; el autor apunta a un único DGX Spark de 128 GB o un Mac Studio de 128 GB.
- GPU recomendadas: hardware de 128 GB de memoria unificada o VRAM (DGX Spark, Mac Studio 128 GB); no se indica compatibilidad con A100, H100 o RTX 4090 en la información disponible.
- GPU de consumo: no cabe en GPUs de consumo de 24–48 GB; el tamaño de pesos supera ampliamente esa horquilla.
- Despliegue: GGUF con llama.cpp; requiere la rama ggml-org/llama.cpp#35028 (grafo nemochonk) y el runtime personalizado PTQ1_0/LB2_BIN del autor. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; las métricas de decodificación batch=1 están pendientes de publicación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| AitherGale-422B-PTQ1_0 (este) | 422,1 B / 24,1 B activos | 1 M | Ternaria 1,75 bpw RTN sin calibrar | Mistral 5 Ecosystem Open-Weight | Artefacto de investigación, KLD pendiente |
| AitherGale-422B-MixedV3-Hadamard | 422,1 B / 24,1 B activos | 1 M | H_128 + PTQ2_0/PTQ2_A32/MXFP4, sin ternaria | Mistral 5 Ecosystem Open-Weight | Requiere awzeal-core LB2_BIN |
| NemoChonk-Flash-422B-A24B-Preview (base) | 422,1 B / 24,1 B activos | 1 M | MXFP4 (255 GB) / IQ2_M (158 GB) | Mistral 5 Ecosystem Open-Weight | Preview upstream |
| AitherApex-552B-1214-MixedV3-Hadamard | 552 B | no disponible | Mixta con Hadamard | Mistral 5 Ecosystem Open-Weight | Flagship con KLD 0,0884 y 88,28 % Top-1 |

## Limitaciones y advertencias
- Cuantización sin calibrar: la ternaria RTN uniforme de 1,75 bpw sobre los 512 expertos enrutados, sin rotación de Hadamard ni imatrix, degrada código y razonamiento; en la variante hermana de 95 B el RMSE en expertos enrutados fue del 44–47,5 %.
- Sin validación KLD en vivo: el autor no ha publicado la puerta KLD ni métricas de decodificación, por lo que la calidad real está sin verificar.
- Runtime incompleto: requiere la rama ggml-org/llama.cpp#35028 y el runtime personalizado PTQ1_0/LB2_BIN; no funciona con llama.cpp estándar.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License permite uso local, benchmarks y productos embebidos, pero el alojamiento como Model-as-a-Service API independiente exige licencia comercial de Mistral.
- Riesgo de alucinación: no cuantificado en esta variante; la degradación de la cuantización puede agravarlo.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Uso recomendado por el propio autor: evitar esta variante para código diario; para Mistral 5 en llama.cpp estándar, usar el modelo upstream.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/Aitherium/AitherGale-422B-PTQ1_0
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- GGUF upstream: https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante recomendada: https://huggingface.co/Aitherium/AitherGale-422B-MixedV3-Hadamard
- Flagship AitherApex: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- AitherApex PTQ1_0: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
- AitherZeal-35B: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- AitherBits-4B-v3-Omni: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Proyector de audio: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Blog del autor: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Forge: https://app.aitherium.com/forge/models
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
