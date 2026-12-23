# cyttic/trocr-small-BY5-bridgeinit-selfinit

## Resumen

`cyttic/trocr-small-BY5-bridgeinit-selfinit` es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (Vision Encoder-Decoder) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base `cyttic/trocr-hebrew-small-untrained`, orientado a la transcripción de texto en imágenes hacia texto, con especial atención al hebreo según la nomenclatura del modelo base.

El modelo cuenta con 235.097.600 parámetros y un tamaño de repositorio de 2,8 GB, con pesos en formato safetensors y compatibilidad con la librería `transformers`. Su pipeline declarado es `image-text-to-text`. La relevancia de esta ficha radica en documentar un modelo experimental de OCR cuyo rendimiento actual (CER de 0,7729 y WER de 1,1879) indica que se encuentra en una fase temprana de entrenamiento, con métricas que sugieren un desempeño todavía muy limitado para uso en producción.

La licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial. El modelo fue creado en septiembre de 2026 y actualizado en diciembre de 2026, con 21 descargas registradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Encoder-Decoder (TrOCR) |
| Parámetros totales | 235.097.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo base sugiere hebreo) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura TrOCR, un esquema vision-encoder-decoder típico de OCR basado en transformer: un codificador de visión procesa la imagen de entrada y un decodificador de texto genera la transcripción correspondiente. El modelo parte del checkpoint `cyttic/trocr-hebrew-small-untrained`, que según su nombre está orientado al reconocimiento de texto hebreo.

El entrenamiento se realizó con los siguientes hiperparámetros: learning rate de 5e-05, batch size de entrenamiento de 8 (16 con acumulación de gradientes de 2), batch size de evaluación de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 1550 pasos de warmup, 1 época completa y precisión mixta nativa (AMP). Se registraron 15.500 pasos de entrenamiento. El dataset de entrenamiento no está especificado en la model card ("unknown dataset"). No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Reconocimiento óptico de caracteres (OCR): transcripción de texto presente en imágenes a texto plano.
- Procesamiento image-to-text mediante pipeline `image-text-to-text` de `transformers`.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidad multilingüe: no confirmada; el modelo base sugiere orientación al hebreo, pero no se declaran idiomas soportados.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (thinking): no disponible.
- Visión: sí (es un modelo de visión por definición).
- Audio: no disponible.

## Casos de uso

- Digitalización de documentos hebreos: el modelo podría emplearse para transcribir documentos escaneados en hebreo a texto editable, aunque las métricas actuales (CER 0,7729) indican que requeriría un ajuste adicional antes de ser fiable en producción.
- Experimentación en investigación de OCR: sirve como punto de partida para estudiar el efecto de inicializaciones específicas (bridge init, self init) en el ajuste fino de TrOCR, dado que el nombre del modelo sugiere variantes de inicialización.
- Fine-tuning posterior sobre dominios concretos: al ser un modelo pequeño (235M parámetros) y con licencia abierta no comercial, es adecuado como base para experimentos académicos de adaptación a otros alfabetos o dominios documentales.
- Pruebas de pipeline de OCR en entornos de investigación: integrable en flujos de `transformers` para validar arquitecturas vision-encoder-decoder con datasets propios.
- Benchmarking de técnicas de inicialización: el modelo permite comparar el impacto de distintas estrategias de inicialización (bridge init, self init) frente a otros checkpoints de la misma familia.
- Prototipado académico de transcripción de manuscritos o textos históricos: con un ajuste adicional y datasets específicos, podría adaptarse a colecciones documentales concretas.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (conjunto de evaluación) son:

| Métrica | Valor |
|---|---|
| Loss | 6,0410 |
| CER | 0,7729 |
| WER | 1,1879 |

Evolución durante el entrenamiento (extracto de la tabla de la model card):

| Training Loss | Epoch | Step | Validation Loss | CER | WER |
|---|---|---|---|---|---|
| 13,5321 | 0,1290 | 2000 | 6,5331 | 0,7890 | 1,2575 |
| 12,6771 | 0,2581 | 4000 | 6,3124 | 0,7675 | 1,1423 |
| 12,8559 | 0,3871 | 6000 | 6,2843 | 0,7982 | 1,2820 |
| 12,5482 | 0,5161 | 8000 | 6,1586 | 0,7657 | 1,1255 |
| 12,3941 | 0,6452 | 10000 | 6,1102 | 0,7802 | 1,1589 |
| 12,5326 | 0,7742 | 12000 | 6,0781 | 0,7771 | 1,1789 |
| 12,4375 | 0,9032 | 14000 | 6,0520 | 0,7742 | 1,2098 |
| 12,1724 | 1,0000 | 15500 | 6,0410 | 0,7729 | 1,1879 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Las métricas de CER (0,7729) y WER (1,1879) son elevadas y sugieren un rendimiento pobre en la tarea de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 235M parámetros, en FP32 se requieren aproximadamente 0,94 GB solo para pesos; en FP16/BF16 unos 0,47 GB; en cuantización de 8 bits unos 0,24 GB. El tamaño del repositorio (2,8 GB) sugiere que puede incluir checkpoints adicionales u otros artefactos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en precisión reducida; modelos como RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` (pipeline `image-text-to-text`), endpoints de Hugging Face. No se declara soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-small-BY5-bridgeinit-selfinit | 235M | no disponible | CER 0,7729 / WER 1,1879 | CC BY-NC-SA 4.0 | Hugging Face |
| cyttic/trocr-hebrew-small-untrained | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| TrOCR small (Microsoft, referencia) | ~62M-334M según variante | no disponible | no disponible en esta ficha | MIT (según variante) | Hugging Face |

No se dispone de datos suficientes para una comparativa detallada con alternativas; la información proporcionada no incluye benchmarks de modelos comparables.

## Limitaciones y advertencias

- Rendimiento muy limitado: CER de 0,7729 y WER de 1,1879 indican que el modelo comete errores en la mayoría de caracteres y palabras; no es apto para uso en producción sin un ajuste adicional sustancial.
- Dataset de entrenamiento desconocido: la model card indica "unknown dataset", lo que impide evaluar sesgos y cobertura.
- Idiomas no declarados: no se especifican los idiomas soportados; el modelo base sugiere hebreo, pero no está confirmado.
- Licencia restrictiva: CC BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Model card incompleta: secciones de descripción, usos previstos y datos de entrenamiento marcadas como "More information needed".
- Riesgo de alucinación en OCR: como todo modelo generativo de texto, puede producir transcripciones plausibles pero incorrectas, especialmente con entradas degradadas.
- Sin soporte declarado de tool calling, agentes ni modo de razonamiento.
- Longitud de contexto no documentada, lo que dificulta planificar el procesamiento de documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/trocr-small-BY5-bridgeinit-selfinit
- Modelo base: https://huggingface.co/cyttic/trocr-hebrew-small-untrained
