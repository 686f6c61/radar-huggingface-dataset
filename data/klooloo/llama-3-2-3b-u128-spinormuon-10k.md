# klooloo/Llama-3.2-3B-U128-SpinorMuon-10k

## Resumen

Llama-3.2-3B-U128-SpinorMuon-10k es un ajuste fino del modelo Llama 3.2 3B Instruct (en su variante de Unsloth) publicado por el usuario klooloo. El modelo aplica una tecnica de adaptacion denominada U(128) Spinor-Muon, basada en adaptadores unitarios y simplécticos reales optimizados directamente sobre la variedad de Lie con un optimizador Riemannian Polar Muon.

El proposito principal es mejorar el rendimiento en generacion de codigo Python (evaluado en MBPP) sin degradar capacidades generales como MMLU o ARC-C, y sin anadir coste de inferencia: los adaptadores U(128) se pliegan algebraicamente en las matrices de pesos originales (`W_merged = W_0 @ U`), por lo que el checkpoint resultante se carga como un modelo Llama 3.2 estandar en transformers, vLLM, SGLang, llama.cpp o mlx-lm.

Es relevante porque demuestra una alternativa de PEFT (parameter-efficient fine-tuning) con menor uso de estado del optimizador y sin sobrecoste de latencia, pensada para investigadores que quieran replicar adaptaciones de codigo sobre modelos pequenos de la familia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptadores U(128) Spinor-Muon plegados |
| Parametros totales | No disponible en la informacion proporcionada (tamano de repo: 6.6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (herencia de Llama 3.2 3B, no especificada en la ficha) |
| Tipos de cuantizacion | No especificados; existe variante MLX 4-bit publicada aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License Agreement (codigo y tooling Apache-2.0) |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, llama.cpp, mlx-lm) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Llama-3.2-3B-Instruct` y se ajusta durante 10.000 pasos sobre 160.000 ejemplos de codigo Python barajados, con un total aproximado de 53,2 millones de tokens efectivos (sin pad) y 0% de datos generales de replay. La fuente de datos combina 367 ejemplos MBPP train+prompt, 18.141 ejemplos de CodeAlpaca-18k y 131.492 ejemplos de `nvidia/OpenCodeInstruct` verificados con tests unitarios; el autor reporta 0 solapamientos exactos por hash con los 16.042 elementos de evaluacion.

Los adaptadores U(128) se implementan como transformaciones unitarias simplécticas reales en la variedad de Lie U(128), con 7,08 millones de grados de libertad intrinsecos, optimizados mediante Riemannian Polar Muon en un unico buffer FP16 (54,0 MB de estado del optimizador, un 4,0× menor que AdamW denso en FP32, con un 6,66% de sobrecoste de optimizador y una deriva de unitariedad de 1,90e-6). Los 36/36 bloques de proyeccion se pliegan algebraicamente en los `nn.Linear` con una preservacion de isometria de Frobenius de 2,42e-07, de modo que no se necesitan adaptadores en tiempo de inferencia. El autor verifica un pase forward en BF16 sobre A100 de 105,27 a 103,31 ms (frente a 102,11 ms del modelo base, un 1,2% de diferencia) con un 99,37% de coincidencia en argmax de token.

## Capacidades

- Generacion de texto y conversacion (etiqueta `conversational`).
- Generacion de codigo Python, con enfasis en problemas tipo MBPP.
- Razonamiento general y respuesta a preguntas tipo MMLU y STEM.
- Integracion directa en pipelines de `transformers`, vLLM, SGLang, llama.cpp y mlx-lm sin codigo adicional.
- Soporte de `text-generation-inference` y de `endpoints_compatible`.
- Capacidades multilingues: limitado al ingles segun la metadata del modelo.
- Capacidades especiales adicionales (tool calling, agentes, vision, audio): no documentadas en la informacion disponible.

## Casos de uso

- Generacion de funciones Python en autocompletado de IDE: el modelo esta ajustado sobre MBPP y un corpus de codigo verificado, por lo que completa funciones cortas con sintaxis estandar sin necesitar adaptadores externos.
- Asistente de correccion de codigo en pipelines de integracion continua: al cargarse como Llama 3.2 estandar en vLLM o llama.cpp, puede servir como endpoint de generacion de parches sobre fragmentos Python.
- Aplicaciones de chat tecnicas en ingles: la base Instruct conserva el formato conversacional de Llama 3.2 y el ajuste con 0% de replay general mantiene precision de MMLU a 61,05% (frente a 61,35% del modelo base), lo que permite usarlo como asistente tecnico de proposito general.
- Investigacion sobre PEFT y optimizacion en variedades de Lie: los pesos plegados y los scripts verificables del repositorio GitLab permiten reproducir la trayectoria de 10.000 pasos y aplicar Spinor-Muon a otros modelos Llama.
- Despliegue en Apple Silicon: la variante MLX 4-bit publicada por el mismo autor ocupa 1,7 GB y esta preparada para `mlx-lm` en Macs con 8 GB o mas de memoria unificada.
- Evaluacion comparativa de adaptadores de bajo rango: el autor publica resultados contra LoRA(r=16), LoRA-Iso, OFTv2 y DoRA en MBPP, ARC-C y MMLU, lo que facilita usar este checkpoint como referencia experimental.
- Servicio de generacion en servidor: al no requerir codigo personalizado en el forward, se puede desplegar con TGI o vLLM sin cambios en el runtime.

## Benchmarks y rendimiento

Datos reportados en la model card, entrenamiento de 10.000 pasos sobre A100-40GB. Las cifras entre parentesis indican NLL cuando aplica.

| Modelo (10.000 pasos) | MBPP 500 Live | MBPP NLL | ARC-C 1K (NLL) | MMLU 14.042 (NLL) | STEM 3.018 (NLL) |
|---|---|---|---|---|---|
| Base (zero-shot) | 30,6% (29,2%) | 1,2620 | 76,2% (0,6420) | 61,35% (0,9914) | 49,47% (1,1063) |
| U(128) + SpinorMuon (este modelo) | 43,2% (43,4%) | 0,7226 | 76,1% (0,6355) | 61,05% (0,9605) | 50,46% (1,0988) |
| OFTv2 (K=4, lr=1e-4) + AdamW | 43,0% (43,2%) | 0,7134 | 76,2% (0,6673) | 61,04% (1,0013) | 50,13% (1,1265) |
| LoRA-Iso(r=128/192) + Muon | 42,0% (42,2%) | 0,7260 | 76,1% (0,6450) | 60,68% (0,9610) | 49,40% (1,1186) |
| LoRA-Iso(r=128/192) + AdamW | 41,8% (42,4%) | 0,7636 | 76,3% (0,6502) | 60,94% (0,9811) | 49,01% (1,1271) |
| LoRA(r=16) + Muon | 43,0% (42,8%) | 0,7467 | 75,3% (0,6681) | 60,95% (0,9878) | 50,70% (1,1204) |
| LoRA(r=16) + AdamW | 42,0% (41,8%) | 0,8081 | 76,5% (0,6457) | 61,08% (0,9755) | 49,27% (1,1245) |
| DoRA(r=16) + AdamW | 41,4% (41,8%) | 0,8052 | 76,1% (0,6498) | 61,07% (0,9871) | 49,37% (1,1258) |

El autor reporta: sin perdida significativa de precision en MMLU 14K frente al modelo base (p = 0,142), mejor NLL global en MMLU (0,9605, z = -10,61 frente a Base y z = -19,75 con p_Holm = 6,26e-86 frente a OFTv2), y un unico adaptador que mejora tanto el NLL de STEM 3.018 (p_Holm <= 3,33e-7) como el de ARC-C 1K respecto al modelo base. Tambien declara 11.482 tokens efectivos/s frente a 10.833 de OFTv2 y 10.529 de LoRA-Iso+Muon.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El tamaño del repositorio es de 6,6 GB, pero el recuento de parametros no esta verificado en la metadata y no se debe inferir de el.
- El autor reporta trekking forward en BF16 sobre A100-40GB (105,27 a 103,31 ms), lo que implica que la inferencia completa en BF16 cabe en GPU con al menos 16-24 GB de memoria, aunque no se publica una tabla de requisitos.
- GPU recomendadas: A100-40GB es la unica citada por el autor en la evaluacion. No se especifica soporte en H100, RTX 4090 u otras.
- Variante cuantizada: existe un checkpoint MLX 4-bit de 1,7 GB preparado para `mlx-lm` en Macs con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `transformers`, vLLM, SGLang, llama.cpp, mlx-lm, TGI y endpoints compatibles (la ficha declara 0,0% de sobrecoste de latencia por ser pesos plegados).
- Latencia y throughput: la model card indica 11.482 tokens efectivos/s durante el entrenamiento comparado; para inferencia solo se da el tiempo de forward BF16 en A100 (aproximadamente 103,31 ms) sin detallar batch ni longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP 500 Live | MMLU 14K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama-3.2-3B-U128-SpinorMuon-10k | No disponible (repo 6,6 GB) | No disponible | 43,2% | 61,05% | Llama 3.2 Community License | Hugging Face |
| Base `unsloth/Llama-3.2-3B-Instruct` | 3B (segun nombre) | No especificado en la ficha | 30,6% | 61,35% | Llama 3.2 Community License | Hugging Face |
| LoRA(r=16) + Muon (misma evaluacion) | Adaptador de rango 16 sobre el mismo base | No disponible | 43,0% | 60,95% | Llama 3.2 Community License | No publicado como checkpoint independiente en la informacion disponible |
| OFTv2 (K=4) + AdamW (misma evaluacion) | Adaptador OFT sobre el mismo base | No disponible | 43,0% | 61,04% | Llama 3.2 Community License | No publicado como checkpoint independiente en la informacion disponible |

## Limitaciones y advertencias

- El ajuste se entreno con 0% de datos generales de replay y unicamente con datos de codigo Python e ingleses; puede degradar capacidades fuera del dominio de programacion, aunque en las evaluaciones reportadas MMLU solo baja 0,30 puntos (61,35% a 61,05%).
- Idioma: la metadata declara solo ingles; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion: al ser un modelo de 3B la base, es previsible la generacion de codigo sintacticamente valido pero incorrecto en problemas complejos; no se aportan datos especificos de tasas de alucinacion.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; hereda los del modelo base Llama 3.2.
- La licencia Llama 3.2 Community License Agreement impone condiciones de uso comercial (politica de uso aceptable y atribucion); hay que revisar los terminos antes de desplegarlo en produccion.
- La variante MLX 4-bit cuantiza pesos reduciendo la precision; no se publican evaluaciones cuantizadas en comparacion con BF16.
- Repositorio con validacion limitada: el autor indica que el recuento de parametros no esta verificado y la model card publica resultados conjuntos para su propio método y para los competidores dentro de la misma evaluacion, sin benchmark independiente.
- Los scripts y whitepaper estan alojados en un repositorio GitLab personal (klooloo-group/spinor-muon); su mantenimiento y soporte no estan garantizados por una organizacion establecida.
- No se documentan capacidades de tool calling, agentes, vision ni audio, por lo que no se debe asumir su soporte.

## Enlaces

- Hugging Face: https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k
- Variante MLX 4-bit: https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit
- Repositorio GitLab (codigo Apache-2.0, tests, scripts de verificacion y whitepaper LaTeX): https://gitlab.com/klooloo-group/spinor-muon
- Whitepaper completo (15 paginas): `U128_Spinor_Muon_Whitepaper.pdf` (enlazado en la model card del modelo)
- Version resumida (5 paginas): `U128_Spinor_Muon_Twitter_Edition.pdf` (enlazado en la model card del modelo)
- Figura de trayectoria: `assets/figure1_10k_llama32.png` (en la model card)
- Contacto: kloolooML@pm.me
