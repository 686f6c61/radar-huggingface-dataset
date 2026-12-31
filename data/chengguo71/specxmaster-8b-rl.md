# ChengGuo71/SpecXMaster-8B-RL

## Resumen

SpecXMaster-8B-RL es un modelo de lenguaje de 8.190.735.360 parámetros derivado de Qwen/Qwen3-8B y ajustado para una tarea muy concreta: elucidar la estructura de moléculas orgánicas (en forma de SMILES canónicos) a partir de espectros de RMN de 1H y 13C. Lo publica el usuario ChengGuo71 como reproducción independiente y no oficial del trabajo SpecXMaster (arXiv:2603.23101 v6), sin vínculo con DP Technology ni con los autores originales del paper.

El modelo se entrena en dos fases: primero un SFT de 600 pasos sobre 19.499 trayectorias multiturno sin fuga de datos, y después 120 pasos de GRPO con muestreo dinámico DAPO sobre 39.477 prompts de tres modalidades. Se comporta como un agente que razona por turnos y llama a herramientas químicas externas (`generate`, `search`, `rerank`, `repair`) hasta producir una respuesta final.

Su relevancia actual es doble: ofrece a la comunidad de IA para ciencia una reproducción abierta con auditoría explícita de fuga de datos (0 InChIKey-14 compartidos entre entrenamiento y los conjuntos oficiales de test) y publica resultados de hit@1 a hit@10 en NMRexp Test y FairNMR500 que igualan o superan las cifras del paper original en varios subconjuntos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3ForCausalLM, familia Qwen3) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible; pesos publicados en bfloat16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (5 shards, aproximadamente 16 GB) |

Datos adicionales del Hub: tamaño de vocabulario 151.936, pipeline text-generation, librería transformers, compatibilidad con text-generation-inference y endpoints. El repositorio ocupa 16,4 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer causal en bfloat16, y conserva su arquitectura sin modificaciones estructurales; el ajuste es de comportamiento, orientado a una política multiturno con llamada a herramientas. El entrenamiento se dividió en dos etapas documentadas:

- **Etapa 1 (SFT):** 600 pasos sobre 19.499 trayectorias multiturno con `loss_mask_type=qwen3`. El autor añade la etiqueta "zero-leakage" y una auditoría posterior que reporta 0 comparticiones de `InChIKey-14` entre el conjunto de entrenamiento y los tests oficiales (NMRexp Test con 107.696 muestras y FairNMR500 con 500 muestras).
- **Etapa 2 (RL):** 120 pasos de GRPO con importance sampling truncado (TIS) y muestreo dinámico DAPO sobre 39.477 prompts de tres modalidades. Hiperparámetros publicados: KL=0.01, LR=1e-6, temperatura 1,1, `target_turns=6` y `lazy_miss_penalty=0.08`.

El checkpoint publicado corresponde al paso 119 de la ronda 2 de RL (`rl_8b_v2_r2_hf_119`). Como innovación operativa destaca el uso de GRPO para estabilizar una política multiherramienta con recompensas de matching de espectros, y el diseño de un esquema de penalización para turnos desperdiciados. La política final converge a cuatro turnos (`generate -> search -> rerank -> answer`), con un uso de `repair` inferior al 0,7 %.

## Capacidades

- Elucidación de estructuras orgánicas a partir de espectros de RMN de 1H, 13C y conjuntos combinados, generando SMILES canónicos como salida.
- Razonamiento multiturno con planificación de llamadas a herramientas químicas (`generate`, `search`, `rerank`, `repair`).
- Formato estructurado estable: validez de formato del 0,9996 y tasa de SMILES válidos entre 0,9994 y 0,9996.
- Generación de candidatos moleculares como parte de la búsqueda guiada en el pool SimNMR-PubChem.
- Reranking de candidatos apoyado en el servicio NMRNet externo.
- Reparación de SMILES inválidos o candidatos con problemas de valencia, aunque con uso residual en la política convergida (menos del 0,7 % de turnos).
- Conversación general en inglés heredada de Qwen3, con soporte de tool calling estándar de la familia Qwen3.
- No dispone de visión, audio ni capacidades multimodales; los espectros se manejan como texto estructurado dentro del bucle de herramientas.

