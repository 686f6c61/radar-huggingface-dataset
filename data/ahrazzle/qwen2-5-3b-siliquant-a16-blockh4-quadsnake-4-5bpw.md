# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw es una copia cuantizada del modelo Qwen2.5-3B, desarrollada por Moissanite Labs / Foundation-0 (usuario de Hugging Face `ahrazzle`). No es un modelo nuevo: es un checkpoint comprimido del transformer Qwen2.5-3B original, almacenado a una media de 5,2390 bits por peso (objetivo nominal de 4,5 bpw) en lugar de 16 bits. La cuantización se aplica a 252 capas lineales mediante una retícula entera de 16 dimensiones (A_16), rotación Hadamard por bloques de 4 pesos (Block-H4) y una asignación de columnas a subbloques en orden serpentino (QuadSnake).

El interés de esta ficha no reside en capacidades nuevas, sino en el compromiso entre compresión y fidelidad: el checkpoint ocupa 2,27 GiB (2.440.040.322 bytes) con una compresión total de 2,5293x, y mantiene una perplejidad de 11,063591 en WikiText-2 frente a 10,970193 del modelo en BF16, con un 92,6859 % de coincidencia top-1. Está pensado para evaluación de investigación e inferencia cuantizada con `transformers`, no para servir en producción.

La relevancia actual es metodológica: el formato `siliquant-hf-v1` combina código de corrección de errores Extended Hamming [16,11,4] para reconstruir coordenadas de paridad, escalas almacenadas como patrones de bits IEEE-754 exactos y una lista dispersa de desbordamientos, lo que permite verificar la integridad del empaquetado sin pérdida (0 errores de síndrome en 173.408.256 bloques).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (`qwen2`), `tie_word_embeddings=True`, base Qwen/Qwen2.5-3B |
| Parametros totales | 2.050.986.216 (metadatos del Hub); 2.774.532.096 pesos en las 252 capas lineales cuantizadas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Retícula A_16 con Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), cocientes empaquetados al minimo de bytes (`qquot`, `k_bits` en {2,3,4}), escalas FP16/FP32 exactas, overflow CSR disperso; grupo `g=128`, objetivo 4,5 bpw, efectivo 5,2390 bpw |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Qwen Research Licence (heredada del modelo base); `license: other` en el Hub |
| Formato de pesos | safetensors, formato `siliquant-hf-v1`, con `custom_code` (requiere `trust_remote_code`) |

Datos adicionales del checkpoint: tamano del repo 2,4 GB; checkpoint de 2,27 GiB (2.440.040.322 bytes); compresion 3,0540x sobre pesos cuantizados y 2,5293x total; calibracion con 6.144 tokens disjuntos de validacion de WikiText-2; embeddings, `lm_head`, pesos de RMSNorm y sesgos permanecen en `bfloat16` sin tocar.

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de Qwen2.5-3B: un transformer decoder-only de la familia `qwen2` con embeddings atados (`tie_word_embeddings=True`). No hay entrenamiento adicional ni ajuste fino: la model card etiqueta el checkpoint como `base_model:finetune` pero el proceso descrito es exclusivamente de cuantizacion post-entrenamiento (PTQ) con calibracion sobre 6.144 tokens de validacion de WikiText-2.

Las innovaciones técnicas están en el esquema de cuantizacion, no en la red:

