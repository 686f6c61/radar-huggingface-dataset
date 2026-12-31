# ChengGuo71/SpecXMaster-8B-SFT

## Resumen

SpecXMaster-8B-SFT es un ajuste fino supervisado (SFT) de Qwen/Qwen3-8B orientado a la elucidación estructural de compuestos químicos a partir de espectros de resonancia magnética nuclear (NMR). Lo publica el usuario ChengGuo71 en Hugging Face como reproducción independiente y no oficial del modelo SpecXMaster descrito en el preprint arXiv:2603.23101 v6, sin vinculación con DP Technology ni con los autores originales del trabajo.

El modelo parte de Qwen3-8B (8.190.735.360 parámetros en bfloat16, vocabulario de 151.936 tokens) y se entrena sobre 19.499 trayectorias multiturno de elucidación NMR sintetizadas, sin fugas de datos frente a los conjuntos de evaluación oficiales. Sirve como punto de partida para el checkpoint posterior SpecXMaster-8B-RL y está pensado como línea base pre-RL para experimentos propios de refuerzo o para despliegue especializado en química computacional.

Su relevancia actual radica en que ofrece pesos abiertos bajo Apache-2.0 para una tarea de IA para la ciencia (ai4science) que habitualmente se resuelve con modelos propietarios o con pipelines específicos, y en que publica métricas de hit@1 y hit@10 sobre conjuntos de evaluación NMR, lo que permite evaluar su utilidad real antes de integrarlo en flujos de trabajo de química.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM), derivada de Qwen3-8B |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en safetensors bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (5 shards, aproximadamente 16 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B: un transformer causal de tipo Qwen3ForCausalLM con vocabulario de 151.936 tokens y pesos en bfloat16. El ajuste se realizó mediante SFT de tipo conversacional con máscara de pérdida específica de Qwen3 (`loss_mask_type = qwen3`), durante 600 pasos con tamaño de lote 32 y una tasa de aprendizaje que decae de 1e-5 a 1e-6, alcanzando una pérdida final de entrenamiento de 0,00222.

Los datos de entrenamiento consisten en 19.499 trayectorias multiturno sintetizadas a partir de Official NMRexp Valid e Generate val interno, con reparto por modalidad: 7.266 de Joint, 5.701 de 13C y 6.532 de 1H. El conjunto incluye 1.499 recuperaciones de casos difíciles y 2.000 fallos honestos, lo que introduce ejemplos donde el modelo debe reconocer que no puede resolver la estructura. Se realizó una auditoría de fuga de datos que confirma 0 claves InChIKey-14 compartidas con Official NMRexp Test (107.696 compuestos) y FairNMR500 (500 compuestos). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación en este checkpoint; el entrenamiento con recompensa se reserva para el checkpoint RL posterior.

## Capacidades

- Generación de texto conversacional multiturno en inglés, orientada a razonamiento sobre espectros NMR.
- Elucidación de estructuras químicas a partir de datos combinados (Joint), de 13C o de 1H.
- Razonamiento paso a paso dentro de trayectorias de elucidación estructural.
- Manejo explícito de casos difíciles y de fallos honestos: el conjunto de entrenamiento incluye 2.000 ejemplos de "honest failures".
- Soporte de la interfaz conversacional de Qwen3 (etiquetas think de Qwen3).
- Capacidad de servir como modelo base para RL posterior (es el punto de partida de SpecXMaster-8B-RL).
- No se documentan capacidades de visión, audio, tool calling ni function calling específicas en la información disponible.

## Casos de uso

- Elucidación estructural automatizada en química orgánica: el modelo recibe espectros NMR en formato textual y genera una propuesta de estructura; con hit@1 de 0,8160 en FairNMR500, resulta adecuado como primera pasada en flujos de identificación de compuestos.
- Asistencia a químicos en laboratorio: como interfaz conversacional en inglés, permite consultas multiturno sobre interpretación de señales 13C o 1H y comparar hipótesis de estructura.
- Filtrado previo en pipelines de análisis de mezclas: el modelo puede procesar grandes lotes de espectros y priorizar candidatos antes de una confirmación experimental, gracias a los 19.499 ejemplos multiturno de entrenamiento.
- Línea base para investigación en RL: el checkpoint está diseñado como inicialización para experimentos propios de recompensa o algoritmo mediante `rollout/run_rl_8b.sh`, por lo que es útil en grupos que estudian RL con verificación en dominios científicos.
- Generación de conjuntos sintéticos de elucidación: el modelo puede producir trayectorias de razonamiento que sirvan como datos de entrenamiento para modelos más pequeños o para destilación.
- Evaluación reproducible de sistemas NMR: al venir con métricas publicadas sobre FairNMR500, FairNMR483 y eval_1k, sirve como referencia para comparar pipelines propios de elucidación.
- Integración en herramientas de química computacional: al estar en formato safetensors y ser compatible con transformers y text-generation-inference, puede cargarse en servicios de inferencia existentes.

## Benchmarks y rendimiento

Evaluación del checkpoint pre-RL con `beam=10` según la model card:

| Benchmark | n | hit@1 | hit@3 | hit@5 | hit@10 |
|---|---:|---:|---:|---:|---:|
| FairNMR500 | 500 | 0,8160 | — | — | 0,9040 |
| FairNMR483 | 483 | 0,8116 | — | — | — |
| eval_1k Joint | 709 | 0,8152 | 0,8717 | 0,8999 | 0,9140 |
| eval_1k 13C masked | 856 | 0,5970 | 0,6846 | 0,7091 | 0,7477 |
| eval_1k 1H masked | 853 | 0,5862 | 0,7222 | 0,7374 | 0,7632 |

No hay comparación publicada con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16-17 GB solo para pesos, más memoria para KV cache; el tamaño del repositorio es de 16,4 GB.
- En cuantización de 8 bits se estima alrededor de 8-9 GB de VRAM y en 4 bits alrededor de 4-5 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas para bfloat16 completo: A100 40/80 GB, H100, L40S o RTX A6000. En consumer, una RTX 4090 (24 GB) puede alojar el modelo en bfloat16 con margen limitado para contexto largo.
- Cabe en GPU de consumo en cuantizaciones de 8 o 4 bits, aunque el autor no publica dichos artefactos.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles con Hugging Face; no se documentan GGUF, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NMR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecXMaster-8B-SFT | 8,19 B | No disponible | hit@1 FairNMR500 0,8160 | Apache-2.0 | Hugging Face |
| SpecXMaster-8B-RL (mismo autor) | ~8,19 B | No disponible | No disponible en esta ficha | Apache-2.0 (según model card del repositorio base) | Hugging Face |
| Qwen/Qwen3-8B | 8,19 B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Modelos especializados de elucidación NMR propietarios | No disponible | No disponible | No disponible | Propietaria | No disponible |

## Limitaciones y advertencias

- Es un checkpoint intermedio (SFT pre-RL); la model card recomienda desplegar SpecXMaster-8B-RL para mayor estabilidad de formato y recall del pool de candidatos.
- Reproducción no oficial: no hay relación con DP Technology ni con los autores originales de SpecXMaster; la validación por terceros es baja.
- Riesgo de alucinación en la propuesta de estructuras químicas, especialmente en las modalidades 13C y 1H, donde hit@1 baja a 0,5970 y 0,5862.
- El entrenamiento se realizó con 2.000 fallos honestos, por lo que el modelo puede devolver negativas explícitas, pero la calidad de esas negativas no está evaluada de forma independiente.
- Solo soporta inglés; no se documenta soporte multilingüe.
- La longitud de contexto no está especificada en la información disponible, lo que limita planificar despliegues con espectros muy extensos.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantías; la exactitud en producción debe validarse con experimentos propios.
- El modelo está restringido a text-generation y no incluye tool calling documentado, lo que complica su integración en agentes.

## Enlaces

- Hugging Face: https://huggingface.co/ChengGuo71/SpecXMaster-8B-SFT
- Checkpoint RL posterior (mismo autor): https://huggingface.co/ChengGuo71/SpecXMaster-8B-RL
- Paper SpecXMaster (arXiv): https://arxiv.org/abs/2603.23101
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
