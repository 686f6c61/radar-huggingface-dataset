# daruokta/prism-t5gemma2-4b-omni-id-med-adapter

## Resumen

Prism-T5Gemma2-4B · Omni ID-Med Adapter es un adaptador DoRA de dos ramas publicado por el usuario daruokta sobre el backbone `daruokta/prism-t5gemma2-4b`, un modelo encoder-decoder basado en la familia T5Gemma2 de Google. El adaptador convierte un backbone estrictamente no autorregresivo en un generador autorregresivo de "System-Two" orientado a razonamiento general bilingue (indonesio e ingles) y a razonamiento clinico, mediante destilacion multi-profesor desde `google/gemma-3-4b-it`, `aisingapore/Gemma-SEA-LION-v4-4B-VL` y `google/medgemma-1.5-4b-it`.

El modelo resuelve el problema de fusionar capacidades de tres profesores distintos sobre una arquitectura con geometria incompatible (normas radiales UL2, atencion fusionada self/cross, proyector de vision rotado), para lo cual introduce mecanismos como DoRALinear con reescalado de magnitud de filas, un MoE gated de dos ramas (general/ID y clinica), SplitKV lineal para atencion cruzada y un puente Procrustes ortogonal de 255.800 filas para embeddings. El resultado es un adaptador intercambiable en caliente que no degrada el comportamiento del modelo base.

Es relevante por su enfoque de destilacion con cero datos externos (zero-data distillation), su soporte de pipeline System-One/System-Two sobre estados comprimidos MEP sin re-codificacion, y su orientacion a consulta clinica en bahasa indonesia, un idioma con escasa cobertura en modelos medicos abiertos. El repositorio ocupa 1,5 GB y se distribuye bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder T5Gemma2 con adaptador DoRA de dos ramas (GatedMoLEDoRALinear) y SplitKV lineal |
| Parametros totales | No disponible (adaptador; el backbone base es de 4B) |
| Parametros activos | No disponible (MoE de adaptador con router por capa; r=160 por rama) |
| Longitud de contexto | 131.072 tokens en el encoder bidireccional (segun model card) |
| Tipos de cuantizacion | BF16 (1,14 GB) y NF4 (359 MB) |
| Idiomas soportados | Indonesio (id) e ingles (en); filtrado estricto a escritura latina |
| Licencia | Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se monta sobre un backbone T5Gemma2 encoder-decoder de 4B. La innovacion principal es el modulo `PrismOmniAdapter`, que sustituye la fusion lineal de task vectors por un DoRA de dos ramas con router oculto compartido por capa: una rama general/ID (r=160) y otra clinica (r=160). La atencion usa `SplitKVDoRALinear` con r_self=192 y r_cross=96 para adaptar de forma puramente lineal la atencion cruzada, manteniendo la propiedad algebraica INTRA Reverse-QWK. Se anade un puente Procrustes ortogonal de 255.800 filas para alinear embeddings y un proyector de vision dual exacto (buffer `mm_proj_med15_weight`, conmutables via `vision_mode="med15"`).

El entrenamiento es 100% zero-data: 1.000 muestras multi-turno autosintetizadas desde los profesores, repartidas en cuatro pools (ID_GEN 300, EN_GEN 150, EN_MED 250, ID_MED 300), con 600 en indonesio y 400 en ingles. Incluye 619 dialogos de dos turnos, 313 casos de RAG/EHR con `CorpusCache` sobre estados MEP (r en {1,2,4,8}) y 392 muestras adicionales. La destilacion usa fusión contrastiva en espacio de logits (`z_Med1.5 + 0.55 * (z_SEA - z_G3-IT)` para ID_MED) y un rollout on-policy en el paso 85 con 64 trayectorias.

## Capacidades

- Generacion de texto autorregresiva multi-turno en indonesio e ingles.
- Razonamiento general y STEM (destilado de Gemma-3-4B-IT para preservar MMLU-Pro).
- Razonamiento clinico, diagnostico diferencial, analisis de EHR longitudinal y extraccion lab-to-JSON.
- Modo de pensamiento silencioso mediante etiquetas think (IDs 100 y 101 sin enmascarar).
- Consulta clinica cross-lingual en bahasa indonesia con registro natural.
- RAG exacto sobre `CorpusCache` con reranking comprimido Lychee/KaLM (MEP r=16->2) y juicios calibrados Bongard (noul/choice/score).
- Pipeline System-One a System-Two sin re-codificacion sobre estados MEP comprimidos (r=2/4/8).
- Proyector de vision dual para entrada multimodal (MedGemma-1.5 y Gemma-3-IT).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, via pipeline System-One/System-Two.

