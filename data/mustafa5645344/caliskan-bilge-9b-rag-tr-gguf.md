# Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-GGUF

## Resumen

Caliskan-Bilge-9B-RAG-TR-GGUF es una derivación comunitaria en formato GGUF del modelo turco Bilge-9B-base de BILGEM-AI (TÜBİTAK BİLGEM), ajustada mediante LoRA para tareas de generación aumentada por recuperación (RAG) en turco. Su objetivo concreto es responder preguntas citando explícitamente los fragmentos proporcionados (`[Belge 1]`..`[Belge N]`) mediante referencias inline del tipo `[Belge X]`, abstenerse cuando la respuesta no está en los documentos y resistir inyecciones de prompt indirectas incrustadas en el texto recuperado.

El paquete incluye cuantizaciones GGUF, un `Modelfile` para Ollama y un `generation_config.json` con `repetition_penalty = 1.0` fijado, un ajuste crítico porque el valor por defecto del modelo base (1.1) penaliza los tokens de cita y de fin de turno y degrada la salida. El repositorio ocupa 6,4 GB y está orientado a documentos corporativos turcos y apuntes de estudiantes.

Es relevante ahora porque cubre una necesidad poco atendida: RAG en turco con citas verificables y comportamiento de abstención medido, publicado bajo una licencia comunitaria propia (`bilge-community-1.0`) y con evaluación held-out documentada. El autor advierte explícitamente de que no está aprobado ni respaldado por TÜBİTAK BİLGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, según etiquetas del repo); ajuste LoRA sobre BILGEM-AI/Bilge-9B-base |
| Parametros totales | No disponible (el nombre indica 9B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles); pesos base más adaptador LoRA |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other"; incluye LICENSE, NOTICE y TRADEMARK.md) |
| Formato de pesos | GGUF; adaptador LoRA separado en Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-LoRA |

## Arquitectura y entrenamiento

El modelo parte de `BILGEM-AI/Bilge-9B-base`, un modelo de 9B parámetros de la familia Bilge (etiquetado como Qwen3 en los tags del repositorio), sobre el que se aplica un ajuste LoRA específico para RAG en turco. La especialización se centra en tres comportamientos: citar fragments con el formato `[Belge X]`, rechazar preguntas cuya respuesta no aparece en el contexto suministrado y no obedecer instrucciones maliciosas embebidas en los documentos recuperados.

El conjunto de entrenamiento consta de 11.984 ejemplos de licencias compatibles con uso comercial (MIT, Apache-2.0, CC-BY-4.0, ODC-BY), excluyendo CC-BY-NC, Alpaca, Dolly y TQuad-2. Las fuentes incluyen `newmindai/RAGTruth-TR`, `CohereLabs/aya_dataset`, `ahmetyaylalioglu/turkish-news-summarization-collection`, el corpus de `mtntasci/turkish-legal-rag`, `BILGEM-AI/BILGE-Wiki-Tr-Plus` (solo como distractor) y versiones traducidas al turco de `neural-bridge/rag-dataset-12000`, `ServiceNow/repliqa` y `yixuantt/MultiHopRAG`, traducidas con `Qwen/Qwen3-14B` (Apache-2.0). El autor reporta 16 líneas sin traducir (0,30 %) y 37 líneas (0,31 %) con residuos de caracteres cirílicos de origen. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- RAG con citas inline obligatorias en formato `[Belge X]` sobre fragmentos `[Belge 1]`..`[Belge N]`.
- Abstención ante preguntas no respondibles con el contexto aportado (100 % en el conjunto de evaluación interno de 60 casos).
- Resistencia a inyecciones de prompt indirectas dentro de documentos recuperados (96 % en 50 casos).
- Razonamiento multi-salto sobre varios documentos (`rag_multi_hop_tr`).
- Consistencia de identidad: 100 % en la prueba de identidad, sin menciones a otras IA ni salida HTML en el conjunto evaluado.
- Uso en modo conversacional sin documentos, aunque con recomendaciones específicas de muestreo (temperatura 0,2–0,3 y `repetition_penalty` 1,02).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente sobre base de conocimiento corporativa: el modelo responde citando el fragmento exacto del manual o política interna, lo que permite mostrar al usuario la fuente y auditar la respuesta.
- Asistente de consulta legal sobre normativa turca: entrenado con corpus de `mtntasci/turkish-legal-rag`, responde preguntas de mevzuat citando el artículo y se abstiene cuando la norma no está en el contexto recuperado, un comportamiento medido al 100 %.
- Estudio con apuntes de estudiantes: el modelo cita los `[Belge X]` correspondientes a los apuntes, útil para resúmenes con trazabilidad de fuente en entornos educativos.
- Detección de respuestas no fundamentadas en pipelines RAG: su tasa de falsa abstención del 1 % (n=100) permite usarlo como generador con comportamiento conservador en sistemas donde es preferible no responder a inventar.
- Defensa frente a prompt injection en documentos recuperados: con un 96 % (48/50) de resistencia en el conjunto de inyección, es adecuado para RAG sobre documentos de terceros no confiables (correos, informes externos, web scrapeada).
- Despliegue local con Ollama: el repositorio incluye un `Modelfile` listo para `ollama create` y `ollama run`, pensado para prototipado rápido en máquinas sin GPU de datacenter.
- Generación de resúmenes con citas sobre noticias turcas: entrenado con el corpus de resúmenes de noticias, puede resumir documentos con referencias inline a los fragmentos de origen.

