# ahrazzle/Qwen2.5-0.5B-Siliquant-A16-BlockH4-QuadLPT-4.5bpw

## Resumen

Qwen2.5-0.5B-Siliquant-A16-BlockH4-QuadLPT-4.5bpw es una copia cuantizada del modelo Qwen2.5-0.5B de Alibaba Qwen, publicada por el autor ahrazzle (Moissanite Labs / Foundation-0) bajo el formato propietario `siliquant-hf-v1`. Se trata de un modelo de generacion de texto en ingles de 0,5B parametros, comprimido a una tasa efectiva de 5,2523 bits por peso (bpw) mediante cuantizacion en retícula entera de 16 dimensiones (A_16) con codificacion de correccion de errores Extended Hamming [16,11,4], rotacion Hadamard por bloques de 4 pesos (Block-H4) y reordenacion de columnas QuadLPT.

El checkpoint ocupa 484 MiB (507.502.032 bytes) frente a los aproximadamente 1 GB del modelo base en BF16, lo que supone una compresion total de 1,9468x y de 3,0463x sobre los pesos cuantizados. La propuesta es relevante para la investigacion en cuantizacion extrema de LLMs: demuestra que es posible almacenar pesos a ~5,25 bpw con una perdida de perplejidad moderada en WikiText-2 (18,312281 frente a 17,950473 en BF16, con un 91,0470% de coincidencia top-1) y sin errores de sindrome en 22.364.160 bloques.

No anade capacidades nuevas respecto a Qwen2.5-0.5B; su interes reside en la metodologia de compresion y en la verificacion algebraica del formato, no en el rendimiento del modelo en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, `tie_word_embeddings=True`) |
| Parametros totales | 360.454.824 (metadatos del Hub); 357.826.560 pesos en las 168 capas lineales cuantizadas |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | Retícula A_16 con Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), cocientes empaquetados por bytes minimos (`qquot`, 2-4 bits), escalas exactas IEEE-754, lista CSR de desbordamientos; embeddings, `lm_head`, RMSNorm y sesgos en bfloat16 |
| Idiomas soportados | Ingles (`en` en los tags; campo `language` no disponible) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-0.5B) |
| Formato de pesos | safetensors con `custom_code` (formato `siliquant-hf-v1`), libreria transformers |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B, un transformer decoder-only denso de 0,5B parametros con embeddings atados (`tie_word_embeddings=True`). Sobre el se aplica un esquema de cuantizacion post-entrenamiento (PTQ) en el que 168 capas lineales (357.826.560 pesos) se agrupan en bloques de 16 pesos y se proyectan sobre la retícula A_16 = 2Z^16 + C_[16,11,4]. Cada grupo se codifica con 11 bits sistematicos del codigo Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), que reconstruyen las 5 coordenadas de paridad {0, 1, 2, 4, 8}; los cocientes se empaquetan en bytes minimos con 2, 3 o 4 bits segun la capa, y los valores fuera de rango se guardan en una lista CSR dispersa (`qov_rowptr`, `qov_col`, `qov_val`) en lugar de ensanchar todas las entradas.

