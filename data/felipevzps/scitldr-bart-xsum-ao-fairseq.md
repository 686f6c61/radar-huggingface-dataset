# felipevzps/scitldr-bart-xsum-ao-fairseq

## Resumen

`scitldr-bart-xsum-ao-fairseq` es una redistribución no oficial del modelo SciTLDR BART-XSum en su variante abstract-only (AO), desarrollado originalmente por Isabel Cachola, Kyle Lo, Arman Cohan y Daniel S. Weld en el Allen Institute for AI (AI2). El modelo resuelve una tarea muy concreta: generar un resumen extremo (TL;DR) en inglés a partir del abstract de un artículo científico. Se apoya en BART-large-XSum de Facebook AI como punto de partida y fue ajustado sobre el corpus SciTLDR.

La contribución de esta release comunitaria (autor `felipevzps`) no es de entrenamiento, sino de empaquetado: se ha eliminado el estado del optimizador y los metadatos de entrenamiento, reduciendo el checkpoint de 4,06 GB a 813 MB (aproximadamente un 80 % menos) sin alterar los 514 tensores del modelo ni su precisión FP16. No se ha aplicado cuantización adicional ni reentrenamiento.

Es relevante para quienes necesitan un sumarizador científico ligero y determinista en pipelines de procesamiento de literatura, con una validación explícita de equivalencia frente al checkpoint original (100 de 100 resúmenes idénticos sobre el split de test de SciTLDR-A). El contexto y el tamaño de parámetros no se detallan en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (encoder-decoder transformer), variante BART-large-XSum |
| Parametros totales | no disponible (BART-large, orden de ~400M; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (checkpoint original); no se aplicó cuantización adicional |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible en la ficha de Hugging Face; el repositorio upstream incluye Apache 2.0 y avisos MIT de Fairseq |
| Formato de pesos | PyTorch pickle (`.pt`) para Fairseq 0.10.2 |

## Arquitectura y entrenamiento

El modelo es un BART-large-XSum, es decir, un transformer encoder-decoder con embeddings de encoder y decoder compartidos (almacenamiento unificado en este checkpoint). Sobre esa base, AI2 ajustó el modelo para la tarea de resumen extremo de abstracts científicos usando el dataset SciTLDR (`allenai/scitldr`), en su configuración abstract-only (AO): la entrada es el abstract y la salida es un TL;DR corto en inglés.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; la información proporcionada no los incluye. La innovación destacable de esta release es puramente de ingeniería: eliminación del estado del optimizador y metadatos, compartición de embeddings idénticos y preservación de los 514 tensores en FP16, con verificación de integridad mediante SHA-256. El checkpoint no permite reanudar el entrenamiento original y requiere el diccionario SciTLDR y los ficheros GPT-2 BPE para funcionar.

## Capacidades

- Generación de resúmenes extremos (TL;DR) en inglés a partir de abstracts de artículos científicos.
- Salida corta y controlada: decodificación con beam size 2, length penalty 1.0, mínimo 10 y máximo 60 tokens, bloqueo de trigramas repetidos.
- Modo de reintento: si el resumen carece de puntuación terminal, se decodifica de nuevo con límite de 96 tokens.
- Inferencia determinista y verificable frente al checkpoint original (100/100 resúmenes idénticos en la muestra de validación).
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades de agente, multi-step reasoning, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de literatura científica: generar un TL;DR de cada abstract en un repositorio (por ejemplo, arXiv o PubMed) para priorizar lecturas antes de la revisión completa, aprovechando la salida corta y controlada.
- Indexación y búsqueda semántica: producir resúmenes normalizados de abstracts que sirvan como campo adicional en un motor de búsqueda o en un sistema de recomendación de papers.
- Boletines y alertas de investigación: alimentar un digest automático con TL;DRs de nuevos artículos, integrándolo en un pipeline por lotes con Fairseq.
- Enriquecimiento de bases de datos bibliográficas: añadir un campo de resumen extremo a registros existentes para facilitar la lectura rápida por parte de revisores.
- Preprocesamiento para revisión sistemática: reducir abstracts a frases clave que ayuden a cribar candidatos en herramientas de screening.
- Docencia y divulgación: generar resúmenes breves de abstracts para materiales introductorios, siempre con verificación humana de las afirmaciones científicas.
- Evaluación comparativa de sumarizadores: usar el checkpoint ligero como línea base reproducible en experimentos de summarization científica, gracias a su determinismo y a los checksums publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la validación de equivalencia: 100 resúmenes idénticos de 100 sobre los primeros 100 abstracts del split de test de SciTLDR-A, comparando el checkpoint reducido con el original en el mismo entorno de CPU y con los mismos ajustes de decodificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 813 MB en FP16 y el modelo base es BART-large, por lo que cabe holgadamente en GPUs de consumo, aunque la cifra exacta no se documenta.
- GPU recomendadas: no especificadas; la validación se realizó en CPU con Fairseq, lo que sugiere que la inferencia es viable sin GPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM; no se confirma un mínimo exacto.
- Opciones de despliegue: Fairseq 0.10.2 (requisito explícito), con el diccionario SciTLDR y los ficheros GPT-2 BPE. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scitldr-bart-xsum-ao-fairseq | no disponible (BART-large) | no disponible | TL;DR de abstracts científicos (en) | no disponible en HF; upstream Apache 2.0 | Hugging Face, Fairseq |
| SciTLDR BART-XSum original (AI2) | BART-large | no disponible | TL;DR de abstracts científicos (en) | Apache 2.0 (repo upstream) | Checkpoint alojado externamente por AI2 |
| facebook/bart-large-xsum | BART-large | no disponible | Resumen extremo genérico (en) | MIT (según aviso incluido) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no cubre otros idiomas.
- Dominio restringido: diseñado para abstracts científicos; su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: los resúmenes generados pueden omitir hallazgos o introducir errores; es obligatorio verificar las afirmaciones científicas contra el paper original.
- Licencia: la ficha de Hugging Face no declara licencia; el repositorio upstream incluye Apache 2.0 y avisos MIT de Fairseq, pero la redistribución no reclama una licencia nueva. Conviene revisar los términos antes de uso comercial.
- Formato de pesos en PyTorch pickle: requiere cargar solo ficheros de fuentes fiables y verificar el SHA-256 (`e153405e...`) antes de usarlo.
- No permite reanudar el entrenamiento original; es exclusivamente de inferencia.
- Dependencia de Fairseq 0.10.2 y de artefactos auxiliares (diccionario SciTLDR y BPE de GPT-2), lo que complica la integración con stacks modernos.
- Sin soporte documentado de tool calling, agentes ni multimodalidad.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felipevzps/scitldr-bart-xsum-ao-fairseq
- Proyecto original SciTLDR (AI2): https://github.com/allenai/scitldr
- Repositorio SciTLDR (commit referenciado): https://github.com/allenai/scitldr/tree/5ccad9c00a60ad75c9e04abf7f27d0f53f983b20
- Paper SciTLDR (Findings EMNLP 2020): https://aclanthology.org/2020.findings-emnlp.428/
- DOI del paper: https://doi.org/10.18653/v1/2020.findings-emnlp.428
- BibTeX: https://aclanthology.org/2020.findings-emnlp.428.bib
- BART-large-XSum (Facebook AI): https://huggingface.co/facebook/bart-large-xsum
- Dataset SciTLDR: https://huggingface.co/datasets/allenai/scitldr
