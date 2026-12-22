# karwin7664/BX-Llama-3.3-70B-Instruct-NVFP4-VTQ

## Resumen

BX-Llama-3.3-70B-Instruct-NVFP4-VTQ es una conversión cuantizada del modelo Llama-3.3-70B-Instruct de Meta, publicada por el usuario karwin7664 en Hugging Face. El repositorio redistribuye pesos en formato GGUF cuantizados en NVFP4 (FP4 E2M1 nativo de la arquitectura Blackwell de NVIDIA) y una variante híbrida denominada Win32G que combina atención y cabeza en NVFP4 con capas FFN en VTQ_T3, orientada a ejecutar el modelo completo en una única GPU de consumo de 32 GB.

El paquete incluye además un modelo borrador (drafter) Llama-3.2-1B-Instruct también en NVFP4 para decodificación especulativa, lo que permite acelerar la generación manteniendo verificación sin pérdida. La librería propietaria empleada es `blackwellxceed-dense` (abreviada `bxd`), disponible en un repositorio de GitHub del mismo autor.

La relevancia de esta ficha radica en que demuestra una vía práctica para servir un modelo denso de 70B en hardware Blackwell de gama alta para consumidor (RTX 5090 de 32 GB) mediante cuantización FP4 nativa y decodificación especulativa, algo que con cuantizaciones tradicionales de 4 bits requeriría más memoria o particionado entre varias GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), cuantizado en NVFP4 / VTQ híbrido |
| Parametros totales | 70B (según el modelo base Llama-3.3-70B-Instruct; recuento sin verificar en este repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de arranque usa `--ctx 16384`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 nativo Blackwell); variante Win32G con NVFP4 en atención/cabeza y VTQ_T3 en FFN; drafter en NVFP4 |
| Idiomas soportados | No disponibles de forma oficial en el repo; la model card menciona generación coherente en inglés y coreano |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF (archivos `llama3_3_70b_instruct_nvfp4.gguf`, `llama3_3_70b_instruct_win32g_nvfp4_vtq.gguf`, `llama3_2_1b_instruct_nvfp4.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.3-70B-Instruct, un transformer denso de 70 000 millones de parámetros entrenado por Meta con instrucciones y optimizado mediante técnicas de alineación (RLHF/DPO según la documentación pública de Llama 3.3). Este repositorio no reentrena el modelo: parte de `unsloth/Llama-3.3-70B-Instruct` y aplica una conversión cuantizada a formatos propietarios de la librería `blackwellxceed-dense`.

La innovación técnica principal es el uso de NVFP4, un formato de punto flotante de 4 bits (E2M1) con escalado de bloque soportado por hardware en las GPU Blackwell (sm_120a, como la RTX 5090). La variante Win32G reduce aún más el pie de memoria al mantener atención y cabeza en NVFP4 y aplicar VTQ_T3 (una cuantización vectorial de 3 bits) a las capas feed-forward. El paquete incluye un drafter Llama-3.2-1B-Instruct en NVFP4 que actúa como modelo especulativo, con verificación exacta de las propuestas para no degradar la salida. La model card indica que todos los artefactos fueron verificados en GPU física con sumas de comprobación en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano (según la verificación del autor; otros idiomas no documentados).
- Instrucciones conversacionales multi-turno heredadas de Llama-3.3-70B-Instruct.
- Generación de código, con verificación específica en el benchmark `sparkDash` (código) y `sparkDash-KO` (estructurado).
- Decodificación especulativa con drafter Llama-3.2-1B-Instruct, con E[τ] reportado de 4,86 en código y 6,89 en estructurado.
- Ejecución 100 % en VRAM de una RTX 5090 de 32 GB con la variante Win32G.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio ni tool calling específicas en este repositorio (aunque el modelo base Llama-3.3 las soporta parcialmente vía tool calling).

## Casos de uso

- Servicio de inferencia en una única RTX 5090 de 32 GB: la variante Win32G (27,95 GiB) permite cargar el 70B completo sin offload a CPU, adecuado para prototipos y despliegues locales con presupuesto de hardware limitado.
- Aceleración de generación en producción mediante decodificación especulativa: el drafter de 1B en NVFP4 propone tokens que el 70B verifica, reduciendo la latencia por token en tareas de código y salida estructurada.
- Generación de código asistida en estaciones de trabajo: el modelo base Llama-3.3-70B-Instruct mantiene buen rendimiento en HumanEval y tareas de programación; con la cuantización FP4 se puede integrar en IDE locales o pipelines de revisión.
- Evaluación de cuantización FP4 en hardware Blackwell: útil para investigadores que quieran medir la degradación de calidad de NVFP4 y VTQ_T3 frente a BF16 o GGUF Q4_K_M en tareas reales.
- Chat multi-turno en inglés y coreano: la verificación del autor cubre generación coherente en ambos idiomas, útil para asistentes locales bilingües.
- Experimentación con decodificación especulativa: el par 70B + 1B permite reproducir y ajustar parámetros de drafter (temperatura, ventana) en entornos de investigación.
- Despliegue en entornos con requisitos de memoria estrictos: la variante NVFP4 pura (36,97 GiB) encaja en RTX PRO 6000 de 96 GB o B200, mientras que Win32G cubre el caso de 32 GB.

## Benchmarks y rendimiento

La model card reporta únicamente datos de throughput y aceptación del drafter en hardware físico, sin métricas de calidad tipo MMLU, HumanEval o GSM8K:

| Configuración | Suite | Temp | Throughput / notas |
|---|---|---|---|
| Blackwell sm_120a (Win32G NVFP4-VTQ + Companion) | `sparkDash` EN + `sparkDash-KO` | 0,0 / 0,7 | Full-VRAM Native FP4 + VTQ; E[τ] = 4,86 (código) / 6,89 (estructurado) verificado en V100 32 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para `llama3_3_70b_instruct_nvfp4.gguf` (NVFP4 puro): 36,97 GiB; requiere GPU Blackwell de gran capacidad (RTX PRO 6000 96 GB, B200) o configuración híbrida PCIe de 32 GB.
- VRAM para `llama3_3_70b_instruct_win32g_nvfp4_vtq.gguf`: 27,95 GiB; cabe al 100 % en una RTX 5090 de 32 GB.
- VRAM para el drafter `llama3_2_1b_instruct_nvfp4.gguf`: 671 MiB; se carga junto al modelo principal.
- GPU recomendadas: RTX 5090 (32 GB, sm_120a) para Win32G; RTX PRO 6000 (96 GB) o B200 para NVFP4 puro.
- No cabe en GPU de consumo de gama media (RTX 4090 de 24 GB, RTX 4080, etc.) sin offload o cuantizaciones más agresivas no incluidas en este repo.
- Despliegue: la librería propietaria `bxd` (BlackwellXceed-Dense) con el comando `bxd serve --model ... --drafter ... --ctx 16384 --port 8080`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no se publican cifras concretas de tok/s; solo el factor E[τ] del drafter y la indicación de "Full-VRAM Native FP4 + VTQ".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Llama-3.3-70B-Instruct-NVFP4-VTQ (este repo) | 70B denso | No disponible (ejemplo con 16 384) | NVFP4 / VTQ_T3, GGUF | llama3.3 | Hugging Face, librería `bxd` |
| Llama-3.3-70B-Instruct (Meta original) | 70B denso | 128 000 tokens (según ficha oficial de Llama 3.3) | BF16, safetensors | llama3.3 | Hugging Face, vLLM, TGI, llama.cpp |
| unsloth/Llama-3.3-70B-Instruct (base de este repo) | 70B denso | 128 000 tokens | safetensors (BF16/FP8) | llama3.3 | Hugging Face |
| Quantized GGUF Q4_K_M de Llama-3.3-70B (comunidad) | 70B denso | 128 000 tokens | GGUF Q4_K_M (~40 GB) | llama3.3 | Hugging Face, llama.cpp, Ollama |

No se dispone de comparativas publicadas con otros modelos de la misma categoría (por ejemplo, Qwen2.5-72B o Mixtral) en la información proporcionada.

## Limitaciones y advertencias

- Cuantización NVFP4 y VTQ_T3 pueden introducir degradación de calidad frente a BF16; el autor no publica métricas de perplejidad ni benchmarks estándar para cuantificarla.
- La librería `blackwellxceed-dense` es propietaria y específica de hardware Blackwell (sm_120a); no es portable a GPU Ampere, Hopper o AMD sin conversión adicional.
- El recuento de parámetros (70B) se infiere del modelo base y no está verificado en este repositorio.
- El contexto efectivo no está documentado en la model card; el ejemplo usa 16 384 tokens, muy por debajo de los 128 000 del Llama-3.3 original.
- Los idiomas soportados no están documentados oficialmente; solo se verifican inglés y coreano.
- La licencia llama3.3 impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribución y cláusulas de uso aceptable de Meta); es responsabilidad del usuario revisar los términos.
- Riesgo de alucinación inherente a los modelos Llama-3.3-70B-Instruct, no mitigado por la cuantización.
- El repositorio tiene 0 likes y 803 descargas; es un artefacto de comunidad sin revisión independiente más allá de las comprobaciones del autor.
- No se documenta compatibilidad con servidores de inferencia estándar (vLLM, TGI, llama.cpp), lo que limita su integración en pilas existentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/BX-Llama-3.3-70B-Instruct-NVFP4-VTQ
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Drafter: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Librería BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
