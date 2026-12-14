# dbstraffin/MiniCPM5-DSpark-GGUF

## Resumen

MiniCPM5-DSpark-GGUF es un conjunto de cuantizaciones GGUF del cabezal borrador (draft head) DSpark para el modelo MiniCPM5-15B-A2.5B, publicado por el usuario dbstraffin. No se trata de un modelo generativo completo, sino de un componente auxiliar de 0,4 mil millones de parametros (aproximadamente 428,6 millones segun los metadatos del Hub) disenado para actuar como draft en decodificacion especulativa dentro de llama.cpp, mediante el mecanismo `draft-dspark`. El modelo base del que deriva es openbmb/MiniCPM5-15B-A2.5B-DSpark, publicado por OpenBMB bajo licencia Apache-2.0.

El problema que resuelve es concreto: acelerar la inferencia del modelo objetivo MiniCPM5-15B-A2.5B sin alterar la salida. El cabezal propone tokens candidatos que el modelo grande verifica, de modo que la salida greedy resulta byte a byte identica a la de la inferencia sin especulacion. Este repositorio ofrece versiones cuantizadas (de Q8_0 a Q2_K) del cabezal en formato GGUF, lo que reduce su huella de 439 MiB a 152 MiB y permite integrarlo en despliegues con llama.cpp.

