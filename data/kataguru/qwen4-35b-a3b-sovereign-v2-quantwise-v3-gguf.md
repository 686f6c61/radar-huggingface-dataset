# kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-GGUF

## Resumen

Kataguru Qwen4-35B-A3B Sovereign-v2 QuantWise v3 GGUF es una recuantizacion comunitaria del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario kataguru. Se trata de un modelo de arquitectura MoE (Mezcla de Expertos) con vision y cabeza MTP (multi-token prediction) especulativa, sobre el que el autor aplica cuatro "cartuchos quirurgicos" disjuntos que modifican expertos enrutados en las capas L06-L37/L39: un modulo de desactivacion de rechazos (`SOMA v2.1b`), un cartucho de codigo (`Step 1C Coder`), uno de dominio fines/europeo y otro industrial-finlandes. Posteriormente comprime el resultado a GGUF mediante GPTQ por bloques con Cholesky secuencial y ridge no lineal (metodo propio del autor, `QuantWise v3`), sin parchear el motor `llama.cpp`.

El modelo se distribuye en dos niveles de cuantizacion pensados para GPUs de consumo: un nivel "16GB" (`IQ2_S/IQ3_XXS/IQ4_NL`, 13,37 GiB) y uno "24GB" (`IQ3_S/IQ4_NL`, 17,85 GiB), ambos con proyector de vision (`mmproj`) en `f16` y `Q8_0` y tablas PLE (`engram/`) separadas para descargar a RAM de CPU. El autor reporta reducciones de divergencia KL del 10-20 % frente a cuantizaciones convencionales de igual tamano, y 96,3 % en HumanEval (nivel 24GB).

Es relevante ahora porque combina tres cosas poco frecuentes en un modelo abierto cuantizado: soporte multimodal completo, modo de razonamiento ligero y una personalizacion de dominio (finlandes, afinacion "uncensored") con licencia Apache-2.0 heredada del modelo base. No obstante, la propia model card marca esta version como superseded por QuantWise 4.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision y cabeza MTP especulativa; pesos en GGUF |
| Parametros totales | 35B (indicado en el nombre del modelo; recuento sin verificar), aproximadamente 3B activos por token (A3B) |
| Parametros activos | Aproximadamente 3B (MoE, segun nomenclatura A3B) |
| Longitud de contexto | 16.384 tokens en las pruebas del autor (contexto soportado por el modelo base: no disponible) |
| Tipos de cuantizacion | Nivel 16GB: IQ2_S, IQ3_XXS, IQ4_NL (PLE en IQ4_NL). Nivel 24GB: IQ3_S, IQ4_NL (PLE en Q5_1). Proyector vision en f16 y Q8_0 |
| Idiomas soportados | No disponible oficialmente; el autor declara optimizacion para finlandes, europeo e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`main` + `mmproj` + `engram/` PLE); existe edicion MLX de 29,75 GiB |
| Modificaciones sobre el base | 4 cartuchos quirurgicos disjuntos, 1.152 expertos enrutados modificados en total, 0 solapamiento; escudo de desinicizacion en `lm_head` (factor 0,93 sobre 55.328 filas CJK) |
| Tamano del repo | 76,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 35B parametros totales y aproximadamente 3B activos (nomenclatura A3B), al que el autor anade una cabeza MTP oficial de 1207 tokens (`blk.40.*`) para decodificacion especulativa y proyectores de vision multimodales. Sobre los pesos BF16 oficiales se injertan cuatro modulos disjuntos, sin expertos compartidos entre ellos: `SOMA v2.1b` (ablacion selectiva de la direccion de rechazo en L06-L39, 52 proyecciones de tronco y 2.053 expertos selectivos), `Step 1C Coder` (384 expertos enrutados en L06-L37), `Sovereign v2.0 FI/Euro` (384 expertos) y `Sovereign v2.1 Industrial-FI + Kotus` (384 expertos). Ademas se aplica un escudo gentle 0,93 sobre filas Han/CJK de la capa `lm_head` para reducir "bleed" de escritura china.

