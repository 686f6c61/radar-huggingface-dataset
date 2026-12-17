# Dsg2/LS4-200M-A50M-Instruct-Preview

## Resumen

LS4-200M-A50M-Instruct-Preview es un modelo de lenguaje de tipo MoE disperso (sparse MoE) con una tabla de n-gramas integrada, desarrollado por el usuario Dsg2 dentro de la familia LS. Se trata de la variante instruct de LS4-200M-A50M-Base, obtenida mediante un ajuste fino supervisado (SFT) sobre aproximadamente 100 millones de tokens de chat destilado procedente de Dsg2/MiniCPM5-2B-distill.

El modelo cuenta con 200,54M de parametros totales y 49,21M de parametros activos, con una longitud de contexto de 2048 tokens y un vocabulario de 16384 entradas. Su interes radica en la eficiencia: con menos de 50M de parametros activos compite con modelos densos de ~300M, y establece un nuevo record de LAMBADA dentro de la familia LS (20,65) manteniendo el resto de benchmarks respecto al modelo base.

La licencia es Apache-2.0 y el modelo esta orientado exclusivamente al ingles. Se distribuye con un checkpoint FP32 (479 MB) acompanado de estados de optimizador (Adam, Muon y tabla de n-gramas) para su uso con la herramienta tinylm, ademas de un archivo `model.q8.safetensors` de 207 MB para inferencia directa con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE + n-gramas (transformer con routing top-k) |
| Parametros totales | 200.540.768 |
| Parametros activos | 49.208.608 |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Q8 (safetensors); tabla de n-gramas en Q4; checkpoint FP32 |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Q8), binario propietario tinylm (FP32) |
| Dimension oculta | 224 |
| Capas | 16 |
| Cabezas de atencion | 7 |
| Cabezas KV | 1 (GQA) |
| Dimension FFN | 1328 |
| Expertos | 8 |
| Top-k routing | 3 |
| Vocabulario | 16384 |
| Parametros backbone | 119.770.336 |
| Parametros attention gate | 802.816 |
| Parametros n-gram | 79.967.616 (Q4) |
| Optimizador | Muon 2D, AdamW en el resto |

## Arquitectura y entrenamiento

La arquitectura combina un backbone transformer con atencion de cabezas KV compartidas (1 cabeza KV frente a 7 cabezas de consulta, es decir, GQA) con una capa MoE de 8 expertos y routing top-3, y una tabla de n-gramas cuantizada en Q4 de 79,97M de parametros que se suma al backbone para la prediccion del siguiente token. El modelo base tiene 119,77M de parametros en el backbone, 0,80M en la puerta de atencion y 79,97M en la tabla de n-gramas, lo que da los 200,54M totales. La dimension oculta es 224 y el FFN de cada experto es 1328.

El entrenamiento del modelo base se dividio en dos fases. La fase A (estable) recorrio 390.560 pasos sobre aproximadamente 12B de tokens con un learning rate mantenido en 1,05e-3 y un warmup de 1.000 pasos, a 33.523 tokens/s durante 98 horas. La fase B (cooldown) recorrio 104.320 pasos adicionales sobre aproximadamente 3B de tokens con el learning rate bajando de 1,05e-3 a 2,1e-5, a 31.808 tokens/s durante 28 horas. En total, unos 15B de tokens. El corpus mezcla fineweb-edu, Ultra-FineWeb, Ultra-FineWeb-L3, cosmopedia, OpenMathInstruct-2, finemath, tres colecciones educativas de ajibawa-2023 y un conjunto sintetico propio de aritmetica escolar (`arithb`, 0,9B de tokens). La fase de decaimiento incluyo splits de entrenamiento de HellaSwag, ARC, PIQA, OpenBookQA, SciQ, CommonsenseQA y WinoGrande. El optimizador es Muon para matrices 2D y AdamW para el resto, con un estado adicional de optimizador para la tabla de n-gramas.

El ajuste SFT (variante Instruct-Preview) se realizo sobre aproximadamente 100M de tokens de chat destilado de MiniCPM5-2B, segun indica el autor.

## Capacidades

