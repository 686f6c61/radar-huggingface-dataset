# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2-2b

## Resumen

L8-PMX-K16-NP-2B es un modelo de lenguaje de investigación de 8 capas y dimensión 384 desarrollado por dimitarpg13 dentro del proyecto semsimula. No es un transformer: se define como un "conservative language model" basado en mecánica lagrangiana, con un potencial escalar, integrador exacto y pozos en modo Poisson (16 pozos, K16), sin bloque de atención ni fuerza de pares. Se entrenó sobre OpenWebText con un presupuesto de 2,13 mil millones de tokens, aunque el run se detuvo en el paso 30.600 (0,50B de tokens) tras no superar la criba pre-registrada.

El modelo es relevante como pieza de un estudio de ablación de mecanismos ("ladder study") pre-registrado: compara de forma emparejada, paso a paso, contra su gemelo SR2-NP-L8-2B sin pozos, con los mismos datos, lotes, ventanas de evaluación, tasa de aprendizaje y semilla. El resultado principal es negativo pero informativo: los pozos hacen que el modelo dependa de ellos (quitarlos empeora la perplejidad un 47% en el paso 25.000 y un 73% en el 30.000), pero el gemelo sin pozos sigue por delante.

No es un modelo listo para producción: es un checkpoint intermedio de un experimento científico, con perplejidades de mitad de entrenamiento (58,64 en el paso 25.000 y 56,50 en el 30.000 sobre validación de OpenWebText).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer: modelo de lenguaje conservativo con potencial escalar, mecánica lagrangiana, integrador exacto (BAOAB), pozos en modo Poisson (K16), sin atención ni fuerza de pares; geometría riemanniana con métrica de Jacobi |
| Parametros totales | no disponible (el nombre indica 2B, pero no se detalla el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repo 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura abandona el bloque de atención y se formula como un sistema dinámico conservativo: un potencial escalar anisotrópico gaussiano, integración exacta en el flujo amortiguado (BAOAB, con cfc), registros en modo Poisson y métrica de Jacobi sobre geodésicas riemannianas. El modelo tiene 8 capas y dimensión 384, y en esta variante se añaden 16 pozos en modo Poisson (PMX-K16) respecto al gemelo sin pozos SR2-NP-L8-2B. Las ocupaciones de los pozos φ_v(t) determinan la profundidad de cada pozo en cada posición.

El entrenamiento usa OpenWebText (Skylion007/openwebtext) con un presupuesto planificado de 2,13B tokens, coincidiendo paso a paso con SR2-NP-L8-2B en datos, lotes, ventanas de evaluación, tasa de aprendizaje y semilla. El run se detuvo tras la criba del paso 25.000 al no alcanzar el umbral pre-registrado de 0,0165 nats de ventaja (valor de criba Λ = −0,0148 nats, error estándar 0,0013), quedando en el paso 30.600 (0,50B tokens), todavía en el pico de tasa de aprendizaje. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Modelado de lenguaje autoregresivo evaluado por perplejidad sobre OpenWebText.
- Mecanismo de pozos activable/desactivable en inferencia para análisis de ablación (variantes off, frozen y frozen from 128).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio.
- Multilingüe: no; solo inglés.

## Casos de uso

- Investigación en arquitecturas no transformer: sirve para reproducir el estudio de ablación de pozos en modo Poisson y comparar curvas de perplejidad emparejadas por paso con SR2-NP-L8-2B.
- Análisis de mecanismos internos: las variantes off/frozen permiten medir cuánto depende el modelo de los pozos (Δ de pérdida por secuencia) usando `pm_static_landscape.py`.
- Estudio de dinámicas conservativas en aprendizaje profundo: el integrador BAOAB y la métrica de Jacobi permiten analizar estabilidad y flujo de gradientes en un sistema físico.
- Reproducción de cribas pre-registradas: el protocolo (umbral de 0,0165 nats, ventanas de evaluación del sampler de entrenamiento) es un ejemplo práctico de evaluación estadística rigurosa de hipótesis.
- Benchmark de referencia para futuras generaciones del ladder semsimula: los checkpoints de los pasos 25.000 y 30.000 sirven como línea base con perplejidades conocidas (58,64 y 56,50).
- Docencia y divulgación: ilustra cómo se diseña un modelo de lenguaje sin atención y cómo se interpreta un resultado negativo con dependencia de mecanismo.

## Benchmarks y rendimiento

Perplejidad de validación en bloque 512 sobre el archivo de validación del ladder, evaluaciones únicas en los mismos pasos que SR2-NP-L8-2B:

| Paso | Fase | SR2-NP-L8-2B | Este modelo | Ventaja (nats) |
| ---: | --- | ---: | ---: | ---: |
| 500 | warmup | 919,55 | 918,83 | +0,0008 |
| 1.500 | warmup | 318,06 | 309,61 | +0,0269 |
| 3.000 | warmup | 172,98 | 162,83 | +0,0605 |
| 6.500 | fin de warmup | 100,78 | 100,19 | +0,0058 |
| 8.000 | estable | 85,14 | 85,78 | −0,0076 |
| 12.000 | estable | 71,00 | 71,61 | −0,0086 |
| 16.500 | estable | 63,64 | 63,94 | −0,0047 |
| 20.000 | estable | 59,92 | 60,81 | −0,0147 |
| 25.000 | estable (criba) | 57,87 | 58,64 | −0,0134 |
| 30.000 | estable | 55,92 | 56,50 | −0,0103 |
| 30.500 | estable, última evaluación | 55,35 | 56,25 | −0,0161 |

Resumen de la criba (pasos 20.000 a 25.000, 11 evaluaciones): ventaja media Λ = −0,0148 nats (error estándar 0,0013), con las 11 ventajas negativas entre −0,0093 y −0,0228. Ventaja media por tramos: +0,0331 (500–3.000), +0,0231 (3.000–8.000), −0,0089 (8.000–12.000), −0,0110 (12.000–16.000), −0,0081 (16.000–20.000), −0,0148 (20.000–25.000) y −0,0129 (25.000–30.500).

Lectura "wells-off" (inferencia, 16 secuencias de validación de OpenWebText de 512 tokens): quitar los pozos cuesta +47% de perplejidad en el paso 25.000 y +73% en el 30.000. A 0,53B tokens el mismo modelo quedó en 48,55 frente a 49,27 de SR2-NP-L8 (1,46% mejor).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,6 GB, lo que sugiere pesos en precisión reducida o checkpoint parcial, pero no se confirma.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por tamaño de repo (0,6 GB) es plausible en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: PyTorch (librería declarada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Capas / dim | Contexto | Perplejidad (paso 25.000) | Licencia |
|---|---|---|---|---|---|
| L8-PMX-K16-NP-2B (este) | Conservativa, pozos Poisson K16 | 8 / 384 | no disponible (eval. 512) | 58,64 | cc-by-4.0 |
| SR2-NP-L8-2B | Conservativa, sin pozos | 8 / 384 | no disponible (eval. 512) | 57,87 | no disponible en la información |
| L8-PMX-K16-NP (0,53B tokens) | Conservativa, pozos Poisson K16 | 8 / 384 | no disponible | 48,55 (a 0,53B) | no disponible en la información |

No se dispone de comparación con transformers estándar del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Estado: detenido en la criba; no es un modelo terminado. Las perplejidades son de mitad de entrenamiento (pico de tasa de aprendizaje).
- Resultado negativo: los pozos no aportan ganancia frente al gemelo sin pozos; el modelo depende de ellos pero rinde peor.
- Solo inglés; sin capacidades documentadas de código, matemáticas, tool calling ni agentes.
- Riesgo de alucinación: no evaluado; al ser un modelo de investigación con perplejidad alta (≈56–58), la calidad de generación es limitada.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el modelo no está validado para producción.
- Sesgos: no documentados; entrenado en OpenWebText, hereda sesgos del corpus.
- No hay datos de cuantización, contexto máximo ni despliegue estándar; la arquitectura no transformer limita la compatibilidad con ecosistemas habituales.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2-2b
- Gemelo sin pozos SR2-NP-L8-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Modelo a 0,53B tokens L8-PMX-K16-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2
- Colección 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Nota de pre-registro: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/L8_PMX_K16_NP_at_2B_and_4B.md
- Script de lectura wells-off: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/debug/pm_static_landscape.py
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