El metodo de cuantizacion es propio del autor (`QuantWise v3`): GPTQ por bloques con Cholesky secuencial sobre las 40 capas de SwiGLU, con orden `DOWN > UP`, combinado con ridge no lineal en forma cerrada, y sin parches del motor `llama.cpp`. El autor compara frente a `llama-quantize --imatrix` (RTN) a iguales tamanos, reportando reduccion de divergencia KL media en tres lenguajes de 15,9 % en el nivel 16GB y 10,6 % en el 24GB. No se documenta el proceso de entrenamiento de los cartuchos (numero de tokens, datos, si hubo RLHF o DPO) ni del modelo base. La model card indica que esta release queda reemplazada por QuantWise 4.1.

## Capacidades

- Generacion de texto armonico y razonamiento, con cabeza MTP especulativa para acelerar la decodificacion.
- Generacion de codigo de alta precision: el autor reporta 96,3 % en HumanEval y 88,4 % en HumanEval+ con el nivel 24GB.
- Vision: soporte de imagen mediante proyectores `mmproj` en f16 y Q8_0.
- Idiomas: optimizado por autor para finlandes (morfologia Kotus-200: 71,0 % en nivel 24GB), ingles y lenguas europeas (control de bleed CJK 0/120 en Euro-120 para el nivel 24GB).
- Desinhibicion controlada (`SOMA`): elimina rechazos falsos y reten sensual mientras mantiene bloqueo de danos graves (4/4 rechazados en la prueba del autor).
- Compatibilidad con stock `llama.cpp`, LM Studio y formato MLX en Apple Silicon.
- Modo de pensamiento controlable: la model card menciona `enable_thinking=False` y valores de "effort" (p. ej. `effort=low`), aunque la informacion disponible no detalla el mecanismo.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion local: el nivel 24GB alcanza 96,3 % en HumanEval con 196 tok/s en decodificacion, lo que permite integracion en entornos de desarrollo sin acceso a APIs externas.
- Desarrollo en finlandes: el cartucho `Industrial-FI + Kotus` cubre terminologia tecnica y morfologia nativa, util para documentacion tecnica y redaccion de producto en ese idioma.
- Analisis multimodal en local: la inclusion de `mmproj` permite describir imagenes o extraer texto de capturas en una estacion de trabajo con una sola GPU de 24GB.
- Traduccion y redaccion europea: el cartucho `Sovereign FI/Euro` y el control de bleed CJK a 0/120 lo hacen adecuado para textos en lenguas europeas con contaminacion de escritura no latina.
- Investigacion sobre desinhibicion: el modulo `SOMA` permite estudiar el comportamiento de rechazos en modelos abiertos con un control selectivo documentado (6/6 benignos, 4/4 danos graves rechazados).
- Despliegue en Mac: la edicion MLX de 29,75 GiB cubre Apple Silicon para pruebas de laboratorio con memoria unificada grande.
- Prototipado de inferencia especulativa: la cabeza MTP de 1207 tokens es util para medir aceleraciones en `llama.cpp` sin cambiar de modelo de referencia.

## Benchmarks y rendimiento

Resultados reportados por el autor en una sola RTX 5090 (`llama.cpp b13029`, `-ngl 99 -ot per_layer_token_embd=CPU -fa on --jinja`), comparados con `llama-quantize --imatrix` a igual tamano:

| Metrica | QuantWise v3 16GB | QuantWise v3 24GB | RTN 16GB | RTN 24GB |
|---|---:|---:|---:|---:|
| Tamano principal | 13,37 GiB | 17,85 GiB | 13,37 GiB | 17,85 GiB |
| KLD fines | 0,131045 | 0,070978 | 0,165410 | 0,074771 |
| KLD ingles | 0,137963 | 0,055775 | 0,153202 | 0,060526 |
| KLD codigo | 0,102751 | 0,047568 | 0,123586 | 0,059611 |
| KLD medio 3 idiomas | 0,123920 (−15,9 %) | 0,058107 (−10,6 %) | 0,147399 | 0,064969 |
| HumanEval | 87,2 % | 96,3 % | no disponible | no disponible |
| HumanEval+ | 82,3 % | 88,4 % | no disponible | no disponible |
| Kotus-200 (finlandes) | 65,50 % | 71,00 % | no disponible | no disponible |
| Velocidad prosa FI | 177,2 tok/s | 181,5 tok/s | no disponible | no disponible |
| Velocidad codigo EN | 188,1 tok/s | 195,9 tok/s | no disponible | no disponible |