- Generacion de texto en ingles con modo chat/instrucciones (variante Instruct-Preview).
- Razonamiento basico y tareas de sentido comun y conocimiento general evaluadas en benchmarks como HellaSwag, ARC, PIQA y LAMBADA.
- Aritmetica de nivel escolar, reforzada con el conjunto sintetico `arithb` y OpenMathInstruct-2.
- Capacidad de respuesta a instrucciones tras el SFT sobre chat destilado.
- Soporte de inferencia con `transformers` mediante el archivo Q8 safetensors, y con la herramienta tinylm usando el checkpoint FP32 y sus estados de optimizador.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta soporte multilingue: solo ingles.
- No se documenta vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Prototipado rapido de chatbots en ingles: el modelo cabe en cualquier GPU de consumo y su ventana de 2048 tokens permite conversaciones multi-turno cortas con un coste de inferencia minimo.
- Educacion y tutoria basica: el entrenamiento incluye corpus educativos (cosmopedia, colecciones de ajibawa-2023) y aritmetica escolar, lo que lo hace adecuado para asistentes de deberes de nivel primaria y secundaria en ingles.
- Investigacion en arquitecturas MoE y n-gramas: el checkpoint incluye los estados de optimizador (Adam, Muon, tabla de n-gramas), lo que permite reproducir o continuar el entrenamiento y estudiar el efecto de la tabla de n-gramas en modelos pequenos.
- Evaluacion de tecnicas de eficiencia: con 49,2M de parametros activos y 200,5M totales, sirve como banco de pruebas para comparar routing top-k, GQA y cuantizacion Q4/Q8 en modelos de menos de 250M de parametros.
- Generacion de texto en entornos con recursos muy limitados: el archivo Q8 de 207 MB permite ejecutar inferencia en CPU o en GPUs con 1-2 GB de VRAM.
- Filtrado y clasificacion de texto en ingles: como modelo de lenguaje pequeno y rapido, puede usarse para puntuar o filtrar documentos en pipelines de datos, aunque no se documenta un fine-tuning especifico para esta tarea.
- Destilacion y generacion de datos sinteticos: al ser un modelo instruct pequeno, puede generar pares de instruccion-respuesta para aumentar datasets de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor (acc normalizada excepto LAMBADA; II segun la formula del Open SLM Leaderboard; densidad de inteligencia = II / sqrt(parametros activos * parametros totales)):

| Modelo | HellaSwag | ARC-E | ARC-C | PIQA | LAMBADA | ArithMark | II | Densidad |
|---|---|---|---|---|---|---|---|---|
| LS2.5-108M-A17M-Base | 28,24 | 36,66 | 23,21 | 57,40 | 17,89 | 37,00 | 9,89 | 0,231 |
| LS3-300M-A18M-Base (298M A28M) | 30,31 | 44,28 | 23,98 | 60,39 | 17,56 | 38,80 | 14,53 | 0,198 |
| LS4-200M-A50M-Base (200M A50M) | 30,38 | 46,93 | 23,89 | 60,66 | 18,55 | 35,40 | 14,08 | 0,141 |
| LS4-200M-A50M-Instruct-Preview (200,54M A49,21M) | 29,30 | 44,65 | 24,83 | 60,45 | 20,65 | 36,10 | 13,49 | 0,136 |

El modelo instruct mejora el LAMBADA respecto al base (20,65 frente a 18,55) y el ARC-C (24,83 frente a 23,89), pero empeora ligeramente en HellaSwag, ARC-E y PIQA. El indice II baja de 14,08 a 13,49 y la densidad de inteligencia de 0,141 a 0,136.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB con el archivo Q8 (207 MB de pesos mas overhead de activaciones y KV cache); en FP32, alrededor de 0,8-1 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (con `model.q8.safetensors`) y la herramienta tinylm (con el checkpoint FP32 y sus estados de optimizador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| LS4-200M-A50M-Instruct-Preview | 200,54M | 49,21M | 2048 | Apache-2.0 | Ingles | Hugging Face (repo Dsg2) |
| LS4-200M-A50M-Base | 200M | 50M | 2048 | Apache-2.0 | Ingles | Hugging Face (repo Dsg2) |
| LS3-300M-A18M-Base | 298M | 28M | no disponible | no disponible | Ingles | Hugging Face (familia LS) |
| LS2.5-108M-A17M-Base | 108M | 17M | no disponible | no disponible | Ingles | Hugging Face (familia LS) |

Frente a los modelos de la propia familia LS, el instruct de LS4 mejora LAMBADA y ARC-C pero pierde algo en HellaSwag, ARC-E y PIQA. Frente a modelos densos de tamano similar de otras familias (por ejemplo, modelos de 200-300M de parametros), no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta (2048 tokens), lo que limita conversaciones largas, documentos extensos y tareas de razonamiento multi-paso.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Es una version "Preview" con una cantidad pequena de SFT (aproximadamente 100M de tokens), por lo que el seguimiento de instrucciones puede ser fragil y la calidad de chat limitada.
- Riesgo de alucinacion alto por el tamano reducido del modelo (49,2M de parametros activos) y por el entrenamiento sobre datos destilados.
- El modelo instruct empeora ligeramente respecto al base en HellaSwag, ARC-E y PIQA, lo que sugiere cierto olvido catastrofico durante el SFT.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de SFT (MiniCPM5-2B-distill) deben verificarse por separado; no se detalla la licencia del dataset de destilacion.
- El formato binario propietario de tinylm no es compatible con los ecosistemas de inferencia habituales (vLLM, llama.cpp, Ollama); la unica ruta estandar es `transformers` con el safetensors Q8.
- No se documenta soporte de tool calling, agentes ni modo de pensamiento, por lo que no es adecuado para pipelines de agentes en produccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dsg2/LS4-200M-A50M-Instruct-Preview
- Modelo base: https://huggingface.co/Dsg2/LS4-200M-A50M-Base
- Dataset de destilacion SFT: https://huggingface.co/dsg2/MiniCPM5-2B-distill
- Open SLM Leaderboard (formula II): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
