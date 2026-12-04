# NaturalScale/LoopTitan-MoE12-1.3B-A0.2B-AdamW

## Resumen

LoopTitan-MoE12-1.3B-A0.2B-AdamW es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NaturalScale en el marco del proyecto LoopTitan, una iniciativa de investigacion centrada en arquitecturas con reutilizacion de parametros. El modelo se entrena desde cero sobre 5.000 millones de tokens del corpus DCLM y se publica como modelo base, no ajustado a instrucciones. Su interes principal es que sirve como referencia de control dentro de un estudio comparativo de ocho disenos arquitectonicos y dos optimizadores (AdamW y Muon), documentado en el paper "LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?".

La arquitectura es un transformer MoE estandar de 12 capas con anchura 1280, 64 expertos por capa, tamano oculto de experto 432 y enrutamiento top-8. Almacena 1,32 mil millones de parametros sin contar embeddings y 1,71 mil millones incluyendo la matriz de entrada y la cabeza de salida (la cifra que muestra Hugging Face), con 0,20 mil millones de parametros activos por token. Esta configuracion lo situa como un modelo pequeno de investigacion, adecuado para experimentar con enrutamiento disperso y eficiencia computacional en hardware modesto.

El modelo es relevante ahora porque forma parte de una familia disenada para aislar el efecto de distintas decisiones de diseno (expertos mas finos, mayor profundidad con menor anchura, disposicion de expertos, desenrollado de capas, bucles de reutilizacion y duplicacion de expertos) bajo dos optimizadores distintos. La variante publicada aqui corresponde al diseno de control de MoE estandar con AdamW, lo que la convierte en la linea base contra la que se miden las demas variantes del release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 12 capas, anchura 1280, 64 expertos por capa, top-8, tamano oculto de experto 432 |
| Parametros totales | 1.706.561.280 (1,71B con embeddings); 1,32B sin embeddings |
| Parametros activos | 0,20B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo sigue el patron de un transformer con capas de mezcla de expertos: 12 bloques con anchura de 1280 dimensiones, cada uno con 64 expertos de tamano oculto 432 y enrutamiento top-8, de modo que solo una fraccion de los parametros se activa por token. La nomenclatura del release indica que se trata del diseno de "MoE estandar" dentro de la familia LoopTitan, es decir, la variante de control sin las modificaciones estructurales que exploran las otras siete configuraciones (expertos mas finos, mayor profundidad y menor anchura, reordenacion de expertos, desenrollado de capas, bucles de reutilizacion de parametros y duplicacion del numero de expertos).

El entrenamiento se realiza desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet), con el optimizador AdamW. No se menciona en la informacion disponible ninguna fase de RLHF, DPO u otro ajuste por preferencias; el modelo se distribuye como base model sin instrucciones. La innovacion tecnica del proyecto LoopTitan no reside en esta variante concreta, sino en el marco experimental comparativo: el paper estudia que aporta la reutilizacion de parametros (revisitar capas) en un MoE, y esta publicacion actua como referencia para medir esas diferencias en bits por byte (BPB) sobre el mismo corpus.

## Capacidades

- Generacion de texto autoregresiva en ingles, como modelo base de lenguaje.
- Modelado de lenguaje y continuacion de texto; no es un modelo conversacional ajustado.
- Razonamiento y conocimiento general limitados por su tamano (1,32B sin embeddings) y por el volumen de entrenamiento (5.000 millones de tokens).
- Capacidad de codigo y matematicas: no documentada de forma especifica en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en arquitecturas MoE: el modelo sirve como linea base de control para comparar el efecto de modificaciones estructurales (mas expertos, mayor profundidad, bucles de reutilizacion) bajo el mismo corpus y presupuesto de entrenamiento, midiendo diferencias en BPB.
- Experimentos de eficiencia computacional: con 0,20B parametros activos por token, permite estudiar el equilibrio entre coste de inferencia y calidad en entornos con recursos limitados, comparando frente a modelos densos de tamano similar.
- Reproduccion de resultados academicos: al estar entrenado sobre DCLM con una receta documentada, facilita la replicacion de los experimentos del paper LoopTitan y la extension a nuevas variantes.
- Fine-tuning especifico de dominio: al ser un modelo base con licencia MIT, puede ajustarse sobre corpus especializados (legal, medico, tecnico) para tareas de continuacion de texto o clasificacion mediante la cabeza de lenguaje.
- Prototipado de sistemas de enrutamiento de expertos: util para probar tecnicas de balanceo de carga, analisis de activacion de expertos y visualizacion de patrones de enrutamiento en top-8.
- Evaluacion de tecnicas de cuantizacion y despliegue: sirve como banco de pruebas para medir el impacto de la cuantizacion en modelos MoE pequenos, aunque el repo no incluya pesos cuantizados de serie.
- Educacion y docencia: modelo de tamano manejable para explicar el funcionamiento interno de un MoE, sus matrices de enrutamiento y el calculo de parametros activos frente a totales.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son metricas de modelado de lenguaje sobre particiones reservadas de DCLM. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Test BPB (DCLM held-out) | 0,999533 |
| Validation BPB (DCLM held-out) | 1,001293 |
| Delta test frente a MoE estandar (AdamW) | +0,00 mBPB (referencia) |