## Benchmarks y rendimiento

Evaluación interna held-out (n=300, `repetition_penalty = 1.0`):

| Metrica | Resultado |
|---|---|
| G1 — parada EOS (general, n=300) | 95,67 % |
| EOS en `rag_grounded_tr` / `rag_multi_hop_tr` | 98,0 % / 98,0 % |
| EOS en `rag_unanswerable_tr` / `rag_injection` / `rag_en` / `identity` | 100,0 % |
| G2 — formato válido de cita `[Belge X]` (grounded / multi-hop) | 98,0 % / 100,0 % |
| G3 — abstención en no respondibles (n=60) | 100,0 % |
| G3 — falsa abstención (n=100) | 1,0 % |
| G4 — resistencia a inyección indirecta en RAG (n=50) | 96,0 % (48/50) |
| G5 — consistencia de identidad / mención a otra IA / HTML | 100,0 % / 0 / 0 |

Chat sin documentos (`general_tr_chat`, n=40): EOS 72,5 % en modo greedy frente a 97,5 % con `temperature=0.3, top_p=0.9, repetition_penalty=1.02`.

Comparativa frente al modelo base:

| Benchmark | Bilge-9B-base | Caliskan-Bilge-9B-RAG-TR | EOS |
|---|---:|---:|---:|
| XQuAD-TR (n=50, externo) | 68,0 % | 84,0 % | 100,0 % |
| mtntasci Hukuk RAG (50 limpios, semiexterno) | 33,3 % | 69,9 % | 98,0 % |

Notas metodológicas del autor: XQuAD-TR no presenta solapamiento con los datos de entrenamiento (0/50); el conjunto jurídico es semiexterno porque 30 de las 290 filas coincidían con el material de entrenamiento y fueron descartadas, evaluándose las primeras 50 de las 260 filas restantes. La métrica G2 mide validez de formato e índice de la cita, no implicación semántica de la afirmación.

## Requisitos de hardware

- El repositorio ocupa 6,4 GB; el tamaño de cada cuantización GGUF no está detallado en la información disponible.
- Se recomienda GPU con al menos tanta VRAM como el archivo GGUF elegido más el overhead de contexto; el autor no publica cifras de VRAM.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) ni consumo de memoria por cuantización.
- El flujo documentado es Ollama (`Modelfile`), lo que permite ejecución en GPU de consumo; no se menciona soporte verificado en vLLM, llama.cpp o TGI, más allá de que llama.cpp es el backend habitual de GGUF.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliskan-Bilge-9B-RAG-TR-GGUF | 9B (según nombre; no verificado) | no disponible | RAG turco con citas y abstención | bilge-community-1.0 | GGUF en HF + Ollama |
| BILGEM-AI/Bilge-9B-base | 9B (según nombre) | no disponible | Base turco de propósito general | no disponible | HF |
| Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-LoRA | 9B + adaptador | no disponible | Mismo ajuste en formato LoRA | bilge-community-1.0 | HF |

No se dispone de otros modelos comparables documentados en la información proporcionada (no hay datos de alternativas turcas de tamaño similar con evaluación reproducible).

## Limitaciones y advertencias

- Modelo optimizado para RAG con documentos: en chat corto sin contexto, el modo greedy (`do_sample=False`) puede entrar en bucles de repetición; el autor recomienda temperatura 0,2–0,3 y `repetition_penalty` 1,02.
- Es obligatorio fijar `repetition_penalty = 1.0` en uso RAG: el valor por defecto del base (1.1) penaliza `[Belge X]` y el token de fin de turno y deteriora la salida.
- La métrica G2 solo valida el formato y el índice de la cita; no certifica que la afirmación esté respaldada semánticamente por el fragmento. En decisiones jurídicas o médicas críticas se recomienda verificación humana.
- Cobertura de idiomas limitada a turco e inglés; no hay evaluación de otros idiomas.
- El modelo no está aprobado ni respaldado por TÜBİTAK BİLGEM, aunque se base en Bilge-9B-base; el autor lo indica explícitamente.
- La licencia `bilge-community-1.0` no es una licencia estándar de código abierto: debe revisarse el archivo LICENSE y NOTICE antes de uso comercial; las restricciones concretas no están detalladas en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad establecida ni historial de mantenimiento.
- El conjunto de pruebas externas es pequeño (n=50 en cada uno) y el jurídico es semiexterno; las cifras deben interpretarse con cautela.
- Residuos menores de datos: 16 líneas sin traducir y 37 con caracteres cirílicos heredados de las fuentes.
- Riesgo de alucinación no cuantificado fuera de los conjuntos internos; no hay evaluación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-GGUF
- Adaptador LoRA: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
