# dimitarpg13/semsimula-fock-parflm-depthcond-vtheta-openwebtext

## Resumen

`semsimula-fock-parflm-depthcond-vtheta-openwebtext` es un checkpoint de investigación de la familia Fock-PARFLM, una línea de modelos de lenguaje "conservativos" desarrollada por el autor independiente dimitarpg13 (Semantic Simulation SPLM). No es un transformer ni usa atención: la arquitectura es un modelo de lenguaje basado en energía (energy-based model) con un potencial escalar V_θ condicionado por profundidad y multicontexto, expresado como mezcla gaussiana, que se integra sobre un espacio de Fock con registros virtuales y un "reverse channel". El objetivo del proyecto es explorar alternativas a la atención con inferencia de memoria constante y formulación físico-matemática (mecánica lagrangiana, geometría riemanniana).

Este checkpoint concreto es el flagship a escala OpenWebText con dimensión d=384, entrenado sobre el dataset Skylion007/openwebtext y evaluado en perplejidad de validación. Su relevancia actual es doble: por un lado, documenta un experimento arquitectónico poco convencional; por otro, el propio autor ha marcado el modelo como **superseded** (sustituido por una variante anisotrópica con regularización de acoplamiento de Fock) y ha abierto una **investigación de fuga causal** que pone en duda la perplejidad reportada de 27,23.

La model card advierte explícitamente de que el mecanismo de reverse channel mezcla información de tokens futuros en un estado de registro global compartido, violando la causalidad estricta de izquierda a derecha. En una sonda sobre un checkpoint posterior de la misma arquitectura, la perplejidad "honesta" (sin fuga) ascendió de 7,69 a 258,07, con una inflación de NLL de +3,51 nats. Por tanto, este modelo debe tratarse como material de investigación histórica, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM v2.1, modelo de lenguaje conservativo basado en energía; sin transformer ni atención; potencial escalar V_θ condicionado por profundidad y multicontexto (mezcla gaussiana), espacio de Fock con registros virtuales y reverse channel |
| Parametros totales | no disponible (dimensión de modelo d=384, L=16 capas según la model card) |
| Parametros activos | no aplica (no es MoE; usa enrutamiento disperso, sparse routing) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repositorio 2,6 GB; no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura se aparta por completo del transformer: es un modelo de lenguaje conservativo en el que la dinámica se define mediante un potencial escalar V_θ, con formulación inspirada en mecánica lagrangiana y geometría riemanniana (geodésicas riemannianas). El potencial de este checkpoint es una mezcla gaussiana multicontexto condicionada por profundidad, que sustituye al MLP escalar de versiones anteriores. El modelo opera en un espacio de Fock con registros virtuales y un reverse channel que mezcla el contenido de cada token en un estado de registro global compartido; incorpora enrutamiento disperso (sparse routing), embeddings no atados (untied embeddings) y un schedule de entrenamiento WSD (warmup-stable-decay). La inferencia se plantea con memoria constante, sin atención.

El entrenamiento se realizó sobre OpenWebText (Skylion007/openwebtext). No se dispone del número exacto de tokens, de la composición detallada del dataset ni de si hubo etapas de RLHF o DPO. La innovación técnica central es el mecanismo de Fock con reverse channel, que es precisamente el origen del problema de causalidad detectado: el estado de registro compartido se lee por todos los tokens de un mismo paso de integración, incluyendo tokens anteriores en la secuencia, lo que filtra información del futuro hacia el pasado. El autor ha implementado una corrección (`prefix_causal_registers`) verificada con sensibilidad exacta de 0,0 ante perturbaciones futuras en float64, pero requiere reentrenamiento para obtener perplejidades honestas.

## Capacidades

