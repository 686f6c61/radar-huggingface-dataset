# lyt12/UniMS

## Resumen

UniMS (Unified Bidirectional Modeling of Molecules and Mass Spectra) es un modelo multimodal de aprendizaje automático científico desarrollado por el usuario lyt12, orientado al modelado bidireccional entre moléculas y espectros de masas en tándem (MS/MS). El modelo unifica en un único checkpoint cuatro tareas de MassSpecGym: recuperación de espectros (mass retrieval), recuperación de fórmula molecular, simulación forward de espectros de masa exacta y elucidación estructural *de novo* sin base de datos. Con 850.397.826 parámetros activos únicos, combina un encoder de espectros Transformer, un tronco Graphormer para grafos moleculares, un simulador Fragment-DAG y un decodificador autorregresivo de SMILES.

La relevancia de UniMS radica en que resuelve las cuatro tareas con un solo checkpoint bloqueado y sin predictores externos aprendidos en inferencia, lo que simplifica despliegues en metabolómica y química analítica. Emplea un tokenizador BPE de 2.048 tokens sobre SMILES canónicos y adaptadores LoRA específicos (SpecFP LoRA de rango 64 y Sim LoRA de rango 32) para modular el comportamiento según la tarea. El repositorio ocupa 3,4 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Transformer encoder de espectros (12L × 1024d, 16 cabezas, Pre-RMSNorm SwiGLU), Graphormer molecular (16L × 1024d, 16 cabezas, sesgo SPD + orden de enlace), DAG Transformer simulador (6L × 512d, 8 cabezas, ≤3 cortes, ≤384 fragmentos) y decodificador AR SMILES (16L × 1024d, RoPE + cross-attention a picos) |
| Parametros totales | 850.397.826 parámetros activos únicos |
| Parametros activos | No aplica (no es MoE); incluye adaptadores LoRA: SpecFP LoRA (rango 64, α=128, 12.632.064 params) y Sim LoRA (rango 32, α=64, 8.421.376 params) |
| Longitud de contexto | No disponible (tokenizador SMILES BPE de 2.048 tokens; sin contexto textual especificado) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precisión nativa; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No aplica / no disponible (modelo científico sobre SMILES y espectros, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, `UniMS3_Final_Locked.pt`, 3,2 GB) + tokenizador JSON (`smiles_bpe_2048.json`) |

## Arquitectura y entrenamiento

UniMS integra cuatro módulos principales en un único grafo computacional. El Spectrum Encoder (190,46 M params, 22,40 %) procesa picos MS/MS con un Transformer de 12 capas y dimensión 1024 con sesgo en |Δm/z| y una compuerta de subfórmula. El Molecular Graph Trunk (202,62 M params, 23,83 %) es un Graphormer de 16 capas con sesgos de distancia de camino más corto (SPD) y orden de enlace, más un adaptador LoRA Sim para fragmentación sensible a condiciones de adquisición. El Exact-Mass Fragment-DAG Simulator Head (33,15 M params, 3,90 %) es un DAG Transformer de 6 capas y dimensión 512 que modela fragmentación con hasta 3 cortes y hasta 384 fragmentos, con δ_H en [-6, +6]. El Causal AR SMILES Decoder (402,10 M params, 47,28 %) es un Transformer de 16 capas con RoPE, cross-attention a picos vivos y vocabulario BPE de 2.048 tokens. Se añaden cabezas específicas: Peak↔Atom MaxSim Retrieval Head (526.337 params, proyecciones L2-normalizadas de 256 dimensiones) y un UnifiedIsomerRanker embebido (483.842 params, Set-Transformer de 2 capas y 128 dimensiones, equivariante a permutaciones, con 92 características).

El entrenamiento se realizó sobre el dataset MassSpecGym (versión 1.5 según los metadatos de benchmark del manifiesto). La model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Las innovaciones técnicas destacables incluyen la fusión triple SpecFP (Peak↔Atom MaxSim + simulación forward online + SpecFP de 3 vías) para mass retrieval, el modo Mode-B de los adaptadores LoRA para conmutar entre tareas, y la capacidad de elucidación estructural *de novo* sin predictores externos aprendidos en inferencia. La simulación forward cubre los aductos [M+H]+ y [M+Na]+ y energías de colisión anotadas y no anotadas.

## Capacidades

- Mass retrieval (recuperación de espectros): fusión triple Peak↔Atom MaxSim, simulación forward online y SpecFP; Hit@1 de 57,44 % en el conjunto de test completo.
- Formula retrieval (discriminación de isómeros bajo fórmula elemental fija): Hit@1 de 43,94 % en test completo.
- Simulación forward de espectro de masa exacta: cabeza Fragment-DAG de una etapa con Sim LoRA, cobertura de aductos [M+H]+ y [M+Na]+ y estados de energía de colisión anotados/no anotados.
- Elucidación estructural *de novo* sin base de datos: variantes con fórmula conocida y con fórmula desconocida, sin predictores externos aprendidos.
- Generación autorregresiva de SMILES canónicos mediante decodificador causal con cross-attention a picos.
- Ranking de isómeros mediante UnifiedIsomerRanker embebido (Set-Transformer equivariante a permutaciones).
- Procesamiento multimodal de grafos moleculares (Graphormer) y espectros (Transformer de picos).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM de propósito general; no dispone de modo thinking, visión ni audio.

## Casos de uso

