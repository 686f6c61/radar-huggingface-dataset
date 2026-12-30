# Champikch/minigolfo-glm4-moe-32e-normuon

## Resumen

`minigolfo-glm4-moe-32e-normuon` es un modelo de lenguaje de arquitectura MoE (mezcla de expertos) desarrollado por Champikch dentro de la categoría Minigolfo del proyecto Parámetro Golfo de CervantesLabs. Se trata de un modelo de 327.890.944 parámetros totales con 44.775.424 parámetros activos, construido sobre la implementación nativa `Glm4MoeForCausalLM` de `transformers`, sin necesidad de `trust_remote_code` ni de `auto_map`.

El modelo se ha entrenado desde cero con 958,7 millones de tokens en cuatro idiomas peninsulares (español, catalán, gallego y euskera) y una ventana de contexto de 1.000 tokens. Su relevancia radica en que emplea el optimizador NorMuon (NS5 con normalización por fila) en las matrices 2D ocultas, combinado con AdamW para embeddings, router y normas, y un esquema de balanceo de expertos sin pérdida auxiliar mediante `e_score_correction_bias` dinámico en FP32.

Es un modelo de escala reducida, orientado a experimentación en entrenamiento eficiente de MoE y a evaluación de técnicas de optimización en lenguas minoritarias, más que a despliegue en producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Glm4MoeForCausalLM` (MoE, 12 capas, `d=512`, `h_moe=512`, GQA 8/2, QK-Norm, embeddings compartidos) |
| Parametros totales | 327.890.944 |
| Parametros activos | 44.775.424 (32 expertos enrutados top-2 + 1 compartido) |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo MoE con 12 capas, dimensión oculta `d=512` y dimensión de expertos `h_moe=512`. Emplea 32 expertos enrutados con selección top-2 más un experto compartido, atención con GQA de 8 cabezas de consulta por 2 de clave/valor, QK-Norm y embeddings compartidos entre entrada y salida. La inicialización residual es de `0,02/sqrt(2L)`. El enrutado se realiza en FP32 y el balanceo de carga evita pérdida auxiliar mediante un `e_score_correction_bias` dinámico en FP32 con `gamma=1e-3` hasta el 70 % del entrenamiento y decaimiento lineal a 0 en el 80 %.

El entrenamiento utilizó el conjunto `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`), con 958.720 filas procesadas en orden estricto, equivalentes a 958,7 millones de tokens y contexto de 1.000. El optimizador es NorMuon (NS5 con normalización por fila) para las matrices 2D ocultas y AdamW para embeddings, router y normas, con recorte de gradiente desacoplado. El cómputo acumulado `F_tri` sobre parámetros activos es de `2,929e17` (`6ND` activos `2,576e17`, NS5 sobre todos los expertos `6,521e16`, `F_tri + NS5 = 3,581e17`). El tokenizador es `spanislm-16k-baseline`.

## Capacidades

- Generación de texto autoregresiva en español, catalán, gallego y euskera.
- Modelado de lenguaje y evaluación de perplejidad/BPB en las cuatro lenguas peninsulares.
- Capacidad de razonamiento y generación de código no evaluada ni documentada en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (etiquetas think): no documentado.

## Casos de uso

- Investigación en entrenamiento eficiente de MoE: el modelo sirve como referencia reproducible para estudiar el efecto del optimizador NorMuon frente a AdamW en matrices ocultas de un MoE pequeño con datos y receta totalmente documentados.
- Evaluación de balanceo de expertos sin pérdida auxiliar: su esquema de `e_score_correction_bias` dinámico con `gamma=1e-3` permite validar empíricamente si el enrutado en FP32 mantiene carga equilibrada en 32 expertos top-2 sin pérdida auxiliar.
- Modelado de lenguas minoritarias peninsulares: con métricas BPB por idioma (es, ca, gl, eu) publicadas por checkpoint, es útil para comparar tokenizadores de 16k y recetas de preentrenamiento en catalán, gallego y euskera.
- Prototipado de pipelines con `transformers`: al ser un `Glm4MoeForCausalLM` nativo sin `trust_remote_code`, se integra directamente en scripts estándar de generación y evaluación sin dependencias externas.
- Análisis de curvas de escalado con checkpoints intermedios: los checkpoints `ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100` permiten estudiar la evolución del BPB entre 95,9 M y 958,7 M de tokens.
- Experimentación académica sobre arquitecturas MoE de contexto corto: con 1.000 tokens de ventana es adecuado para tareas de modelado de lenguaje de secuencia corta o para estudiar el impacto del contexto limitado en lenguas con morfología rica como el euskera.
- Base para ajuste fino en tareas específicas de las cuatro lenguas: su licencia Apache 2.0 y su tamaño reducido (44,7 M de parámetros activos) facilitan experimentos de fine-tuning en GPU de consumo.

## Benchmarks y rendimiento

El autor publica la métrica `spanislm_bpb_heldout` v1.2 (bits por byte en conjunto retenido) por idioma y checkpoint:

| Checkpoint | Tokens | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|
| `ck_010` | 95,9 M | 1,1853 | 1,3372 | 1,4059 | 1,5482 | 1,3324 |
| `ck_025` | 239,7 M | 1,0759 | 1,2103 | 1,2679 | 1,3968 | 1,2053 |
| `ck_050` | 479,4 M | 1,0033 | 1,1205 | 1,1806 | 1,2985 | 1,1212 |
| `ck_075` | 719,0 M | 0,9499 | 1,0547 | 1,1172 | 1,2219 | 1,0587 |
| `ck_100` | 958,7 M | 0,9210 | 1,0202 | 1,0776 | 1,1794 | 1,0238 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP32/BF16: con 327,9 M de parámetros totales, en BF16 rondaría unos 0,65 GB de pesos más el estado del contexto (contexto de 1.000 tokens) y las cachés de atención KV (GQA 8/2, 12 capas), lo que en total situaría la inferencia en aproximadamente 1 GB de VRAM.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,33 GB de pesos; en 4 bits, aproximadamente 0,17 GB. Los formatos concretos de cuantización no están documentados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede alojarlo en BF16. No requiere A100 ni H100; funciona en GTX 1660, RTX 3060, RTX 4090 o incluso CPU.
- Cabe en GPU de consumo sin problemas dada su escala reducida.
- Opciones de despliegue: `transformers` es la ruta nativa documentada (sin `trust_remote_code`). vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `minigolfo-glm4-moe-32e-normuon` | 327,89 M | 44,78 M | 1.000 | es, ca, gl, eu | apache-2.0 | HF (0 descargas) |
| Otros modelos de la categoría Minigolfo de Parámetro Golfo | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos MoE ligeros comparables (p. ej. Qwen1.5-MoE, Mixtral) | no disponible en la información | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables sobre modelos comparables de la misma categoría o de MoE de escala equivalente para establecer una comparativa cuantitativa. La categoría Minigolfo de Parámetro Golfo es un espacio de experimentación de CervantesLabs; se recomienda consultar el repositorio del proyecto para identificar checkpoints hermanos.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (1.000 tokens): no es apto para tareas que requieran documentos largos, conversaciones extensas ni razonamiento multi-paso con historial amplio.
- Modelo de 44,78 M de parámetros activos: la calidad de generación será muy inferior a la de LLM modernos de varios miles de millones de parámetros; está pensado para experimentación, no para producción de alta calidad.
- Riesgo de alucinación alto en cualquier tarea generativa abierta por la escala del modelo.
- Entrenado únicamente con 958,7 M de tokens: posible infraajuste en dominios especializados y en registros formales.
- Idiomas cubiertos limitados a es, ca, gl, eu; no hay evidencia de competencia en inglés ni en otras lenguas.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero la escala y el contexto limitan su viabilidad real en producción.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), tool calling ni capacidad de agentes; no debe asumirse que estas capacidades estén presentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.
- Formato de pesos safetensors: no se documenta disponibilidad de GGUF ni de cuantizaciones listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/Champikch/minigolfo-glm4-moe-32e-normuon
- Proyecto Parámetro Golfo (CervantesLabs): https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
