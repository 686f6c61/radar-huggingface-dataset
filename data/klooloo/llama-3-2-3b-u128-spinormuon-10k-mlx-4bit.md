# klooloo/Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit

## Resumen

Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit es la conversion cuantizada a 4 bits para Apple Silicon (formato MLX) de un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, desarrollado por el autor klooloo. El ajuste aplica una tecnica propia denominada U(128) Spinor-Muon, un metodo de PEFT ortogonal que pliega 36 proyecciones unitarias U(128) directamente sobre los pesos base (W_merged = W_0 @ U), de modo que la inferencia no anade ningun coste computacional respecto al modelo original.

El entrenamiento se realizo durante 10.000 pasos sobre 160.000 ejemplos de codigo Python, sin datos generales de replay (0% general replay data). El resultado principal es una mejora notable en generacion de codigo (MBPP pass@1 en BF16 completo: 30,6% a 43,2%) manteniendo el rendimiento general practicamente plano en MMLU (61,35% a 61,05%, diferencia estadisticamente no significativa) y reduciendo la perplejidad.

Esta version concreta esta cuantizada a 4,501 bits por peso con group_size=64, ocupa 1,7 GB y esta pensada para ejecutarse en cualquier Mac con Apple Silicon de 8 GB o mas (M1/M2/M3/M4) usando mlx-lm, con un consumo aproximado de 2,0 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptacion PEFT ortogonal U(128) plegada en los pesos |
| Parametros totales | No disponible (el autor indica que el recuento de parametros no esta verificado; no debe inferirse del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit MLX (4,501 bits/peso, group_size=64); pesos BF16 merged disponibles en el repo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | safetensors (MLX, 4-bit cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct (transformer decoder-only de Meta) y le aplica una adaptacion de tipo PEFT ortogonal denominada Spinor-Muon con grupo unitario U(128). La innovacion clave es que las 36 proyecciones U(128) aprendidas se fusionan de forma exacta en los pesos originales mediante W_merged = W_0 @ U, con una diferencia maxima en FP32 de 2,72e-05 y un error de isometria de Frobenius de 2,43e-07. Esto significa que el modelo fusionado conserva la estructura del base sin capas adicionales en inferencia.

El ajuste fino se ejecuto durante 10.000 pasos con datos barajados de codigo Python (160.000 ejemplos, sin replay de datos generales). El autor reporta una eficiencia de entrenamiento de 11.482 tokens/s efectivos (16.816 con padding), un estado del optimizador en FP16 de un solo buffer de 54 MB (4,0x menor que OFTv2 y LoRA-Iso), 7,08M de grados de libertad intrinsecos y una deriva de unitariedad de 1,90e-6 (17,7x mas ajustada que OFTv2). No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat de Llama-3.2-Instruct.
- Generacion de codigo Python, tarea para la que fue especificamente ajustado (mejora de +12,6 puntos en MBPP pass@1 en BF16: 30,6% a 43,2%).
- Razonamiento general y respuesta a preguntas de conocimiento (MMLU 61,05% en la evaluacion completa de 14.042 preguntas, estadisticamente equivalente al base).
- Razonamiento cientifico y de sentido comun (ARC-Challenge: 70,5% en la evaluacion de 200 preguntas en 4-bit, frente a 69,5% del base).
- Capacidad multilingue limitada al ingles segun la model card.
- Al estar basado en Llama-3.2-3B-Instruct, hereda las capacidades conversacionales del modelo original; no se documentan capacidades de tool calling, agentes ni vision en la informacion proporcionada.
- No se menciona modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar funciones Python (por ejemplo, algoritmos como LIS en O(n log n)) directamente en un portatil con Apple Silicon de 8 GB, sin conexion a la nube, gracias a sus 2,0 GB de memoria unificada.
- Autocompletado y generacion de codigo en editores para desarrolladores con hardware Apple: su ajuste especifico en Python y la reduccion de errores de sintaxis (de 11 a 0 en la evaluacion de 60 tests MBPP) lo hacen adecuado para integraciones tipo plugin de IDE.
- Prototipado offline de pipelines de generacion de codigo: al ejecutarse con mlx-lm en local, permite iterar sobre prompts y evaluaciones sin coste de API ni dependencia de red.
- Evaluacion comparativa de tecnicas PEFT: el repositorio incluye scripts de verificacion y un preprint en GitLab (Apache-2.0), por lo que sirve como referencia reproducible para investigadores que comparan metodos ortogonales (Spinor-Muon, OFTv2, LoRA-Iso).
- Educacion y formacion en IA: el modelo demuestra en un tamano manejable (3B, 4-bit) como una adaptacion de bajo rango/ortogonal puede mejorar una tarea concreta sin degradar el rendimiento general, con metricas publicadas y estadisticas (McNemar, NLL).
- Chat conversacional ligero en ingles en aplicaciones de escritorio: compatible con la plantilla de chat de Llama-3.2-Instruct y con la API de mlx-lm para generar respuestas multi-turno en local.
- Banco de pruebas para investigacion en cuantizacion MLX: al compararse contra el base cuantizado con la receta identica (mlx_lm convert -q --q-bits 4 --q-group-size 64), sirve para medir el impacto de la cuantizacion 4-bit en modelos ajustados.

## Benchmarks y rendimiento

Resultados en 4-bit MLX sobre un Mac M1 de 8 GB (4,501 bpw, 1,7 GB), comparados con el base Llama-3.2-3B-Instruct cuantizado con la misma receta:

| Metrica (4-bit MLX en M1 8 GB) | Base Llama-3.2-3B (4-bit) | U(128) 10K (4-bit) | Delta |
|---|---:|---:|---:|
| MBPP pass@1 (n=60) | 18,33% (11/60) | 38,33% (23/60) | +20,0 pts (McNemar p = 0,00049) |
| MBPP errores de sintaxis / PPL canonica | 11 / 4,13 | 0 / 2,33 | -11 errores, -43,6% PPL |
| ARC-Challenge (n=200) exactitud / NLL | 69,5% / 0,7577 | 70,5% / 0,7415 | +1,0 pt (p = 0,804), -0,0162 NLL |
| MMLU (n=200) NLL / exactitud | 1,0657 / 58,5% | 1,0273 / 55,5% | -0,0384 NLL; exactitud no significativa (p = 0,307) |
| Throughput de decodificacion / RAM Metal pico | 28,35 tok/s / 1,866 GB | 28,03 tok/s / 1,866 GB | 0,000 GB RAM, throughput equivalente |

Resultados BF16 en la evaluacion completa (modelo merged sin cuantizar):

| Metrica | Base | U(128) 10K |
|---|---:|---:|
| MBPP pass@1 (500 tareas) | 30,6% | 43,2% (217/500, p = 1,72e-10) |
| MMLU oficial (14.042 preguntas) | 61,35% | 61,05% (p = 0,142; NLL 0,9605) |
| MMLU STEM (3.018 preguntas) | 49,47% | 50,46% |
| ARC-C (1.000 preguntas) NLL | 0,6420 | 0,6355 |

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 2,0 GB en Apple Silicon (repo de 1,8 GB; pico Metal medido de 1,866 GB).
- GPU compatibles: cualquier chip Apple Silicon (M1, M2, M3, M4) con 8 GB o mas de memoria unificada. No es compatible directamente con GPUs NVIDIA/AMD al estar en formato MLX.
- Cabe en Mac consumer: si, en equipos con 8 GB o mas de RAM unificada.
- Opciones de despliegue: mlx-lm (libreria oficial para ejecutar el modelo). Para entornos no Apple, usar el modelo BF16 merged del repo base con vLLM, TGI o llama.cpp tras convertir a GGUF (no se proporciona GGUF en este repo).
- Latencia y throughput medidos en M1 8 GB: 28,03 tok/s en decodificacion para el modelo 4-bit (35,28 ms/token), frente a 28,35 tok/s del base cuantizado (35,68 ms/token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento codigo (MBPP pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit | No disponible (base 3B) | No disponible | 38,33% en 4-bit MLX (n=60); 43,2% en BF16 (n=500) | Llama 3.2 Community License | Hugging Face (MLX 4-bit) |
| Llama-3.2-3B-Instruct (base, 4-bit MLX) | 3B aprox. (segun Meta) | No disponible | 18,33% en 4-bit (n=60) | Llama 3.2 Community License | Hugging Face |
| Llama-3.2-3B-U128-SpinorMuon-10k (BF16) | No disponible (base 3B) | No disponible | 43,2% (n=500) | Llama 3.2 Community License | Hugging Face |
| OFTv2 adaptado sobre Llama-3.2-3B (referencia del estudio) | 3B base | No disponible | Inferior al U(128) segun el estudio (no se proporcionan cifras concretas de MBPP) | No disponible | No disponible |

## Limitaciones y advertencias

- El ajuste se realizo exclusivamente con datos de codigo Python (0% de datos generales de replay); aunque MMLU se mantiene estadisticamente plano, el modelo puede degradar ligeramente en tareas fuera de dominio como Humanidades o Ciencias Sociales (en el split de 200 preguntas, Humanidades cae de 57,58% a 48,48%, no significativo por tamano muestral).
- Riesgo de alucinacion inherente a los modelos de 3B y acentuado fuera del dominio de programacion.
- Soporte limitado al ingles; no se garantiza calidad en castellano ni otros idiomas.
- La model card no documenta la longitud de contexto soportada; conviene no asumir ventanas largas sin verificacion.
- Licencia Llama 3.2 Community License Agreement: sujeta a restricciones de uso (politica de uso aceptable de Meta, umbral de 700 millones de usuarios mensuales para licencias separadas, requisitos de atribucion). Revisar antes de uso comercial.
- Exclusivo para Apple Silicon en formato MLX; para GPUs NVIDIA/AMD hay que usar los pesos BF16 del repo base y convertir.
- El recuento de parametros no esta verificado segun la propia documentacion del repositorio; no debe inferirse del tamano de pesos.
- Las metricas en 4-bit con n=60 y n=200 tienen intervalos de confianza amplios; los deltas en ARC y MMLU no son estadisticamente significativos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit
- Modelo base BF16 merged: https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k
- Codigo, scripts de verificacion y preprint (Apache-2.0): https://gitlab.com/klooloo-group/spinor-muon
- Contacto del autor: kloolooML@pm.me
