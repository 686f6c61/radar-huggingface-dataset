# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b

## Resumen

SR2-NP-L8-2B es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje "conservativo" basado en mecánica lagrangiana, con un potencial escalar compartido entre capas y un integrador exacto (BAOAB) en lugar de atención. El modelo tiene 8 capas, ancho 384, 76,6 millones de parámetros y fue entrenado sobre OpenWebText durante 130.000 pasos (2,13 mil millones de tokens).

Su relevancia es experimental: forma parte de un estudio pre-registrado ("ladder study") que compara arquitecturas conservativas libres de atención frente a GPT-2 con presupuesto de tokens y parámetros controlados. En esta ejecución de 2B tokens, el modelo alcanza una perplejidad de validación de 38,90 en bloques de 512, un 8,9 % por debajo del GPT-2 emparejado en tokens (42,69) pero con más del doble de parámetros (76,6M frente a 33,7M). La paridad a igual número de parámetros aún no está decidida porque el GPT-2 de 76,6M (FF14) no tiene ejecución de 2B tokens.

El modelo está pensado exclusivamente para investigación en arquitecturas alternativas, no para uso en producción. Solo soporta inglés y su licencia es CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo conservativo lagrangiano con potencial escalar anisotrópico gaussiano, espacio de Fock, integrador exacto BAOAB y geometría riemanniana (métrica de Jacobi) |
| Parámetros totales | 76.594.057 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 1,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es completamente distinta a un transformer: no hay atención ni mecanismo de pares de fuerza ("no-pair-force"). El modelo se define como un sistema conservativo con un potencial escalar compartido entre las 8 capas, canales de contexto y embeddings también compartidos; las capas solo difieren en códigos de profundidad y compuertas de registro. La dinámica se integra con el esquema BAOAB (un integrador simpléctico exacto) sobre una geometría riemanniana con métrica de Jacobi, y el espacio de estados se describe como espacio de Fock. El potencial es gaussiano anisotrópico. El modelo se etiqueta como "fully-conservative" y "energy-based".

El entrenamiento usó OpenWebText (split de validación para evaluación) durante 130.000 pasos con batches de 32 y bloques de 512, lo que suma exactamente 2.129.920.000 tokens (unos 28 tokens por parámetro). Se ejecutó en cinco sesiones de Colab (cuatro en A100 80 GB y una en G4), con reanudación desde autosave preservando estado del optimizador y sampler. Hubo un paso omitido (59.034) por gradiente no finito debido a un underflow en la lectura de registro sin ruta a los tokens; se corrigió y los logits no cambiaron. Se realizaron 26 auditorías de fuga (SCAF) cada 5.000 pasos: 25 limpias y una con veredicto LEAK por redondeo en TF32 que se descartó al repetir en CPU (float32 y float64). No se menciona RLHF ni DPO; el entrenamiento es de modelado de lenguaje puro.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autoregresivo con perplejidad medida en OpenWebText.
- Capacidad de razonamiento, código, matemáticas o visión: no disponible; el modelo es de investigación y no se documentan capacidades específicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no se documentan (sin modo "thinking", sin visión ni audio).

## Casos de uso