No se han publicado resultados de otros benchmarks (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Nivel 16GB: peso principal de 13,37 GiB; junto con PLE `IQ4_NL` y proyector de vision en Q8_0 cabe en una GPU de 16GB.
- Nivel 24GB: peso principal de 17,85 GiB; junto con PLE `Q5_1` y `mmproj` cabe en una GPU de 24GB.
- GPU verificadas por el autor: una RTX 5090 con `-ngl 99 -ot per_layer_token_embd=CPU -fa on`. GPU recomendadas oficialmente: no disponibles; por tamano encaja en RTX 4090, RTX 5090 y L40S, y en Mac con 32-64 GB de memoria unificada usando la edicion MLX (29,75 GiB).
- No cabe en GPUs consumer de 8-12GB con el nivel 24GB; el nivel 16GB es el minimo viable.
- Despliegue: `llama.cpp`, `llama-server`, Ollama, LM Studio, y MLX en Apple Silicon. TGI y vLLM no se mencionan en la informacion disponible.
- Velocidad medida: 177-196 tok/s de decodificacion con 512 tokens de generacion en RTX 5090. El traspaso de PLE a CPU requiere el flag `-ot per_layer_token_embd=CPU`.
- La cabeza MTP esta incluida pero no se reporta la aceleracion obtenida con decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Renderimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| Kataguru Qwen4-35B-A3B Sovereign-v2 QuantWise v3 | ~35B totales, ~3B activos (segun nombre) | 16.384 (en pruebas) | Apache-2.0 | HumanEval 96,3 % (24GB) | GGUF y MLX en Hugging Face |
| QuantWise 4.1 (sucesor del mismo autor) | ~35B totales, ~3B activos | no disponible | Apache-2.0 | no disponible (se anuncia mayor precision: Good 17,86 GiB / Medium 13,50 GiB / Small 10,50 GiB) | GGUF en Hugging Face |
| Qwen4-35B-A3B oficial | ~35B totales, ~3B activos | no disponible | Apache-2.0 | no disponible en la info | BF16 en Hugging Face |
| QuantWise v3 MLX | ~35B totales, ~3B activos | no disponible | Apache-2.0 | no disponible | 29,75 GiB, 3.260/3.260 claves |

## Limitaciones y advertencias

- Esta release esta marcada como superseded por QuantWise 4.1; el autor recomienda usar la version nueva.
- Proveedor comunitario (kataguru), no el autor original del modelo base; los resultados de benchmarks y KLD proceden solo de la model card y no se han verificado de forma independiente.
- Los modificaciones quirurgicas (desinhibicion `SOMA`, escudo de desinicizacion en `lm_head`) son no estandar y pueden alterar el comportamiento en tareas ajenas a las probadas.
- Riesgo de alucinacion: no se documentan tasas de hallucinacion ni evaluaciones en un conjuntos independientes.
- Idiomas: el autor solo verifica finlandes, ingles y seis lenguas europeas; no hay datos de cobertura multilingue general.
- La licencia Apache-2.0 procede del modelo base, pero los cartuchos personalizados no documentan su licencia propia ni el origen de los datos usados para construirlos.
- Requiere descargar PLE aparte a CPU para que quepa en 16GB; olvidar el flag `-ot per_layer_token_embd=CPU` puede provocar errores de memoria.
- La evaluacion de velocidad se ha hecho en una RTX 5090 con contexto de 16K; el rendimiento en GPUs inferiores no se reporta.
- El perfilado "uncensored" puede no ser adecuado para productos que requieran politicas de moderacion estrictas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-GGUF
- Version MLX: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-MLX
- Version sucesora QuantWise 4.1: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v4.1-GGUF
- DOI Zenodo: https://zenodo.org/record/25645040
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
