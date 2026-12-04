# NaturalScale/LoopTitan-MoE12-2xExperts-2.6B-A0.2B-AdamW

## Resumen

LoopTitan-MoE12-2xExperts-2.6B-A0.2B-AdamW es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NaturalScale dentro del proyecto de investigacion LoopTitan, cuyo objetivo es estudiar que aporta la reutilizacion de parametros (parameter revisit) en arquitecturas MoE. El modelo se entrena desde cero sobre 5.000 millones de tokens del corpus DCLM y constituye un modelo base, no ajustado por instrucciones, pensado como banco de pruebas para investigacion sobre disenos de MoE y optimizadores.

La arquitectura es un transformer MoE estandar con el doble de expertos: 12 capas, anchura 1280, 128 expertos por capa y tamano oculto de experto 432. Almacena 2.590 millones de parametros sin embeddings (2.980 millones contando el embedding de entrada y la cabeza de salida, que es la cifra que muestra Hugging Face) y activa 200 millones de parametros por token. Se publica junto a otras siete variantes de diseno del mismo estudio, cada una entrenada con AdamW y con Muon.

Su relevancia es fundamentalmente cientifica: forma parte de una comparativa controlada de ocho disenos de MoE (expertos mas finos, mas profundo y estrecho, distribucion de expertos, desenrollado, bucle, una visita extra y el doble de expertos) que mide el impacto de cada decision de diseno en bits por byte (BPB) sobre DCLM. No es un modelo orientado a produccion ni a tareas conversacionales, sino una pieza reproducible para investigar la relacion entre capacidad, computo activo y calidad de modelado del lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 12 capas, anchura 1280, 128 expertos por capa, experto de tamano oculto 432 |
| Parametros totales | 2.981.564.160 (2,98 B, incluyendo embeddings); 2,59 B sin embeddings |
| Parametros activos | 0,20 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles; declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado `moeloop`) |

## Arquitectura y entrenamiento

El modelo sigue el diseno "MoE-12 + 2x experts" del paper LoopTitan: un transformer de 12 capas con anchura 1280 y una capa MoE de 128 expertos por bloque, cada uno con tamano oculto 432, lo que duplica el numero de expertos respecto al MoE estandar de referencia del estudio. El modelo activa aproximadamente 0,20 B de parametros por token, lo que lo situa en la categoria de modelos con computo activo muy bajo y gran capacidad almacenada. Requiere codigo personalizado (`moeloop`) para cargarse con transformers.

El entrenamiento se realizo desde cero sobre 5.000 millones de tokens del dataset `mlfoundations/dclm-baseline-1.0-parquet`, usando el optimizador AdamW (esta variante concreta; el estudio tambien publica la version equivalente con Muon). No se menciona ajuste por instrucciones, RLHF ni DPO: es un modelo base. La innovacion principal del trabajo no es una tecnica de atencion o decodificacion, sino el estudio sistematico de la reutilizacion de parametros y del reparto de expertos, comparando ocho disenos bajo dos optimizadores y midiendo la ganancia en BPB frente al MoE estandar.

## Capacidades

- Modelado de lenguaje y generacion de texto en ingles (modelo base, sin ajuste conversacional).
- Razonamiento de siguiente token sobre corpus web de alta calidad (DCLM).
- Capacidad de continuacion y completado de texto; no se declara soporte de chat ni de instrucciones.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se declaran modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre arquitecturas MoE: sirve como punto de comparacion reproducible frente al MoE estandar y a las otras siete variantes del estudio, gracias a sus resultados de BPB publicados sobre DCLM.
- Estudio de optimizadores: al existir una variante gemela entrenada con Muon, permite aislar el efecto del optimizador (AdamW frente a Muon) manteniendo fijos datos y arquitectura.
- Experimentos de eficiencia computacional: con solo 0,20 B de parametros activos por token, es util para medir latencia y throughput en entornos con recursos limitados frente a modelos densos de tamano comparable.
- Analisis de escalado de expertos: permite estudiar como afecta duplicar el numero de expertos por capa (128 frente al MoE estandar) a la calidad de modelado del lenguaje.
- Generacion de texto base y evaluacion de perplejidad/BPB: adecuado para pipelines de evaluacion de modelos de lenguaje sobre dominios web.
- Docencia y formacion: modelo pequeno y de licencia MIT que se puede entrenar y ejecutar en laboratorios academicos para ilustrar el funcionamiento interno de un MoE.
- Base para ajuste fino posterior: al ser un modelo base con licencia permisiva, puede servir de punto de partida para experimentos de fine-tuning en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre particiones held-out de `mlfoundations/dclm-baseline-1.0-parquet`:

| Metrica | Valor | Comparacion |
|---|---|---|
| Test BPB | 0,985241 | -14,29 mBPB frente al MoE estandar (AdamW) |
| Validation BPB | 0,986998 | no disponible |

En el conjunto de ocho disenos del estudio, esta variante ("Twice the experts") es la que logra la mayor mejora con AdamW (-14,3 mBPB), seguida de cerca por "One more visit" (-14,8 mBPB con AdamW). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 11,9 GB en safetensors (fp32/bf16 segun configuracion); en bf16 se necesitan aproximadamente 6 GB solo para pesos, mas memoria para activaciones y cache. En cuantizacion de 8 bits cabria en torno a 3 GB y en 4 bits en torno a 1,5-2 GB, aunque no se declaran cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100/H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB o superiores en bf16, y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers con codigo personalizado (`moeloop`); no se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-MoE12-2xExperts-2.6B-A0.2B-AdamW | 2,98 B | 0,20 B | no disponible | MIT | MoE de investigacion, 5 B tokens DCLM |
| MoE estandar del estudio LoopTitan | no disponible | no disponible | no disponible | MIT | Referencia base del paper (AdamW/Muon) |
| Variante LoopTitan con Muon | 2,98 B | 0,20 B | no disponible | MIT | Mismo diseno, optimizador Muon |

No se dispone de comparaciones con modelos de proposito general de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no es adecuado para uso conversacional directo sin fine-tuning.
- Entrenado solo con 5.000 millones de tokens, muy por debajo de los modelos de produccion; la calidad de generacion sera limitada.
- Solo ingles declarado; no hay soporte multilingue verificado.
- Riesgo elevado de alucinacion y de generar contenido incoherente en tareas abiertas.
- Posibles sesgos heredados del corpus DCLM (texto web), no evaluados en la model card.
- Resultados de BPB declarados por el autor y marcados como no verificados.
- Requiere codigo personalizado (`moeloop`); puede no funcionar con herramientas estandar de inferencia.
- Licencia MIT permisiva para uso comercial, pero el modelo no esta pensado ni validado para produccion.
- Longitud de contexto no documentada; no se debe asumir una ventana larga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE12-2xExperts-2.6B-A0.2B-AdamW
- Paper: https://arxiv.org/abs/2611.34821
- Pagina del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de codigo: https://github.com/datamllab/LoopTitan
- Documentacion: https://datamllab.github.io/LoopTitan/docs/
- Resultados Phase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Coleccion de modelos: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Dataset: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
