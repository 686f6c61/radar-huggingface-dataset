# HeewoongNoh/Llama-3.1-8B-MSP-LLM-adapters

## Resumen

Llama-3.1-8B-MSP-LLM-adapters es un conjunto de dos adaptadores LoRA publicados por HeewoongNoh sobre el modelo base meta-llama/Meta-Llama-3.1-8B-Instruct. Forman parte de MSP-LLM, un framework estructurado presentado en el articulo de NeurIPS 2026 "MSP-LLM: A Structured Large Language Model Framework for Inorganic Material Synthesis Planning". El modelo resuelve un problema muy concreto: dado un compuesto inorganico objetivo, predecir un conjunto de precursores (PP) y, a continuacion, una secuencia de operaciones de sintesis (SOP), encadenados mediante una decision de clase de material.

Los adaptadores no modifican los pesos del modelo base: son ficheros PEFT de rango bajo (r = 16, alpha = 32, dropout 0,1) aplicados sobre las proyecciones q_proj, k_proj, v_proj y o_proj del transformer de 8B parametros. El repositorio pesa aproximadamente 0,1 GB y no incluye pesos del modelo base, que debe descargarse por separado aceptando los terminos de la licencia Llama 3.1.

La relevancia es acotada pero clara para el nicho de materiales: demuestra que un LLM generalista de 8B, con ajuste fino ligero, puede estructurar el razonamiento de planificacion de sintesis inorganica con precision top-1 del 72,85 % en prediccion de precursores sobre un split target-disjoint. Es un recurso de investigacion, no un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptadores LoRA sobre q_proj, k_proj, v_proj y o_proj |
| Parametros totales | 8 mil millones (modelo base); adaptadores LoRA con r = 16, alpha = 32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.1 8B Instruct; no especificada en la model card) |
| Tipos de cuantizacion | no disponible en la model card; al ser adaptadores PEFT, la cuantizacion se aplica al modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Llama 3.1 con 8 mil millones de parametros y atencion por grupos (GQA), entrenado originalmente por Meta con RLHF y DPO. Sobre el se aplican dos adaptadores LoRA independientes: uno para prediccion de precursores (pp/) y otro para prediccion de secuencias de operaciones de sintesis (sop/). Los adaptadores se entrenaron sobre el split 2 (target-disjoint), semilla 42, de modo que los compuestos objetivo de test nunca aparecen en entrenamiento.

El adaptador SOP publicado se entreno sin contexto de sintesis (la configuracion "No / No" de la Tabla 8, Apendice E.1 del paper), que es la que usa la demo publica porque esta solo recibe una formula como entrada. Los resultados principales del paper para SOP emplean contexto extraido de los titulos de los articulos fuente y provienen de otro adaptador no incluido en este repositorio. Los datos de entrenamiento son recetas de sintesis extraidas automaticamente de la literatura de materiales; no se detalla en la model card el numero de tokens ni la composicion exacta del corpus. El pipeline MSP encadena la salida PP top-1 directamente en SOP, sin fallback a otros rangos.

## Capacidades

- Prediccion de conjuntos de precursores (PP) para una composicion inorganica objetivo, con busqueda por haz de 10 candidatos.
- Prediccion de secuencias de operaciones de sintesis (SOP) dado un conjunto de precursores.
- Razonamiento estructurado en cadena: decision de clase de material que enlaza PP y SOP.
- Generacion de texto en ingles heredada del modelo base Llama 3.1 8B Instruct.
- No se documenta soporte de tool calling, function calling ni modo thinking especifico en la model card.
- No se documenta capacidad multimodal (vision, audio) ni multilingue mas alla del ingles.

## Casos de uso

