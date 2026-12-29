# 1bit-MONSTER/Mamba-370M-GGUF

## Resumen

Mamba-370M-GGUF es la conversion a formato GGUF del modelo Mamba-370M de state-spaces, realizada por el usuario 1bit-MONSTER. Se trata de una arquitectura de espacio de estados (SSM) pura, sin mecanismos de atencion ni capas MoE, con 371.516.416 parametros. El modelo base fue convertido desde su copia en formato transformers (`state-spaces/mamba-370m-hf`, commit `b519127f`) y se distribuye bajo licencia Apache 2.0.

El repositorio incluye una version en precision f16 (recomendada por el autor) y cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M y Q4_K_M). Segun las mediciones del autor, ninguna cuantizacion alcanza el umbral de calidad autoimpuesto (95 % de coincidencia en top-1 frente al f16), por lo que las versiones cuantizadas se recomiendan unicamente para entornos con memoria restringida.

Su relevancia actual radica en que el repositorio documenta y reproduce una correccion del kernel Vulkan `SSM_SCAN` para Mamba-1, que elevo el rendimiento de decodificacion de 25,8 tok/s a 173,5 tok/s en hardware Strix Halo. Ademas, sirve como caso de referencia para la ruta de ejecucion GGUF de Mamba en el motor 1bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-1 (SSM puro, sin atencion ni MoE) |
| Parametros totales | 371.516.416 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16 (recomendada), Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Mamba-370M emplea una arquitectura de espacio de estados selectivo (SSM) pura, sin bloques de atencion ni mezcla de expertos. El vocabulario declarado en los metadatos del GGUF es de 50.280 tokens. El modelo fue convertido a GGUF desde la copia en formato transformers `state-spaces/mamba-370m-hf` en el commit `b519127f`, y el f16 resultante tiene un sha256 de `d77303b0e3063c0e329265d3c2bed501d64c3e465f9dab3a57f17f4737b46465`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable del repositorio es la correccion del kernel Vulkan `SSM_SCAN` de Mamba-1, que resolvio una brecha de correccion y rendimiento que limitaba la velocidad de decodificacion. El autor tambien documenta un bug en el matmul repacked de CPU de llama.cpp para pesos q4_0 e iq4_nl, que leia la entrada `ssm_dt` de Mamba como si estuviera empaquetada; el fallo esta corregido en su fork de llama.cpp (PR #514, issue engine#3531).

## Capacidades

- Generacion de texto autoregresiva basada en SSM.
- Razonamiento y codigo: capacidades no documentadas en la informacion disponible.
- Matematicas: no disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no disponible.

## Casos de uso

- Evaluacion de arquitecturas SSM en produccion: el modelo sirve como caso de referencia para medir el rendimiento de kernels Mamba-1 en GPU Vulkan y comparar frente a transformers con atencion.
- Prototipado en entornos con memoria muy limitada: las cuantizaciones Q4_K_M (222 MiB) y Q5_K_M (259 MiB) permiten ejecutar generacion de texto en dispositivos con menos de 1 GB de VRAM, aunque con perdida de calidad respecto al f16.
- Reproduccion de benchmarks de inferencia: el repositorio documenta mediciones concretas con `llama-bench` (prefill 3.723 tok/s, decode 135 tok/s en Strix Halo) que permiten validar builds de llama.cpp.
- Educacion e investigacion sobre SSM: al ser Mamba-1 puro sin atencion ni MoE, es un modelo adecuado para estudiar el funcionamiento interno de los espacios de estados en un tamano manejable (371M parametros).
- Integracion en pipelines de CI para regresion de kernels: el sha256 de referencia y los logs de `llama-perplexity --kl-divergence` permiten detectar regresiones en kernels de inferencia.
- Despliegue en hardware emergente: el autor indica que el modelo ejecuta en la ruta GGUF de llama.cpp del motor 1bit sobre HRX GPU, sirviendo como prueba de concepto para plataformas no convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio si publica mediciones de inferencia y calidad de cuantizacion:

| Metrica | Resultado |
|---|---|
| Prefill pp512 (Strix Halo, f16) | 3.723 ± 37 tok/s |
| Decode tg128 (Strix Halo, f16) | 135 ± 1,7 tok/s |
| Decode tg128 (Vulkan backend anterior, 2026-09) | 163 tok/s |
| Prefill pp512 (Vulkan backend anterior, 2026-09) | 6.530 tok/s |

Calidad de cuantizacion frente al f16 (medida con `llama-perplexity --kl-divergence`, wikitext-2, `-c 512 --chunks 8`):

| Archivo | Tamano | KLD medio vs f16 | Same top-1 | HRX tg128 |
|---|---|---|---|---|
| `mamba-370m-f16.gguf` (recomendado) | 715 MiB | 0 (referencia) | 99,95 % | 135 tok/s |
| `mamba-370m-Q8_0.gguf` | 385 MiB | 0,0186 | 92,16 % | 167 tok/s |
| `mamba-370m-Q6_K.gguf` | 301 MiB | 0,1320 | 78,78 % | 197 tok/s |
| `mamba-370m-Q5_K_M.gguf` | 259 MiB | 0,1508 | 76,47 % | 103 tok/s |
| `mamba-370m-Q4_K_M.gguf` | 222 MiB | 0,2546 | 72,21 % | 108 tok/s |

El autor indica que `Q4_0`, `IQ4_XS` y `Q3_K_M` no estan publicados todavia; tras la correccion del bug de CPU midieron KLD medios de 0,287, 0,177 y 0,560 respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 715 MiB para f16; entre 222 MiB (Q4_K_M) y 385 MiB (Q8_0) para cuantizaciones.
- GPU recomendadas: Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S) es el hardware donde el autor ha medido el rendimiento. No se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, por su tamano reducido (menos de 1 GB en f16), aunque no hay mediciones publicadas en tarjetas consumer concretas.
- Opciones de despliegue: llama.cpp (incluido el fork de 1bit-MONSTER con la correccion del kernel Vulkan `SSM_SCAN`) y el motor 1bit (`1bit serve -m mamba-370m-f16.gguf --device hrx`). No se documenta soporte en vLLM, Ollama o TGI.
- Latencia y throughput estimados: 135 tok/s de decodificacion y 3.723 tok/s de prefill en Strix Halo con f16; hasta 197 tok/s en Q6_K.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas con modelos equivalentes en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mamba-370M-GGUF (este) | 371,5 M | No disponible | 135 tok/s tg128 en Strix Halo (f16) | Apache 2.0 | GGUF en Hugging Face |
| state-spaces/mamba-370m | 371,5 M | No disponible | No disponible | Apache 2.0 | Peso original en Hugging Face |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sensibilidad alta a la cuantizacion: la mejor cuantizacion (Q8_0) pierde aproximadamente un 7,8 % de coincidencia top-1 respecto al f16 (92,16 % frente al umbral del 95 % fijado por el autor). Para calidad, usar el f16.
- El autor etiqueta explicitamente las cuantizaciones como "below our quality bar" y las destina solo a entornos con memoria restringida.
- Bug conocido en el matmul repacked de CPU de llama.cpp para pesos q4_0 e iq4_nl con Mamba: produce ruido (KLD medio ~21, same top-1 ~2 %) en builds antiguos. Requiere el fork de 1bit-MONSTER o usar `--no-repack`.
- Archivos `Q4_0`, `IQ4_XS` y `Q3_K_M` no estan publicados todavia.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado; se trata de un modelo base sin ajuste de instrucciones conocida, por lo que no se recomienda su uso directo en tareas conversacionales.
- Idiomas soportados: no disponibles; el vocabulario de 50.280 tokens sugiere un enfoque predominantemente en ingles, pero no se confirma.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial, heredada del modelo base.
- El kernel Vulkan `SSM_SCAN` corregido esta documentado en el repositorio del motor 1bit; el backend Vulkan fue retirado del motor, y las mediciones actuales usan la ruta GGUF de llama.cpp.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Mamba-370M-GGUF
- Modelo base original: https://huggingface.co/state-spaces/mamba-370m
- Copia en formato transformers: https://huggingface.co/state-spaces/mamba-370m-hf
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Registro de calidad: https://github.com/1bit-MONSTER/engine/blob/main/registry/quality-runs/Mamba-370M-GGUF/run.md
- PR de llama.cpp con la correccion: https://github.com/1bit-MONSTER/llama.cpp/pull/514
- Issue del bug de repacked: https://github.com/1bit-MONSTER/engine/issues/3531
- Issue de auditoria de publicacion: https://github.com/1bit-MONSTER/engine/issues/3723
- Issue de seguimiento del port Mamba: https://github.com/1bit-MONSTER/engine/issues/3741
