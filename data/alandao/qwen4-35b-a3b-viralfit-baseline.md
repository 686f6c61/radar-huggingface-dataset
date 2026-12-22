# alandao/qwen4-35b-a3b-viralfit-baseline

## Resumen

`alandao/qwen4-35b-a3b-viralfit-baseline` es un adaptador LoRA publicado por el usuario alandao sobre el modelo base `Qwen/Qwen4-35B-A3B`, un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales. El adaptador se ha entrenado mediante rejection-sampling fine-tuning (RFT) con best-of-4 sobre una senal de recompensa denominada "Baseline ViralFit", un modelo lineal de cinco caracteristicas (desviacion estandar de longitud de frase, numero de tokens, numero de caracteres, numero de parrafos y ratio de diversidad lexica) que puntua de 0 a 100 la calidad estilistica de publicaciones para Facebook en vietnamita.

El objetivo declarado es ajustar el estilo de redaccion del modelo para la generacion de posts de tecnologia en vietnamita siguiendo la voz de un canal concreto, sin recurrir a listas de palabras clave ni checklists de canal en la recompensa. El adaptador es relevante como caso practico de RFT con LoRA sobre un modelo MoE grande, y porque documenta con detalle el proceso de entrenamiento, los resultados frente al modelo base y los modos de fallo (fuga de caracteres CJK en texto vietnamita, sobreajuste tras la tercera etapa).

El repositorio ocupa 3,8 GB y contiene unicamente los pesos del adaptador en formato safetensors, no un modelo fusionado. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer; adaptador LoRA sobre el modelo base |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); 941.916.160 parametros entrenables en el adaptador |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencias empaquetadas de 2048 tokens) |
| Tipos de cuantizacion | El adaptador se entrena sobre el GGUF UD-Q4_K_XL (4 bits) del modelo base; no se distribuye GGUF fusionado |
| Idiomas soportados | Vietnamita (objetivo del ajuste); el modelo base no especifica idiomas en la informacion disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen4-35B-A3B`, un modelo MoE de 35B parametros. El LoRA tiene rango 16, alpha 16 y dropout 0, con la lista de modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_z, out_proj`, que Unsloth expande a LoRA de expertos fusionados, resultando en 941.916.160 parametros entrenables. El entrenamiento parte del GGUF `unsloth/Qwen4-35B-A3B-GGUF` UD-Q4_K_XL en 4 bits con offload de 28 capas en una GPU Colab L4.

El proceso de datos es RFT con best-of-4: se generan 4 muestras por cada uno de 20 briefs de RL con el modelo base (temperatura 0,95, top_p 0,95, max_new 380). La recompensa es `Baseline percentile/100 × guards`, donde los guards penalizan longitudes extremas (menos de 150 tokens ×0,5; mas de 3500 ×0,7), repeticion de 4-gramas, presencia de URL (−0,15), ratio de diacriticos vietnamitas, mas de 6 emojis (−0,1) y cualquier caracter CJK (×0,3). Solo se acepta la mejor muestra por brief si esta libre de CJK, obteniendo 20 ganadores con Baseline medio de 88,4. El SFT se realizo en dos etapas: 10 epocas con LR 1e-4 coseno (loss 2,23 a 1,56, sin desplazamiento medible) y 20 epocas adicionales con LR 5e-5 (loss 1,56 a 0,91), totalizando 30 epocas. Se uso empaquetado a 2048, batch por dispositivo 1, acumulacion de gradiente 8, AdamW de 8 bits y gradient checkpointing. Una tercera etapa de 20 epocas adicionales (loss 0,55) sobreajusto y no se publica.

## Capacidades

- Generacion de texto en vietnamita con estilo de publicacion para Facebook (posts de tecnologia).
- Ajuste de estilo guiado por una metrica cuantitativa de cinco caracteristicas (longitud de frase, tokens, caracteres, parrafos, diversidad lexica).
- Capacidades heredadas del modelo base Qwen4-35B-A3B: razonamiento, codigo, matematicas y conocimiento general, aunque no se detallan en la informacion proporcionada.
- Soporte de chat template con `enable_thinking=False` (etiquetas think desactivadas en la evaluacion).
- Reduccion de fuga de caracteres CJK en texto vietnamita: 6 de 60 publicaciones frente a 12 de 60 del modelo base.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Generacion de publicaciones para canales de Facebook en vietnamita: el adaptador produce posts completos a partir de un brief siguiendo la voz de un canal concreto, con una puntuacion Baseline media de 84,77 frente a 82,88 del modelo base en 60 briefs de evaluacion.
- Automatizacion editorial de contenido tecnologico: permite generar borradores de posts con estructura y longitud controladas, ya que la recompensa penaliza longitudes extremas y repeticiones.
- Evaluacion de tecnicas de RFT sobre modelos MoE grandes: el adaptador sirve como referencia reproducible de un pipeline LoRA + rejection sampling con recompensa programatica, documentado con scripts de scorer y reward.
- Prototipado de ajuste de estilo con LoRA de bajo rango: con 941M parametros entrenables y entrenamiento en una GPU L4 de Colab, es un caso de bajo coste para experimentar con adaptadores sobre modelos de 35B.
- Filtrado de calidad estilistica en pipelines de generacion: el scorer Baseline (port en Python con 0 discrepancias frente al oraculo TypeScript en 300 textos) puede integrarse como metrica de control de calidad en produccion.
- Investigacion sobre mitigacion de mezcla de idiomas: el adaptador documenta una reduccion del 50% en la emision de caracteres Han en texto vietnamita, util para estudiar fugas de idioma en modelos multilingues.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 60 briefs retenidos (T=0,7, top_p=0,9, max_new=380):

