# NaturalScale/LoopTitan-MoE12-2xExperts-2.6B-A0.2B-Muon

## Resumen

LoopTitan-MoE12-2xExperts-2.6B-A0.2B-Muon es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NaturalScale en el marco del proyecto LoopTitan, una iniciativa de investigacion centrada en el estudio de arquitecturas con parametros revisitados en modelos MoE. El modelo se entrena desde cero sobre 5.000 millones de tokens del corpus DCLM y se publica como modelo base, sin ajuste por instrucciones, con el objetivo de servir como banco de pruebas reproducible para la investigacion en arquitecturas MoE.

La arquitectura consta de 12 capas con anchura 1280, 128 expertos por capa y tamano oculto de experto 432, lo que da lugar a 2.590 millones de parametros sin embeddings (2.980 millones contando embedding de entrada y cabeza de salida) y aproximadamente 200 millones de parametros activos por token. Esta variante concreta, denominada "2x experts" en el paper, duplica el numero de expertos respecto al MoE estandar y se entrena con el optimizador Muon.

Su relevancia es fundamentalmente investigadora: forma parte de una familia de ocho disenos experimentales (cada uno entrenado con AdamW y con Muon) que permiten comparar el efecto de distintas decisiones arquitectonicas sobre la perplejidad medida en bits por byte (BPB). No esta pensado para uso en produccion conversacional ni como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (12 capas, anchura 1280, 128 expertos por capa, experto oculto 432) |
| Parametros totales | 2.981.564.160 (2.59B sin embeddings; 2.98B con embedding de entrada y cabeza de salida) |
| Parametros activos | 0.20B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 12 capas con anchura 1280 y 128 expertos por capa, cada uno con tamano oculto 432. La variante "2x experts" duplica el numero de expertos respecto al MoE estandar de referencia del proyecto LoopTitan, manteniendo un regimen de activacion dispersa que resulta en unos 200 millones de parametros activos por token. El modelo se entrena desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet), en una sola fase de preentrenamiento sin ajuste por instrucciones ni alineamiento posterior.

La innovacion metodologica principal es el uso del optimizador Muon en lugar de AdamW, y la comparacion sistematica entre ambos dentro de la familia LoopTitan. El paper "LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?" estudia el efecto de revisitar parametros (looping) en arquitecturas MoE, y esta variante concreta es uno de los ocho disenos experimentales publicados. El modelo requiere codigo personalizado (custom_code) para cargarse con transformers.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base.
- Modelado de lenguaje y calculo de perplejidad (BPB) sobre corpus de texto.
- Razonamiento de siguiente token sin ajuste instructivo: no sigue instrucciones de forma fiable sin fine-tuning.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en arquitecturas MoE: el modelo sirve como punto de comparacion reproducible frente al MoE estandar y las otras seis variantes de la familia LoopTitan, con metricas BPB publicadas sobre splits held-out de DCLM.
- Estudio del optimizador Muon: permite analizar el efecto del optimizador sobre la convergencia y la calidad final en un regimen de 5.000 millones de tokens, comparando directamente con la variante entrenada con AdamW.
- Experimentos de escalado de expertos: al duplicar el numero de expertos respecto al MoE estandar, es util para medir el rendimiento de arquitecturas con mayor granularidad de expertos manteniendo parametros activos bajos.
- Base para fine-tuning academico: al ser un modelo base de licencia MIT y solo 2.98B parametros, puede ajustarse en tareas concretas de investigacion en entornos con recursos limitados.
- Evaluacion de tecnicas de cuantizacion y despliegue: su tamano moderado permite probar pipelines de inferencia y cuantizacion sobre un MoE de activacion dispersa.
- Reproduccion de resultados cientificos: el codigo, la documentacion y los resultados de la fase 1 estan publicados, lo que facilita replicar los experimentos del paper.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre splits held-out de mlfoundations/dclm-baseline-1.0-parquet:

| Metrica | Valor |
|---|---|
| Test BPB | 0.964525 |
| Validation BPB | 0.966379 |
| Delta test vs MoE estandar (Muon) | -9.85 mBPB |

En la comparativa interna de la familia LoopTitan (test mBPB frente al MoE estandar, por optimizador), esta variante de doble numero de expertos obtiene -14.3 mBPB con AdamW y -9.9 mBPB con Muon. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 11.9 GB en safetensors; en fp16 se requieren aproximadamente 6 GB solo para pesos, mas overhead de activaciones y cache KV. En cuantizacion de 8 bits cabria en torno a 3-4 GB y en 4 bits alrededor de 2 GB, aunque no se documentan recetas oficiales de cuantizacion.
- GPU recomendadas: el modelo cabe en GPUs de consumo con 8-12 GB de VRAM en fp16; para entrenamiento o fine-tuning se recomienda A100 o H100 por el soporte de codigo personalizado y la gestion de expertos.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070 o superiores, siempre que la implementacion del MoE sea compatible.
- Opciones de despliegue: transformers con custom_code (requerido); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-MoE12-2xExperts-2.6B-A0.2B-Muon | 2.98B | 0.20B | no disponible | MIT | Modelo base de investigacion, 5B tokens DCLM |
| MoE estandar LoopTitan (referencia) | no disponible | no disponible | no disponible | MIT | Linea base interna del paper, mismo regimen de entrenamiento |
| Otras variantes LoopTitan Phase 1 | no disponible | no disponible | no disponible | MIT | Siete disenos adicionales con AdamW y Muon |
| Modelos MoE de proposito general de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de comparaciones publicadas en la informacion |

La comparacion directa con modelos MoE comerciales o de proposito general no esta disponible en la informacion proporcionada; el modelo esta disenado como referencia cientifica dentro de su propia familia.

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo: no sigue instrucciones ni mantiene conversaciones de forma fiable sin fine-tuning.
- Solo declara soporte de ingles; el rendimiento en otros idiomas no esta caracterizado.
- Entrenado unicamente con 5.000 millones de tokens, muy por debajo de los regimenes de produccion, por lo que su calidad general sera limitada.
- Riesgo elevado de alucinacion y de generar contenido incoherente o factualmente incorrecto.
- No se documentan sesgos especificos, pero al entrenarse sobre DCLM puede heredar sesgos del corpus web.
- La longitud de contexto no esta documentada, lo que impide planificar su uso en tareas de contexto largo.
- Requiere codigo personalizado para cargarse con transformers, lo que puede limitar la compatibilidad con herramientas de despliegue estandar.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados.

## Enlaces

- Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE12-2xExperts-2.6B-A0.2B-Muon
- Paper: https://arxiv.org/abs/2611.34821
- Repositorio de codigo: https://github.com/datamllab/LoopTitan
- Documentacion: https://datamllab.github.io/LoopTitan/docs/
- Pagina del proyecto: https://datamllab.github.io/LoopTitan/
- Resultados de la fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Coleccion de modelos: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Dataset: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
