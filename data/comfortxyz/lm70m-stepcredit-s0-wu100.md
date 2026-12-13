# comfortxyz/lm70m-stepcredit-s0-wu100

## Resumen

`comfortxyz/lm70m-stepcredit-s0-wu100` es un checkpoint de investigacion publicado por el usuario comfortxyz en Hugging Face. No se trata de un modelo pensado para uso generativo general, sino de un artefacto experimental para el estudio de la dinamica de entrenamiento y la atribucion exacta de credito por paso (per-step credit attribution). Concretamente, es una variante corta de una familia de tres ejecuciones de 30.000 pasos (`lm70m-stepcredit-s0`, `-s1`, `-s2`) que replica la forma de Pythia-70M.

El modelo emplea la arquitectura GPT-NeoX con la configuracion de Pythia-70M: 6 capas, anchura 512 y 8 cabezas de atencion. Se entrena sobre el dataset The Pile sin derechos de autor (uncopyrighted Pile, revision 3be90335b66f24456a5d6659d9c8d208c0357119) con el tokenizador de Pythia. La unica diferencia respecto a la ejecucion principal de semilla 0 es que usa 100 pasos de warm-up en lugar de 300, manteniendo la misma semilla, el mismo orden de datos y el mismo conjunto de evaluacion.

Su relevancia es metodologica: el repositorio incluye snapshots de parametros cada pocos pasos, los tokens exactos de cada lote de entrenamiento y registros con el desglose exacto del cambio en la perdida de evaluacion atribuido a cada grupo de parametros (mediante gradientes integrados y valores de Shapley). Esto lo convierte en material para investigar como contribuye cada paso y cada bloque al aprendizaje, no en un modelo para desplegar en produccion. La ejecucion se detiene en el paso 2.000 y conserva el schedule de learning rate del entrenamiento de 30.000 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only denso) |
| Parametros totales | no disponible (forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en fp32 y fp16 mixto durante entrenamiento) |
| Idiomas soportados | no disponible (tokenizador de Pythia sobre The Pile, predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (PyTorch, fp32 en snapshots y `final_state.pt`); tokens en `.npy` (uint16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only GPT-NeoX con la forma de Pythia-70M: 6 capas, dimension de modelo 512 y 8 cabezas de atencion. El entrenamiento usa The Pile sin derechos de autor (revision concreta indicada en la model card) con el tokenizador de Pythia, lotes de 128 secuencias de 512 tokens, optimizador AdamW con betas (0.9, 0.95), clipping de gradiente 1.0 y precision mixta fp16. La tasa de aprendizaje alcanza un pico de 0.001 con weight decay de 0.01.

La innovacion no esta en la arquitectura sino en el registro experimental. El schedule de learning rate es warm-up lineal seguido de decaimiento coseno hasta el 10% a lo largo de 30.000 pasos, aunque esta ejecucion se detiene en el paso 2.000, lo que permite comparar sus pasos con los mismos pasos de la semilla 0 del entrenamiento completo. El repositorio guarda snapshots de todos los parametros en fp32 en 121 puntos (cada 10 pasos hasta 1.000, cada 50 despues), los identificadores de tokens de cada lote de entrenamiento y registros con el cambio real en la perdida de evaluacion desglosado sobre 8 grupos de parametros (emb_in, L0-L5, emb_out) mediante gradientes integrados a lo largo del paso. Tambien incluye un desglose fino por sub-bloques (ln1, attn, ln2, mlp, ln_f, head) y valores de Shapley por ventanas de 100 pasos sobre un juego de 8 jugadores.

## Capacidades

- Generacion de texto basica propia de un modelo de 70M de parametros entrenado sobre The Pile; no se documentan capacidades destacadas de razonamiento, codigo o matematicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento sobre The Pile y el tokenizador de Pythia sugieren un sesgo fuerte hacia el ingles.
- No se documenta modo thinking, vision ni audio.
- Capacidad especial: trazabilidad exacta de la contribucion de cada paso y cada grupo de parametros al cambio en la perdida de evaluacion, util para analisis de atribucion.

## Casos de uso

- Investigacion en atribucion de credito: usar los snapshots y los registros `lca.csv` y `lca_parts.csv` para estudiar como se reparte el cambio en la perdida de evaluacion entre grupos de parametros en cada paso.
- Analisis de la dinamica de entrenamiento: comparar esta ejecucion de warm-up corto (100 pasos) con la de 300 pasos de la semilla 0 para aislar el efecto del warm-up en las primeras fases del entrenamiento.
- Reproducibilidad de experimentos: los tokens exactos por lote (`tokens/tokens_AAAAAA_BBBBBB.npy`) permiten reconstruir con precision las entradas de cada paso y verificar resultados.
- Estudio de valores de Shapley en modelos pequenos: los ficheros `split_100.csv` ofrecen el juego exacto de 8 jugadores por ventana de 100 pasos, util para validar metodos de atribucion.
- Analisis de gradientes y clipping: los campos `gnorm`, `tgnorm`, `unorm`, `wnorm` y `clipnorm` permiten estudiar la interaccion entre clipping, weight decay y actualizaciones.
- Docencia y metodologia: servir de ejemplo reproducible de un pipeline de entrenamiento con instrumentacion exhaustiva para cursos o talleres sobre interpretabilidad y dinamica de entrenamiento.
- Verificacion de tecnicas de atribucion: comparar los valores exactos de gradientes integrados con aproximaciones mas baratas (por ejemplo, gradiente por producto) usando los mismos snapshots.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de la forma de Pythia-70M en fp16 ocupa del orden de 140 MB de pesos; en fp32, unos 280 MB. No se proporcionan mediciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por memoria; no se documentan requisitos especificos.
- Cabe en GPU consumer: si, por el tamano reducido de la forma Pythia-70M; no se confirma con mediciones del autor.
- Opciones de despliegue: los pesos se distribuyen como ficheros `.pt` de PyTorch, no como safetensors ni GGUF; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 35,2 GB por los snapshots en fp32 y los ficheros de tokens, no por el tamano del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lm70m-stepcredit-s0-wu100 | forma Pythia-70M (6 capas, 512, 8 cabezas) | no disponible (secuencias de 512) | investigacion de atribucion por paso | apache-2.0 | Hugging Face |
| Pythia-70M | 70M | 2.048 tokens (modelo base) | modelo base de investigacion | apache-2.0 | Hugging Face, EleutherAI |
| lm70m-stepcredit-s0 / -s1 / -s2 | forma Pythia-70M | no disponible | ejecuciones completas de 30.000 pasos del mismo estudio | apache-2.0 | Hugging Face (mismo autor) |

La comparacion con Pythia-70M es la mas directa por compartir forma y tokenizador, aunque el proposito de este checkpoint es el analisis de atribucion, no el rendimiento en tareas. No se dispone de datos de benchmarks para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo marca como "released for review"; no esta pensado para uso en produccion.
- Entrenamiento truncado: solo 2.000 pasos frente a los 30.000 del schedule, por lo que la calidad del modelo final es limitada y no comparable a un Pythia-70M completamente entrenado.
- Sesgos: al entrenarse sobre The Pile, hereda los sesgos de ese corpus; no se documenta ninguna mitigacion.
- Riesgo de alucinacion: alto en tareas generativas por el tamano reducido y el entrenamiento parcial; no se documenta evaluacion al respecto.
- Idioma: no se declaran idiomas soportados; el sesgo hacia el ingles es esperable.
- Licencia: apache-2.0 permite uso comercial, pero el estado experimental y la falta de evaluacion desaconsejan ese uso.
- Formato: los pesos en `.pt` requieren cargarlos con `torch.load`; no hay versiones cuantizadas ni formatos de despliegue estandar.
- Volumen: el repositorio de 35,2 GB esta dominado por snapshots y tokens, no por el modelo; conviene descargar solo los ficheros necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s0-wu100
- Ejecuciones companeras citadas en la model card: `lm70m-stepcredit-s0`, `lm70m-stepcredit-s1`, `lm70m-stepcredit-s2` (mismo autor en Hugging Face)
- Dataset The Pile (uncopyrighted, revision 3be90335b66f24456a5d6659d9c8d208c0357119): no se proporciona enlace directo en la informacion disponible
- Pythia (EleutherAI): no se proporciona enlace directo en la informacion disponible
