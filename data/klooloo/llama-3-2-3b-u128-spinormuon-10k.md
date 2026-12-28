# klooloo/Llama-3.2-3B-U128-SpinorMuon-10k

## Resumen

Llama-3.2-3B-U128-SpinorMuon-10k es un ajuste fino del modelo base unsloth/Llama-3.2-3B-Instruct publicado por el usuario klooloo. El modelo aplica una tecnica de adaptacion denominada U(128) Spinor-Muon, que entrena adaptadores unitarios real-simplecticos sobre la variedad U(128) mediante optimizacion riemanniana de Muon en precision FP16, con 7,08 millones de grados de libertad intrinsecos del grupo de Lie y un estado de optimizador de 54,0 MB.

El entrenamiento se realizo durante 10.000 pasos sobre aproximadamente 160.000 ejemplos de codigo Python (MBPP, CodeAlpaca-18k y OpenCodeInstruct), sin datos de replay general y con unos 53,2 millones de tokens efectivos no de relleno. La innovacion principal es que los adaptadores U(128) se pliegan algebraicamente en los pesos estandar de nn.Linear (36 de 36 proyecciones, con una preservacion de isometria de Frobenius de 2,42e-07), de modo que el modelo resultante se carga como un modelo Llama convencional sin codigo de adaptador personalizado ni sobrecoste de inferencia.