Antes del redondeo, cada bloque de 4 pesos se mezcla con una transformada Hadamard de 4 puntos (Block-H4), de modo que un peso grande se reparte entre las cuatro coordenadas en lugar de concentrarse en una. Las columnas se reordenan con QuadLPT (una variante de LPT, longest processing time) para que las columnas mas pesadas caigan en sub-bloques distintos. Las escalas de bloque y de columna se almacenan como patrones de bits IEEE-754 sin truncar (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar la perdida de mantisa al convertir a BF16. La calibracion uso 6.144 tokens disjuntos de validacion de WikiText-2. No se menciona ningun proceso de RLHF, DPO ni fine-tuning adicional sobre el modelo base.

## Capacidades

- Generacion de texto en ingles, heredada de Qwen2.5-0.5B; el autor indica explicitamente que no anade habilidades nuevas respecto al modelo base.
- Razonamiento basico y respuesta conversacional de un modelo de 0,5B parametros.
- Generacion de codigo limitada; el autor reporta calidad en CPython (PPL 4,972443 frente a 4,860631 en BF16).
- Inferencia en CPU o CUDA con `from_pretrained` estandar, sin compilacion CUDA personalizada; los kernels PTX y AVX-512 incluidos son implementaciones de referencia.
- No se documentan tool calling, function calling, modo agente, capacidades multimodales ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de investigacion en cuantizacion extrema: el modelo sirve como banco de pruebas reproducible para medir el impacto de la retícula A_16, la rotacion Block-H4 y la permutacion QuadLPT frente a variantes como Global Sort, Block-H2 o la version sin permutar, con metricas KL y coincidencia top-1 ya publicadas.
- Inferencia en dispositivos con memoria muy limitada: con 484 MiB de checkpoint puede cargarse en entornos edge o en CPU sin GPU dedicada, usando `from_pretrained` y los kernels de referencia.
- Prototipado de pipelines de generacion de texto en ingles donde el coste de memoria importa mas que la calidad absoluta, por ejemplo clasificacion de texto corto o generacion de resumenes breves.
- Validacion de formatos de cuantizacion: el formato `siliquant-hf-v1` incluye verificacion SECDED (0 errores de sindrome en 22.364.160 bloques), lo que permite probar herramientas de empaquetado y verificacion del repositorio Moissanite-Labs/siliquant.
- Base para experimentos de destilacion o fine-tuning ligero sobre un modelo ya comprimido, aprovechando que embeddings, `lm_head`, RMSNorm y sesgos permanecen en bfloat16.
- Estudio de la perdida de calidad en codigo: el autor publica perplejidad en CPython, lo que permite usar el modelo como referencia en experimentos de cuantizacion orientados a tareas de programacion.

## Benchmarks y rendimiento

| Metrica | SiliQuant A16 Block-H4 QuadLPT | BF16 (Qwen2.5-0.5B) | Diferencia |
|---|---|---|---|
| WikiText-2 PPL | 18,312281 | 17,950473 | +0,361808 |
| WikiText-2 KL | 0,025955 | - | - |
| WikiText-2 top-1 match | 91,0470% | 100% | -8,9530 pp |
| CPython PPL | 4,972443 | 4,860631 | +0,111812 |
| CPython KL | 0,023575 | - | - |
| CPython top-1 match | 92,7838% | 100% | -7,2162 pp |

Comparaciones internas publicadas por el autor en WikiText-2 KL: Global Sort 0,032504 (-20,15% respecto a este modelo), Block-H4 sin permutar 0,029413 (-11,76%) y Block-H2 (-3,76%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para los pesos en el formato cuantizado, mas overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU o CUDA. Cualquier GPU con al menos 1 GB de VRAM es suficiente (GTX 1050, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales y en muchas integradas.
- Opciones de despliegue: transformers con `from_pretrained` y `custom_code` (unica via documentada); no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI, y el formato `siliquant-hf-v1` es propietario, por lo que la compatibilidad con esos motores no esta disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no optimizadas para produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Siliquant-A16-BlockH4-QuadLPT-4.5bpw | 360,5M | No disponible | safetensors `siliquant-hf-v1`, 484 MiB | Apache 2.0 | Cuantizacion en retícula A_16 con codigo Hamming |
| Qwen/Qwen2.5-0.5B (BF16) | 494M aprox. | No disponible | safetensors BF16, ~1 GB | Apache 2.0 | Modelo base; PPL WikiText-2 17,950473 |
| Qwen2.5-0.5B en GGUF Q4_K_M | 494M aprox. | No disponible | GGUF, ~0,4 GB | Apache 2.0 | Formato estandar compatible con llama.cpp; no se dispone de metricas comparables en la informacion |

No se dispone de datos de benchmarks de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es para evaluacion e investigacion y que no es un servicio de produccion.
- Perdida de calidad medible: 91,0470% de coincidencia top-1 en WikiText-2 y 92,7838% en CPython respecto a BF16; la perplejidad empeora en ambas tareas.
- Modelo de 0,5B parametros: capacidad limitada de razonamiento, conocimiento factual y generacion de codigo complejo, heredada del modelo base.
- Idioma: solo ingles etiquetado; el rendimiento en castellano no esta documentado.
- Formato propietario `siliquant-hf-v1` con `custom_code`: requiere confiar en el codigo remoto del repositorio y no es compatible con motores de inferencia estandar como llama.cpp, vLLM u Ollama.
- Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no optimizadas; el rendimiento en produccion puede ser pobre.
- Riesgo de alucinacion propio de un modelo pequeno; no se han publicado evaluaciones de sesgo ni de seguridad.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales conocidas para uso comercial, aunque el formato de cuantizacion y el codigo asociado deben revisarse en el repositorio GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-0.5B-Siliquant-A16-BlockH4-QuadLPT-4.5bpw
- Coleccion SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliquant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
