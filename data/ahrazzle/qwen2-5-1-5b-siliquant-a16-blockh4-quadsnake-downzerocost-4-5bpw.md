# ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw

## Resumen

Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw es una copia cuantizada del modelo Qwen2.5-1.5B de Alibaba, publicada por ahrazzle bajo el paraguas de Moissanite Labs. No es un modelo nuevo: hereda íntegramente la arquitectura y los pesos del original, pero los comprime mediante una técnica propia de cuantización en retícula (lattice quantization) que reduce el almacenamiento de 16 bits por peso a 5,19 bits por peso efectivos.

La propuesta técnica se apoya en tres ideas: codificar cada grupo de 16 pesos sobre la retícula A_16 con un código de Hamming extendido [16,11,4] que reconstruye 5 coordenadas de paridad, aplicar una rotación Hadamard de bloque H4 a cada grupo de 4 pesos antes del redondeo y plegar la permutación de entrada de `down_proj` en las matrices `gate_proj`/`up_proj` durante la construcción del checkpoint, de modo que en inferencia no haya reordenamientos en tiempo de ejecución.

Es relevante porque demuestra que se puede comprimir un transformer de 1.500 millones de parámetros hasta 1,23 GiB con una pérdida de perplejidad de solo 0,19 puntos en WikiText-2 (12,80 frente a 12,62 en BF16) y un 92,49 % de acuerdo top-1, sin kernels CUDA personalizados ni compilación adicional. Está pensado para evaluación e investigación, no para servir en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (`qwen2`), `tie_word_embeddings=True`, con 196 capas lineales cuantizadas |
| Parametros totales | 1.050.735.530 (metadatos del Hub); 1.310.195.712 pesos cuantizados en las 196 capas lineales |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-1.5B) |
| Tipos de cuantizacion | Retícula A_16 con Hamming extendido [16,11,4] (`qham11`, 0,6875 bpw), cocientes empaquetados al mínimo byte (`qquot`, k_bits=4), desbordamientos CSR dispersos, escalas en bits IEEE-754 exactos; objetivo 4,5 bpw, efectivo 5,1900 bpw; grupo g=128 |
| Idiomas soportados | Inglés (`en` según la model card) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-1.5B) |
| Formato de pesos | safetensors con `custom_code` (librería `transformers`), tamaño del repo 1,3 GB, checkpoint de 1.317.189.257 bytes (1,23 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B, un transformer denso con embeddings y `lm_head` atados. Sobre él se aplica la receta `A16-HF-v1` (`b45_hA16_BlockH4_quad_snake_down_zerocost`, grupo g=128, objetivo 4,5 bpw). Cada vector de pesos cuantizado se codifica en la retícula A_16 = 2Z^16 + C_[16,11,4]: de cada 16 pesos se almacenan 11 bits sistemáticos y las 5 coordenadas de paridad {0, 1, 2, 4, 8} se reconstruyen con el código Extended Hamming [16,11,4]. Antes del redondeo, cada bloque de 4 pesos se mezcla con una rotación Hadamard H4 para repartir el peso de los valores grandes entre coordenadas.

La innovación principal es el plegado offline de `down_proj`: la permutación de filas que `down_proj` necesitaría en inferencia se empuja a las filas de salida de `gate_proj` y `up_proj` al construir el checkpoint, con lo que las 196 capas cargan con `perm_in=None` y el sobrecoste de gather en tiempo de ejecución es del 0,00 %. El orden serpentino QuadSnake asigna columnas a sub-bloques de forma alterna para que columnas pesadas contiguas no caigan en el mismo sub-bloque. Las escalas de bloque y de columna se guardan como patrones de bits IEEE-754 en bruto (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar truncamientos silenciosos de mantisa al convertir a BF16. Embeddings, `lm_head`, pesos de RMSNorm y sesgos permanecen en bfloat16 sin tocar.

La calibración utilizó 6.144 tokens de validación de WikiText-2 disjuntos. El empaquetado es SECDED sin errores: 81.887.232 bloques A_16 con 0 errores de síndrome. No se indica en la información disponible si hubo entrenamiento adicional, RLHF o DPO; se trata de una cuantización post-entrenamiento del modelo original.

## Capacidades

- Generación de texto en inglés, heredada de Qwen2.5-1.5B.
- Razonamiento básico, código y matemáticas elementales, en la medida en que las soporta el modelo base de 1,5B.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- No se documenta en la información proporcionada soporte de tool calling, function calling, agentes, visión ni audio; el autor indica explícitamente que el modelo "no tiene habilidades más allá de su modelo base".
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Evaluación de técnicas de cuantización: el checkpoint permite reproducir las métricas publicadas (PPL 12,804216 en WikiText-2, PPL 3,802756 en CPython, 92,4902 % y 94,7896 % de acuerdo top-1) y comparar la receta A16-HF-v1 frente a Block-H2 u otras alternativas en un modelo de referencia pequeño.
- Inferencia en CPU o GPU de gama baja: con 1,23 GiB de checkpoint y soporte de `from_pretrained` estándar en CPU o CUDA, cabe en portátiles y en GPUs con 4 GB o más de VRAM, útil para prototipos de generación de texto en inglés sin infraestructura dedicada.
- Investigación sobre códigos correctores en cuantización: los bloques A_16 con Hamming extendido [16,11,4] y el empaquetado SECDED permiten estudiar la relación entre distancia mínima del código y degradación de perplejidad.
- Estudio del plegado de permutaciones en inferencia: el caso `down_proj` con `perm_in=None` en las 196 capas sirve como ejemplo reproducible de cómo eliminar gathers en tiempo de ejecución sin tocar los kernels.
- Docencia y experimentación con formatos de pesos personalizados: el repositorio `Moissanite-Labs/quant` incluye herramientas de empaquetado y verificación que se pueden aplicar a este checkpoint para entender el formato `A16-HF-v1`.
- Generación de texto en inglés para tareas ligeras de resumen o completado en entornos con memoria limitada, aceptando la pérdida de calidad de 0,19 puntos de perplejidad frente a BF16.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia BF16 |
|---|---|---|
| WikiText-2 PPL | 12,804216 | 12,617995 |
| WikiText-2 KL | 0,022783 | — |
| WikiText-2 top-1 agreement | 92,4902 % | — |
| CPython PPL | 3,802756 | 3,739529 |
| CPython KL | 0,015399 | — |
| CPython top-1 agreement | 94,7896 % | — |
| Compresion de pesos cuantizados | 3,0829x | — |
| Compresion total | 2,3439x | — |
| Sobrecoste de gather en runtime | 0,00 % | — |
| Errores de sindrome SECDED | 0 sobre 81.887.232 bloques | — |

El autor afirma que este checkpoint es el "campeón WikiText-2 KL" de Qwen2.5-1.5B en la receta A16-HF-v1, con una mejora del 2,14 % frente a Block-H2 (KL 0,023281). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB de pesos más overhead de activaciones y caché KV; en la práctica, menos de 2 GB en cuantización de 4,5 bpw.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; funciona en RTX 3050, RTX 4060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más; también en CPU.
- Opciones de despliegue: `transformers` con `from_pretrained` (requiere `custom_code`); el autor indica que no es para serving en producción. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona kernels PTX y AVX-512 de referencia incluidos, sin compilación CUDA personalizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw | 1.050.735.530 | No disponible | Apache 2.0 | safetensors + custom_code | 5,19 bpw efectivos, 1,23 GiB, PPL WikiText-2 12,804 |
| Qwen/Qwen2.5-1.5B (BF16) | 1.540 millones aprox. (modelo base) | No disponible | Apache 2.0 | safetensors | Referencia sin cuantizar, PPL WikiText-2 12,618 |
| Qwen2.5-1.5B-A16-BlockH2 (receta Block-H2) | No disponible | No disponible | Apache 2.0 | safetensors | KL 0,023281, superado por este checkpoint en un 2,14 % |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es para evaluación e investigación, no para serving en producción.
- Degradación medible frente a BF16: 0,19 puntos de perplejidad en WikiText-2 y 0,06 en CPython, con un 7,5 % de desacuerdo top-1 en WikiText-2.
- Idioma limitado al inglés según la model card; no se declaran otros idiomas.
- Riesgo de alucinación heredado del modelo base de 1,5B, que es pequeño y con conocimiento factual limitado.
- Requiere `trust_remote_code` y la librería `custom_code` para cargar los pesos; no es un checkpoint estándar de `transformers`.
- Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no optimizadas para producción.
- No se documentan sesgos específicos; los sesgos del modelo base Qwen2.5-1.5B se heredan sin mitigación adicional.
- La licencia Apache 2.0 se hereda del modelo base, por lo que el uso comercial está permitido en los términos de dicha licencia, aunque el autor desaconseja su uso en producción por la naturaleza experimental de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
- Repositorio de cuantización: https://github.com/Moissanite-Labs/quant
- Colección del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Variante relacionada: https://huggingface.co/ahrazzle/Qwen2.5-1.5B-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw-mlabs