## Casos de uso

- **Pipeline de elucidación estructural en laboratorio de química orgánica:** el modelo recibe la lista de picos de 1H y 13C, llama a `generate` para proponer candidatos, `search` para filtrar contra una base de referencia y `rerank` para ordenar; el químico revisa las tres primeras propuestas antes de validar experimentalmente.
- **Priorización de candidatos en cribado de productos naturales:** al ejecutarse con concurrencia 8 sobre lotes de cientos de muestras (como en el script de evaluación de FairNMR500), permite descartar rápidamente estructuras improbables entre decenas de miles de compuestos.
- **Asistencia a revistas o bases de datos de espectros:** integración vía API en servicios que reciben espectros crudos y devuelven SMILES y puntuaciones, con hit@5 cercano al 91 % en el conjunto oficial completo combinado.
- **Generación de anotaciones de referencia para datasets químicos:** el modelo sirve como anotador automático previo a la verificación humana en tareas de estructuración de registros experimentales.
- **Investigación en IA para ciencia:** base reproducible para estudiar cómo el aprendizaje por refuerzo con GRPO moldea políticas multiherramienta en dominios científicos, al venir con hiperparámetros y trazabilidad de datos publicados.
- **Módulo de soporte a la decisión en plataformas de química analítica:** exposición mediante SGLang o TGI detrás de una cola de trabajos que alimenta a un sistema de gestión de laboratorio.
- **Evaluación comparativa de agentes químicos:** el modelo sirve como línea base para investigaciones que comparen políticas de tool calling y estrategias de reparación en elucidación estructural.

## Benchmarks y rendimiento

Evaluación con el pipeline Phase 4.5 (SpecXMaster-Generate-v2, búsqueda sobre 105,8 millones de compuestos SimNMR-PubChem y rerank con NMRNet a 5 folds) y el `rank-matcher` oficial de FairNMR500:

| Conjunto / modalidad | n | hit@1 | hit@3 | hit@5 | hit@10 | Paper v6 hit@1 / @3 / @5 / @10 |
|---|---:|---:|---:|---:|---:|---|
| NMRexp Test - Joint (completo) | 78.297 | 0,8071 | 0,8981 | 0,9184 | 0,9335 | 0,783 / 0,895 / 0,912 / 0,925 |
| NMRexp Test - 13C (5k masked) | 5.000 | 0,6252 | 0,7438 | 0,7758 | 0,8004 | 0,515 / 0,620 / 0,641 / 0,661 |
| NMRexp Test - 1H (5k masked) | 5.000 | 0,5636 | 0,7104 | 0,7602 | 0,8092 | 0,511 / 0,630 / 0,652 / 0,693 |
| FairNMR500 | 500 | 0,8080 | 0,8980 | 0,9140 | 0,9260 | 0,7820 (391/500) |
| FairNMR483 (deduplicado frente a train oficial) | 483 | 0,8033 | 0,8944 | 0,9110 | 0,9234 | No disponible |

