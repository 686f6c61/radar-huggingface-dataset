# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-b-s0

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-hin-b-s0 es un modelo de lenguaje de 124,98 millones de parametros desarrollado por AdaptiveChunking dentro del proyecto beetle-hnet. Se trata de una ejecucion de entrenamiento concreta de una arquitectura H-Net (hierarchical network) de nivel de byte, orientada a un objetivo de "parity" y con un esquema de segmentacion dinamica de tokens (dynamic chunking). El modelo forma parte de una familia de experimentos centrados en tokenizacion adaptativa a nivel de byte, no en un asistente conversacional al uso.

El checkpoint se entrena sobre un corpus multilingue de FineWeb con 12 idiomas (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my), con un total de 15.219 pasos de 32 secuencias de 2048 bytes cada uno, lo que equivale a aproximadamente 1.000 millones de bytes procesados (el nombre del modelo indica "2b", 2.000 millones de bytes). El modelo es de tipo monolingue en su etiqueta ("monolingual") pero el entrenamiento incluye varios idiomas, y la variante concreta corresponde al idioma hindi (hin) con semilla 0 y schedule B.

Su relevancia es fundamentalmente de investigacion: explora arquitecturas alternativas al transformer estandar con tokenizacion a nivel de byte y chunking dinamico, un area activa para eliminar la dependencia de tokenizadores subword y mejorar la robustez multilingue. No es un modelo listo para produccion ni para tareas genericas de asistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network), nivel de byte, con dynamic chunking |
| Parametros totales | 124.979.328 (124,98 M) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (entrenado con secuencias de 2048 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | entrenado con en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my; etiqueta "monolingual" (variante hin) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con pesos tied almacenados una sola vez), checkpoint.pt de PyTorch |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura H-Net, una red jerarquica que opera directamente sobre bytes en lugar de tokens subword. Incorpora un mecanismo de dynamic chunking ("dechunk=ema") que agrupa dinamicamente los bytes en unidades de mayor nivel mediante una media exponencial, lo que permite al modelo aprender segmentaciones adaptativas sin un tokenizador externo fijo. El objetivo de entrenamiento es "parity" y el schedule de checkpoints es de tipo B, con ramas `step-N` en una escala logaritmica de base 2.

El entrenamiento se realizo sobre FineWeb multilingue con 12 idiomas, durante 15.219 pasos con batch de 32 secuencias de 2048 bytes, lo que supone unos 1.000 millones de bytes vistos en esta ejecucion (el identificador "2b" sugiere un presupuesto de 2.000 millones de bytes para la familia). El repositorio conserva el estado completo del entrenador (`training_state/checkpoint.pt`) en cada checkpoint para permitir reanudacion exacta, y los pesos tied se almacenan una sola vez con un mapeo en `config.json["tied_weights"]`. No se documenta el uso de RLHF, DPO ni datos de preferencias.

## Capacidades

- Modelado de lenguaje a nivel de byte: predice el siguiente byte, no tokens subword.
- Segmentacion adaptativa mediante dynamic chunking, que puede aprovecharse para estudiar fronteras de unidades linguisticas.
- Entrenamiento multilingue sobre 12 idiomas, con capacidad potencial de modelado en escrituras latinas, cirilicas, griegas, devanagari, tamil, thai, han y birmana.
- Sondas de frontera FLORES+ incluidas en la rama `main` (`probe/`) para evaluar la calidad de la segmentacion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en tokenizacion libre de tokenizador: permite estudiar como un modelo H-Net aprende fronteras de palabras y morfemas directamente desde bytes, comparando con tokenizadores BPE o SentencePiece sobre los mismos corpus.
- Experimentos de robustez multilingue: al operar sobre bytes, evita el problema de vocabularios subword sesgados hacia idiomas con muchos recursos; util para analizar el rendimiento en hindi, tamil, thai o birmano frente a modelos con tokenizador.
- Reproduccion de entrenamiento: el repositorio incluye el estado completo del entrenador en cada checkpoint, lo que permite reanudar, bifurcar o auditar el proceso de entrenamiento paso a paso.
- Base para ablaciones de arquitectura: sirve como punto de partida para comparar H-Net con transformers de tamano similar en tareas de modelado de lenguaje a nivel de byte.
- Evaluacion de segmentacion: las sondas FLORES+ permiten medir la calidad de las fronteras de chunk producidas por el mecanismo de dechunk, un caso de uso directo para quien investigue segmentacion.
- Estudio de eficiencia de datos: con un presupuesto de entrenamiento acotado (2.000 millones de bytes), es util para analizar curvas de aprendizaje y leyes de escala en regimenes de datos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124,98 M de parametros); en fp16/bf16, unos 0,25 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia; para entrenamiento o reanudacion desde checkpoint se recomienda al menos una A100 o H100 por el estado del optimizador y el tamano del repositorio (25 GB).
- Cabe holgadamente en GPU consumer: si, incluso en GPUs con 4-8 GB de VRAM para inferencia.
- Opciones de despliegue: el modelo es PyTorch puro con safetensors; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI, y al ser una arquitectura H-Net con chunking dinamico es probable que requiera el codigo del proyecto beetle-hnet para cargarse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-hin-b-s0 | 124,98 M | no disponible (entrenado a 2048 bytes) | H-Net byte-level con dynamic chunking | apache-2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | Transformer decoder con tokenizador BPE | MIT | Amplia |
| Pythia-160m | 160 M | 2048 tokens | Transformer decoder con tokenizador GPT-NeoX | apache-2.0 | Amplia |
| ByT5-small | 300 M | 512 bytes | Transformer encoder-decoder byte-level | apache-2.0 | Amplia |

La comparativa es orientativa: no se dispone de resultados de benchmarks que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion, asistencia conversacional ni generacion de codigo.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a alternativas.
- Idiomas: aunque el entrenamiento incluye 12 idiomas, la etiqueta indica variante monolingue (hin); el rendimiento fuera del hindi no esta documentado.
- Riesgo de alucinacion: inherente a cualquier modelo de lenguaje; sin alineamiento documentado (no se menciona RLHF ni DPO).
- Sesgos: el corpus FineWeb puede contener sesgos de dominio y de representacion idiomatica; no se documenta ninguna mitigacion.
- Contexto limitado: entrenado con secuencias de 2048 bytes, lo que restringe el contexto efectivo en comparacion con modelos de contexto largo.
- Dependencia de codigo: requiere el proyecto beetle-hnet para cargar y ejecutar correctamente la arquitectura H-Net.
- Licencia apache-2.0: permite uso comercial, pero al ser un artefacto de investigacion conviene verificar la procedencia de los datos de FineWeb para usos sensibles.
- Repositorio de 25 GB: el almacenamiento de checkpoints intermedios y del estado del entrenador complica su despliegue en entornos con espacio limitado.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-hin-b-s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- FineWeb (dataset): https://huggingface.co/datasets/HuggingFaceFW/fineweb
- FLORES+ (evaluacion multilingue): https://github.com/facebookresearch/flores
