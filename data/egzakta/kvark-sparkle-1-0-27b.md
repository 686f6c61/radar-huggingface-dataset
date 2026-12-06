# Egzakta/Kvark-Sparkle-1.0-27B

## Resumen

Kvark-Sparkle-1.0-27B es un ajuste fino (finetune) del modelo Qwen3.8-27B desarrollado por Egzakta, orientado a reducir de forma drastica la longitud de las cadenas de razonamiento sin sacrificar precision. El modelo mantiene intacta la arquitectura del modelo base (un transformer hibrido con 64 capas, de las cuales 48 usan atencion lineal y 16 atencion completa) y anade un entrenamiento especifico sobre datasets de matematicas, instrucciones y generacion de codigo para producir respuestas mas concisas en modo thinking.

La propuesta de valor es concreta: segun los datos declarados por el autor, Sparkle responde en aproximadamente la mitad de tiempo que Qwen3.8-27B con una precision practicamente identica en GPQA Diamond (89,3 frente a 89,4) y AIME (93,3 frente a 94,0), y mejora en LiveCodeBench (82,7 frente a 77,3). El ahorro viene de recortar los tokens de razonamiento entre un 60 % y un 62 % en tareas cientificas y matematicas.

El modelo tiene 27.356.728.560 parametros reales (27,8B en BF16), una ventana de contexto nativa de 262.144 tokens, codificador de vision de 27 capas y una cabeza MTP (multi-token prediction) heredada del base que habilita decodificacion especulativa. Se distribuye bajo licencia Apache 2.0 en BF16, FP8 y GGUF, lo que facilita su despliegue tanto en vLLM como en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (Qwen3.8-27B sin modificar): 64 capas, 48 de atencion lineal y 16 de atencion completa |
| Parametros totales | 27.356.728.560 (27,8B en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; evaluado hasta 64k |
| Tipos de cuantizacion | BF16, FP8, GGUF (Q8_0 hasta IQ4_XS) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y FP8), GGUF |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.8-27B: 64 capas con atencion hibrida, donde solo 16 capas de atencion completa almacenan KV cache (64 KiB por token en BF16, 32 KiB en FP8), lo que reduce drasticamente el coste de memoria en contextos largos. La dimension oculta es 5.120, el vocabulario de 248.320 tokens y la atencion completa usa 24 cabezas de consulta con 4 cabezas clave-valor y dimension de cabeza 256. Incorpora un codificador de vision de 27 capas, por lo que el pipeline es image-text-to-text. La cabeza MTP de una capa se mantiene del modelo base y se emplea para decodificacion especulativa.

El ajuste fino se realizo sobre una mezcla de datasets publicos: DeepMath-103K (matematicas), IF_multi_constraints_upto5 (seguimiento de instrucciones con multiples restricciones), SuperGPQA (preguntas cientificas de nivel avanzado) y LiveCodeBench code_generation_lite (generacion de codigo competitivo). La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta de la mezcla, ni si se aplicaron tecnicas de RLHF o DPO; esa informacion figura como no disponible.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con cadenas de razonamiento notablemente mas cortas que el modelo base.
- Razonamiento matematico de competicion (entrenado con DeepMath-103K y evaluado en AIME).
- Generacion de codigo, con mejora declarada sobre el base en LiveCodeBench.
- Seguimiento estricto de instrucciones con multiples restricciones (IFEval).
- Comprension de imagenes y texto (image-text-to-text) gracias al codificador de vision de 27 capas.
- Decodificacion especulativa mediante la cabeza MTP heredada del base.
- Soporte de contexto largo: hasta 262.144 tokens nativos, evaluado hasta 64k.
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- Tool calling y function calling: no se documenta explicitamente en la informacion disponible.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede resolver preguntas de nivel doctorado (GPQA Diamond) con cadenas de razonamiento de unos 3.100 tokens de mediana, lo que lo hace viable en asistentes de investigacion donde la latencia importa.
- Generacion de codigo en produccion: su rendimiento en LiveCodeBench (82,7 pass@1) y su capacidad de contexto largo permiten integrarlo en pipelines que necesitan entender repositorios extensos y generar parches.
- Tutoria matematica interactiva: con AIME en 93,3 y razonamientos un 62 % mas cortos que el base, es adecuado para aplicaciones conversacionales donde el usuario espera respuestas en segundos.
- Procesamiento de documentos largos con imagenes: la ventana de 262k tokens y el codificador de vision permiten analizar informes, articulos o capturas en una sola pasada.
- Agentes de codigo en CI/CD: la cabeza MTP permite decodificacion especulativa, acelerando la generacion en entornos con vLLM y GPUs de datacenter.
- Cumplimiento estricto de instrucciones en backends: IFEval de 91,3 con solo 470 tokens de razonamiento de mediana lo hace apto para tareas de extraccion y formateo donde el coste por token es critico.
- Despliegue en hardware de consumo: las variantes GGUF (15,3 a 29,0 GB) permiten ejecutarlo en estaciones con una sola GPU de 24 GB o en configuraciones CPU+GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). Ambos modelos con pesos FP8, thinking activado, limite de 64k tokens y los mismos prompts; temperatura 1.0, top_p 0.95, top_k 20.

