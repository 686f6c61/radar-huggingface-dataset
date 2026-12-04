# NaturalScale/LoopTitan-MoE12-Deep-1.3B-A0.3B-Muon

## Resumen

LoopTitan-MoE12-Deep-1.3B-A0.3B-Muon es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por NaturalScale en el marco del proyecto de investigación LoopTitan, cuyo objetivo es estudiar qué aporta la revisitación de parámetros en arquitecturas MoE. El modelo se entrena desde cero sobre 5.000 millones de tokens del corpus DCLM y se publica como modelo base, sin ajuste por instrucciones. Forma parte de una familia de nueve diseños experimentales (ocho entrenados con AdamW y Muon, uno solo con Muon) descritos en el artículo "LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?".

La arquitectura es un transformer MoE estándar pero más profundo: 18 capas, anchura 1280, 42 expertos por capa y tamaño oculto de experto 432, sin ninguna capa revisitada (de ahí "Deep" y el papel de "control más profundo" en el paper). Almacena 1.320 millones de parámetros sin contar embeddings, 1.708 millones incluyendo el embedding de entrada y la cabeza de salida (la cifra que muestra Hugging Face), y activa aproximadamente 0.300 millones de parámetros por token.

Su relevancia es fundamentalmente investigadora: sirve como punto de comparación controlado para medir el efecto de técnicas como el bucle de capas o la revisitación de parámetros frente a simplemente aumentar la profundidad del MoE. El checkpoint publicado corresponde a la semilla 42 y utiliza el optimizador Muon; las semillas 43 y 44 de la misma configuración no se han liberado. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (18 capas, anchura 1280, 42 expertos por capa, experto de tamaño oculto 432, sin capas revisitadas) |
| Parametros totales | 1.708.281.600 (con embeddings); 1.320 millones sin embeddings |
| Parametros activos | ~0.30B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 18 capas con anchura 1280 y 42 expertos por capa, cada uno con tamaño oculto 432. Se trata de un MoE "estándar" pero más profundo que el control de referencia, sin bucle ni revisitación de capas: en el paper desempeña el papel de "control más profundo" frente a las variantes con revisitación de parámetros. El checkpoint se entrenó con el optimizador Muon (no con AdamW), una elección que el proyecto compara sistemáticamente en sus nueve diseños.

El entrenamiento se realizó desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet). No se documenta en la información disponible si hubo fases de RLHF, DPO u otro ajuste posterior; el modelo se describe explícitamente como base, no instruction-tuned. La innovación técnica destacable no está en el propio checkpoint, sino en el marco experimental del que forma parte: la comparación controlada entre profundidad, número de expertos, bucle de capas y optimizador para aislar el efecto de la revisitación de parámetros. El modelo requiere código personalizado (custom_code) para cargarse con transformers.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base.
- Modelado de lenguaje y continuación de texto; no está ajustado para seguir instrucciones ni para diálogo.
- Razonamiento y conocimiento general derivados del preentrenamiento sobre DCLM, sin evaluación publicada de tareas específicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan modos especiales (thinking, visión, audio) ni capacidades multimodales.

## Casos de uso

- Investigación sobre arquitecturas MoE: el modelo sirve como control profundo para estudiar el efecto de la revisitación de parámetros y del optimizador Muon, comparándolo con las otras ocho variantes de la familia LoopTitan.
- Experimentos de eficiencia de activación: con ~0.30B parámetros activos por token y 1.71B almacenados, es adecuado para estudiar el equilibrio entre capacidad y coste de cómputo en inferencia MoE.
- Reproducción de resultados académicos: permite replicar las métricas de BPB del paper sobre los splits held-out de DCLM y validar pipelines de evaluación.
- Fine-tuning supervisado como base: al ser un modelo base en inglés, puede servir de punto de partida para tareas de ajuste específicas (clasificación, extracción, generación de dominio) en entornos de investigación.
- Estudio comparativo de optimizadores: su entrenamiento con Muon lo convierte en una referencia para analizar diferencias de convergencia y calidad frente a variantes entrenadas con AdamW.
- Docencia y divulgación: modelo de tamaño contenido (6.8 GB de repo) que permite ilustrar el funcionamiento interno de un MoE con 42 expertos y activación dispersa en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre splits held-out de DCLM:

| Metrica | Valor |
|---|---|
| Test BPB | 0.963942 |
| Validation BPB | 0.965794 |
| Delta test frente al MoE estándar (Muon) | -10.43 mBPB |

Las semillas 43 y 44 de la misma configuración, no publicadas, alcanzan un test BPB de 0.963324 y 0.963299 respectivamente, ambas inferiores al valor de este checkpoint (semilla 42). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, los 1.71B parámetros ocupan aproximadamente 3.4 GB de pesos; con overhead de activaciones y caché KV conviene reservar entre 5 y 8 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con buen throughput; también válido en GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3070/4060 Ti en adelante) en bf16; en cuantizaciones de 8 o 4 bits cabría en GPUs de 4-6 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers con custom_code (requerido); no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, y la integración con estas herramientas requeriría conversión y adaptación del código personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-MoE12-Deep-1.3B-A0.3B-Muon | 1.71B (con embeddings) | ~0.30B | no disponible | MIT | Control profundo del estudio LoopTitan, entrenado con Muon |
| MoE estándar LoopTitan (referencia del paper) | no disponible | no disponible | no disponible | MIT | Base de comparación; el Deep mejora -10.43 mBPB en test |
| Variante "One more visit" (AdamW/Muon) | no disponible | no disponible | no disponible | MIT | Mejor resultado de la familia (-14.8 / -12.2 mBPB) |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse directamente como asistente conversacional ni para seguir instrucciones sin fine-tuning previo.
- Solo inglés: la model card declara únicamente el idioma inglés; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación y sesgos: al ser un modelo entrenado sobre DCLM sin filtrado adicional documentado, puede reproducir sesgos del corpus y generar contenido factualmente incorrecto.
- Entrenamiento limitado: 5.000 millones de tokens es un presupuesto pequeño para estándares actuales, lo que limita el conocimiento factual y la calidad general frente a modelos de mayor escala.
- Requiere custom_code: la carga con transformers depende de código personalizado del repositorio, lo que añade fricción de integración y riesgos de compatibilidad.
- Semilla única publicada: solo se libera la semilla 42; las semillas 43 y 44 obtienen mejores resultados pero no están disponibles, lo que limita la reproducibilidad completa.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval ni GSM8K, por lo que la evaluación práctica queda limitada a la métrica de BPB.
- Licencia MIT: permite uso comercial, pero al ser un modelo de investigación sin garantías de calidad, su uso en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE12-Deep-1.3B-A0.3B-Muon
- Página del proyecto LoopTitan: https://datamllab.github.io/LoopTitan/
- Repositorio de código: https://github.com/datamllab/LoopTitan
- Documentación: https://datamllab.github.io/LoopTitan/docs/
- Resultados de la fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Colección de modelos LoopTitan Phase 1: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Artículo: https://arxiv.org/abs/2611.34821
- Issue sobre semillas no publicadas: https://github.com/datamllab/LoopTitan/issues/328
