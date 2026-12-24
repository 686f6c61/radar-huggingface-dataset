# gsgun/MedGemma-2-26B-A4B-it-abliterated-Basalt

## Resumen

MedGemma-2-26B-A4B-it-abliterated-Basalt es un empaquetado cuantizado en NVFP4 del modelo `google/medgemma-2-26B-A4B-it` tras aplicar una ablación de rechazos con Abliterix v1.12.2, generado por el usuario gsgun y publicado el 24 de diciembre de 2026. El objetivo es ofrecer una variante «abliterated» orientada a dominios clínicos, es decir, con las capas de rechazo parcialmente suprimidas para reducir negativas a responder, y servible con el runtime Basalt en GPUs Blackwell de consumo profesional (RTX PRO 6000, sm_120) mediante cuantización NVFP4 y decodificación especulativa opcional con un drafter.

El modelo base pertenece a la familia MedGemma 2 de Google, con una arquitectura MoE de 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token (el sufijo A4B). El contexto máximo configurado en la receta de servido alcanza 262.144 tokens, aunque el almacenamiento en KV puede limitarse con cuantización fp8. El empaquetado ocupa 14,2 GiB en GPU y deja 1,4 GiB de expertos en RAM, lo que lo hace viable en una única GPU de 24 GB o superior.

