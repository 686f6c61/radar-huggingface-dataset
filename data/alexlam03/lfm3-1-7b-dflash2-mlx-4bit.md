# alexLam03/LFM3-1.7B-DFlash2-MLX-4bit

## Resumen

LFM3-1.7B-DFlash2-MLX-4bit es una cuantizacion a 4 bits en formato MLX del draft model DFlash2 de Liquid AI para LFM3-1.7B, publicada por el usuario alexLam03. No se trata de un modelo autonomo: es un borrador de decodificacion especulativa de 191 MB que genera bloques de 15 tokens en una sola pasada y los somete a verificacion por parte del modelo objetivo LFM3-1.7B, de modo que las predicciones incorrectas se descartan y el texto final es equivalente al del modelo base.

La relevancia de esta pieza es que reduce la memoria y permite acelerar la inferencia de LFM3-1.7B en Apple Silicon hasta 2,2 veces en tareas de razonamiento matematico, manteniendo una tasa de aceptacion practicamente identica a la del borrador original en BF16. Es la variante mas pequena de la familia DFlash2 (la mitad del 8-bit), orientada a dispositivos con memoria ajustada como telefonos y portatiles con poca RAM unificada.

El modelo se apoya en la libreria MLX y en la arquitectura Qwen3 del modelo base, con etiquetas think para el modo de razonamiento. La licencia lfm1.0 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de decodificacion especulativa (DFlash2) sobre base Qwen3/LFM3; formato MLX |
| Parametros totales | no disponible (repo de 0,2 GB; el peso del draft es de 191 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); la familia DFlash2 ofrecer tambien 5, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" con enlace a LICENSE) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El repositorio contiene un draft model de decodificacion especulativa que, en cada pasada, propone un bloque de hasta 15 tokens; el modelo objetivo LFM3-1.7B verifica el bloque completo de una vez con rollback de cache. Este mecanismo no altera la distribucion de salida del objetivo: los tokens rechazados se descartan, por lo que el borrador afecta a la velocidad y no al contenido generado.

Los pesos estan cuantizados a 4 bits en formato MLX y siguen el layout `DFlash2DraftModel` de mlx-vlm. No se ha publicado informacion sobre el proceso de entrenamiento del draft (datos, tokens, tecnicas de alineacion) ni sobre el uso de RLHF o DPO. El modelo base Qwen3/Liquid sugiere un transformer con modo de razonamiento explicito controlado mediante etiquetas think.

## Capacidades

- Decodificacion especulativa: genera bloques de hasta 15 tokens por pasada para acelerar LFM3-1.7B; la longitud del bloque se reduce automaticamente cuando el objetivo rechaza predicciones.
- Generacion de texto y razonamiento matematico: mayor ganancia de velocidad en prompts de tipo GSM8K.
- Seguimiento de instrucciones: funciona tambien en prompts de IFEval, aunque con menor ganancia.
- Modo thinking: el modelo base admite activar y desactivar el razonamiento explicito; el draft se comporta de forma distinta en cada caso.
- Compatibilidad con sampling: funciona con las recomendaciones de Liquid AI (temperatura 0,1, top-k 50, repetition penalty 1,1) con la misma tasa de aceptacion que en decoding greedy.
- Integracion Swift: compatible con aplicaciones nativas mediante mlx-swift-lm, aunque el port del draft no esta incluido en el repositorio.
- Tool calling y agentes: dependen del modelo objetivo, no del draft.

## Casos de uso

- Aceleracion de inferencia local en Mac: usar el draft junto a LFM3-1.7B-MLX-8bit en un portatil Apple Silicon para obtener hasta 2,2 veces mas tokens por segundo en matematematicas (267 tok/s frente a 122 en M4 Pro) con el mismo texto final.
- Aplicaciones de escritorio con mlx-swift-lm: integrar el draft en una app Swift con muestreo configurado (temperatura 0,1, top-k 50) para pasar de 117 a 240 tok/s en razonamiento.
- Dispositivos con memoria muy ajustada: el repositorio de 191 MB cabe en telefonos o Macs con poca RAM unificada, donde las variantes de 6 y 8 bits serian excesivas; el pico de memoria en la prueba Swift es de 2,27 GB frente a 2,44 GB con el draft de 8 bits.
- Catalogos de inferencia con presupuesto de VRAM/aneado: incluir el draft en una estacion de trabajo con un solo modelo objetivo compartido para varios clientes.
- Evaluacion y benchmarking de decodificacion especulativa: el script `generate.py` con `--compare` permite medir la aceleracion con y sin draft sobre prompts propios.
- Prototipado de runtime: usar el draft como referencia para integrar el mecanismo DFlash2 en servidores MLX o en conversores de pesos.
- Interaccion con contexto corto de preguntas matematicas: menor tiempo al primer token (66 ms frente a 84 ms) en prompts tipo GSM8K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este draft. La model card publica datos de velocidad y aceptacion como borrador para LFM3-1.7B-MLX-8bit en un Apple M4 Pro de 24 GB:

**Tokens por segundo (decoding greedy, prompts GSM8K e IFEval, 256 tokens nuevos):**