| Modelo | Baseline percentile | Strong% (>=75) | Checklist legacy /16 | Overall (50/50) | Filas CJK | VMLU 744 |
|---|---:|---:|---:|---:|---:|---:|
| Base Qwen4 | 82,88 | 86,7% | 11,77 | 78,21 | 12/60 | 73,66% |
| + old SFT | 60,47 | 28,3% | 12,13 | 68,15 | 0/60 | 74,33% |
| + old RL (checklist legacy) | 63,12 | 30,0% | 12,42 | 70,36 | 0/60 | 74,60% |
| **Este adaptador (Baseline RFT)** | **84,77** | **90,0%** | 11,82 | **79,31** | **6/60** | 73,66% |
| RFT 40 epocas (no publicado, dev) | 83,78 | 85,0% | 11,90 | 79,08 | 12/60 | 74,87% |

El autor senala que la mejora de +1,89 en Baseline frente al modelo base tiene un intervalo de confianza bootstrap del 95% de [−0,5, +4,3] con 36 victorias, 24 derrotas y 0 empates en comparacion pareada, por lo que es positiva pero no estadisticamente significativa con 60 briefs. El checklist legacy permanece practicamente igual (11,82 frente a 11,77) y VMLU 744 zero-shot no cambia (73,66%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 35B en 4 bits (UD-Q4_K_XL) requiere aproximadamente 20-25 GB de VRAM si se carga completo, y el entrenamiento se realizo con offload de 28 capas en una GPU L4 de 16 GB.
- GPU recomendadas: el entrenamiento se ejecuto en Colab L4; para inferencia sin offload se necesitan GPUs de 24 GB o mas (RTX 4090, A100 40/80 GB, H100).
- Cabe en GPU de consumo: si, con cuantizacion 4 bits y offload de capas en GPUs de 16-24 GB; no se proporcionan mediciones concretas.
- Opciones de despliegue: Unsloth con `FastLanguageModel.from_pretrained` cargando el GGUF base UD-Q4_K_XL y el adaptador; no se documentan otras opciones como vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alandao/qwen4-35b-a3b-viralfit-baseline` | 35B (MoE), 941M entrenables | No disponible | Baseline 84,77; VMLU 73,66% | Apache 2.0 | Adaptador LoRA en HF (18 descargas) |
| Base `Qwen/Qwen4-35B-A3B` | 35B (MoE) | No disponible | Baseline 82,88; VMLU 73,66% | No disponible en la informacion | Modelo base en HF |
| + old SFT (mencionado en la model card) | 35B (MoE) | No disponible | Baseline 60,47; VMLU 74,33% | No disponible | No publicado como repo independiente |
| + old RL con checklist legacy | 35B (MoE) | No disponible | Baseline 63,12; VMLU 74,60% | No disponible | No publicado como repo independiente |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo run, 20 briefs de RL y 60 briefs de evaluacion: la mejora de +1,89 en Baseline esta dentro del ruido estadistico (IC 95% [−0,5, +4,3]).
- La fuga de caracteres CJK se reduce (6/60) pero no se elimina; el autor recomienda anadir al system prompt una instruccion explicita para escribir solo en vietnamita sin caracteres Han.
- La metrica Baseline esta dominada por la longitud y la varianza de longitud de frase; los guards de la recompensa limitan el padding pero no lo eliminan.
- No se distribuye un GGUF fusionado; el adaptador debe aplicarse sobre el GGUF base, lo que anade complejidad de despliegue.
- La tercera etapa de entrenamiento (40 epocas totales) sobreajusto: la ganancia de Baseline bajo a +0,90 y la fuga CJK volvio a 12/60, por lo que no se publica.
- El adaptador esta especializado en un dominio muy concreto (posts de Facebook en vietnamita sobre tecnologia) y puede degradar el rendimiento en otras tareas o idiomas respecto al modelo base.
- La licencia Apache 2.0 aplica al adaptador; el modelo base Qwen4-35B-A3B tiene su propia licencia, no detallada en la informacion disponible, que debe verificarse antes de uso comercial.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/alandao/qwen4-35b-a3b-viralfit-baseline
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base usado en entrenamiento: `unsloth/Qwen4-35B-A3B-GGUF` (UD-Q4_K_XL)
- Datos (privado, mencionado en la model card): `alandao/qwen4-viralfit-data`
- Artefactos de benchmark (mencionado): `alandao/qwen4-viralfit-benchmarks` (carpeta `baseline-rft/`)
- Repositorio de desarrollo (mencionado): `alandao/qwen4-viralfit-dev` (`lora_base_v2exp2/`)