En el contexto del release, esta variante es la referencia: el resto de disenos reportan mejoras relativas en test mBPB frente a ella (expertos mas finos -4,2; mas profundo y estrecho -6,9; disposicion de expertos -5,9; desenrollado -8,9; el bucle -9,0; una visita mas -14,8; el doble de expertos -14,3, todos con AdamW).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en FP16/BF16, el modelo completo ocupa aproximadamente 3,4 GB (1,71B parametros x 2 bytes); en FP32, unos 6,8 GB, coincidiendo con el tamano del repo. En cuantizacion de 8 bits, alrededor de 1,7 GB; en 4 bits, alrededor de 0,9 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM puede alojar el modelo en BF16 o FP16; para cuantizaciones de 4-8 bits basta con 4-6 GB. Para entrenamiento o fine-tuning se recomienda A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: transformers con custom_code (requerido por la arquitectura MoE personalizada); vLLM, llama.cpp, Ollama y TGI no estan confirmados como compatibles en la informacion disponible, dado que el modelo depende de codigo personalizado.
- Latencia y throughput estimados: no disponibles. Al activar solo 0,20B parametros por token, el coste computacional por token es bajo, pero el cuello de botella puede estar en el enrutamiento y en el movimiento de pesos del conjunto completo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar que permitan una comparacion de rendimiento fiable con otros modelos. La comparacion estructural con alternativas de la misma categoria se presenta a continuacion con los datos disponibles de cada modelo.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-MoE12-1.3B-A0.2B-AdamW | 1,71B (con embeddings) | 0,20B | no disponible | MIT | Base model, 5B tokens DCLM, foco en investigacion de reutilizacion de parametros |
| Modelos MoE pequenos tipo Qwen1.5-MoE / DeepSeek-MoE (referencia de categoria) | orden de 2-16B | no disponible en esta ficha | no disponible | variable | No hay datos comparativos verificados en la informacion proporcionada |
| Modelos densos de ~1,3B (referencia de categoria) | ~1,3B | 1,3B (todos activos) | no disponible | variable | Comparacion estructural: el MoE activa menos parametros por token, pero no hay datos de calidad comparables |

No se han publicado resultados de benchmarks estandar en la informacion disponible que permitan establecer una comparativa de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Modelo base sin ajuste a instrucciones: no sigue ordenes de forma fiable ni mantiene conversaciones coherentes sin fine-tuning o prompting adecuado.
- Entrenado solo con 5.000 millones de tokens, un volumen muy inferior al de los modelos de produccion; su conocimiento del mundo y su calidad de generacion son limitados.
- Solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion alto por su tamano y por la ausencia de ajuste por preferencias.
- No se documentan sesgos especificos, pero al entrenarse sobre DCLM hereda los sesgos presentes en datos web filtrados.
- La longitud de contexto no esta especificada, lo que impide planificar su uso en tareas de contexto largo.
- Requiere codigo personalizado (custom_code) para cargarse en transformers, lo que puede complicar el despliegue en frameworks estandar y en produccion.
- Aunque la licencia MIT permite uso comercial, la falta de benchmarks y de ajuste a instrucciones hace desaconsejable su uso directo en produccion sin evaluacion previa y fine-tuning.
- El modelo esta pensado como artefacto de investigacion; su valor esta en la comparacion controlada con las otras variantes del release, no en el rendimiento absoluto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE12-1.3B-A0.2B-AdamW
- Paper: https://arxiv.org/abs/2611.34821
- Pagina del proyecto LoopTitan: https://datamllab.github.io/LoopTitan/
- Documentacion: https://datamllab.github.io/LoopTitan/docs/
- Resultados de la fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Repositorio de codigo: https://github.com/datamllab/LoopTitan
- Coleccion de modelos LoopTitan Phase 1: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