| Build | Tamano | Matematicas con thinking | Matematicas sin thinking | Instrucciones cotidianas |
| --- | ---: | ---: | ---: | ---: |
| Sin drafter | - | 122 | 121 | 121 |
| BF16 original | 678 MB | 254 (x2,1) | 187 (x1,5) | 119 (x1,0) |
| 8-bit | 360 MB | 277 (x2,3) | 212 (x1,8) | 134 (x1,1) |
| 6-bit | 275 MB | 291 (x2,4) | 209 (x1,7) | 134 (x1,1) |
| 5-bit | 233 MB | 275 (x2,3) | 204 (x1,7) | 130 (x1,1) |
| 4-bit (este) | 191 MB | 267 (x2,2) | 206 (x1,7) | 128 (x1,1) |

**App Swift nativa (mlx-swift-lm, temperatura 0,1, top-k 50, penalty 1,1):**

| Build | Matematicas con thinking | Matematicas sin thinking | Instrucciones cotidianas | Memoria pico |
| --- | ---: | ---: | ---: | ---: |
| Sin drafter | 117 | 117 | 117 | 2,09 GB |
| 8-bit | 242 (x2,1) | 206 (x1,8) | 144 (x1,2) | 2,44 GB |
| 6-bit | 244 (x2,1) | 216 (x1,8) | 145 (x1,2) | 2,36 GB |
| 4-bit (este) | 237 (x2,0) | 216 (x1,8) | 143 (x1,2) | 2,27 GB |

**Tokens aceptados por pasada del objetivo (aceptados + 1):**

| Build | GSM8K con thinking | GSM8K sin thinking | IFEval sin thinking |
| --- | ---: | ---: | ---: |
| BF16 original | 6,40 | 4,92 | 2,68 |
| 8-bit | 6,42 (+0,3 %) | 4,94 (+0,5 %) | 2,69 (+0,3 %) |
| 6-bit | 6,39 (-0,2 %) | 4,95 (+0,7 %) | 2,69 (+0,3 %) |

Con `--draft-tokens 5`, las instrucciones cotidianas suben a 144-146 tok/s (x1,2) en todas las variantes, a costa de reducir la matematica a 243-249 y 201-207 tok/s. Las diferencias de pocos puntos porcentuales entre cuantizaciones estan dentro del ruido. En dos pasadas greedy de unos 4.000 tokens, cada token coincidio con la primera opcion del objetivo o quedo a menos de 0,375 logits.

## Requisitos de hardware

- VRAM/RAM unificada: el draft ocupa 191 MB; con LFM3-1.7B-MLX-8bit como objetivo, la prueba Swift reporta 2,27 GB pico (frente a 2,44 GB con el draft de 8 bits).
- GPU recomendadas: Apple Silicon (M4 Pro medido; la model card indica que en M4 o anteriores conviene DSpark 6-bit, y que en M5 no se ha probado). En hardware NVIDIA no hay soporte MLX.
- Consumer GPU: si, en Mac con Apple Silicon; no aplica a GPUs NVIDIA/AMD.
- Despliegue: script `generate.py` incluido en el repositorio con `pip install git+https://github.com/ml-explore/mlx-lm` (LFM3 no esta en release a partir de 0.32.2); carga compatible con `load_drafter` de mlx-vlm 0.8.6 (que no permite aun usar LFM3 como objetivo); integracion en Swift con mlx-swift-lm; soporte en oMLX mediante PR abierto (no testado).
- Latencia y throughput: 267 tok/s (M4 Pro, greedy, matematicas con thinking) frente a 122 sin draft; 237 tok/s en app Swift con sampling. Tiempo al primer token de 66 ms frente a 84 ms en prompts matematicos.

## Comparativa con modelos similares

| Build | Tamano | Aceleracion (math, thinking on) | Memoria pico Swift | Licencia |
| --- | ---: | ---: | ---: | --- |
| BF16 original | 678 MB | x2,1 (254 tok/s) | no disponible | lfm1.0 |
| DFlash2 8-bit | 360 MB | x2,3 (277 tok/s) | 2,44 GB | lfm1.0 |
| DSpark 6-bit | no disponible | no disponible (recomendado en M4 o anteriores) | no disponible | lfm1.0 |
| DFlash2 4-bit (este) | 191 MB | x2,2 (267 tok/s) | 2,27 GB | lfm1.0 |

No hay datos publicados para comparar con borradores de otros autores o modelos comparables.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere LFM3-1.7B como objetivo; sin el, no genera respuestas.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA ni otras plataformas en la informacion disponible.
- Ningun runtime MLX conocido soporta de serie LFM3 con este drafter; hace falta el script del repositorio o un PR no testeado.
- En M4 o chips anteriores, el autor recomienda DSpark 6-bit por ser mas rapido; en M5 no hay mediciones.
- La aceleracion es mucho menor en texto cotidiano (x1,1) que en razonamiento matematico; con bloques de 5 tokens se incrementa algo la ganancia en instrucciones pero baja en matematicas.
- El modelo no ha sido evaluado en calidad de salida, idiomas, sesgos ni alucinacion: esos aspectos dependen del objetivo LFM3-1.7B.
- La licencia lfm1.0 puede imponer restricciones de uso comercial; consultar LICENSE antes de usarlo en produccion.
- El port Swift del drafter no esta incluido en el repositorio; el script Python no ofrece integracion con servidores de produccion.
- El recuento de parametros no esta verificado; el tamano del repo (0,2 GB) no debe usarse para inferir requisitos de VRAM del modelo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Objetivo 8-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- DFlash2 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- DFlash2 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- DFlash2 5-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- DSpark 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- PR en oMLX: https://github.com/jundot/omlx/pull/6872