## Casos de uso

- Consulta clinica en bahasa indonesia: el adaptador genera respuestas multi-turno con registro natural y precision clinica combinando MedGemma-1.5 y SEA-LION-v4, adecuado para asistentes medicos en Indonesia.
- Extraccion estructurada de laboratorio a JSON: convierte informes analiticos y EHR en JSON valido usando el modo de pensamiento clinico, integrable en pipelines de historia clinica electronica.
- Analisis longitudinal de EHR: procesa registros largos de IGD/ICU mediante el encoder de 131K tokens y el `CorpusCache`, permitiendo consultas sobre historiales extensos sin re-codificar.
- RAG clinico con reranking comprimido: indexa informes de radiologia o documentos tecnicos una vez y ejecuta juicios System-One calibrados antes de generar la respuesta con el adaptador activo.
- Asistente bilingue ID/EN para soporte tecnico: mantiene fluidez en ambos idiomas con razonamiento general destilado de Gemma-3-4B-IT, util para equipos con personal mixto.
- Despliegue en GPU de portatil: la variante NF4 de 359 MB permite ejecutar el adaptador sobre el backbone en GPUs consumer de 6 GB, habilitando prototipado local de asistentes clinicos.
- Evaluacion de imagenes medicas: el proyector de vision dual permite alternar entre el proyector de MedGemma-1.5 y el de Gemma-3-IT para tareas de radiologia y patologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cualitativamente una caida del 9,8% en MMLU-Pro de MedGemma-1.5 que el pool EN_GEN busca contrarrestar, pero no aporta cifras finales del adaptador.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el adaptador en BF16 ocupa 1,14 GB y en NF4 359 MB, a lo que se suma el backbone de 4B.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: la variante NF4 (359 MB) se anuncia para GPUs de portatil de 6 GB, presumiblemente junto al backbone cuantizado.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Prism-T5Gemma2-4B Omni ID-Med Adapter | Adaptador sobre backbone 4B | 131K (encoder) | Gemma | Encoder-decoder + DoRA dual, ID/EN clinico |
| google/medgemma-1.5-4b-it | 4B | No disponible | Gemma | Medico multimodal, ingles |
| google/gemma-3-4b-it | 4B | No disponible | Gemma | Razonamiento general multimodal |
| aisingapore/Gemma-SEA-LION-v4-4B-VL | 4B | No disponible | Gemma | Multilingue del sudeste asiatico |

La comparativa de rendimiento cuantitativo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre indonesio e ingles con escritura latina; excluye explicitamente otras escrituras del sudeste asiatico.
- Riesgo de alucinacion clinica: es un adaptador destilado, no un dispositivo medico validado; no debe usarse para decision clinica sin supervision profesional.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion a Google; revisar los terminos antes de produccion.
- El entrenamiento es zero-data con 1.000 muestras autosintetizadas, lo que limita la diversidad y puede producir sobreajuste a los sesgos de los profesores.
- El pipeline System-One/System-Two depende de componentes propios (`CorpusCache`, Lychee/KaLM, Bongard) cuya disponibilidad y documentacion no se detallan.
- El adaptador requiere el backbone `daruokta/prism-t5gemma2-4b`, de baja difusion (0 descargas, 0 likes), lo que reduce la validacion comunitaria.
- No hay benchmarks publicados que confirmen las garantias de "zero drift" declaradas por el autor.
- El soporte de tool calling y de agentes no esta documentado de forma explicita.

## Enlaces

- Hugging Face: https://huggingface.co/daruokta/prism-t5gemma2-4b-omni-id-med-adapter
- Modelo base: https://huggingface.co/daruokta/prism-t5gemma2-4b
- Profesor general: https://huggingface.co/google/gemma-3-4b-it
- Profesor SEA: https://huggingface.co/aisingapore/Gemma-SEA-LION-v4-4B-VL
- Profesor medico: https://huggingface.co/google/medgemma-1.5-4b-it
- Paper referenciado (arXiv 2507.05201): https://arxiv.org/abs/2507.05201
- Paper referenciado (arXiv 2604.05081): https://arxiv.org/abs/2604.05081
- Paper referenciado (arXiv 2609.14193): https://arxiv.org/abs/2609.14193
- Paper DoRA (arXiv 2402.09353): https://arxiv.org/abs/2402.09353