- **Retícula A_16 con código corrector de errores**: cada 16 pesos se ajustan a la retícula A_16 = 2Z^16 + C_[16,11,4]. Solo se almacenan 11 bits por grupo y las 5 coordenadas de paridad {0, 1, 2, 4, 8} se reconstruyen con el código Extended Hamming [16,11,4] (`qham11`), lo que supone 0,6875 bpw para esa parte.
- **Rotación Block-H4**: cada bloque de 4 pesos se mezcla con una transformada de Hadamard de 4 puntos antes del redondeo, repartiendo un peso grande entre varias coordenadas en lugar de concentrarlo en una sola.
- **Orden serpentino QuadSnake**: las columnas se asignan a subbloques en orden de ida y vuelta, de modo que columnas pesadas adyacentes alternan entre subbloques. Esto implica `gather` en tiempo de ejecucion salvo que se usen kernels fusionados.
- **Escalas exactas**: las escalas de bloque y de columna se guardan como patrones de bits IEEE-754 sin procesar (`scales_fp16_bits`, `colscale_fp32_bits`), evitando truncamientos silenciosos de mantisa al convertir a BF16.
- **Overflow CSR disperso**: los valores fuera del rango comun se almacenan como lista explícita `(row, column, value)` en lugar de ensanchar todas las entradas.

La verificación de integridad del empaquetado SECDED reporta 0 errores de síndrome sobre 173.408.256 bloques A_16.

## Capacidades

