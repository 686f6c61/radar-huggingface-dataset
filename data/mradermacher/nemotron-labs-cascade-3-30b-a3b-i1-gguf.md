# mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF

## Resumen

`mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF` es una recopilación de cuantizaciones GGUF del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, generadas por el usuario mradermacher mediante cuantización con importancia (imatrix) y pesos ponderados. El modelo base pertenece a la familia Nemotron de NVIDIA Labs y, por el sufijo del identificador, corresponde a una arquitectura Mixture-of-Experts (MoE) con aproximadamente 30.000 millones de parámetros totales y alrededor de 3.000 millones de parámetros activos por token.

El repositorio no contiene el modelo original sino un conjunto de ficheros GGUF en múltiples niveles de cuantización (desde Q2_K_S e IQ1_S hasta Q6_K), pensados para ejecución local con llama.cpp, Ollama y otros motores compatibles con GGUF. El tamaño total del repositorio es de 95,8 GB, coherente con la suma de todas las variantes cuantizadas del modelo de ~31,58 mil millones de parámetros.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE de 30B en hardware consumer mediante cuantizaciones agresivas, manteniendo solo ~3B parámetros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamaño equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el sufijo A3B del identificador |
| Parametros totales | 31.577.940.288 (~31,58B) |
| Parametros activos | ~3B (deducido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones del modelo base en safetensors de NVIDIA) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, un transformer con arquitectura Mixture-of-Experts identificado por el sufijo "A3B" (aproximadamente 3.000 millones de parámetros activos sobre ~31,58 mil millones totales). La model card de esta ficha no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa.

La contribución específica de este repositorio es la cuantización: se han generado variantes GGUF con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, usando cuantización con matriz de importancia (imatrix) y pesos ponderados. Esto permite reducir el peso en disco y en memoria de un modelo de ~31,6B parámetros a rangos que van desde ~10-12 GB (IQ1_S/IQ2) hasta ~25-30 GB (Q6_K), habilitando su ejecución en GPUs consumer y en CPU con suficiente RAM.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Razonamiento y generación de código: capacidades esperables en un modelo de la familia Nemotron, aunque no documentadas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que indica que puede servirse mediante APIs compatibles con OpenAI en motores que soporten GGUF.

## Casos de uso

- Inferencia local en estación de trabajo: usar la cuantización Q4_K_M (~18-20 GB) en una GPU con 24 GB de VRAM (RTX 4090, RTX 3090) para ejecutar un MoE de 30B con solo ~3B parámetros activos por token, obteniendo latencias bajas pese al tamaño total.
- Despliegue en servidor con CPU y RAM abundante: las variantes Q2_K o IQ3 permiten ejecutar el modelo en equipos sin GPU dedicada usando llama.cpp, útil para prototipado y pruebas de calidad antes de invertir en hardware.
- Asistentes conversacionales autoalojados: la etiqueta `conversational` y el formato GGUF facilitan integrar el modelo en interfaces tipo chat (Ollama, LM Studio, text-generation-webui) para uso personal o interno.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 niveles de cuantización distintos, lo que permite medir el trade-off calidad/latencia/memoria en un mismo modelo y elegir el punto óptimo para cada caso.
- Servicio de API compatible con OpenAI: gracias a la etiqueta `endpoints_compatible`, puede exponerse mediante servidores GGUF (llama.cpp server, vLLM con soporte GGUF) para integrarlo en aplicaciones existentes sin cambiar el cliente.
- Investigación sobre eficiencia de MoE: el modelo permite estudiar el comportamiento de un MoE de ~31,6B con ~3B activos en distintos niveles de cuantización, comparando perplejidad y calidad de generación.
- Fine-tuning ligero sobre cuantizaciones (LoRA sobre GGUF): posible en variantes de mayor precisión (Q5_K_M, Q6_K) para adaptar el modelo a dominios concretos con recursos moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, modelo de ~31,6B parámetros):
  - IQ1_S / IQ2_XXS / Q2_K_S: ~8-12 GB.
  - Q3_K_M / IQ3_M: ~13-15 GB.
  - Q4_K_M / IQ4_XS: ~17-20 GB.
  - Q5_K_M / Q6_K: ~22-27 GB.
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M y superiores; RTX 4080/4070 Ti (16 GB) para Q3_K_M o IQ4_XS.
  - Profesional: A100 40/80 GB, H100 80 GB, L40S 48 GB para cuantizaciones altas y contexto largo.
- Cabe en GPU consumer: sí, en RTX 4090/3090 para Q4_K_M; en GPUs de 16 GB con cuantizaciones Q3/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (soporte GGUF), servidores compatibles con endpoints OpenAI.
- Latencia y throughput estimados: no disponible en la información proporcionada. Al ser MoE con ~3B activos, se espera un throughput notablemente superior al de un denso de 30B, pero no hay cifras publicadas en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (este repo, GGUF) | ~31,58B | ~3B (deducido) | no disponible | no disponible | GGUF | Hugging Face |
| Modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B | ~31,58B | ~3B (deducido) | no disponible | no disponible | safetensors | Hugging Face |
| Alternativas MoE de tamano similar (p. ej. Mixtral 8x7B, Qwen MoE) | ~47B / ~57B | ~13B / ~14B | 32K-128K tipicamente | Apache 2.0 / otras | safetensors, GGUF | Hugging Face |

Nota: los datos de las alternativas son orientativos y no provienen de la información proporcionada en esta ficha; se incluyen solo como referencia de categoría. No hay benchmarks publicados para comparar rendimiento real.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` antes de desplegarlo en producción.
- Idiomas no declarados: no hay garantía de calidad multilingüe fuera del inglés.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la model card del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos de benchmarks que permitan estimar su fiabilidad.
- Cuantizaciones agresivas (IQ1, IQ2, Q2_K): pueden degradar notablemente la calidad de generación; se recomienda validar con evaluaciones propias antes de usar en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación de las cuantizaciones.
- El repositorio es una cuantización de terceros (mradermacher), no el modelo oficial de NVIDIA; posibles diferencias de comportamiento respecto al original.
- Tamaño del repo (95,8 GB): requiere espacio en disco considerable si se descargan todas las variantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