- Planificacion de sintesis inorganica en laboratorio: dado un compuesto objetivo, el adaptador PP propone conjuntos de precursores candidatos (top-1 con 72,85 % de exactitud) que el investigador puede contrastar con su experiencia antes de disenar el experimento.
- Generacion de hipotesis de rutas de sintesis: el adaptador SOP produce secuencias de operaciones (molienda, calcinacion, etc.) que sirven como punto de partida para protocolos experimentales, siempre sujetos a revision experta.
- Curacion y enriquecimiento de bases de datos de sintesis: el pipeline puede generar candidatos PP/SOP para compuestos sin receta documentada y priorizar cuales validar experimentalmente.
- Investigacion en NLP cientifico: permite reproducir y extender los resultados del paper MSP-LLM sobre el split target-disjoint, comparando configuraciones con y sin contexto de sintesis.
- Filtrado previo en cribado de materiales: integrado en un pipeline de descubrimiento, reduce el espacio de precursores plausibles antes de simulaciones termodinamicas costosas.
- Demo interactiva y docencia: el starter de la pagina del proyecto sirve una interfaz local (http://127.0.0.1:8000) para explorar predicciones en vivo con una GPU de 8 GB.

## Benchmarks y rendimiento

Split 2 (target-disjoint), 1072 registros de test, busqueda por haz con 10 candidatos. Exactitud exact-match en porcentaje.

| Tarea | Top-1 | Top-3 | Top-5 | Top-10 | Fuente |
|---|---|---|---|---|---|
| PP (precursores) | 72,85 | 88,99 | 93,56 | 96,36 | Tabla 1 |
| MSP (PP top-1 → SOP) | 5,97 | 11,29 | 14,65 | 20,06 | Tabla 8, sin contexto |

| Tarea | Top-10 | NED | LCS | F1 | Fuente |
|---|---|---|---|---|---|
| SOP (con precursores ground-truth) | 29,38 | 0,728 | 0,816 | 0,844 | Tabla 8, sin contexto |

Como referencia, la configuracion principal del paper con contexto de sintesis alcanza SOP Top-10 de 31,44 y MSP Top-10 de 23,23 con Llama-3.1-8B. No se han publicado en la informacion disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) para estos adaptadores.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB libres en GPU NVIDIA para el pipeline completo en la configuracion de la demo (modelo base en precision reducida mas adaptadores).
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB; para mayor throughput, A100 o H100 con el modelo base en bf16 (unos 16 GB de VRAM).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: el starter oficial usa Python con la libreria transformers y PEFT; no se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia: un plan completo tarda aproximadamente un minuto, porque cada peticion recarga el modelo para cada etapa del pipeline. Requiere Linux.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables directos (adaptadores LoRA para planificacion de sintesis inorganica) con datos de rendimiento verificables. Como referencia del modelo base y su familia:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.1-8B-MSP-LLM-adapters | 8B + LoRA | 128k (base) | Llama 3.1 Community | Hugging Face (este repo) |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8B | 128k | Llama 3.1 Community | Hugging Face |
| Modelos especializados en sintesis de materiales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las salidas son predicciones del modelo, no protocolos experimentales validados; requieren revision por expertos en materiales.
- Entrenado sobre recetas extraidas automaticamente de la literatura, por lo que la cobertura queda limitada a ese corpus.
- Las formulas se usan tal cual se escriben: no se normalizan el orden de elementos, los parentesis ni la estequiometria.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El adaptador SOP publicado no usa contexto de sintesis, lo que reduce su rendimiento frente a la configuracion principal del paper (Top-10 29,38 frente a 31,44).
- El pipeline MSP encadena unicamente el PP top-1 en SOP, sin fallback a otros rangos, lo que propaga errores de la primera etapa.
- Riesgo de alucinacion inherente al modelo base: puede generar secuencias de operaciones plausibles pero quimicamente invalidas.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones (incluida la clausula de 700 millones de usuarios mensuales y la politica de uso aceptable); es obligatorio incluir el aviso de "Built with Llama".
- El modelo base debe descargarse por separado aceptando los terminos de Meta; el repositorio solo contiene adaptadores de 0,1 GB.
- Requiere Linux y GPU NVIDIA; la recarga del modelo por etapa anade latencia de aproximadamente un minuto por plan.

## Enlaces

- Hugging Face: https://huggingface.co/HeewoongNoh/Llama-3.1-8B-MSP-LLM-adapters
- Paper (arXiv): https://arxiv.org/abs/2602.07543
- Codigo: https://github.com/HeewoongNoh/MSP-LLM
- Pagina del proyecto y demo: https://heewoongnoh.github.io/MSP-LLM/
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
