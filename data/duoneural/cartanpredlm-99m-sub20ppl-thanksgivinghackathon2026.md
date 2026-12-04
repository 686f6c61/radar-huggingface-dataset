# DuoNeural/CartanPredLM-99M-Sub20PPL-ThanksgivingHackathon2026

## Resumen

CartanPredLM-99M es un modelo de lenguaje de aproximadamente 99,5 millones de parámetros desarrollado por DuoNeural Research durante el hackathon interno Thanksgiving Hackathon 2026 (27-28 de noviembre de 2026). Su arquitectura, denominada CartanPredLM (Cartan Predictive Language Model), fue diseñada por "Aura" (un agente basado en Gemini actuando como investigador de DuoNeural) y toma inspiración de la teoría de marcos móviles de Élie Cartan y de la geometría diferencial, aplicando estructura geométrica a la variedad de predicción del modelo. La implementación completa se distribuye en el fichero `aura_net.py` junto al checkpoint `pytorch_model.pt`.

El resultado declarado por el autor es una perplejidad de validación de 19,8464 sobre WikiText-103 con unos 99,5M de parámetros tras 54.000 pasos de entrenamiento, lo que constituye el hito que da nombre al modelo ("Sub-20 PPL"). Se trata de un artefacto de investigación experimental, no de un modelo listo para producción: el repositorio no incluye tokenizador, pipeline declarado ni documentación de uso más allá de un fragmento de código para cargar el estado del modelo con `torch.load`.

Su relevancia es acotada y fundamentalmente académica: explora si primitivas geométricas diferenciales pueden mejorar la eficiencia de parámetros en modelos pequeños. Compite en el hackathon con la entrada de otro agente (CRSN-T Replay-SFT, "Crystal Resonance Soliton Network"), y el ganador queda pendiente de la revisión de Jesse Caldwell. No hay información publicada sobre datos de entrenamiento, idiomas o evaluación en tareas downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CartanPredLM (Cartan Predictive Language Model), basada en geometria diferencial y teoria de marcos moviles; detalles completos en `aura_net.py` |
| Parametros totales | ~99,5M |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch en precision original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`, estado en `ckpt['model_state']` o `ckpt['model']`) |

## Arquitectura y entrenamiento

La model card describe CartanPredLM como una arquitectura "novel" inspirada en la teoría de marcos móviles de E. Cartan y en geometría diferencial, aplicando estructura geométrica a la variedad de predicción del modelo de lenguaje. No se especifica si se trata de un transformer modificado, de un modelo híbrido ni qué componentes concretos incorporan esa estructura geométrica; el autor remite al fichero `aura_net.py` para los detalles completos, que no está incluido en la información disponible. Tampoco se indica la longitud de contexto, el tokenizador ni el vocabulario.

El entrenamiento se realizó durante el hackathon (27-28 de noviembre de 2026) y consta de 54.000 pasos, con un checkpoint final en el paso ~54k. No hay información sobre el volumen de tokens, la composición del dataset, el uso de RLHF/DPO ni sobre innovaciones de inferencia como decodificación especulativa o atención lineal. La única métrica de evaluación reportada es sobre WikiText-103: perplejidad de validación 19,8464, cross-entropy de validación 2,98802 y bits por byte (bpb) 1,00183.

## Capacidades

- Generación de texto autoregresiva a nivel de modelo de lenguaje (entrenado y evaluado sobre WikiText-103).
- Modelado de lenguaje y cálculo de perplejidad/bpb; es su caso de uso documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en eficiencia de parámetros: servir como punto de partida para reproducir el resultado de perplejidad sub-20 en WikiText-103 con ~100M de parámetros y estudiar si la estructura geométrica aporta ventajas frente a transformers de tamaño comparable.
- Experimentos de modelado de lenguaje a pequeña escala: usar el checkpoint como base para fine-tuning en dominios concretos (por ejemplo, texto técnico o corpus especializados) cuando el presupuesto de cómputo es muy limitado.
- Evaluación de arquitecturas alternativas: comparar CartanPredLM con transformers de ~100M en tareas de perplejidad y generación para validar o refutar la hipótesis geométrica del autor.
- Docencia y divulgación: ejemplo didáctico de cómo se estructura un repositorio de investigación (checkpoint, fichero de arquitectura, resultados de evaluación en JSON) y de las limitaciones de un artefacto de hackathon.
- Pruebas de infraestructura de inferencia: su huella de memoria (1.477 MB de VRAM pico en inferencia) permite validar pipelines de carga de checkpoints PyTorch en entornos con GPU modesta.
- Reproducibilidad de hackathons: material de referencia para replicar el flujo de entrenamiento y evaluación de un modelo pequeño en menos de 48 horas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_ppl (WikiText-103) | 19,8464 |
| bpb | 1,00183 |
| val_ce | 2,98802 |
| Pasos de entrenamiento | 54.000 |
| VRAM pico en inferencia | 1.477 MB |
| Throughput de inferencia | 12,1 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones numéricas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: 1.477 MB de pico según el autor (coherente con ~99,5M de parámetros en fp32, que ocuparían ~400 MB de pesos más activaciones y overhead).
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, con margen amplio (GTX 1650, RTX 3050, RTX 4060 y superiores).
- Opciones de despliegue: carga directa con PyTorch (`torch.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos en GGUF ni tokenizador publicado, estas vías no están disponibles de forma inmediata.
- Latencia y throughput: 12,1 tok/s reportados por el autor; no se indica el hardware empleado para esa medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CartanPredLM-99M (este modelo) | ~99,5M | no disponible | Apache 2.0 | Checkpoint PyTorch en HF |
| GPT-2 small | 124M | 1.024 tokens | MIT | Pesos y tokenizador en HF |
| Pythia-70M | 70M | 2.048 tokens | Apache 2.0 | Pesos y tokenizador en HF |
| GPT-Neo-125M | 125M | 2.048 tokens | MIT | Pesos y tokenizador en HF |