Métricas complementarias: validez de formato 0,9996, tasa de SMILES válidos entre 0,9994 y 0,9996, media de 4,01 turnos por muestra. En el conjunto Joint completo, la diferencia de hit@3 respecto al paper v6 es de +0,31 puntos (unas 245 moléculas), un margen estrecho según el propio autor.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16,4 GB solo para pesos, más caché KV y overhead de runtime; con SGLang configurado con `--mem-fraction-static 0.75` conviene reservar entre 20 y 24 GB.
- Cuantización a 4 bits: los pesos bajarían a unos 5 GB, encajando en GPUs de 8-12 GB; el autor no publica cuantizaciones listas, así que habría que generarlas con llama.cpp o similar asumiendo riesgo de degradación en SMILES.
- GPU recomendadas: A100 40 GB o H100 para servir con concurrencia alta; RTX 4090 (24 GB) suficiente para una instancia bfloat16 con `--tp 1`.
- Consumidor: cabe en RTX 3090, RTX 4090 y GPUs de 16-24 GB en bfloat16; en 8-12 GB solo con cuantización generada por el usuario.
- Opciones de despliegue: el autor documenta SGLang con backend de atención flashinfer y tensor parallel 1; la model card etiqueta compatibilidad con text-generation-inference y endpoints. vLLM, llama.cpp y Ollama no se mencionan en la información disponible, aunque al ser un Qwen3 estándar deberían ser compatibles con adaptación del chat template y del bucle de herramientas.
- Latencia y throughput: no disponibles en la información proporcionada. El único dato operativo es que la evaluación sobre FairNMR500 se recomienda con concurrencia 8, lo que indica un servicio con capacidad de servir varias peticiones simultáneas por réplica.
- Requisito funcional adicional: el modelo necesita los microservicios `generate`, `search` (SimNMR-PubChem, 105,8 millones de compuestos) y `nerrnet/rerank` en marcha; sin ellos el rendimiento reportado no se reproduce.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecXMaster-8B-RL (este) | 8,19 B | No disponible | FairNMR500 hit@1 0,8080; NMRexp Joint hit@1 0,8071 | Apache-2.0 | Hugging Face (ChengGuo71) |
| SpecXMaster paper v6 (referencia) | No disponible | No disponible | FairNMR500 hit@1 0,7820; NMRexp Joint hit@1 0,783 | No disponible | No disponible |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros agentes químicos comparables de la misma categoría (por ejemplo, modelos especializados en elucidación por RMN) en el material proporcionado, por lo que la comparativa con alternativas externas al linaje Qwen3 queda como no disponible. Cabe señalar que los resultados de este checkpoint dependen del pipeline Phase 4.5 y no son comparables a métricas de texto puro de un 8B sin herramientas.

## Limitaciones y advertencias

- Es una reproducción independiente y no oficial; no existe relación con los autores de SpecXMaster ni con DP Technology, y los resultados pueden diferir de los publicados.
- No es un predictor puro de texto: los buenos resultados en hit@3 a hit@10 dependen del pool de candidatos de Phase 4.5 y de los microservicios externos. Sin esas herramientas el rendimiento no está garantizado.
- La política converge a cuatro turnos fijos (`generate -> search -> rerank -> answer`) con menos del 0,7 % de uso de `repair`, lo que puede limitar la recuperación de casos complejos que requieran reparaciones iterativas.
- La diferencia de hit@3 frente al paper v6 en el conjunto Joint completo es de solo +0,31 puntos (unas 245 moléculas), dentro de un margen estrecho y sensible a variaciones de infraestructura.
- Riesgo de alucinación estructural: el modelo puede emitir SMILES plausibles pero incorrectos; el propio autor advierte que las predicciones deben ser verificadas independientemente por un químico antes de cualquier uso experimental.
- Error no trivial en espectros individuales: hit@1 del 0,6252 en 13C y del 0,5636 en 1H (subconjunto de 5.000 muestras), por lo que el uso monocanal es significativamente menos fiable que el conjunto combinado.
- Idioma: solo inglés; las instrucciones o datos de entrada en castellano no están soportados de forma declarada.
- Longitud de contexto: no disponible en la model card, lo que dificulta planificar entradas con espectros extensos o catálogos muy largos; conviene validar experimentalmente el límite efectivo antes de producción.
- Licencia Apache-2.0 permite uso comercial, pero los microservicios de búsqueda y rerank (SimNMR-PubChem, NMRNet) pueden tener términos propios que deben revisarse por separado.
- Modelo con muy baja adopción en el Hub en el momento de la ficha (0 descargas, 0 likes) y publicado el mismo día, por lo que no existe validación independiente de terceros.
- Los números de benchmark provienen únicamente del autor; no hay replicaciones externas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChengGuo71/SpecXMaster-8B-RL
- Paper de referencia SpecXMaster (arXiv:2603.23101 v6): https://arxiv.org/abs/2603.23101
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorios, demos o blogs adicionales: no disponibles en la información proporcionada.