| Benchmark | Sparkle | Qwen3.8-27B | Diferencia | Tokens de razonamiento (mediana) Sparkle | Qwen | Recorte |
|---|---|---|---|---|---|---|
| GPQA Diamond (198 items x 5 semillas) | 89,3 | 89,4 | −0,1 [−1,9; +1,8] | 3.122 | 7.854 | −60 % |
| AIME 2025-2026 (60 problemas x 5 semillas) | 93,3 | 94,0 | −0,7 [−3,3; +2,0] | 5.502 | 14.318 | −62 % |
| LiveCodeBench v6 (50 problemas x 3 semillas) | 82,7 | 77,3 | +5,3 | 6.664 | 19.950 | −67 % |
| IFEval (strict prompt-level) | 91,3 | 92,4 | −1,1 | 470 | 714 | −34 % |
| MMLU-Pro (subconjunto de 980 items) | 83,3 | 84,0 | −0,7 | 429 | 727 | −41 % |

Tiempo mediano de respuesta declarado: 13,7 s para Sparkle frente a 28,1 s para Qwen3.8-27B.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55 GB de pesos, mas KV cache; requiere multiples GPUs o una GPU de 80 GB.
- VRAM estimada en FP8: aproximadamente 29 GB de pesos; cabe en una A100 40 GB, H100 80 GB o L40S.
- VRAM estimada en GGUF: de 15,3 GB (IQ4_XS) a 29,0 GB (Q8_0); la variante IQ4_XS cabe en GPUs de consumo de 16-24 GB.
- KV cache: 64 KiB por token en BF16 y 32 KiB en FP8, almacenado solo en las 16 capas de atencion completa.
- GPUs recomendadas: H100 o A100 para FP8 y contexto largo; RTX 4090 (24 GB) viable con GGUF cuantizado y contexto moderado.
- Opciones de despliegue: vLLM (variante FP8), llama.cpp (variantes GGUF), transformers (BF16). Ollama y TGI no se mencionan en la informacion disponible.
- Throughput y latencia: el autor declara un tiempo mediano de respuesta de 13,7 s frente a 28,1 s del base en las condiciones de evaluacion descritas; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | AIME | LiveCodeBench | Licencia |
|---|---|---|---|---|---|---|
| Kvark-Sparkle-1.0-27B | 27,8B | 262.144 | 89,3 | 93,3 | 82,7 | Apache 2.0 |
| Qwen3.8-27B (base) | 27,8B | 262.144 | 89,4 | 94,0 | 77,3 | Apache 2.0 |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base. No se dispone de datos de benchmarks de otros modelos de tamano similar en el material de referencia.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- El recorte de tokens de razonamiento puede degradar tareas que requieren cadenas de razonamiento muy largas; el modelo base mantiene una ligera ventaja en AIME, IFEval y MMLU-Pro.
- El modelo solo declara soporte de ingles; no hay evidencia de calidad en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- No se detalla la composicion exacta del dataset de entrenamiento ni los sesgos conocidos.
- La ventana nativa es de 262.144 tokens, pero la evaluacion solo llega a 64k; el rendimiento mas alla de ese limite no esta caracterizado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.8-27B antes de un uso comercial.
- El soporte de tool calling y function calling no esta documentado en la model card.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/Egzakta/Kvark-Sparkle-1.0-27B
- Variante FP8 para vLLM: https://huggingface.co/Egzakta/Kvark-Sparkle-1.0-27B-FP8
- Variante GGUF para llama.cpp: https://huggingface.co/Egzakta/Kvark-Sparkle-1.0-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset DeepMath-103K: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- Dataset IF_multi_constraints_upto5: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset SuperGPQA: https://huggingface.co/datasets/m-a-p/SuperGPQA
- Dataset LiveCodeBench: https://huggingface.co/datasets/livecodebench/code_generation_lite