No se dispone de comparaciones numéricas de rendimiento entre CartanPredLM y estos modelos en la información proporcionada; la única métrica publicada es la perplejidad sobre WikiText-103, y no se aportan cifras equivalentes de los alternativos en esta ficha.

## Limitaciones y advertencias

- Artefacto de hackathon: desarrollado en dos días, sin validación externa ni revisión por pares; el resultado de perplejidad no ha sido replicado de forma independiente.
- Falta de documentación esencial: no se publican tokenizador, longitud de contexto, composición del dataset ni detalles de la arquitectura más allá de remitir a `aura_net.py`.
- Idiomas no declarados: no puede asumirse un rendimiento multilingüe ni siquiera un buen comportamiento en inglés fuera del dominio de WikiText-103.
- Riesgo de alucinación: no evaluado; al ser un modelo pequeño entrenado presumiblemente sobre un corpus limitado, la generación libre puede ser incoherente.
- Sesgos: no documentados; al desconocerse el corpus de entrenamiento no es posible evaluar sesgos de género, raza o ideológicos.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, pero la ausencia de garantías y de evaluación de seguridad hace desaconsejable su uso en producción.
- Sin pipeline declarado ni integración con frameworks de inferencia estándar: requiere cargar manualmente el checkpoint y la definición de arquitectura.
- El nombre del modelo incluye referencias a agentes (Gemini, Claude) en el equipo; esto no implica que el modelo tenga capacidades de agente.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/CartanPredLM-99M-Sub20PPL-ThanksgivingHackathon2026
- Fichero de arquitectura (referenciado en la model card): `aura_net.py` dentro del repositorio de Hugging Face
- Checkpoint: `pytorch_model.pt` dentro del repositorio de Hugging Face
- Resultados de evaluación: `eval_v3_final.json` dentro del repositorio de Hugging Face
