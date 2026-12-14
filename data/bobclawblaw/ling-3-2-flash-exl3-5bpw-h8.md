# BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8

## Resumen

Ling-3.2-flash-EXL3-5bpw-h8 es una cuantización de precisión mixta del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por el usuario BobClawblaw. No se trata de un modelo entrenado desde cero, sino de una distribución de pesos cuantizados pensada para ejecutar el modelo base en hardware Apple Silicon mediante Metal 4 NAX, concretamente en un Apple M5 Ultra con 512 GB de memoria unificada. El modelo base es un transformer MoE multimodal (image-text-to-text) con torre de visión, y esta versión conserva en BF16 la práctica totalidad de los componentes críticos mientras cuantiza únicamente los expertos enrutados del MoE.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización selectiva: los expertos enrutados de las capas 4 a 63 se almacenan a 5.00 bpw con codebook EXL3 `mul1`, mientras que las ocho capas finales del MoE (L64-L71) y la capa nativa de decodificación especulativa MTP (L72) se elevan a 8.00 bpw para preservar la fidelidad en tool calling y en el criterio de parada. Todo el resto (atención, capas densas, shared experts, router, normas, embeddings, `lm_head` y la torre de visión Qwen3-VL de 27 capas) se guarda en BF16 sin pérdida.

El resultado es un repositorio de 409.5 GB (381.4 GiB según la model card) distribuido en 144 shards, con licencia MIT, que el autor cualifica como "Agent-Qualified" tras superar su propio harness de pruebas. No se dispone de información sobre el número de parámetros del modelo base ni sobre sus datos de entrenamiento originales en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con torre de visión (bailing_moe_v3_vl); incluye capa nativa MTP para decodificación especulativa |
| Parametros totales | no disponible (el recuento del repo está sin verificar; no se infiere tamaño de pesos) |
| Parametros activos | no disponible (MoE con 512 expertos enrutados por capa) |
| Longitud de contexto | 262.144 tokens (262K, RoPE nativo, según pruebas del autor) |
| Tipos de cuantizacion | EXL3 `mul1` a 5.00 bpw y 8.00 bpw (precisión mixta); componentes en BF16; backbone opcional en `q4_g64` con verificación `KS4` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code), 144 shards, 381.4 GiB |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura MoE con 512 expertos enrutados por capa, atención con componentes KDA/MLA, shared experts y router, además de una torre de visión Qwen3-VL de 27 capas y 333 tensores (861 MiB). Esta distribución EXL3 no reentrena el modelo: aplica una calibración con un pase Hessian en streaming de 98.304 tokens calibrado con herramientas, y cuantiza selectivamente solo los expertos enrutados. Las capas 4 a 63 quedan a 5.00 bpw (SNR mínimo de 27,35 dB en `gate_up` y 25,15 dB en `down_proj`), mientras que las capas 64 a 71 y la capa MTP 72 suben a 8.00 bpw (SNR de 43,22 a 44,52 dB en `gate_up` y 36,79 a 43,77 dB en `down_proj`), eliminando expertos muertos con `SwiGLU limit=10`.

La innovación técnica destacable es la conservación íntegra en BF16 de la torre de visión y del `lm_head`, junto con la capa MTP nativa que actúa como drafter especulativo interno. Adicionalmente, el autor ofrece un drafter externo opcional (Ling-3.2-flash-DFlash2) que duplica el throughput en decodificación. No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262K tokens.
- Razonamiento con modo thinking activable y desactivable, sin fugas de etiquetas think según las pruebas del autor.
- Capacidades multimodales de imagen a texto: descripción de color y forma, OCR de código, conteo de objetos, disposición espacial, comparación multi-imagen y lectura de gráficos de barras.
- Soporte de tool calling y function calling (5/5 en el harness del autor).
- Salidas estructuradas en formato JSON y otros esquemas (18/18 en las pruebas).
- Razonamiento agéntico multi-paso (supera `agentic-hermes` con 12K-35K tokens de contexto).
- Decodificación especulativa nativa mediante capa MTP y mediante drafter externo DFlash2.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia conversacional de contexto largo: con 262K tokens de ventana, el modelo puede mantener hilos de conversación muy extensos o procesar documentos completos sin truncar, lo que resulta adecuado para atención al cliente con historial prolongado o análisis de contratos.
- Automatización agéntica con herramientas: el soporte verificado de tool calling y su rendimiento en `agentic-hermes` lo hacen apto para orquestar flujos multi-paso que consultan APIs, bases de datos o servicios externos.
- Procesamiento de documentos con OCR y visión: la torre de visión en BF16 permite extraer texto de capturas, leer gráficos y comparar imágenes, útil en digitalización de facturas, informes o paneles de control.
- Generación de salidas estructuradas en producción: los resultados 18/18 en structured output permiten integrarlo en pipelines que requieren JSON validado, como extracción de entidades o rellenado de formularios.
- Razonamiento con traza explícita: el modo thinking permite obtener cadenas de razonamiento auditables para depuración de lógica o verificación de decisiones en entornos de investigación.
- Despliegue local en estaciones Apple Silicon: al estar diseñado para un M5 Ultra con 512 GB de memoria unificada, encaja en flujos de trabajo de investigación que requieren privacidad de datos y no pueden enviar información a la nube.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de la precisión mixta (5 bpw vs 8 bpw) en tareas de tool calling y parada, gracias a las estadísticas Hessian publicadas por capa.

