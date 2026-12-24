# cyttic/exp42-ctc-b3-p0ft-k1p-seed44

## Resumen

exp42-ctc-b3-p0ft-k1p-seed44 es un modelo de reconocimiento automático de texto manuscrito (HTR) basado en CTC desarrollado por cyttic. Se trata de un ajuste fino (finetune) del modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` con semilla 44, entrenado sobre 12 líneas reales del corpus Pinkas procedentes de 1 página de adaptación. El modelo resuelve la transcripción de escritura manuscrita histórica (lector CTC), un dominio con aplicaciones directas en digitalización de archivos y humanidades digitales.

El checkpoint ocupa 0,3 GB en el repositorio y contiene 87.279.756 parámetros en formato safetensors. El autor reporta sobre las páginas de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) un CER de 0,5901 y un WER de 1,0258. Se distribuye bajo licencia CC-BY-NC-SA-4.0, lo que restringe el uso comercial.

Es relevante como ejemplo de experimento de adaptación de bajo recurso (pocas líneas reales de ajuste) en el pipeline experimental exp42 del autor, y por su dependencia del corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) para datos de entrenamiento y evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector CTC (transcripción de texto manuscrito); detalles internos no disponibles |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC (Connectionist Temporal Classification) para reconocimiento de texto manuscrito, según la model card ("vit CTC reader"). Se obtiene por ajuste fino del modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` con semilla 44, dentro del run `b3_k1_s44` del experimento exp42 ("Pinkas pilot"). El entrenamiento de ajuste emplea 12 líneas reales del corpus Pinkas provenientes de 1 página de adaptación. La model card no detalla la composición completa del dataset, el número de tokens, ni si se aplicaron técnicas de RLHF/DPO; tampoco especifica si el backbone es un ViT o una variante híbrida.

La evaluación reportada se realiza sobre páginas de desarrollo (3 páginas, 108 líneas) con preprocesado de estirado de contraste y decodificación greedy, obteniendo CER 0,5901 y WER 1,0258. Los datos Pinkas provienen del conjunto *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) mediante decodificación CTC sobre líneas de escritura histórica.
- Transcripción a nivel de línea, orientada a documentos del corpus Pinkas.
- Evaluación con métricas CER y WER.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo más allá de lo que implique la transcripción de manuscritos.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalización de registros históricos Pinkas: transcripción línea a línea de manuscritos comunitarios para construir índices buscables, aprovechando que el modelo fue ajustado específicamente sobre líneas reales de este corpus.
- Investigación en humanidades digitales: obtención automática de transcripciones preliminares de líneas manuscritas que luego un paleógrafo revisa, con el CER de 0,5901 como referencia de calidad esperada en su dominio de desarrollo.
- Banco de pruebas para experimentos de adaptación de bajo recurso: servir como punto de partida para estudiar cómo varía el rendimiento al ajustar con un número reducido de líneas reales (12 en este caso) frente a modelos base como `exp39-ctc-human10bi-hhdgeom-llmgen-50k`.
- Medición de sensibilidad a la semilla: al ser el run `seed 44` de una familia de experimentos, permite comparar variabilidad entre semillas en tareas de HTR.
- Evaluación de preprocesado: el uso documentado de estirado de contraste permite analizar el impacto de mejoras de imagen en el CER/WER de un lector CTC.
- Reproducibilidad académica: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita replicar o auditar los resultados del experimento.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (páginas de desarrollo: 3 páginas, 108 líneas, estirado de contraste, greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,5901 |
| WER (dev) | 1,0258 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 87,3 M de parámetros en safetensors (FP32) el peso del modelo ronda los 0,35 GB, por lo que en la práctica cabría en GPU de consumo, aunque el autor no lo documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no documentada explícitamente; por tamaño de parámetros sería viable en GPUs consumer, pero sin datos de latencia ni throughput.
- Opciones de despliegue: no disponible (solo se confirma el formato safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-b3-p0ft-k1p-seed44 | 87.279.756 | no disponible | CER 0,5901 / WER 1,0258 (dev, 108 líneas) | cc-by-nc-sa-4.0 | Hugging Face |
| cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base del finetune) |
| Otros modelos HTR sobre Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir igual; además impone atribución.
- Rendimiento limitado en su propio conjunto de desarrollo: CER 0,5901 y WER 1,0258 indican una tasa de error elevada para producción sin revisión humana.
- Entrenamiento de ajuste con muy pocos datos (12 líneas reales de 1 página de adaptación), lo que aumenta el riesgo de sobreajuste y de baja generalización a otras páginas, escritores o dominios.
- El resultado se reporta solo con decodificación greedy y estirado de contraste; no se documentan otras configuraciones de decodificación ni robustez a variaciones de imagen.
- Idiomas soportados no disponibles; el dominio del corpus Pinkas es manuscrito histórico, no se garantiza funcionamiento fuera de ese dominio.
- Riesgo de alucinación en transcripción: como todo modelo CTC, puede producir caracteres espurios u omisiones, especialmente con CER alto.
- Sin información de sesgos, contexto máximo ni requisitos de hardware; el uso en producción requeriría validación propia.
- Modelo con 0 descargas y 0 likes en el Hub en la fecha de consulta: ecosistema de soporte y comunidad inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k1p-seed44
- Modelo base referenciado: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL de Zenodo no disponible en la información proporcionada.
