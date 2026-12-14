# neemon/anlp-a2-part2-muon

## Resumen

anlp-a2-part2-muon es un checkpoint de un transformer decoder-only entrenado desde cero por el usuario neemon (GitHub/Hugging Face) en el marco del curso Advanced NLP (IIIT-H, Monsoon 2026). El modelo se presenta como una prueba de concepto del optimizador Muon, una variante de descenso de gradiente que ortogonaliza el momento mediante iteraciones de Newton-Schulz antes de aplicarlo a las matrices de pesos. El repositorio contiene unicamente los pesos y el tokenizer compartido del assignment; el codigo de arquitectura, entrenamiento y evaluacion reside en el repositorio del curso.

La arquitectura es un transformer denso de 8 capas con `d_model` 512, 8 cabezas de atencion (sin GQA, `n_kv_heads` = 8), FFN denso de 2048 y un vocabulario de 32 000 tokens, con un contexto de solo 256 tokens. Aunque las etiquetas del repositorio incluyen `mixture-of-experts`, la propia model card indica `n_routed_experts` = 0 y `n_shared_experts` = 0, por lo que se trata de un modelo denso. El pipeline declarado es traduccion y los idiomas cubiertos son ingles, vietnamita y japones.

Su relevancia es limitada fuera del ambito academico: no hay benchmarks publicados, la perdida de validacion es 3.4554 y la perplejidad registrada es `nan`, lo que sugiere un problema de calculo o de estabilidad numerica en la evaluacion. Es util como referencia reproducible de entrenamiento con Muon y como ejemplo de juguete para estudiar el efecto del optimizador, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con RMSNorm |
| Parametros totales | no disponible (estimacion a partir de la config: ~13-14 M en embeddings y ~27 M en el resto) |
| Parametros activos | no aplica (modelo denso, `n_routed_experts` = 0) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, vi, ja |
| Licencia | MIT |
| Formato de pesos | `model.pt` (checkpoint PyTorch via `torch.load`), tokenizer en `tokenizer.json` |

Configuracion detallada segun la model card: `d_model` 512, `n_layers` 8, `n_heads` 8, `n_kv_heads` 8, `vocab_size` 32 000, `d_ff` 2048, `top_k` 0, `norm` RMSNorm, FFN denso.

## Arquitectura y entrenamiento

Transformer decoder-only de 8 capas con atencion multi-cabeza clasica (8 cabezas de query y 8 de key/value, sin grouped-query attention), normalizacion RMSNorm y feed-forward denso de dimension 2048. El vocabulario de 32 000 tokens se comparte con el resto de modelos del assignment, y el tokenizer se distribuye junto con el checkpoint en formato `tokenizer.json` (libreria `tokenizers`). El contexto de 256 tokens es muy reducido y condiciona cualquier uso real.

El elemento diferenciador es el optimizador Muon: en lugar de aplicar el momento directamente, lo ortogonaliza con iteraciones de Newton-Schulz antes de la actualizacion, lo que estabiliza el entrenamiento de matrices grandes. El modelo se entreno desde cero sobre 43 021 354 tokens objetivo puntuados, alcanzando una perdida de validacion de 3.4554. No se documentan en la informacion disponible la composicion del dataset, el numero total de pasos, la presencia de RLHF/DPO ni tecnicas de decodificacion especulativa. La perplejidad de validacion registrada es `nan`, lo que apunta a un fallo en el calculo de la metrica o a inestabilidad numerica durante la evaluacion.

## Capacidades

- Generacion de texto autoregresiva en ingles, vietnamita y japones, orientada a tareas de traduccion segun el pipeline declarado.
- Traduccion entre los tres idiomas del vocabulario de entrenamiento (en, vi, ja), aunque sin datos publicados de calidad por par de lenguas.
- Razonamiento basico y generacion de texto generico limitados por el tamano del modelo (~40 M de parametros estimados) y el contexto de 256 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue restringida a los tres idiomas indicados; el castellano no esta cubierto.

## Casos de uso