- Investigación en arquitecturas alternativas a transformers: el modelo sirve como punto de comparación controlado frente a GPT-2 en estudios de ablación de mecanismos (atención frente a dinámica conservativa), con presupuesto de tokens y parámetros emparejados.
- Reproducción de estudios pre-registrados: los resultados (perplejidad 38,90 en bloques de 512) y las llamadas pre-registradas (CP1-CP3, CP5, CP6, CP14, CP15, FL1-FL5) permiten verificar hipótesis sobre si la dinámica conservativa escala con tokens.
- Análisis de eficiencia de parámetros: con 76,6M de parámetros y 28 tokens por parámetro, es útil para estudiar curvas de escalado en regímenes de datos limitados.
- Docencia e ilustración de modelos basados en energía: el modelo ejemplifica una implementación completa de un LM conservativo con integrador BAOAB y métrica de Jacobi, útil para cursos de arquitecturas no estándar.
- Estudio de estabilidad numérica en entrenamiento: los registros de auditorías de fuga, gradientes no finitos y watchdogs documentados permiten investigar técnicas de monitoreo en modelos físicos.
- Benchmark de referencia para futuras variantes: cualquier nueva arquitectura conservativa del mismo proyecto puede compararse contra este punto de 2B tokens en la misma ventana de validación.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Tokens | Parámetros | Perplejidad (bloque 512, settled) | Relación con este modelo |
|---|---:|---:|---:|---:|
| SR2-NP-L8-2B (este modelo) | 2,13B | 76,6M | 38,90 | — |
| SR2-NP-L8 (mismo modelo a 0,53B) | 0,53B | 76,6M | 49,27 | −21,0 % |
| SR2-2B (2 capas con par de fuerza) | 2,13B | 76,6M | 48,58 | −19,9 % |
| GPT-2 emparejado en tokens a 2B (G2B) | 2,13B | 33,7M | 42,69 | −8,9 % |
| GPT-2 emparejado en tokens a 0,53B (W2) | 0,53B | 33,7M | 48,37 | −19,6 % |
| GPT-2 emparejado en parámetros (FF14) a 0,53B | 0,53B | 76,6M | 44,07 | −11,7 % |

Detalles: settled 38,90 es la media de las tres últimas evaluaciones (38,81; 39,36; 38,53). Mejor 37,91 en el paso 126.500; final 38,53. Evaluación en el fichero de validación propio de OpenWebText de la escalera, con ventanas idénticas entre modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6M de parámetros en float32 serían unos 0,3 GB de pesos más estados de contexto. El repo ocupa 1,2 GB (incluye checkpoints y estado del optimizador).
- GPU recomendadas: el entrenamiento se hizo en A100 80 GB y en una G4 (Colab). Para inferencia, cualquier GPU consumer moderna debería ser suficiente por el tamaño del modelo, aunque no se documentan requisitos oficiales.
- Cabe en GPU consumer: sí, por tamaño de parámetros (76,6M), aunque no hay guía oficial de despliegue.
- Opciones de despliegue: `pytorch` (librería declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia |
|---|---|---:|---|---:|---|
| SR2-NP-L8-2B (este) | Conservativa lagrangiana, sin atención | 76,6M | No disponible | 38,90 | CC-BY-4.0 |
| GPT-2 emparejado en tokens (G2B) | Transformer | 33,7M | No disponible | 42,69 | No disponible en la ficha |
| GPT-2 emparejado en parámetros (FF14, 0,53B) | Transformer | 76,6M | No disponible | 44,07 | No disponible en la ficha |
| SR2-2B (2 capas con par de fuerza) | Conservativa con par de fuerza | 76,6M | No disponible | 48,58 | CC-BY-4.0 |

La comparación relevante es contra GPT-2 de tamaño equivalente; no se dispone de datos de modelos externos al proyecto.

## Limitaciones y advertencias

- Modelo de investigación: no destinado a producción; no se documentan garantías de robustez, seguridad ni sesgos.
- Solo inglés; sin soporte multilingüe.
- Perplejidad de 38,90 en OpenWebText es alta en términos absolutos; la calidad de generación no está evaluada con benchmarks estándar (MMLU, HumanEval, GSM8K no disponibles).
- La paridad a igual número de parámetros no está decidida: el GPT-2 de 76,6M (FF14) no tiene ejecución de 2B tokens, por lo que la ventaja observada frente a G2B puede deberse al mayor número de parámetros.
- Longitud de contexto no documentada; las evaluaciones usan bloques de 512.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo es experimental y no se recomienda su uso comercial.
- Riesgo de alucinación no evaluado; sin datos de RLHF ni ajuste de instrucciones.
- Se documentó un paso con gradiente no finito (59.034) y una auditoría de fuga con veredicto LEAK por redondeo en TF32, descartada posteriormente; son caveats de reproducibilidad.
- No hay soporte documentado para cuantización ni para motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Modelo base SR2-NP-L8 (0,53B): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-2B (2 capas con par de fuerza): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- GPT-2 emparejado en tokens a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- GPT-2 emparejado en parámetros (FF14): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Colección 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3 (0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
