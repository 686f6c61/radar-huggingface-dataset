# NaturalScale/LoopTitan-Unrolled-1.3B-A0.2B-Muon

## Resumen

LoopTitan-Unrolled-1.3B-A0.2B-Muon es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NaturalScale dentro del proyecto de investigación LoopTitan. Se trata de un modelo base entrenado desde cero sobre 5.000 millones de tokens del corpus DCLM, sin ajuste por instrucciones. Forma parte de una familia de ocho diseños experimentales que comparan distintas variantes arquitectónicas de MoE con dos optimizadores (AdamW y Muon), y este checkpoint concreto corresponde al diseño "unrolled" (control sin revisita de parámetros) entrenado con Muon.

La relevancia del modelo es fundamentalmente investigadora: sirve para estudiar si la revisita de parámetros (looping) aporta ventajas medibles frente a un MoE estándar. Este checkpoint actúa como control no-revisitado del bucle de extremo de cadena, con 18 capas de anchura 1056, 88 expertos en las tres primeras y tres últimas capas y 44 en las doce intermedias, con tamaño oculto de experto 384 y sin parámetros compartidos entre visitas.

El modelo almacena 1.330 millones de parámetros sin contar embeddings y 1.650 millones incluyendo el embedding de entrada y la cabeza de salida, con 220 millones de parámetros activos por token. Está pensado para text-generation en inglés y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 18 capas, anchura 1056, diseno unrolled sin revisita de parametros |
| Parametros totales | 1.649.606.112 (incluye embedding de entrada y cabeza de salida); 1.330 millones sin embeddings |
| Parametros activos | 220 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 18 capas y anchura de 1056. La distribucion de expertos es heterogenea: 88 expertos en cada una de las tres primeras y tres ultimas capas, y 44 expertos en cada una de las doce capas intermedias, con un tamano oculto de experto de 384. El residual de las capas intermedias se escala por 0,5. Este checkpoint concreto es el "control unrolled": no comparte parametros entre visitas y sirve como referencia frente a las variantes con bucle de parametros del proyecto LoopTitan.

El entrenamiento se realizo desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet), usando el optimizador Muon. No es un modelo ajustado por instrucciones ni se reporta RLHF o DPO. El modelo requiere codigo personalizado (custom_code) para cargarse con transformers.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base.
- Modelado de lenguaje y estimacion de probabilidad de texto (metrica BPB sobre DCLM).
- No dispone de ajuste por instrucciones, por lo que no sigue instrucciones de forma fiable sin adaptacion adicional.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre arquitecturas MoE: sirve como control no-revisitado para comparar el efecto del looping de parametros frente a un MoE estandar en experimentos academicos.
- Estudio comparativo de optimizadores: permite contrastar el comportamiento de Muon frente a AdamW en el mismo diseno arquitectonico, ya que la familia incluye ambos checkpoints.
- Evaluacion de eficiencia de parametros activos: con 220 millones activos por token, es util para medir el equilibrio entre capacidad total y coste computacional en inferencia.
- Fine-tuning como base para tareas de dominio: al ser un modelo base en ingles, puede ajustarse posteriormente para clasificacion, resumen u otras tareas especificas.
- Reproduccion de resultados de investigacion: el checkpoint permite reproducir las metricas BPB reportadas en el paper sobre los splits held-out de DCLM.
- Experimentos de destilacion o inicializacion: su tamano moderado (1,65 mil millones de parametros totales) lo hace manejable como punto de partida en pipelines de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre splits held-out de mlfoundations/dclm-baseline-1.0-parquet:

| Metrica | Valor |
|---|---:|
| Test BPB | 0,971043 |
| Validation BPB | 0,972988 |
| Delta test frente a MoE estandar (Muon) | -3,33 mBPB |

Segun la model card, este diseno "unrolled" con Muon mejora en 3,33 miliBPB al MoE estandar con Muon. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 6,6 GB en safetensors; en precision completa (fp16/bf16) se requiere aproximadamente 3,3 GB solo para pesos, mas overhead de activaciones y cache KV. En cuantizacion de 8 bits rondaria 1,7 GB y en 4 bits alrededor de 0,9 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cabe en GPU de consumo como RTX 3090 o RTX 4090 en fp16; para mayor throughput en produccion, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en precision reducida.
- Opciones de despliegue: transformers con custom_code (requerido); vLLM, llama.cpp, Ollama y TGI no estan confirmados como compatibles dado el uso de codigo personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-Unrolled-1.3B-A0.2B-Muon | 1,65 B | 0,22 B | no disponible | MIT | Control unrolled, Muon |
| LoopTitan (variante con bucle) | no disponible | no disponible | no disponible | MIT | Misma familia, con revisita de parametros |
| MoE estandar de la familia LoopTitan | no disponible | no disponible | no disponible | MIT | Referencia base de la comparativa del paper |

No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y puede generar texto incoherente en dialogos.
- Entrenado solo con 5.000 millones de tokens, un volumen muy reducido frente a modelos de produccion, lo que limita su calidad general.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion elevado por su naturaleza de modelo base de escala pequena.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre DCLM puede heredar sesgos del corpus web.
- Requiere codigo personalizado para cargarse, lo que puede complicar el despliegue en herramientas estandar.
- Licencia MIT permite uso comercial, pero al ser un modelo de investigacion su calidad en produccion es limitada.
- Los resultados de benchmarks son declarados por el autor y no estan verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-Unrolled-1.3B-A0.2B-Muon
- Paper: https://arxiv.org/abs/2611.34821
- Pagina del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de codigo: https://github.com/datamllab/LoopTitan
- Documentacion: https://datamllab.github.io/LoopTitan/docs/
- Resultados de la fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Coleccion de modelos LoopTitan Phase 1: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
