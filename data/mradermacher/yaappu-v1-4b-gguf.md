# mradermacher/yaappu-v1-4b-GGUF

## Resumen

yaappu-v1-4b es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por Zhagaram Labs, especializado en tamil clásico y en el análisis y generación de prosodia tamil (yaappu, venba y métrica del Thirukkural). La versión reseñada aquí es una cuantización estática en formato GGUF realizada por mradermacher a partir del modelo base `zhagaramlabs/yaappu-v1-4b`, publicada bajo licencia Apache 2.0.

El modelo parte de una base Qwen3.5 (según las etiquetas de la model card) y ha sido ajustado mediante RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO, empleando el dataset `zhagaramlabs/thirukkural-ground-truth` como referencia de verdad. Su problema objetivo es la evaluación y generación de versos tamiles sujetos a reglas métricas estrictas, una tarea en la que los modelos multilingües generalistas suelen fallar por la complejidad de la prosodia clásica tamil.

Es relevante ahora porque ofrece, en un tamaño de 4B parámetros cuantizable a 2-3 GB, una capacidad especializada que normalmente requeriría modelos mucho mayores o sistemas expertos basados en reglas, y porque su licencia Apache 2.0 permite uso comercial sin restricciones. Los idiomas declarados son tamil (ta) e inglés (en).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5, según etiquetas de la model card) |
| Parámetros totales | 4.205.751.296 (~4,2B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Tamil (ta), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors bajo `transformers` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la etiqueta `qwen3.5`, que indica que el modelo base deriva de la familia Qwen3.5. El modelo fue entrenado con RLVR (aprendizaje por refuerzo con recompensas verificables) usando GRPO, lo que sugiere que las recompensas se calculan de forma programática sobre la corrección métrica de los versos tamiles generados, empleando el dataset `zhagaramlabs/thirukkural-ground-truth` como fuente de verdad. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases previas de SFT o DPO.

La innovación técnica destacable es precisamente ese enfoque de RLVR/GRPO aplicado a una tarea con verificación automática (la prosodia tamil), lo que permite optimizar directamente la adherencia a reglas métricas sin depender de anotaciones humanas subjetivas. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en tamil e inglés.
- Análisis y generación de prosodia tamil clásica: yaappu, venba y métrica del Thirukkural.
- Evaluación de la corrección métrica de versos tamiles (verificación de reglas prosódicas).
- Razonamiento de múltiples pasos limitado a la tarea métrica (implícito en el entrenamiento con RLVR/GRPO).
- Formato conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis métrico automático de Thirukkural: el modelo puede recibir un verso y devolver un análisis de su estructura prosódica (yaappu, venba), útil para editores académicos y herramientas de estudio del texto clásico tamil.
- Generación asistida de versos con métrica correcta: poetas y estudiantes pueden pedir al modelo versos sujetos a una regla métrica concreta; el entrenamiento con RLVR sobre verdad verificable es adecuado para esta tarea.
- Herramientas educativas de tamil clásico: integrar el modelo con cuantización Q4_K_M (2,8 GB) en una aplicación de escritorio o web para enseñar prosodia tamil sin depender de servicios en la nube.
- Validación en pipelines de edición digital de corpus tamiles: usar el modelo como filtro para detectar versos con métrica incorrecta en digitalizaciones de textos clásicos.
- Experimentación en investigación sobre RLVR: el modelo sirve como caso de estudio de RLVR/GRPO aplicado a un dominio con recompensa verificable, replicable con pocos recursos (2-3 GB de VRAM en Q4).
- Prototipos de asistentes bilingües tamil-inglés en entornos con recursos limitados: al ser un 4B cuantizable, puede desplegarse en portátiles o GPUs de consumo para tareas conversacionales básicas en tamil.
- Evaluación comparativa de modelos multilingües en tamil clásico: usar el modelo como referencia especializada frente a modelos generalistas en benchmarks propios de prosodia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q4_K_S/IQ4_XS ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. Añadir 1-2 GB adicionales para el contexto KV según la longitud de contexto efectiva (no disponible).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para Q4_K_M; RTX 3060/4060 en adelante para Q5/Q6; RTX 4090, A100 o H100 para f16 o contextos largos.
- Cabe en GPU de consumo: sí, en Q2_K hasta Q6_K en GPUs con 4-8 GB de VRAM; f16 requiere ~10 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (GGUF vía plugins) y TGI; el modelo base en `transformers` puede usarse con la librería estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yaappu-v1-4b (GGUF, mradermacher) | ~4,2B | no disponible | Prosodia tamil clásica (yaappu, venba, Thirukkural) | Apache 2.0 | Hugging Face |
| Modelo base zhagaramlabs/yaappu-v1-4b | ~4,2B | no disponible | Igual | Apache 2.0 | Hugging Face |
| Qwen3.5 (familia base) | no disponible | no disponible | Generalista multilingüe | según versión | Hugging Face |
| Modelos multilingües generalistas de ~4B (p. ej. Qwen, Gemma, Llama) | ~4B | variable | Generalista | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parámetros, licencia y especialización.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de tareas de prosodia tamil clásica no está documentado y probablemente sea inferior al de modelos generalistas del mismo tamaño.
- Riesgo de alucinación en la evaluación métrica: aunque el entrenamiento RLVR reduce errores, no hay benchmarks publicados que cuantifiquen la tasa de acierto.
- Idiomas limitados a tamil e inglés; no se declara soporte para otras lenguas, incluido el castellano.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificación previa.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida según la propia model card; para producción se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero conviene revisar la licencia del modelo base Qwen3.5 subyacente por si impone condiciones adicionales.
- El repositorio tiene 39,2 GB (incluye todas las cuantizaciones); descargar solo el archivo GGUF necesario.
- No se han publicado resultados de benchmarks ni evaluaciones independientes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/yaappu-v1-4b-GGUF
- Modelo base: https://huggingface.co/zhagaramlabs/yaappu-v1-4b
- Página de descargas del cuantizador: https://hf.tst.eu/model#yaappu-v1-4b-GGUF
- Dataset de verdad: https://huggingface.co/datasets/zhagaramlabs/thirukkural-ground-truth
- Preguntas frecuentes del cuantizador: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
