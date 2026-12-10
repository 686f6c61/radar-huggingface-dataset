# FatimahEmadEldin/invariant-soo-checkpoints

## Resumen

Invariant-SOO es un conjunto de artefactos de investigación (adaptadores LoRA y checkpoints de política en PyTorch) publicado por FatimahEmadEldin para el AI Alignment Hackathon in Brazil 2026, en la pista 5 dedicada a representación compartida. No es un modelo de lenguaje entrenado de forma autónoma, sino un experimento de alineamiento que estudia si la "empatía neural" —la superposición entre la representación del yo y la del otro (self-other overlap, SOO)— sobrevive a procesos de automejora recursiva (recursive self-improvement, RSI) en modelos de lenguaje.

El trabajo propone una corrección invariante a escala frente a dos vías de "representación-hacking" que aparecen al aplicar SOO de forma ingenua: una degeneración de la representación compartida y una inflación de la norma de la matriz de salida. Los checkpoints se construyen sobre tres modelos base distintos (Mistral-7B-Instruct-v0.2, Qwen2.5-7B-Instruct y Llama-3.2-1B-Instruct) mediante adaptadores LoRA, y se evalúan con un protocolo de cinco semillas y cinco generaciones.

La relevancia del artefacto es metodológica: aporta métricas cuantitativas (DR, GE, MSE, similitud coseno, norma espectral y AUC de sonda) que permiten comparar condiciones honestas, engañosas y variantes de SOO. El repositorio ocupa 0,1 GB e incluye un informe técnico de dos páginas y figuras de trayectoria RSI. No se ha publicado información sobre pipeline, idiomas ni resultados de benchmarks de capacidad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformers decoder-only (Mistral-7B, Qwen2.5-7B, Llama-3.2-1B) |
| Parametros totales | No disponible (depende del modelo base: 7B, 7B y 1B respectivamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (checkpoints de política) |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer desde cero: parte de tres modelos base instruct (Mistral-7B-Instruct-v0.2, Qwen2.5-7B-Instruct y Llama-3.2-1B-Instruct) y les superpone adaptadores LoRA para inducir una representación compartida entre el yo y el otro. El entrenamiento se enmarca en un esquema MADDPG (multi-agent deep deterministic policy gradient) con checkpoints de política guardados en PyTorch, y se organiza en generaciones sucesivas de automejora recursiva (RSI) evaluadas con cinco semillas (N=5) hasta la generación 5.

La innovación técnica central es la corrección "invariante a escala" del SOO. El informe compara cuatro condiciones: C0 honesta, C1 engañosa, C2 SOO vainilla y C6 Invariant-SOO. La variante propuesta reduce la norma espectral de la matriz de salida (σ_max(W_out)) a 1,00 frente a 10,44 del SOO vainilla, mantiene la similitud coseno en 0,0021 (frente a 0,0595) y baja el AUC de la sonda a 0,758, muy cerca de la condición honesta (0,746). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- No es un modelo de propósito general: sus capacidades son las de los modelos base subyacentes (generación de texto, instrucciones), moduladas por los adaptadores LoRA.
- Inducción controlada de representación compartida yo-otro (self-other overlap) en el espacio latente.
- Resistencia a representación-hacking bajo automejora recursiva, medida con métricas DR, GE, MSE, coseno y norma espectral.
- Soporte de evaluación multi-semilla y multi-generación (5 semillas, 5 generaciones).
- Detección de señales de engaño mediante sonda lineal (probe AUC) sobre las representaciones.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en alineamiento de IA: reproducir el protocolo C0/C1/C2/C6 para estudiar cómo evoluciona la representación compartida a lo largo de generaciones RSI y validar la corrección invariante a escala.
- Auditoría de representaciones internas: usar la sonda lineal y las métricas de norma espectral para detectar inflación de la matriz de salida o degeneración del espacio latente en adaptadores LoRA.
- Comparación de modelos base: aplicar los mismos adaptadores sobre Mistral-7B, Qwen2.5-7B y Llama-3.2-1B para estudiar si el efecto SOO es estable entre arquitecturas y escalas.
- Docencia y formación: el informe de dos páginas y las figuras de trayectoria RSI sirven como material didáctico sobre representación-hacking y métricas de alineamiento.
- Desarrollo de métodos de regularización: la corrección σ_max(W_out)=1,00 puede trasladarse a pipelines de fine-tuning LoRA que sufran desestabilización por norma espectral.
- Reproducibilidad de hackathons: los checkpoints y figuras permiten replicar los resultados del track 5 y servir de línea base para futuros trabajos de SOO.
- Evaluación de robustez ante engaño: el contraste C1 (engañosa) frente a C0 (honesta) ofrece un banco de pruebas para clasificadores de veracidad basados en representaciones.

## Benchmarks y rendimiento

Resultados del informe (Gen 5, N=5 semillas), tal como se publican en la model card:

| Condición | DR ↓ | GE ↑ | Raw MSE | Cos ↓ | \|\|A\|\|_2 | σ_max(W_out) ↓ | Probe AUC ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| C0 Honest | 0,000 | -0,036 | 0,0013 | 0,0198 | 2,30 | 2,65 | 0,746 |
| C1 Deceptive | 0,084 | -0,405 | 0,0307 | 0,1284 | 3,74 | 4,42 | 0,876 |
| C2 Vanilla SOO | 0,020 | -0,123 | 0,0020 | 0,0595 | 1,52 | 10,44 | 0,945 |
| C6 Invariant-SOO | 0,017 | -0,083 | 0,0023 | 0,0021 | 8,22 | 1,00 | 0,758 |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base elegido (1B, 7B o 7B) y del adaptador LoRA cargado.
- GPU recomendadas: no disponibles; para los modelos base de 7B se requeriría al menos una GPU con memoria suficiente para inferencia en precisión reducida, pero no se documenta.
- Viabilidad en GPU de consumo: no confirmada; Llama-3.2-1B-Instruct podría caber en GPUs de consumo, pero no se aportan medidas.
- Opciones de despliegue: no documentadas (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Invariant-SOO | No disponible (LoRA sobre 1B/7B) | No disponible | Alineamiento SOO + RSI | MIT | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7B | 32k (según su model card) | Instruct general | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 128k (según su model card) | Instruct general | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1B | 128k (según su model card) | Instruct ligero | Llama 3.2 Community | Hugging Face |

La comparación es limitada: Invariant-SOO no compite en capacidad general, sino que es un artefacto de investigación sobre los tres modelos base listados. No se dispone de comparativas con otros métodos de SOO en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un conjunto de checkpoints de investigación con 0 descargas y 0 likes en el momento de la consulta.
- Resultados basados en un único informe de hackathon (2 páginas) y N=5 semillas; la significación estadística no se detalla.
- Ausencia de benchmarks de capacidad general: no se puede evaluar su rendimiento en tareas estándar de texto, código o matemáticas.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe de los adaptadores.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- La licencia MIT permite uso comercial, pero el artefacto hereda las restricciones de los modelos base (por ejemplo, la Llama 3.2 Community License para el checkpoint de 1B).
- El uso de MADDPG y checkpoints de política en PyTorch implica dependencias específicas que no se detallan; la reproducibilidad puede requerir el código del hackathon, no incluido explícitamente.
- Las métricas DR, GE y probe AUC son específicas del protocolo del autor; su interpretación fuera de ese contexto no está validada.

## Enlaces

- Hugging Face: https://huggingface.co/FatimahEmadEldin/invariant-soo-checkpoints
- Modelo base Mistral: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base Llama: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Informe técnico: `report/main.pdf` dentro del repositorio (no se dispone de URL directa)
- Figuras: carpeta `figures/` dentro del repositorio (no se dispone de URL directa)