- Identificación de metabolitos en pipelines de metabolómica: el modelo puede recuperar el espectro de referencia más probable (Hit@1 de 57,44 %) y la fórmula molecular (Hit@1 de 43,94 %) a partir de un espectro MS/MS experimental, integrándose en flujos de anotación de muestras biológicas.
- Elucidación estructural *de novo* en química analítica: dado un espectro MS/MS sin coincidencia en bases de datos, el decodificador SMILES genera estructuras candidatas (Top-1 de 11,89 % con fórmula conocida y 7,47 % con fórmula desconocida), útil cuando no existe biblioteca de referencia.
- Simulación forward para validación de candidatos: el Fragment-DAG head predice el espectro esperado de una molécula propuesta (coseno de 0,5669 en `simulation_challenge`), permitiendo contrastar hipótesis estructurales con espectros experimentales.
- Discriminación de isómeros: el UnifiedIsomerRanker y la tarea de formula retrieval permiten distinguir isómeros bajo una misma fórmula elemental, escenario habitual en metabolómica donde la fórmula no basta para identificar el compuesto.
- Enriquecimiento de bases de datos de espectros: el modelo puede generar espectros simulados para moléculas sin espectro experimental, ampliando bibliotecas de referencia para búsquedas posteriores.
- Control de calidad en adquisición MS/MS: la cobertura de aductos [M+H]+ y [M+Na]+ y de energías de colisión anotadas/no anotadas permite modelar la variabilidad instrumental y detectar espectros anómalos.
- Investigación en aprendizaje automático científico: el checkpoint bloqueado y los adaptadores LoRA documentados sirven como base para experimentos de transferencia en tareas relacionadas de química computacional.

## Benchmarks y rendimiento

Resultados en MassSpecGym v1.5 (conjunto de test de 17.556 espectros), evaluados con el checkpoint único y sin predictores externos aprendidos:

| Tarea | Metrica | Valor |
|---|---|---|
| Known-Formula De Novo | Top-1 / Top-10 | 11,89 % / 20,35 % |
| Known-Formula De Novo | MCES@1 / MCES@10 | 11,79 / 9,75 |
| Known-Formula De Novo | Tanimoto@1 / Tanimoto@10 | 0,40 / 0,50 |
| Unknown-Formula De Novo | Top-1 / Top-10 | 7,47 % / 12,90 % |
| Unknown-Formula De Novo | MCES@1 / MCES@10 | 17,47 / 13,88 |
| Unknown-Formula De Novo | Tanimoto@1 / Tanimoto@10 | 0,31 / 0,40 |
| Mass Retrieval (test completo) | Hit@1 / Hit@5 / Hit@20 | 57,44 % / 77,38 % / 87,65 % |
| Mass Retrieval (`simulation_challenge`) | Hit@1 / Hit@5 / Hit@20 | 73,68 % / 91,84 % / 97,03 % |
| Formula Retrieval (test completo) | Hit@1 / Hit@5 / Hit@20 | 43,94 % / 69,43 % / 83,79 % |
| Formula Retrieval (`simulation_challenge`) | Hit@1 / Hit@5 / Hit@20 | 51,94 % / 82,88 % / 94,42 % |
| Forward Simulation (`simulation_challenge`) | Cosine / Cosine sin precursor | 0,5669 / 0,5408 |
| Forward Simulation (`simulation_challenge`) | Jensen-Shannon Similarity | 0,5447 |
| Forward Simulation (`simulation_challenge`) | Predicciones vacías | 0,0 % |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 3,2 GB en precisión nativa (probablemente fp32); en fp16/bf16 se estima en torno a 1,7-2 GB de pesos, más overhead de activaciones y buffers para grafos y espectros.
- GPU recomendadas: no se especifican en la model card; por tamaño, cabría en GPUs de consumo como RTX 3090/4090 (24 GB) con margen amplio, y en GPUs de datacenter como A100, H100 o L40S.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con ≥8 GB de VRAM en fp16, aunque la model card no lo confirma.
- Opciones de despliegue: el repositorio usa PyTorch puro con `torch.load` y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo científico).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. UniMS se posiciona como un modelo unificado para las cuatro tareas de MassSpecGym, pero no se dispone de datos de rendimiento de alternativas (como modelos específicos de simulación de espectros o de elucidación estructural) para establecer una comparativa cuantitativa. Por tanto, la comparativa se marca como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre MassSpecGym, el rendimiento puede degradarse fuera de la distribución de ese dataset (otros instrumentos, condiciones de ionización o clases químicas).
- Riesgo de alucinación: el decodificador SMILES puede generar estructuras químicamente inválidas o incorrectas; los Top-1 de elucidación *de novo* (11,89 % y 7,47 %) indican que la mayoría de las predicciones no coinciden con la estructura real, por lo que se requiere validación experta.
- Limitaciones de contexto o idioma: no aplica idioma natural; el tokenizador BPE de 2.048 tokens sobre SMILES impone un límite implícito a la longitud de las moléculas representables.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Caveats para producción: el checkpoint se carga con `weights_only=False`, lo que implica riesgos de seguridad al cargar pesos de terceros; el modelo no incluye predictores externos aprendidos, pero depende del pipeline de preprocesado de espectros del repositorio de código; no se documentan cuantizaciones ni formatos de despliegue optimizados, lo que puede limitar el throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lyt12/UniMS
- Paper: https://huggingface.co/papers/2612.23572
- Repositorio de código: https://github.com/Lee612-1/UniMS
- Dataset MassSpecGym: https://huggingface.co/datasets/roman-bushuiev/MassSpecGym