- Generacion de texto en ingles: es la tarea principal declarada (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y matematicas: capacidades heredadas de Qwen2.5-3B; no se documentan evaluaciones especificas en la informacion disponible.
- Generacion de codigo: evaluada indirectamente mediante perplejidad en CPython (3,166559 frente a 3,111936 en BF16, 94,9364 % de coincidencia top-1).
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card; el modelo base Qwen2.5-3B soporta mas idiomas, pero esta ficha no los declara.
- Capacidades especiales: no se declaran modo de razonamiento, vision ni audio. La unica particularidad es el formato de cuantizacion con decodificacion verificable.
- Ejecucion en CPU o CUDA con `from_pretrained` estandar, sin compilacion CUDA personalizada; los kernels PTX y AVX-512 incluidos son implementaciones de referencia.

## Casos de uso

- Evaluacion de investigacion en cuantizacion: el checkpoint sirve como referencia reproducible para comparar recetas de cuantizacion (Block-H4 frente a Block-H2, orden global frente a QuadSnake) midiendo perplejidad en WikiText-2 y CPython con el mismo pipeline de `transformers`.
- Pruebas de integridad de formatos de pesos: los 173.408.256 bloques A_16 con verificación SECDED permiten validar herramientas de empaquetado y despaquetado y detectar corrupciones en la cadena de conversión.
- Inferencia en equipos con poca VRAM: con 2,27 GiB de checkpoint, el modelo cabe en GPU de consumo de 4-8 GB y permite prototipar generacion de texto en ingles sin infraestructura de datacenter.
- Prototipado de asistentes conversacionales en ingles: la etiqueta `conversational` y la fidelidad del 92,6859 % top-1 frente a BF16 lo hacen util para demos internas de chat donde no se exige calidad de produccion.
- Experimentos de despliegue en CPU: al no requerir compilacion CUDA y ofrecer kernels de referencia AVX-512, es adecuado para bancos de pruebas en servidores sin GPU.
- Estudio de coste de los `gather` de QuadSnake: permite medir el impacto en latencia de las permutaciones en tiempo de ejecucion frente a kernels fusionados, un dato relevante para quien disene kernels de cuantizacion.
- Docencia y formacion: sirve para ilustrar cuantizacion con retículas, codigos correctores de errores y rotaciones Hadamard sobre un modelo real de 3B.

## Benchmarks y rendimiento

| Metrica | SiliQuant 4.5 bpw | BF16 (Qwen2.5-3B) | Diferencia |
|---|---|---|---|
| WikiText-2 PPL | 11,063591 | 10,970193 | +0,85 % |
| WikiText-2 KL | 0,023154 | referencia | no aplica |
| WikiText-2 top-1 agreement | 92,6859 % | 100 % | -7,3141 pp |
| CPython PPL | 3,166559 | 3,111936 | +1,76 % |
| CPython KL | 0,020494 | referencia | no aplica |
| CPython top-1 agreement | 94,9364 % | 100 % | -5,0636 pp |
| Errores de sindrome SECDED | 0 sobre 173.408.256 bloques | no aplica | no aplica |

Comparaciones internas de la receta reportadas por el autor, en WikiText-2: mejora del 4,24 % frente a Block-H2, del 11,03 % frente a orden global y del 6,54 % frente a Block-H4 sin permutar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 2,27 GiB; con activaciones y cache KV para contexto moderado, el uso se situa en torno a 3-4 GB en precision nativa del formato. No se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM; el modelo no requiere compilacion CUDA personalizada. No hay datos especificos para A100, H100 o RTX 4090 en la informacion disponible.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; en tarjetas de 4 GB el margen es ajustado.
- CPU: ejecutable en CPU con los kernels de referencia AVX-512 incluidos, sin garantia de rendimiento.
- Opciones de despliegue: `transformers` con `from_pretrained` y `trust_remote_code` (formato `siliquant-hf-v1` y `custom_code`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, estas rutas no estan soportadas de forma directa.
- Latencia y throughput: no disponibles. La model card advierte de que las permutaciones QuadSnake requieren `gather` en tiempo de ejecucion salvo que se usen kernels fusionados, lo que anade coste frente a una cuantizacion sin permutacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw | 2,05 B (metadatos) / 2,77 B en capas cuantizadas | no disponible | PPL WikiText-2 11,063591; 92,6859 % top-1 | Qwen Research Licence | Hugging Face, `siliquant-hf-v1`, `custom_code` |
| Qwen/Qwen2.5-3B (BF16) | 3 B | no disponible en esta ficha | PPL WikiText-2 10,970193 | Qwen Research Licence | Hugging Face, safetensors estandar |
| Block-H2 de la misma familia SiliQuant | misma base | no disponible | 4,24 % peor en WikiText-2 que esta variante | Qwen Research Licence | Coleccion SiliQuant en Hugging Face |
| Block-H4 sin permutar (misma familia) | misma base | no disponible | 6,54 % peor en WikiText-2 que esta variante | Qwen Research Licence | Coleccion SiliQuant en Hugging Face |

No se dispone de datos de otras familias de cuantizacion (GPTQ, AWQ, GGUF Q4) para Qwen2.5-3B en la informacion proporcionada, por lo que la comparativa se limita a variantes de la misma receta y al modelo base.

## Limitaciones y advertencias

- **No apto para produccion**: la propia model card lo declara para evaluacion de investigacion e inferencia cuantizada con `transformers`, no para servir en produccion.
- **Licencia restrictiva**: hereda la Qwen Research Licence del modelo base; el uso comercial esta sujeto a las condiciones de dicha licencia, no es una licencia permisiva.
- **Solo ingles**: la model card declara unicamente `en`; el rendimiento en otros idiomas no esta garantizado ni evaluado.
- **Perdida de fidelidad medible**: 92,6859 % de coincidencia top-1 en WikiText-2 y 94,9364 % en CPython implican que entre el 5 % y el 7 % de las predicciones difieren del modelo BF16.
- **Riesgo de alucinacion**: heredado de Qwen2.5-3B y potencialmente agravado por el error de cuantizacion; no hay evaluaciones de factualidad en la informacion disponible.
- **Dependencia de codigo personalizado**: requiere `trust_remote_code` y el formato `siliquant-hf-v1`; no funciona con cargadores estandar ni con motores de inferencia habituales como vLLM o llama.cpp.
- **Coste de las permutaciones**: QuadSnake exige `gather` en tiempo de ejecucion si no se usan kernels fusionados, lo que puede degradar la latencia.
- **Kernels de referencia**: los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no optimizadas para produccion.
- **Escalas y overflow**: la lista CSR de desbordamientos y las escalas en bits exactos anaden complejidad de despaquetado; cualquier herramienta externa debe respetar el formato para no truncar mantisas.
- **Sesgos**: no se documentan analisis de sesgo en la informacion disponible; deben asumirse los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw
- Coleccion SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliquant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
