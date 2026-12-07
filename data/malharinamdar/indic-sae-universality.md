# malharinamdar/indic-sae-universality

## Resumen

`indic-sae-universality` es un repositorio de artefactos de investigación publicado por Malhar Inamdar (PICT) que acompaña al artículo *Stress-Testing Sparse-Feature Universality and the Matryoshka Hierarchy in Monolingual Indic Small Language Models*, presentado en UniReps 2026. No es un modelo de lenguaje generativo al uso, sino un paquete que contiene tres modelos base de 54M de parámetros entrenados sobre TinyStories en hindi, maratí y bengalí, junto con diccionarios de autoencoders dispersos (SAE) entrenados sobre sus activaciones y análisis de similitud representacional. El objetivo es estudiar si las características dispersas aprendidas por un SAE son universales entre lenguas y si existe una jerarquía tipo Matryoshka en dichas características.

El repositorio resulta relevante para la comunidad de interpretabilidad porque publica pesos reales de SAE (BatchTopK Matryoshka) sobre modelos multilingües pequeños, algo poco frecuente en lenguas indic, y porque documenta explícitamente los problemas de alineación de identificadores de conceptos entre lenguas. La licencia del conjunto no está declarada a nivel de repositorio, aunque los checkpoints base conservan la licencia Apache-2.0 de su origen y el código del cargador se distribuye bajo MIT.

Los modelos base son nanoGPT de seis bloques, ocho cabezas de atención y anchura residual 512, con tokenizador Sarvam-1, entrenados sobre cuentos infantiles sintéticos. El repositorio ocupa 2,3 GB e incluye pesos en safetensors, análisis en ZIP y scripts de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo nanoGPT (6 bloques, 8 cabezas, anchura residual 512) + SAE BatchTopK Matryoshka sobre activaciones |
| Parametros totales | 54M por modelo base (3 modelos: hindi, maratí, bengalí) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | hindi (hi), maratí (mr), bengalí (bn) |
| Licencia | no disponible a nivel de repositorio; checkpoints base bajo Apache-2.0 (LICENSE-base.txt); código del cargador bajo MIT |
| Formato de pesos | safetensors (modelos base y SAE); análisis en ZIP |

## Arquitectura y entrenamiento

Cada modelo base es un transformer decoder-only de estilo nanoGPT con seis bloques, ocho cabezas de atención, anchura residual 512 y matriz de embedding/output atada (una sola copia en el checkpoint). Emplea el tokenizador Sarvam-1 y fue entrenado originalmente por Patil et al. sobre cuentos infantiles sintéticos TinyStories en hindi, maratí y bengalí de forma directa. Los checkpoints publicados aquí contienen únicamente los pesos de inferencia convertidos a safetensors, sin estado del optimizador.

