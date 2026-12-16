# fadimarayati/triloom-psialign-grpo

## Resumen

Triloom PsiAlign (variante GRPO) es un modelo de transformer especializado en diseno de secuencias de ARN codificantes (CDS) para ARNm con N1-metilpseudouridina (m¹Ψ), desarrollado por el usuario fadimarayati dentro del proyecto Triloom Bio. El modelo parte de una arquitectura RoPE + GQA + SwiGLU condicionada por codones y ha sido post-entrenado mediante RLVR (GRPO) y DPO con adaptadores PEFT LoRA, alineado contra un verificador de funcion de particion de McCaskill para m¹Ψ y un validador de fabricacion por transcripcion in vitro (IVT).

El problema que aborda es la optimizacion de codones sinonimos en ARNm terapeuticos: maximizar la expresion (CAI, estructura del Kozak, energia libre de plegamiento) manteniendo la proteina traducida intacta y cumpliendo restricciones fisicas verificables. La relevancia actual radica en su enfoque RLVR con recompensas derivadas de un verificador fisico exacto, que eleva la tasa de aprobacion de la puerta IVT del 50 % (SFT base) al 100 % (GRPO + LoRA) en el conjunto de test held-out.

El repositorio ocupa 0.0 GB, no registra descargas ni likes, y no declara idiomas soportados. El alcance del recuento de parametros no esta verificado, por lo que no se infiere tamano de pesos ni VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con RoPE, GQA y SwiGLU, condicionado por codones (RNA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (PyTorch eager y ONNX Runtime); INT8 dinamico (ONNX Runtime) |
| Idiomas soportados | no disponible (modelo de dominio biologico, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors; exportacion ONNX Runtime |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo con atencion RoPE, Grouped Query Attention (GQA) y MLP SwiGLU, especializado en generar secuencias de codones de ARN. El post-entrenamiento se realiza con adaptadores PEFT LoRA sobre una base SFT entrenada con maxima verosimilitud (MLE). La alineacion combina DPO y RLVR mediante GRPO, usando como recompensa un verificador fisico que calcula la funcion de particion de McCaskill para m¹Ψ y comprueba restricciones de fabricacion IVT.

El pipeline compara tres politicas en test held-out: SFT base (MLE), DPO + LoRA y GRPO + LoRA. La innovacion principal es el uso de un verificador fisico exacto como recompensa en RLVR, en lugar de un modelo de recompensa aprendido, lo que permite optimizar directamente propiedades termodinamicas (energia libre de ensamblaje, probabilidad de bases no apareadas en Kozak y AUG) junto con metricas de uso de codones (CAI humano).

## Capacidades

- Generacion de secuencias CDS de ARN con codones sinonimos para una proteina dada.
- Optimizacion condicionada por propiedades fisicas: P(unpaired) en Kozak y AUG, ΔG de ensamblaje y CAI humano.
- Generacion por lotes de variantes sinonimas (`generate_synonymous_batch`).
- Alineacion con verificador IVT para cumplimiento de restricciones de fabricacion.
- Inferencia en PyTorch y exportacion a ONNX Runtime con cuantizacion INT8 dinamica.
- No dispone de tool calling, capacidades de agente, vision, audio ni multilingueismo en lenguaje natural.

## Casos de uso

- Diseno de ARNm terapeuticos: el modelo genera variantes sinonimas de una CDS manteniendo la proteina y optimizando CAI y estructura del Kozak, util para candidatos vacunales o terapias de reemplazo.
- Filtrado previo a sintesis IVT: la puerta IVT integrada en el entrenamiento (100 % de aprobacion en GRPO) permite descartar secuencias problemáticas antes de fabricar el ARNm.
- Optimizacion de energia libre de plegamiento: con ΔG_ens de -54.11 kcal/mol en GRPO, el modelo produce secuencias con estructuras secundarias mas estables, relevantes para la vida util del ARNm.
- Generacion de librerias de variantes: `generate_synonymous_batch` permite producir multiples candidatos por proteina para cribado experimental posterior.
- Despliegue en produccion con ONNX Runtime: latencia media de 1.834 ms y throughput de 174515.2 tok/s en CPU FP32, adecuado para servicios de diseno de secuencias de baja latencia.
- Integracion en pipelines bioinformaticos: la licencia MIT y el formato safetensors/ONNX facilitan su incorporacion en flujos de diseno computacional existentes.

## Benchmarks y rendimiento

Evaluacion en test held-out (metricas del autor):

| Politica | Verifier Reward | m¹Ψ Kozak P(unpaired) | m¹Ψ AUG P(unpaired) | m¹Ψ ΔG_ens (kcal/mol) | Human CAI | IVT Gate Pass |
|---|---|---|---|---|---|---|
| SFT Base (MLE) | 2.498 | 68.7% | 49.2% | -50.85 | 0.947 | 50% |
| DPO + LoRA | 2.629 | 69.8% | 53.7% | -49.83 | 0.830 | 75% |
| GRPO + LoRA (RLVR) | 3.342 | 72.8% | 81.0% | -54.11 | 0.973 | 100% |

Perfilado de inferencia en produccion (CPU, FP32 salvo indicacion):

| Backend | Latencia media (ms) | Latencia p95 (ms) | Throughput (tok/s) | Max abs(Δlogits) | Tamano (MB) |
|---|---|---|---|---|---|
| PyTorch Eager (FP32 CPU) | 2.528 | 2.921 | 126597.5 | 0.0 | 3.093 |
| ONNX Runtime (FP32 CPU) | 1.834 | 2.215 | 174515.2 | 9.54e-07 | 3.851 |
| ONNX Runtime (Dynamic INT8) | 2.043 | 2.352 | 156597.8 | 0.01765 | 1.483 |

## Requisitos de hardware

- VRAM estimada: no disponible (el recuento de parametros no esta verificado y el tamano del repo es 0.0 GB).
- GPU recomendadas: no disponible; el perfilado publicado es en CPU.
- Cabe en consumer GPU: no hay datos para confirmarlo; el tamano de los artefactos ONNX (1.483-3.851 MB) sugiere un modelo pequeno, pero no se confirma.
- Despliegue: PyTorch eager, ONNX Runtime (FP32 e INT8 dinamico). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.834 ms de latencia media y 174515.2 tok/s con ONNX Runtime FP32 en CPU; 2.043 ms y 156597.8 tok/s con INT8 dinamico.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. La comparativa interna entre politicas (SFT base, DPO + LoRA y GRPO + LoRA) se recoge en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado; el dominio es biologico y las secuencias generadas deben validarse experimentalmente antes de su uso.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados; el modelo no es de lenguaje natural.
- Restricciones de licencia: MIT, uso comercial permitido sin restricciones adicionales declaradas.
- Caveats para produccion: el recuento de parametros no esta verificado; el repositorio no tiene descargas ni likes; la exportacion INT8 dinamica introduce una desviacion maxima de logits de 0.01765 frente a PyTorch FP32; los resultados de benchmarks provienen unicamente del autor y no de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/fadimarayati/triloom-psialign-grpo
- Codigo: https://github.com/Fadimarayati/triloom-psialign
- Dataset: https://huggingface.co/datasets/fadimarayati/triloom-psialign-dataset
- Demo: https://huggingface.co/spaces/fadimarayati/triloom-psialign-demo