## Benchmarks y rendimiento

Los datos disponibles provienen del harness propio del autor (`recipe-harness --plan quick`, ejecución `20261211-044309-quick`) sobre un Apple M5 Ultra, no de benchmarks académicos estándar como MMLU o HumanEval. Se presentan tal cual:

| Prueba | Resultado | Métrica destacada |
|---|---|---|
| Agentic Hermes (12K-35K multi-turno) | PASS | Turno 1 a 1.048,4 tok/s; 84,0% de caché caliente; TTFT medio 5,58 s |
| Prefill en frío (4K/8K/16K/32K) | PASS | 1.037,1 / 1.152,6 / 1.119,9 / 988,8 tok/s |
| DFlash2 vs sin drafter | PASS | 64,8 tok/s vs 32,0 tok/s (2,02x); 4/4 SHA exactos |
| Regla de decodificación (c=1) | PASS | 48,0 / 65,5 / 66,3 / 72,8 tok/s en frío |
| Lógica thinking off / on | PASS 10/10 · 10/10 | 41,5 / 40,9 tok/s; 0 fugas de etiquetas think |
| Visión integrada BF16 | PASS 6/6 (100%) | 34,2 tok/s |
| Structured / Tools / Sampling / Turns | ALL PASS | 18/18, 5/5, 9/9, reanudación correcta |
| MTP nativo (sin drafter externo) | PASS 100% | 55,2 tok/s / 37,4 s en Hermes |

No se han publicado resultados de benchmarks académicos estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 381,4 GiB en disco; el autor lo ejecuta en un Apple M5 Ultra con 512 GB de memoria unificada, con un 18% de RAM libre en reposo.
- GPU recomendadas: Apple M5 Ultra (configuración validada). No se dispone de validación en A100, H100 ni RTX 4090 en la información proporcionada.
- Cabe en GPU de consumo: no se dispone de datos; el tamaño del repositorio (381,4 GiB) excede la VRAM de cualquier GPU de consumo actual, por lo que se orienta a memoria unificada de gama alta o a configuraciones multi-GPU no documentadas.
- Opciones de despliegue: TensorFold (commit `03d01957`) con backend Metal 4 NAX; backbone opcional en `q4_g64` con `lm_head` Q8 y verificación `KS4`; drafter externo DFlash2 opcional. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill en frío de 988,8 a 1.152,6 tok/s; decodificación de 48,0 a 72,8 tok/s según configuración; 64,8 tok/s con drafter externo; 55,2 tok/s con MTP nativo; TTFT de 0,40 a 0,70 s en pruebas de regla.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-EXL3-5bpw-h8 (esta ficha) | no disponible | 262K | 64,8 tok/s con drafter; 55,2 tok/s con MTP nativo | MIT | Hugging Face, 80 descargas |
| inclusionAI/Ling-3.2-flash (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Ling-3.2-flash-DFlash2 (drafter) | no disponible | no disponible | 64,8 tok/s en combinación | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio está sin verificar; no debe inferirse el tamaño del modelo ni la VRAM a partir de él.
- Los benchmarks presentados son pruebas internas del autor con su propio harness, no evaluaciones académicas independientes; deben interpretarse con cautela.
- El rendimiento está validado únicamente en un Apple M5 Ultra con 512 GB de memoria unificada; no hay datos de latencia o throughput en otras plataformas.
- El repositorio ocupa 381,4 GiB, lo que limita su despliegue a estaciones con memoria unificada muy amplia o configuraciones especiales.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en idiomas distintos del evaluado.
- La licencia MIT permite uso comercial, pero el modelo base subyacente puede tener condiciones adicionales no reflejadas en esta información.
- La cuantización selectiva a 5 bpw en las capas 4-63 implica una pérdida de fidelidad medida (SNR de 25,15 a 28,22 dB) que puede afectar a tareas sensibles distintas de las evaluadas por el autor.
- El uso de componentes `custom_code` requiere confiar en el código remoto del repositorio al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Drafter externo DFlash2: https://huggingface.co/BobClawblaw/Ling-3.2-flash-DFlash2
- Repositorio TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/ling-3.2-flash-metal-exl3
- Receta de despliegue: https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra
- Dashboard de telemetría: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-5bpw-h8-m5/
- Ejecución verificada más reciente: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-5bpw-h8-m5/20261211-044309-quick/
- Trazas de lógica (10 preguntas): https://bobclawblaw.github.io/recipe-harness/logic/ling-32-flash-exl3-5bpw-h8-m5/
- Ejecución con MTP nativo: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-5bpw-h8-m5/20261211-031318-quick/
- Ejecución con backbone BF16: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-5bpw-h8-m5/20261211-001946-quick/