Sobre la capa 3 (índice cero, tras el cuarto bloque transformer) se entrenaron diccionarios SAE BatchTopK con estructura Matryoshka, es decir, con anchuras de prefijo escalonadas que permiten evaluar la jerarquía de características a distintas granularidades. El repositorio incluye diccionarios para modelos directos, modelos entrenados sobre corpus traducidos y líneas base aleatorias, con umbrales aprendidos almacenados como buffers en el safetensors. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en hindi, maratí y bengalí, limitada a dominios de cuentos infantiles sintéticos.
- Extracción de activaciones y análisis de características dispersas mediante SAE BatchTopK Matryoshka.
- Análisis de similitud representacional entre lenguas (signatures de sustantivos, comparación de IDs de conceptos).
- Evaluación de universalidad de características entre modelos monolingües de distintas lenguas.
- Estudio de jerarquía Matryoshka en diccionarios SAE con anchuras de prefijo variables.
- Carga estricta de tensores y ejecución emparejada de checkpoint y SAE mediante las clases incluidas en `loader/`.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación en interpretabilidad mecanicista: cargar los SAE publicados y analizar qué características se activan en la capa 3 para sustantivos concretos en hindi, maratí y bengalí, usando los scripts de `analysis/`.
- Estudio de universalidad entre lenguas: comparar signatures de conceptos entre los tres modelos monolingües para evaluar si las características dispersas coinciden, aplicando la corrección de alineación documentada en `ALIGNMENT.md`.
- Validación de jerarquía Matryoshka: entrenar o evaluar diccionarios con distintas anchuras de prefijo y medir la salud de las características a cada granularidad usando las métricas registradas en la configuración del checkpoint.
- Reproducibilidad de resultados: ejecutar `load_example.py` con torch, safetensors y huggingface_hub para verificar la carga estricta de tensores y reproducir el emparejamiento checkpoint-SAE del artículo.
- Línea base para nuevos SAE en lenguas indic: emplear los diccionarios archivados y las líneas base aleatorias como referencia al entrenar SAE sobre modelos indic de mayor tamaño.
- Docencia y experimentación con nanoGPT: usar los tres modelos de 54M como ejemplo ligero y ejecutable en CPU para estudiar atención, embeddings atados y análisis de activaciones sin requerir hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por modelo base de 54M en fp32 (unos 216 MB de pesos), holgadamente por debajo de cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; los modelos caben en CPU y en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090).
- Cabe en consumer GPU: sí, en todas las gamas actuales.
- Opciones de despliegue: carga mediante Python con torch y safetensors usando las clases de `loader/`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| indic-sae-universality | 54M por base | no disponible | hi, mr, bn | Apache-2.0 (base) / MIT (código) | Interpretabilidad con SAE |
| TinyStories originales (Eldan y Li) | ~1M-33M | 512 aprox. | inglés | MIT | Generación de cuentos |
| Regional-TinyStories (Patil et al.) | 54M | no disponible | lenguas indic | Apache-2.0 | Generación de cuentos |
| Gemma Scope (SAE sobre Gemma) | SAE sobre 2B-27B | n/a | multilingüe | Gemma Terms | Interpretabilidad con SAE |

La comparación directa con otros paquetes de SAE es limitada porque este repositorio se centra en modelos de 54M y lenguas indic, mientras que alternativas como Gemma Scope operan sobre modelos de miles de millones de parámetros.

## Limitaciones y advertencias

- Los modelos base fueron entrenados exclusivamente sobre cuentos infantiles sintéticos; su rendimiento y los resultados del artículo solo generalizan a las condiciones evaluadas.
- El repositorio advierte de que no se puede inferir una fracción causal atribuible a un generador compartido a partir de los intercambios de corpus.
- Los identificadores de conceptos en bengalí archivados tienen un desplazamiento en la cola; es obligatorio leer `ALIGNMENT.md` y usar los análisis corregidos antes de comparar.
- Los índices de características pueden diferir entre versiones de los diccionarios; las dimensiones de características son específicas de cada modelo.
- Cobertura lingüística limitada a tres lenguas indic y a un dominio muy restringido.
- Licencia del repositorio no declarada explícitamente; verificar términos antes de uso comercial, aunque los checkpoints base conservan Apache-2.0 y el código del cargador es MIT.
- Riesgo de alucinación no evaluado; no hay datos de sesgos publicados.
- No es un modelo apto para producción conversacional ni para tareas fuera del dominio de cuentos sintéticos.

## Enlaces

- Hugging Face: https://huggingface.co/malharinamdar/indic-sae-universality
- Repositorio de código: https://github.com/malharinamdar/indic-sae-universality
- Corrección de alineación: https://huggingface.co/malharinamdar/indic-sae-universality/blob/main/ALIGNMENT.md
- Script de firmas del artículo: https://github.com/malharinamdar/indic-sae-universality/blob/main/src/signatures.py
- Ejemplo de carga: https://huggingface.co/malharinamdar/indic-sae-universality/blob/main/load_example.py
