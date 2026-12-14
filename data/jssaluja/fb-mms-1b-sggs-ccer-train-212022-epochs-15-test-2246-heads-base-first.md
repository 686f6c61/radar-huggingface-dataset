# jssaluja/fb-mms-1b-sggs-ccer-train-212022-epochs-15-test-2246-heads-base-first

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) de `facebook/mms-1b-all`, el modelo multilingüe de reconocimiento automático del habla (ASR) de Meta basado en la arquitectura wav2vec2 con adaptadores de idioma. El autor, `jssaluja`, lo ha entrenado específicamente para transcripción de audio en panyabí (código ISO `pan`), aparentemente sobre grabaciones de recitación religiosa sij (paath y kirtan), según las particiones de evaluación declaradas.

El modelo se distribuye en formato safetensors con la librería Transformers y una licencia CC-BY-NC-4.0, lo que restringe su uso a fines no comerciales. Su relevancia es acotada: se trata de un experimento de ajuste fino de un único autor, con 90 descargas y 1 like, pensado para un dominio muy concreto (audio devocional en panyabí) y con métricas de error relativamente altas (WER global de 0,3659), lo que sugiere que no está orientado a producción general.

El valor principal del repositorio está en la documentación detallada de resultados por época y por partición, así como en la inclusión de cabeceras adicionales ("extra letter heads") para letras base y primeras letras, un detalle poco habitual en ajustes finos de ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (según tags del repositorio), con adaptadores de idioma heredados de `facebook/mms-1b-all` |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; la ventana depende de la configuración de wav2vec2, no declarada en la ficha) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | Panyabí (`pan`) según el campo `language` de la model card |
| Licencia | CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | safetensors (librería Transformers) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mms-1b-all`, un modelo de la familia Massively Multilingual Speech (MMS) de Meta construido sobre wav2vec2 con adaptadores específicos por idioma que permiten cubrir más de mil lenguas con un único backbone compartido. El ajuste fino se ha realizado con el `Trainer` de Transformers (versión 4.51.3) sobre PyTorch 2.11.0+cu130, con precisión mixta nativa (AMP).

Los hiperparámetros declarados son: tasa de aprendizaje 0,001, tamaño de lote de entrenamiento 16, tamaño de lote de evaluación 8, semilla 42, optimizador AdamW (`betas=(0.9, 0.999)`, `epsilon=1e-08`), planificador lineal y 15 épocas. El conjunto de datos de entrenamiento no se especifica en la model card (aparece como `None`). La evaluación se realizó sobre 2246 clips divididos en dos particiones, Paath (1569 clips) y Kirtan (677 clips), más 117 clips de música usados como control negativo para medir falsos positivos de transcripción.

Una innovación destacable del ajuste es la inclusión de cabeceras adicionales ("extra letter heads") que producen, por separado, las letras base y las primeras letras de cada palabra, con métricas CER propias. Esto permite comparar el rendimiento de esas cabeceras frente a la salida principal del modelo.

## Capacidades

- Reconocimiento automático del habla (ASR) en panyabí, orientado a recitaciones religiosas (paath y kirtan).
- Transcripción de audio a texto con métricas de WER, CER, NCER y CCER documentadas.
- Detección de audio no vocal: el modelo está evaluado para no emitir texto ante clips musicales (solo 1 de 117 clips produjo texto en la época 15).
- Cabeceras auxiliares para letras base y primeras letras, útiles para análisis fonético o corrección ortográfica.
- No se declaran capacidades de traducción, diálogo, tool calling, agentes, visión ni razonamiento multimodal.

## Casos de uso

- Transcripción de recitaciones de paath en panyabí: el modelo está ajustado específicamente sobre esta partición (1569 clips de evaluación) y obtiene un WER de 0,3479, adecuado para indexar o archivar grabaciones devocionales en bruto con revisión humana posterior.
- Archivado de kirtan (cánticos): aunque el WER es más alto (0,4747), el modelo puede emplearse para generar borradores de transcripción de grabaciones de kirtan que después se corrigen manualmente.
- Detección de segmentos musicales en grabaciones mixtas: con solo 1 de 117 clips musicales transcritos, el modelo sirve como filtro para descartar fragmentos instrumentales antes de pasar el audio a un transcriptor más costoso.
- Análisis fonético con las cabeceras auxiliares: las cabeceras de letras base y primeras letras permiten estudiar errores de pronunciación o variantes ortográficas en corpus de panyabí.
- Investigación académica en ASR de bajos recursos: el repositorio documenta resultados por época y por partición, lo que lo hace útil como referencia reproducible para experimentos de ajuste fino sobre MMS.
- Evaluación comparativa de adaptadores de idioma: al derivar de `mms-1b-all`, el modelo puede compararse con otros adaptadores de panyabí para medir el efecto del ajuste fino en un dominio concreto.
- Prototipado de subtitulado de contenido religioso en panyabí: con revisión humana obligatoria, puede generar subtítulos preliminares para vídeos de paath o kirtan.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (época 15, métricas como fracciones; menor es mejor):

| Split | Clips | WER | CER | NCER | CCER | Music clips with text |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 2246 | 0,3659 | 0,1062 | 0,0620 | 0,1213 | - |
| Paath | 1569 | 0,3479 | 0,0950 | 0,0455 | 0,1089 | - |
| Kirtan | 677 | 0,4747 | 0,1739 | 0,1596 | 0,1941 | - |
| Music | 117 | - | - | - | - | 1 (0,85 %) |

Evolución por época (Overall):

| Epoch | WER | CER | NCER | CCER | Music clips with text |
|---:|---:|---:|---:|---:|---:|
| 1 | 0,5157 | 0,1650 | 0,1197 | 0,1871 | 1/117 |
| 5 | 0,4340 | 0,1311 | 0,0814 | 0,1481 | 5/117 |
| 10 | 0,4073 | 0,1207 | 0,0734 | 0,1376 | 3/117 |
| 15 | 0,3664 | 0,1063 | 0,0621 | 0,1214 | 1/117 |

Cabeceras auxiliares (época 15):

| Split | Base letters CER | Same, from main output | First letters CER | Same, from main output |
|---|---:|---:|---:|---:|
| Overall | 0,0604 | 0,0620 | 0,0643 | 0,0756 |
| Paath | 0,0439 | 0,0455 | 0,0479 | 0,0584 |
| Kirtan | 0,1571 | 0,1596 | 0,1621 | 0,1784 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el `model-index` del repositorio está vacío.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 23,3 GB en safetensors, pero el recuento de parámetros no está verificado y no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin conocer el tamaño real de los pesos.
- Opciones de despliegue: Transformers (librería declarada) y, por compatibilidad con el formato safetensors, potencialmente servidores compatibles con Transformers como TGI o vLLM, aunque no se declara soporte explícito. No se menciona conversión a GGUF ni soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jssaluja/fb-mms-1b-sggs-ccer-train-212022-epochs-15-test-2246-heads-base-first` | No disponible (base MMS-1B) | No disponible | WER 0,3659 global; 0,3479 Paath; 0,4747 Kirtan | CC-BY-NC-4.0 | Hugging Face, 90 descargas |
| `facebook/mms-1b-all` | ~1B (según nomenclatura del modelo base) | No disponible | No disponible en esta ficha | CC-BY-NC-4.0 (según el modelo base) | Hugging Face, modelo oficial de Meta |
| Otros ajustes finos de MMS para panyabí | No disponible | No disponible | No disponible | Variable | No disponible |

