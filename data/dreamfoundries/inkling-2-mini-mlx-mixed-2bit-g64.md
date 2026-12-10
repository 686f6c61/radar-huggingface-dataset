# DreamFoundries/Inkling-2-Mini-MLX-mixed-2bit-g64

## Resumen
Inkling-2-Mini-MLX-mixed-2bit-g64 es una conversión de bajos bits para MLX del modelo multimodal Inkling 2 Mini de Thinking Machines, publicada por DreamFoundries. Se trata de una cuantización mixta experimental (2, 3, 4 y 8 bits según el tensor) pensada para runtimes que transmiten los expertos enrutados desde almacenamiento en lugar de mantenerlos todos en memoria. El modelo base tiene unos 26.400 millones de parámetros lógicos y es un MoE con arquitectura `inkling2_loop`, que repite las doce capas centrales, dando 48 aplicaciones de capa por token sobre 24 capas almacenadas.

La relevancia de esta conversión está en el tamaño: los pesos totales ocupan 10,91 GiB (11,71 GB) frente a los 12,33 GiB de la conversión mixed-2bit de referencia con grupo 32, gracias a cuantizar los expertos en grupos de 64. Los expertos enrutados de las capas 0-19 son un 15 % más pequeños y el conjunto de expertos un 13,9 % menor. El coste es una pérdida de calidad medible: KL media de 0,1147 frente a 0,1056 de la conversión de referencia, con una concordancia top-1 del 89,4 %.