- Reproduccion academica del optimizador Muon: el checkpoint permite cargar los pesos y comparar la curva de perdida frente a variantes con AdamW en el mismo assignment, aislando el efecto del optimizador.
- Estudio de estabilidad numerica en modelos pequenos: la perplejidad `nan` registrada convierte al modelo en un caso de analisis para depurar el calculo de la metrica en evaluacion.
- Traduccion de frases cortas en, vi y ja en entornos de laboratorio: con contexto de 256 tokens solo admite oraciones o parrafos muy breves, adecuado para pruebas controladas de calidad por par de lenguas.
- Fine-tuning educativo: su tamano reducido permite reentrenar el modelo completo en una sola GPU consumer y experimentar con recetas de datos o de normalizacion.
- Generacion de texto de juguete en demos docentes: util para ilustrar el comportamiento de un decoder-only entrenado desde cero con un vocabulario de 32 000 tokens.
- Base para experimentos de tokenizacion multilingue: al compartir tokenizer con otros modelos del assignment, sirve para medir el impacto del vocabulario en lenguas con escrituras no latinas como el japones y el vietnamita.
- Referencia de comparacion en trabajos sobre optimizadores de segundo orden aproximados: punto de partida reproducible para validar implementaciones de Muon antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion son la perdida de validacion (3.4554) y la perplejidad de validacion, registrada como `nan`, sobre 43 021 354 tokens objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano del repositorio (0.3 GB) y el numero de parametros estimado (~40 M).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna son suficientes.
- Cabe holgadamente en GPU consumer y en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `model.pt`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` requeriria conversion previa a safetensors o GGUF.
- Latencia y throughput: no disponibles. Con contexto de 256 tokens y 8 capas, la latencia esperada es de milisegundos por secuencia en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No hay modelos comparables directos publicados con la misma combinacion de arquitectura, tamano y optimizador. Se incluyen alternativas genericas de traduccion de pequeno tamano como referencia orientativa; los datos de las alternativas no provienen de la informacion proporcionada y deben verificarse en sus respectivas model cards.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anlp-a2-part2-muon | ~40 M (estimado) | 256 | en, vi, ja | MIT | Hugging Face, solo pesos `.pt` |
| Helsinki-NLP opus-mt-en-vi | ~74 M | 512 | en, vi | CC-BY-4.0 | Hugging Face, transformers |
| Helsinki-NLP opus-mt-en-jap | ~74 M | 512 | en, ja | CC-BY-4.0 | Hugging Face, transformers |
| NLLB-200-distilled-600M | 600 M | 1024 | 200 idiomas | CC-BY-NC-4.0 | Hugging Face, transformers |

## Limitaciones y advertencias

- Modelo de assignment academico: no ha pasado por evaluacion de calidad, red teaming ni alineacion; no es apto para produccion.
- Perplejidad de validacion `nan`: indica un fallo en la metrica o inestabilidad numerica; la perdida de 3.4554 no es directamente comparable con modelos entrenados a mayor escala.
- Contexto de 256 tokens: insuficiente para documentos, conversaciones multi-turno o traduccion de parrafos largos.
- Cobertura limitada a en, vi y ja; no soporta castellano ni otras lenguas.
- Riesgo alto de alucinacion y de degeneracion en generaciones largas por el tamano reducido y el entrenamiento limitado (43 M de tokens).
- Sesgos desconocidos: no se documenta la composicion del corpus de entrenamiento, por lo que no se pueden evaluar sesgos de genero, culturales o geopoliticos.
- La etiqueta `mixture-of-experts` del repositorio es enganosa: la configuracion confirma un modelo denso sin expertos enrutados.
- Licencia MIT: permite uso comercial, pero la ausencia de garantias y de evaluacion desaconseja cualquier despliegue real.
- El checkpoint se carga con `weights_only=False` en `torch.load`, lo que implica riesgos de seguridad al cargar ficheros pickle de origen no confiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neemon/anlp-a2-part2-muon
- Repositorio del assignment (arquitectura, entrenamiento y evaluacion): no disponible en la informacion proporcionada
- Paper de Muon (optimizador con ortogonalizacion Newton-Schulz): no disponible en la informacion proporcionada
- Documentacion de la libreria `tokenizers`: no disponible en la informacion proporcionada