- Generación de texto autoregresiva en inglés, tarea declarada en la pipeline (text-generation).
- Modelado de lenguaje a nivel de token con evaluación de perplejidad sobre OpenWebText.
- Inferencia con memoria constante gracias a la ausencia de mecanismo de atención.
- Enrutamiento disperso que activa solo una parte de la estructura por paso.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documenta modo de razonamiento (thinking), visión, audio ni otras modalidades.
- Capacidad experimental de análisis geométrico (geodésicas riemannianas) sobre el espacio latente, orientada a investigación.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como referencia reproducible para estudiar modelos de lenguaje basados en energía sin atención, comparando su comportamiento con líneas transformer bajo el mismo dataset.
- Estudio de fuga causal en mecanismos de estado global: el checkpoint y su auditoría asociada permiten reproducir y analizar cómo un registro compartido entre posiciones rompe la causalidad autoregresiva, un caso didáctico para investigadores de seguridad y evaluación de modelos.
- Experimentos de memoria constante en inferencia: útil para prototipar escenarios donde el coste de memoria no debe crecer con la longitud de secuencia, aunque sin garantías de calidad.
- Reproducción de resultados de perplejidad: permite replicar la cifra reportada de 27,23 y contrastarla con la metodología de perplejidad honesta propuesta por el autor.
- Análisis geométrico del espacio latente: la formulación riemanniana facilita estudiar geodésicas y residuos geodésicos entre escalas d=384, d=768 y d=1024 dentro de la familia.
- Docencia y divulgación sobre modelado basado en energía: ilustra de forma concreta las diferencias entre un potencial escalar y la atención, y los riesgos de los estados compartidos.
- No se recomienda su uso en aplicaciones de producción, atención al cliente, generación de código ni tareas que requieran causalidad estricta.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el model-index, marcados como no verificados y actualmente bajo revisión por la auditoría de fuga causal.

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| Text generation | OpenWebText (validation) | Perplejidad de validación | 27,23 (no verificada; bajo revisión) |
| Ablación reverse channel | OpenWebText | Perplejidad | 27,23 con canal activo vs 125,94 sin canal (comparación relativa válida, ambas infladas) |
| Sonda causal (checkpoint Fase 3, misma arquitectura) | OpenWebText | Perplejidad estándar (con fuga) | 7,69 |
| Sonda causal (checkpoint Fase 3, misma arquitectura) | OpenWebText | Perplejidad honesta (sin fuga) | 258,07 |
| Sonda causal (checkpoint Fase 3, misma arquitectura) | OpenWebText | Inflación de NLL | +3,51 nats (factor ~33× en perplejidad) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 2,6 GB en pesos PyTorch, por lo que la inferencia en precisión completa requeriría al menos ese orden de magnitud más overhead de activaciones.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer de gama alta (RTX 4090, 24 GB) sería suficiente para cargar los pesos, aunque no hay datos de latencia.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, pero no está documentado ni validado.
- Opciones de despliegue: al ser un modelo PyTorch no transformer, no es compatible de forma nativa con vLLM, TGI ni llama.cpp; requeriría código de inferencia propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos directamente comparables en la información disponible: la arquitectura Fock-PARFLM es una línea de investigación propia sin equivalentes públicos en la misma categoría. Como referencia cualitativa dentro de la propia familia:

| Modelo | Arquitectura | Escala | Estado | Licencia |
|---|---|---|---|---|
| Este checkpoint (isotrópico, d=384) | Fock-PARFLM v2.1, V_θ gaussiano isotrópico | d=384, L=16 | Superseded, bajo revisión de fuga causal | CC-BY-4.0 |
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep | Fock-PARFLM anisotrópico con regularización de acoplamiento | d=384, L=16 | Barrido gamma diagnóstico | no disponible |
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep | Fock-PARFLM anisotrópico | d=768, L=16 | Barrido gamma diagnóstico | no disponible |
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep | Fock-PARFLM anisotrópico | d=1024, L=16 | Barrido gamma diagnóstico | no disponible |

Frente a transformers convencionales de tamaño comparable, no se dispone de comparaciones controladas publicadas.

## Limitaciones y advertencias

- **Fuga causal arquitectónica confirmada por el autor**: el reverse channel comparte estado entre posiciones y filtra información futura hacia predicciones pasadas, invalidando la perplejidad autoregresiva reportada de 27,23.
- La perplejidad honesta de este checkpoint concreto no se ha medido, pero la fuga está presente por construcción; en un checkpoint análogo la perplejidad se multiplicó por ~33.
- Modelo marcado como **superseded** y sin mantenimiento; se conserva solo por continuidad de enlaces.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo elevado de alucinación y de generación incoherente, dado que no es un modelo ajustado para instrucciones ni alineado.
- No hay soporte documentado de tool calling, agentes ni formato conversacional.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el estado experimental y la fuga causal desaconsejan cualquier despliegue en producción.
- No es compatible con los runners estándar (vLLM, TGI, llama.cpp, Ollama) sin código propio.
- Los benchmarks no están verificados y están explícitamente bajo revisión.
- Cualquier uso en producción requeriría reentrenar con la corrección `prefix_causal_registers` y volver a evaluar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta-openwebtext
- Familia Fock-PARFLM: https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Colección Semantic Simulation SPLM: https://huggingface.co/collections/dimitarpg13/semantic-simulation-splm-model-family
- Sucesor anisotrópico (ancla TinyStories): https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Sucesor d=384 gamma sweep: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep
- Sucesor d=768 gamma sweep: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep
- Sucesor d=1024 gamma sweep: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep
- Auditoría de fuga causal: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Fock-PARFLM_Causal_Leak_Audit_Results.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