Su relevancia ahora radica en que combina tres piezas poco comunes: un modelo médico de gran ventana de contexto, una ablación que cambia el comportamiento de rechazo y un formato de pesos NVFP4 optimizado para la generación de infraestructura SM_120. Es un artefacto experimental (0 descargas y 0 likes en el momento de la ficha) y su licencia heredada, HAI-DEF, impone restricciones específicas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (família MedGemma 2 de Google) |
| Parametros totales | 26B (según nomenclatura 26B-A4B) |
| Parametros activos | ~4B (sufijo A4B) |
| Longitud de contexto | Hasta 262.144 tokens configurados en Basalt |
| Tipos de cuantizacion | NVFP4 (formato Basalt empaquetado); KV cache en fp8 |
| Idiomas soportados | No disponible |
| Licencia | HAI-DEF Terms of Use (license_name: hai-def, license: other) |
| Formato de pesos | Packs Basalt (`.basalt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura Subyacente es la del modelo base MedGemma 2 26B A4B de Google: un transformer con mezcla de expertos donde 26.000 millones de parámetros totales están disponibles pero solo unos 4.000 millones se activan por token. No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO; todo ello debe consultarse en la documentación de MedGemma 2 de Google. Los datos disponibles indican que la capa de ablación se ejecutó con Abliterix v1.12.2, técnica que ortogonaliza los vectores de rechazo en los pesos, y que el empaquetado se realizó con Basalt v0.11.0.

El empaquetado Basalt se acompaña de dos variantes: una sin drafter (`MedGemma-2-26B-A4B-it-abliterated.basalt`, SHA256 11de7e63...) y otra con drafter (`...-drafter.basalt`, SHA256 70d77e70...) para decodificación especulativa. La variante con drafter ocupa 14,6 GiB de GPU frente a 14,2 GiB de la versión sin drafter, y ambas mantienen 1,4 GiB de expertos desplazados a RAM. Los comandos de servido documentados usan `--kv fp8`, `--max-context 262144`, `--max-running 6`, `--vision dynamic` y, en el fallback sin drafter, `--kv-pool on` con visión desactivada.

## Capacidades

- Generación de texto y razonamiento clínico dentro del dominio médico del modelo base.
- Soporte de visión en la variante con drafter (`--vision dynamic`); el fallback sin drafter se ejecuta con imágenes desactivadas.
- Multi-turno con contexto largo de hasta 262.144 tokens, gestionado por el runtime Basalt.
- Decodificación especulativa con drafter opcional, medida en 384,2 tok/s de mediana.
- Comportamiento «abliterated»: reducción de rechazos en temas sensibles, consecuencia de la técnica de ablación.
- Servido conforme al estilo OpenAI-like del runtime Basalt con pools de KV configurables.
- Tool calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponibles.

## Casos de uso

- Análisis de historiales clínicos largos: el contexto de 262.144 tokens permite procesar informes, notas de evolución y resultados de laboratorio en una sola ventana sin truncar, una ventaja frente a modelos de 8K o 32K.
- Generación de resúmenes médicos con razonamiento: el modo abliterated evita rechazos excesivos que sí aparecen al procesar contenido clínico sensible (síntomas, diagnósticos, medicación), siempre bajo revisión humana.
- Asistencia en documentación clínica: conversaciones multi-turno para redactar informes de urgencias o altas gracias a la ventana de 262K y al soporte de imagen en la variante con drafter.
- Investigación de laboratorio con despliegue local: empaquetado NVFP4 de 14-15 GiB que cabe en una RTX PRO 6000 o en una RTX 4090 con cuantizaciones adicionales, permitiendo ejecutar inferencias sin conexión a internet.
- Benchmarking de decodificación especulativa: la pareja drafter/no-drafter permite medir directamente la ganancia de la decodificación especulativa (384,2 tok/s frente a 257,8 tok/s de mediana en la configuración de referencia).
- Pipelines de investigación sobre el efecto de la ablación: útil para comparar el comportamiento de respuestas de un modelo médico antes y después de la técnica Abliterix, aunque la precisión diagnóstica debe validarse con conjuntos externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta datos de servido:

| Arm | Decode tok/s (server `predicted_per_second`) |
|---|---|
| No-drafter :8893 | 257,8 de mediana (n=6, rango 217,4-288,0) |
| Drafter :8892 | 384,2 de mediana (n=6, rango 293,6-445,3); aceptación de draft 714/1243 |

Las pruebas se hicieron con greedy (temperature=0), max_tokens=200, contexto 262.144, KV en fp8, max-running 6 y una GPU compartida (Glimmer :8888 y ComfyUI :8188 residentes). Un `llmprobe` ABBA con 3 prompts clínicos y 3 bloques midió una mediana de 251,6 tok/s en baseline y 303,2 tok/s en candidato, con salida idéntica en 3/3; la puerta `REJECTED_DRIFT` se disparó por desviación de telemetría del 13,8%/23,9% frente al 5% definido. Tiempos de carga: 100-150 MB/s, 135-183 s.

## Requisitos de hardware

- VRAM: 14,2 GiB para el pack sin drafter y 14,6 GiB con drafter, más 1,4 GiB de expertos en RAM. Se recomienda GPU con 24 GB o superior para margen de KV y batch.
- GPUs probadas: RTX PRO 6000 Blackwell (sm_120) con driver 621.14.
- GPU de consumo: podría caber en RTX 4090 (24 GB) solo si el runtime Basalt soporta sm_89, no confirmado; la cuantización NVFP4 está dirigida a SM_120.
- Despliegue: runtime Basalt v0.11.0 (`basalt serve` con flags `--gpu`, `--kv fp8`, `--max-context 262144`, `--max-running 6`, `--vision dynamic`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: 257,8 tok/s (sin drafter) y 384,2 tok/s (con drafter) en decodificación greedy con contexto 262K.
- Memoria KV: `--kv-pool on` evita reservar KV masivo; `--kv-pool full` reservó 9,36 GiB desde el arranque sin mejorar el reparto en GPU.
- Carga: 100-150 MB/s, unos 135-183 s.

## Comparativa con modelos similares

| Modelo | Parámetros (activos) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsgun/MedGemma-2-26B-A4B-it-abliterated-Basalt | 26B (~4B) | 262.144 | 257,8 tok/s sin drafter; 384,2 con drafter | HAI-DEF | Hugging Face, 0 descargas |
| google/medgemma-2-26B-A4B-it | 26B (~4B) | No disponible | No disponible | HAI-DEF | Modelo base oficial |
| Otros packs NVFP4 de MedGemma 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

El comparativo natural es el modelo base `google/medgemma-2-26B-A4B-it`, del que provenía el empaquetado. No hay otros modelos de la misma categoría (médicos + MoE + NVFP4 + abliterated) identificados en la información disponible.

## Limitaciones y advertencias

- Es un artefacto experimental con 0 descargas y 0 likes; no existe validación pública de su calidad clínica.
- La ablación con Abliterix modifica los vectores de rechazo: puede aumentar la probabilidad de respuestas inadecuadas en contextos delicados, y no debe usarse como producto médico sin supervisión.

- Riesgo de alucinación: el modelo base no tiene garantías de precisión diagnóstico; la ablación no mejora la factualidad y puede amplificar respuestas confiadas pero erróneas.
- La licencia HAI-DEF (`license: other`) impone condiciones adicionales de uso; revisar los términos de Google antes de cualquier uso comercial o médico.
- El requisito de GPU sm_120 (Blackwell) y del runtime Basalt limita la portabilidad; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- El desbordamiento de 1,4 GiB de expertos a RAM puede degradar la latencia en sistemas sin memoria suficiente o sin configuración óptima.
- La variante sin drafter desactiva visión; las imágenes solo están soportadas en la versión con drafter.
- Idiomas soportados no documentados en la ficha.
- Los benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) no se han publicado.

## Enlaces

- Hugging Face: https://huggingface.co/gsgun/MedGemma-2-26B-A4B-it-abliterated-Basalt
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Receta de servido (LLMRecipes): https://github.com/gsgun/LLMRecipes/tree/main/medgemma2-26b-a4b-ablit-basalt-rtx-pro-6000
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