Su relevancia practica radica en la evaluacion publicada: el autor mide la tasa de aceptacion del draft cuantizado frente a la referencia BF16 en dos corpus retenidos (prosa y codigo Rust) y tres longitudes de contexto (4k, 16k, 64k), demostrando que las cuantizaciones Q8_0 a Q4_K_M preservan la aceptacion, mientras que Q3_K_M y Q2_K degradan la aceleracion. Es una ficha de interes para quienes sirven MiniCPM5-15B-A2.5B en produccion y quieren reducir latencia con un draft de baja huella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark draft head (arquitectura `dflash` segun la model card), componente de decodificacion especulativa |
| Parametros totales | 428.633.601 (aproximadamente 0,4B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como propiedad del draft; evaluado con contexto objetivo de 4k, 16k y 64k |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio contiene unicamente cuantizaciones del cabezal DSpark, no un modelo entrenado desde cero. Segun la model card, los pesos se obtuvieron mediante re-cuantizacion simple con `llama-quantize` (sin imatrix ni fine-tuning) a partir de la conversion BF16 a GGUF publicada por OpenBMB, usando llama.cpp v1.1.1 (commit 1579b02). Los pesos son identicos a la release oficial en safetensors; solo cambia el formato de almacenamiento. La arquitectura del draft se identifica como `dflash` y su funcion es proponer tokens candidatos que el modelo objetivo MiniCPM5-15B-A2.5B verifica en cada paso.

No se dispone de informacion sobre el dataset de entrenamiento del cabezal DSpark, el numero de tokens utilizados ni si hubo etapas de RLHF o DPO. La model card se centra exclusivamente en el proceso de cuantizacion y en la evaluacion de la tasa de aceptacion, no en el entrenamiento del draft original. La innovacion tecnica destacable es el propio mecanismo `draft-dspark` de llama.cpp, que combina un draft pequeno con el modelo objetivo para mantener salidas lossless (identicas byte a byte) mientras se acelera la generacion.

## Capacidades

- Decodificacion especulativa: actua como draft en llama.cpp mediante `-hfd` o `--spec-draft-hf`, proponiendo tokens que el modelo objetivo verifica.
- Salida lossless: con cualquier cuantizacion de este repositorio, la salida greedy es byte a byte identica a la inferencia sin especulacion (verificado por cuantizacion).
- Aceleracion de inferencia: mantiene la tasa de aceptacion del draft BF16 con Q8_0 a Q4_K_M, segun la evaluacion del autor.
- Integracion con llama-server: se usa junto al objetivo MiniCPM5-15B-A2.5B en el mismo servidor.
- No es un modelo conversacional autonomo: no genera respuestas por si mismo, no soporta tool calling ni agentes de forma independiente.
- Capacidades multilingues: no disponibles (el draft no se evalua por idioma; hereda el comportamiento del objetivo).
- Capacidades especiales: ninguna mas alla de la especulacion; no hay vision, audio ni modo thinking propio.

## Casos de uso

- Servicio de MiniCPM5-15B-A2.5B con baja latencia: desplegar el objetivo en Q4_K_M con el draft Q8_0 en llama-server para reducir el tiempo por token manteniendo la salida identica; adecuado porque la evaluacion confirma que Q8_0 replica la aceptacion del BF16.
- Generacion de codigo en produccion: usar el draft en tareas de codigo, donde la aceptacion medida es alta (74,5% a 4k y 71,2% a 16k con Q8_0), lo que se traduce en mayor aceleracion en workloads estructurados.
- Contexto largo en servidores con memoria limitada: emplear Q4_K_M como minimo recomendado para servir a 64k de contexto, ya que la model card indica que por debajo de ese nivel la aceptacion cae en profundidad.
- Entornos con GPU de gama media: el draft Q8_0 ocupa 439 MiB y Q4_K_M 243 MiB, por lo que cabe junto al objetivo en GPUs consumer sin desplazar el presupuesto de VRAM del modelo principal.
- Despliegue en llama.cpp sobre hardware modesto: la evaluacion se realizo en una RTX 2000 Ada, lo que sirve de referencia para estaciones de trabajo con GPU de 16 GB.
- Experimentacion con decodificacion especulativa: comparar tasas de aceptacion por cuantizacion en el propio corpus para decidir el equilibrio entre huella y velocidad antes de produccion.
- Pipeline de CI/CD para validacion de latencia: usar el draft Q8_0 como configuracion de referencia y medir regresiones de aceptacion en cada actualizacion del objetivo.

## Benchmarks y rendimiento

La model card publica tasas de aceptacion del draft (porcentaje de tokens propuestos que el objetivo acepta), con objetivo MiniCPM5-15B-A2.5B en Q4_K_M, decodificacion greedy, 2 tokens borrador por paso, en llama.cpp `draft-dspark` sobre RTX 2000 Ada, con dos corpus retenidos (prosa y codigo Rust):

| Draft | Prosa 4k | Prosa 16k | Prosa 64k | Codigo 4k | Codigo 16k | Codigo 64k |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 46,9% | 28,8% | 23,1% | 74,5% | 71,2% | 44,0% |
| Q8_0 | 48,4% | 30,8% | 24,0% | 74,5% | 71,2% | 44,0% |
| Q6_K | 46,9% | 29,7% | 23,1% | 72,1% | 71,2% | 40,3% |
| Q5_K_M | 50,0% | 28,8% | 21,5% | 72,1% | 71,2% | 41,6% |
| Q4_K_M | 48,4% | 29,7% | 24,0% | 64,5% | 68,9% | 42,6% |
| Q3_K_M | 46,9% | 29,7% | 20,9% | 67,6% | 72,1% | 44,0% |
| Q2_K | 42,6% | 24,1% | 14,4% | 65,5% | 53,3% | 21,7% |

Conclusion del autor: Q8_0 a Q4_K_M siguen la aceptacion del BF16 dentro del ruido del corpus; Q3_K_M diverge en profundidad y Q2_K colapsa y elimina la aceleracion. Para contexto largo se recomienda Q4_K_M o superior, siendo Q8_0 la opcion mas segura. No se publican resultados de benchmarks de calidad del modelo objetivo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del draft: 439 MiB (Q8_0), 340 MiB (Q6_K), 290 MiB (Q5_K_M), 243 MiB (Q4_K_M), 197 MiB (Q3_K_M) y 152 MiB (Q2_K), adicionales a la VRAM del objetivo MiniCPM5-15B-A2.5B.
- GPU de referencia en la evaluacion: RTX 2000 Ada (16 GB), suficiente para objetivo Q4_K_M mas draft Q8_0 a 64k de contexto.
- GPU recomendadas: cualquier GPU con VRAM holgada tras cargar el objetivo; el draft es marginal. Para el objetivo, A100, H100 o RTX 4090 ofrecen margen amplio a contextos largos.
- Cabe en GPU consumer: si, el draft por si solo cabe en cualquier GPU consumer; el limite lo marca el objetivo de 15B.
- Opciones de despliegue: llama.cpp (`llama-server` con `-hfd` o `--spec-draft-hf` y `--spec-type draft-dspark`). No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo tasas de aceptacion, que determinan la aceleracion relativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dbstraffin/MiniCPM5-DSpark-GGUF (este) | 0,4B | no disponible (evaluado a 64k) | Draft especulativo cuantizado en GGUF | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF | 0,4B | no disponible | Draft especulativo en BF16 GGUF | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | 0,4B | no disponible | Draft especulativo en safetensors | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo draft en distintos formatos, ya que la informacion disponible no incluye otros cabezales especulativos comparables (por ejemplo, draft heads de otras familias o modelos EAGLE/Medusa). Diferencias clave: este repositorio ofrece cuantizaciones de menor huella que la version BF16 oficial, con la contrapartida de perdida de aceptacion por debajo de Q4_K_M.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como draft de decodificacion especulativa en llama.cpp; no genera respuestas por si mismo.
- Cuantizaciones bajas degradadas: Q3_K_M diverge en profundidad y Q2_K colapsa la aceptacion (21,7% en codigo a 64k frente a 44,0% del BF16), eliminando la aceleracion.
- Evaluacion limitada: solo se probaron objetivo Q4_K_M, decodificacion greedy, dos corpus (prosa y codigo Rust), una GPU (RTX 2000 Ada) y 2 tokens borrador por paso. No se probaron otras cuantizaciones del objetivo, imatrix, fine-tuning, muestreo no greedy, serving concurrente ni otros dominios.
- Dependencia de la version de llama.cpp: la model card cita llama.cpp v1.1.1 (commit 1579b02); cambios en el mecanismo `draft-dspark` pueden alterar el comportamiento.
- Sesgos y alucinacion: no evaluados en la informacion disponible; al ser un draft, la calidad final la determina el modelo objetivo.
- Licencia: Apache-2.0 heredada de OpenBMB, permite uso comercial, pero conviene revisar los terminos del modelo objetivo MiniCPM5-15B-A2.5B por separado.
- Validacion recomendada: medir la tasa de aceptacion en el propio workload antes de desplegar un draft de baja precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dbstraffin/MiniCPM5-DSpark-GGUF
- Modelo base safetensors: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Conversion BF16 GGUF de referencia: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