Su relevancia radica en que demuestra un ajuste fino de codigo con un coste de optimizacion reducido (4,0 veces menos que AdamW denso en FP32) y sin penalizacion de latencia en inferencia, manteniendo el rendimiento general del modelo base en MMLU y mejorando el NLL en dominios STEM y ARC-C.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.2 (familia Llama-3.2-3B-Instruct), con adaptadores U(128) plegados en las proyecciones lineales |
| Parametros totales | No disponible (recuento de parametros sin verificar; el autor no publica el numero total) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama-3.2-3B-Instruct, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible en la ficha principal; existe una version MLX 4-bit publicada aparte (1,7 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License Agreement (el codigo y las herramientas de adaptador spinor-muon son Apache-2.0) |
| Formato de pesos | safetensors (transformers); version MLX 4-bit disponible por separado |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Llama-3.2-3B-Instruct y aplica adaptadores unitarios en el grupo U(128) sobre 36 proyecciones lineales. Cada bloque U(128) se entrena como un adaptador real-simplectico directo sobre la variedad, optimizado con un Muon Polar Riemanniano de buffer unico en FP16. El estado del optimizador ocupa 54,0 MB, lo que supone un 6,66 % de sobrecoste de optimizador y una deriva de unitariedad de 1,90e-6. El entrenamiento duro 10.000 pasos en una A100 de 40 GB, con 160.000 ejemplos de codigo Python barajados (367 ejemplos MBPP train+prompt, 18.141 de CodeAlpaca-18k y 131.492 de nvidia/OpenCodeInstruct verificados con pruebas unitarias), 0 % de datos de replay general y unos 53,2 millones de tokens efectivos, sin solapamientos exactos por hash con los 16.042 elementos de evaluacion.

Tras el entrenamiento, los adaptadores se pliegan algebraicamente (W_merged = W_0 @ U) en los pesos estandar de nn.Linear con una preservacion de isometria de Frobenius de 2,42e-07 en las 36 proyecciones. El resultado se carga directamente en transformers, vLLM, SGLang, llama.cpp o mlx-lm sin codigo de adaptador. No se menciona el uso de RLHF ni DPO en la informacion disponible; el ajuste es supervisado sobre datos de codigo.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama-3.2-3B-Instruct.
- Generacion de codigo Python, con mejora especifica en tareas de sintesis de codigo verificada en MBPP (del 30,6 % al 43,2 % en MBPP 500 Live).
- Razonamiento y conocimiento general en ingles, con NLL mejorado en MMLU completo (14.042 preguntas) y en STEM (3.018 preguntas).
- Razonamiento cientifico y de sentido comun evaluado en ARC-C (1.000 preguntas), con NLL inferior al modelo base.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion proporcionada.
- No se documenta modo de razonamiento explicito ni etiquetas think en la ficha.

## Casos de uso

- Asistente de programacion en Python: el modelo genera funciones y fragmentos de codigo con un NLL de MBPP de 0,7226 frente a 1,2620 del base, lo que lo hace adecuado para autocompletado y generacion de funciones en editores e IDE.
- Evaluacion de modelos de codigo en investigacion: al ser un ajuste con adaptadores plegados y sin sobrecoste de inferencia, sirve como punto de comparacion reproducible frente a LoRA, DoRA y OFTv2 en experimentos de ajuste eficiente de parametros.
- Despliegue en produccion con infraestructura estandar: al cargarse como un modelo Llama convencional en transformers, vLLM, SGLang o llama.cpp, se integra sin cambios en pipelines existentes de inferencia de Llama-3.2-3B.
- Ejecucion local en Apple Silicon: la version MLX 4-bit de 1,7 GB permite ejecutar el modelo en Macs con 8 GB o mas de memoria unificada mediante mlx-lm, util para prototipado y pruebas fuera de servidor.
- Generacion asistida en entornos con recursos limitados: el ajuste de codigo se obtiene con un coste de optimizacion 4,0 veces menor que AdamW denso en FP32, lo que facilita reproducir el ajuste en una unica GPU A100 de 40 GB.
- Tareas de respuesta a preguntas tecnicas en ingles: el NLL mejorado en STEM (1,0988 frente a 1,1063 del base) y el mantenimiento de MMLU (61,05 % frente a 61,35 %) permiten usarlo en cuestionarios tecnicos y evaluaciones academicas en ingles.
- Base para ajustes posteriores especificos de dominio: al mantener el rendimiento general del modelo base, puede servir como punto de partida para nuevos ajustes con LoRA o tecnicas similares en otros dominios.

## Benchmarks y rendimiento

Resultados publicados por el autor (10.000 pasos, A100-40GB):

| Modelo | OptMB | Eff. Tok/s | MBPP 500 Live (Phase 3) | MBPP NLL | 1K ARC-C (NLL) | MMLU 14.042 (NLL) | STEM 3.018 (NLL) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (Zero-Shot) | 0 | — | 30,6 % (29,2 %) | 1,2620 | 76,2 % (0,6420) | 61,35 % (0,9914) | 49,47 % (1,1063) |
| U(128) + SpinorMuon (este modelo) | 54 | 11.482 | 43,2 % (43,4 %) | 0,7226 | 76,1 % (0,6355) | 61,05 % (0,9605) | 50,46 % (1,0988) |
| OFTv2 (K=4, lr=1e-4) + AdamW | 216 | 10.833 | 43,0 % (43,2 %) | 0,7134 | 76,2 % (0,6673) | 61,04 % (1,0013) | 50,13 % (1,1265) |
| LoRA-Iso(r=128/192) + Muon | 54 | 10.529 | 42,0 % (42,2 %) | 0,7260 | 76,1 % (0,6450) | 60,68 % (0,9610) | 49,40 % (1,1186) |
| LoRA-Iso(r=128/192) + AdamW | 216 | 12.096 | 41,8 % (42,4 %) | 0,7636 | 76,3 % (0,6502) | 60,94 % (0,9811) | 49,01 % (1,1271) |
| LoRA(r=16) + Muon | 6 | 10.597 | 43,0 % (42,8 %) | 0,7467 | 75,3 % (0,6681) | 60,95 % (0,9878) | 50,70 % (1,1204) |
| LoRA(r=16) + AdamW | 24 | 12.209 | 42,0 % (41,8 %) | 0,8081 | 76,5 % (0,6457) | 61,08 % (0,9755) | 49,27 % (1,1245) |
| DoRA(r=16) + AdamW | 25 | 11.636 | 41,4 % (41,8 %) | 0,8052 | 76,1 % (0,6498) | 61,07 % (0,9871) | 49,37 % (1,1258) |

Segun el autor, en MMLU completo el modelo no presenta perdida significativa de exactitud frente al base (p = 0,142), obtiene el mejor NLL global (0,9605, frente al base con z = -10,61, p = 2,82e-26, y frente a OFTv2 con z = -19,75, p = 8,94e-87), supera significativamente a LoRA-Iso+Muon en exactitud (p = 0,0474) y es el unico adaptador de los siete que mejora el NLL tanto en STEM como en ARC-C respecto al base. En latencia de inferencia en BF16 sobre A100, el forward pass pasa de 105,27 a 103,31 ms, dentro del 1,2 % de los 102,11 ms del base, con un 99,37 % de coincidencia de token argmax.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada por el autor. Como referencia de la familia Llama-3.2-3B-Instruct (3.000 millones de parametros), el modelo completo en BF16 requiere alrededor de 6-7 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2 GB; no obstante, estos valores no estan confirmados para esta ficha.
- Version MLX 4-bit publicada aparte: 1,7 GB, apta para Macs con 8 GB o mas de memoria unificada con mlx-lm.
- GPU recomendadas: el entrenamiento se realizo en una A100 de 40 GB. Para inferencia, el tamaño del modelo es compatible con GPU de consumo de gama alta (por ejemplo, RTX 4090) y con GPU de centro de datos; no se proporcionan recomendaciones especificas del autor.
- Cabe en GPU de consumo: por el tamaño del modelo base (3B) es previsible que si, aunque la informacion proporcionada no aporta medidas propias de VRAM.
- Opciones de despliegue: transformers, vLLM, SGLang, llama.cpp y mlx-lm (con la version MLX 4-bit); compatible con text-generation-inference segun las etiquetas del repositorio.
- Latencia y throughput: en A100 BF16, 103,31 ms por forward pass (~1,2 % por encima del base, 102,11 ms). El throughput efectivo de entrenamiento del adaptador fue de 11.482 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP 500 Live | MMLU 14K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Llama-3.2-3B-U128-SpinorMuon-10k | No disponible (base 3B) | No disponible | 43,2 % | 61,05 % | Llama 3.2 Community | Hugging Face (0 descargas, 0 likes) |
| unsloth/Llama-3.2-3B-Instruct | No disponible (base 3B) | No disponible | 30,6 % (zero-shot) | 61,35 % | Llama 3.2 | Hugging Face |
| OFTv2 (K=4) + AdamW sobre la misma base | No disponible (base 3B) | No disponible | 43,0 % | 61,04 % | Llama 3.2 | Resultado experimental del autor |
| LoRA(r=16) + AdamW sobre la misma base | No disponible (base 3B) | No disponible | 42,0 % | 61,08 % | Llama 3.2 | Resultado experimental del autor |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de codigo Python y con 0 % de datos de replay general; podria degradar capacidades generales no medidas en dominios distintos de los evaluados, aunque los resultados de MMLU y ARC-C sugieren que el efecto es minimo.
- Solo soporta ingles (etiqueta de idioma en); no se garantiza un buen rendimiento multilingue.
- Modelo con 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay validacion independiente de los resultados mas alla del autor.
- Las metricas de benchmarks proceden unicamente del autor; no se han reproducido de forma independiente en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 3.000 millones de parametros en tareas fuera de codigo o de conocimiento general.
- Licencia Llama 3.2 Community License Agreement: impone restricciones de uso comercial y requisitos propios de la familia Llama (por ejemplo, condiciones de redistribucion y de etiquetado); conviene revisar el texto antes de un uso en produccion.
- El codigo y las herramientas de adaptador (spinor-muon) se publican bajo Apache-2.0, con licencia distinta a la de los pesos.
- No se publica longitud de contexto propia del ajuste; se asume la del modelo base, pero no se confirma en la ficha.
- El recuento de parametros no esta verificado por el autor en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Version MLX 4-bit: https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit
- Repositorio GitLab (codigo, scripts de verificacion, preprint Draft v4 y JSONs): https://gitlab.com/klooloo-group/spinor-muon
- Contacto del autor: kloolooML@pm.me