La comparativa se limita al modelo base y a la categoría general de ajustes finos de MMS; no se dispone de datos de benchmarks de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial del modelo y de sus derivados sin autorización expresa.
- WER elevado (0,3659 global, 0,4747 en kirtan): no es adecuado para transcripción automática sin revisión humana.
- Sesgo de dominio: el ajuste se centra en recitaciones religiosas sij (paath y kirtan); el rendimiento fuera de ese dominio no está evaluado.
- Idioma único declarado (`pan`): no se garantiza soporte para otros idiomas del modelo base tras el ajuste fino.
- Riesgo de alucinación en audio no vocal: aunque solo 1 de 117 clips musicales generó texto, existe la posibilidad de transcripciones espurias en audio instrumental o ruido.
- Documentación incompleta: la model card indica "More information needed" en descripción, usos previstos y datos de entrenamiento; el conjunto de datos de entrenamiento figura como `None`.
- Recuento de parámetros no verificado: el tamaño real de los pesos no está confirmado y no debe inferirse del tamaño del repositorio.
- Repositorio de bajo uso (90 descargas, 1 like): no hay evidencia de validación por parte de la comunidad ni de mantenimiento continuado.
- Fecha de creación y actualización en 2026: conviene verificar la vigencia de los enlaces y de las versiones de dependencias declaradas (Transformers 4.51.3, PyTorch 2.11.0).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jssaluja/fb-mms-1b-sggs-ccer-train-212022-epochs-15-test-2246-heads-base-first
- Modelo base: https://huggingface.co/facebook/mms-1b-all