Es una conversión independiente, no una release oficial de Thinking Machines, y requiere un runtime que soporte la arquitectura `inkling2_loop`, no disponible en las builds publicadas de MLX-LM en el momento de su creación. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (MoE con bucle de capas; 24 capas almacenadas, 48 aplicaciones por token) |
| Parámetros totales | 26.388.641.280 (~26,4 B lógicos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: 2/3/4 bits en expertos, 4 bits en proyecciones de atención, 8 bits en embeddings y cabeza, BF16/F32 en visión, routers, gates y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 11,7 GB de repositorio |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos y una estructura de bucle: las doce capas centrales se ejecutan tres veces, de modo que cada token atraviesa 48 aplicaciones de capa aunque solo se almacenen 24. Incluye un codificador de visión, por lo que acepta entradas de imagen y texto, y routers de expertos, gates de bucle y de mensaje, y proyecciones de atención cuantizadas de forma diferenciada.

El checkpoint de origen es la release oficial en la revisión `6e7c8248f75265bdd4fbab5273304243b5d8c2cb`, que ya viene entrenada en NVFP4 (expertos de capas 0-19) y MXFP8 (expertos de capas 20-23); no existe checkpoint BF16 original. La conversión dequantiza los expertos a float32 y los recuantiza: gate/up de capas 0-19 a 2 bits con grupo 64, down a 3 bits, expertos de capas 20-23 a 4 bits. Cada matriz pasa por una búsqueda de clipping por grupo sobre los factores 1, 0,995, 0,985, 0,97, 0,94, 0,9, 0,85 y 0,8, seleccionada por MSE de reconstrucción, seguida de un refit por mínimos cuadrados de escala y offset con recodificación (tres alternancias). Es cuantización weight-only, sin calibración de activaciones (no GPTQ ni AWQ). El `mtp.safetensors` auxiliar del origen no se incluye.

## Capacidades
- Generación de texto conversacional multi-turno.
- Entrada de imagen y texto (pipeline `image-text-to-text`), con codificador de visión incluido.
- Razonamiento aritmético y resolución de problemas, según los conjuntos de evaluación del autor (prompts de aritmética en inglés y español).
- Generación de código en varios lenguajes: los conjuntos de evaluación incluyen Python, Swift, JavaScript y SQL.
- Capacidades multilingües parciales: se evalúa con prompts en español e inglés.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso
- Despliegue en Apple Silicon con memoria unificada limitada: el modelo completo ocupa 10,91 GiB, por lo que puede ejecutarse en equipos de 16 GB o más si el runtime transmite los expertos desde almacenamiento, algo inviable con la conversión de 4 bits.
- Prototipado de asistentes multimodales en local: al incluir el codificador de visión, permite probar flujos de imagen más texto sin depender de APIs externas, con la ventaja de la licencia Apache 2.0.
- Evaluación de técnicas de cuantización: el manifiesto `QUANTIZATION_MANIFEST.json` documenta cada matriz con sus bits, tamaño de grupo y error de reconstrucción, lo que lo convierte en material útil para estudiar el impacto del grupo 64 frente al 32.
- Generación de código asistida en entornos de desarrollo sobre macOS: los conjuntos de evaluación cubren Python, Swift, JavaScript y SQL, de modo que sirve para autocompletado y explicación de código en local.
- Investigación sobre arquitecturas con bucle de capas: al conservar las 24 capas y las 48 aplicaciones por token, permite experimentar con el comportamiento de `inkling2_loop` sin disponer del checkpoint original en precisión alta.
- Razonamiento aritmético y educativo: los prompts de evaluación incluyen problemas de ritmo de trabajo y explicaciones para niños, escenarios típicos de asistentes educativos donde el modelo puede generar explicaciones paso a paso.

## Benchmarks y rendimiento
Las mediciones del autor comparan la conversión con el checkpoint nativo NVFP4/MXFP8 en el mismo proceso MLX (MLX 0.32.5, `MLX_ENABLE_TF32=0`, Apple M5 Max). Cada prompt se continúa con la generación greedy del modelo origen hasta 640 tokens y se puntúa en las mismas posiciones: KL(source ‖ model) por posición y concordancia top-1 con el token más probable del origen.

Conjunto A (seis prompts de chat en español, inglés, Python, Swift y aritmética; 2.906 posiciones):

| Modelo | Tamaño de expertos | KL media ↓ | Concordancia top-1 ↑ | KL frente a araysuter (IC 95 %) |
|---|---:|---:|---:|---:|
| Conversión MLX 4 bits (referencia) | — | 0,0200 | 95,6 % | 0,19 |
| araysuter mixed-2bit, grupo 32 | 10,28 GiB | 0,1056 | 89,9 % | 1,00 |
| Esta conversión | 8,86 GiB | 0,1147 | 89,4 % | 1,09 (1,02–1,16) |
| Misma receta, grupo 64, solo búsqueda de clipping | 8,86 GiB | 0,1226 | 88,9 % | 1,16 (1,09–1,23) |
| Variante: down a 4 bits, grupo 64, con refit | 9,65 GiB | 0,1014 | 90,4 % | 0,96 (0,89–1,03) |

Conjunto B (seis prompts nuevos: historia, consejos de salud, JavaScript, un problema de ritmo de trabajo, SQL en español y una explicación para un niño; 2.504 posiciones), usado para comprobar el refit sobre texto no empleado en su selección:

| Modelo | KL media conjunto B | Top-1 conjunto B | KL frente a araysuter en B | KL frente a araysuter en A + B (5.410 posiciones) |
|---|---:|---:|---:|---:|
| araysuter mixed-2bit, grupo 32 | 0,0966 | 89 % (dato truncado en la información) | 1,00 | 1,00 |
| Esta conversión | no disponible (dato truncado) | no disponible (dato truncado) | no disponible (dato truncado) | no disponible (dato truncado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Pesos totales: 10,91 GiB (11,71 GB). Desglose: expertos enrutados 8,86 GiB, codificador de visión 0,59 GiB, embeddings y cabeza 0,97 GiB, resto 0,49 GiB.
- VRAM o memoria unificada: al menos unos 12 GB para cargar todos los pesos; el diseño está pensado para runtimes que transmiten los expertos desde disco, lo que reduce la memoria residente a costa de latencia de E/S.
- GPU recomendadas: Apple Silicon (el autor mide en un M5 Max). No hay datos de despliegue en A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 16 GB o más; en GPU NVIDIA de consumo no hay datos.
- Opciones de despliegue: MLX-LM con el port `ml-explore/mlx-lm@0c4c99192230f1943dd468d297f0b8a64ae7b7c2`, que soporta `inkling2_loop`. Las builds publicadas de MLX-LM no soportan la arquitectura. vLLM, llama.cpp, Ollama y TGI no están indicados en la información disponible.
- Latencia y throughput: no disponibles. El autor advierte que los bytes de expertos son lo que un runtime de streaming lee por token, por lo que la velocidad depende del almacenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño de pesos | Calidad (KL media, conjunto A) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Esta conversión (grupo 64) | ~26,4 B | no disponible | 10,91 GiB | 0,1147 | Apache 2.0 | Hugging Face, requiere runtime con `inkling2_loop` |
| araysuter mixed-2bit (grupo 32) | ~26,4 B | no disponible | 12,33 GiB | 0,1056 | no disponible | Hugging Face |
| Conversión MLX 4 bits | ~26,4 B | no disponible | no disponible | 0,0200 | no disponible | Hugging Face |
| Variante down 4 bits, grupo 64 | ~26,4 B | no disponible | 9,65 GiB | 0,1014 | no disponible | no disponible |

## Limitaciones y advertencias
- Conversión experimental de bajos bits: el propio autor advierte de una pérdida de calidad mayor que en las conversiones de 4 bits; la KL media es 5,7 veces la de la referencia de 4 bits.
- Cuantización weight-only sin calibración de activaciones: no emplea GPTQ ni AWQ, por lo que el error de reconstrucción de pesos no garantiza el comportamiento en activaciones reales.
- Requiere un runtime específico: la arquitectura `inkling2_loop` no está soportada por las builds publicadas de MLX-LM; hay que instalar un commit concreto del repositorio.
- El conjunto de evaluación es pequeño (12 prompts, 5.410 posiciones) y de dominio limitado; no sustituye a benchmarks estándar.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas: la model card no declara lista de idiomas; las evaluaciones solo cubren español e inglés.
- No incluye el `mtp.safetensors` auxiliar del checkpoint de origen, por lo que no se puede usar la decodificación multi-token prediction.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión no oficial, la responsabilidad sobre la calidad recae en quien la despliega.
- Los contadores de parámetros de almacenamiento entero empaquetado pueden reportar cifras distintas de los 26,4 B lógicos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DreamFoundries/Inkling-2-Mini-MLX-mixed-2bit-g64
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversión de referencia (grupo 32): https://huggingface.co/araysuter/Inkling-2-Mini-MLX-mixed-2bit
- Port de MLX-LM con soporte de Inkling 2: https://github.com/ml-explore/mlx-lm/tree/0c4c99192230f1943dd468d297f0b8a64ae7b7c2
- Notas de precisión de MLX: https://ml-explore.github.io/mlx/build/html/usage/precision.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Manifiesto de cuantización: https://huggingface.co/DreamFoundries/Inkling-2-Mini-MLX-mixed-2bit-g64/blob/main/QUANTIZATION_MANIFEST.json
