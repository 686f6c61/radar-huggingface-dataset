# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2` (abreviado SR2-NP) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto semsimula, un programa experimental que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la atención estándar de los transformers. Es un modelo sin atención (attention-free) y no transformer, entrenado desde cero sobre OpenWebText con un presupuesto de 532.480.000 tokens.

La variante SR2-NP es el primer brazo del programa de productización del proyecto: elimina por completo la "fuerza de pares" (pair force, V_φ) del modelo SR2 original, es decir, no incluye red de score, ni enrutado top-k, ni potencial de pares. La única vía de comunicación entre tokens son los cinco canales de contexto ξ con enrutado por contenido. El objetivo es demostrar que el núcleo conservativo puede funcionar sin esa componente y abaratar la inferencia.

Con 76.434.307 parámetros y una perplejidad de validación de 58,51 en bloques de 512 tokens sobre OpenWebText, el modelo queda a un 0,3 % del SR2 completo (58,32), lo que respalda la hipótesis de que la fuerza de pares no es imprescindible para este rendimiento. Es relevante ahora como evidencia empírica pre-registrada de que arquitecturas no transformer basadas en física pueden competir con variantes más complejas dentro de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free; modelo de lenguaje conservativo con potencial escalar, mecánica lagrangiana, integrador exacto CFC/BAOAB, espacio de Fock, potencial gaussiano anisotrópico y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 76.434.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloques de evaluación y entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch); formato exacto de fichero no disponible |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 (Gen 3) del proyecto semsimula y se describe como un modelo de lenguaje conservativo: en lugar de atención, utiliza un potencial escalar y dinámica lagrangiana con integración exacta de los modos rígidos como osciladores amortiguados. Emplea un integrador CFC/BAOAB, un potencial gaussiano anisotrópico, espacio de Fock y una formulación riemanniana con geodésicas y métrica de Jacobi. La comunicación entre tokens se realiza exclusivamente mediante cinco canales de contexto ξ con enrutado por contenido (multi-channel ξ). Esta variante concreta (SR2-NP) se entrenó sin la fuerza de pares V_φ, sin red de score, sin enrutado top-k y sin potencial de pares, lo que reduce el modelo en 137.803 parámetros respecto a SR2.

El entrenamiento se realizó desde cero sobre OpenWebText (split de validación para evaluación), con 32.500 pasos × 32 × 512 = 532.480.000 tokens, el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de modelos de la tabla comparativa. Se usó la misma semilla y el mismo calendario que SR2. El coste de entrenamiento fue de 0,68 s por paso en una A100 40 GB, con un pico de memoria de 15,1 GB (19,4 GB durante la evaluación). No se registraron pasos omitidos ni disparos de watchdog o de picos; la norma global del gradiente superó 1,0 en 1 de 560 pasos registrados (paso 300, valor 1,08, en el warm-up). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelo de investigación orientado a la ablación de mecanismos y al estudio de arquitecturas alternativas a la atención.
- Enrutado de contexto por contenido mediante cinco canales ξ.
- Integración exacta de modos rígidos mediante CFC/BAOAB.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara capacidad multilingüe (solo inglés).
- No se declara modo de pensamiento, visión ni audio.

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo sirve como referencia reproducible para estudiar si el núcleo conservativo (sin fuerza de pares) mantiene el rendimiento, comparando directamente con SR2 y K4-R6 bajo el mismo presupuesto de tokens.
- Ablación de mecanismos pre-registrada: las predicciones NP1, NP2 y NP3 se formularon antes del entrenamiento, por lo que el modelo es útil como caso de estudio metodológico de ciencia pre-registrada en IA.
- Estudio de eficiencia de inferencia: al eliminar la fuerza de pares, el modelo reduce el coste por paso (0,68 s frente a 1,62 s de SR2 y 1,10 s de K4-R6 en A100 40 GB), lo que lo hace adecuado para experimentos de escalado con presupuesto de cómputo limitado.
- Evaluación de perplejidad en lenguaje natural: con 58,51 de perplejidad en bloques de 512 tokens sobre OpenWebText, puede usarse como línea base en estudios de modelos de lenguaje de ~76 M de parámetros entrenados con ~532 M de tokens.
- Análisis de dinámica de entrenamiento: los registros de 65 evaluaciones compartidas con SR2 permiten estudiar la formación y evolución de la brecha entre variantes (fase estable frente a fase de decaimiento).
- Reproducción de experimentos de física informada en NLP: el uso de integradores CFC/BAOAB, espacio de Fock y métrica de Jacobi lo hace adecuado para trabajos que conectan mecánica estadística y modelos de lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Perplejidad de validación (OpenWebText, bloque 512, settled) | 58,51 |
| Mejor perplejidad | 56,71 (paso 31.000) |
| Media de las tres últimas evaluaciones (500 pasos) | 58,45 / 58,54 / 58,55 |

Comparativa declarada por el autor:

| Modelo | Fuerza de pares | Parametros | PPL settled | Frente a este modelo | Vs GPT-2 |
|---|---|---:|---:|---:|---:|
| Este modelo (SR2-NP) | ninguna | 76.434.307 | 58,51 | — | 1,175× |
| SR2 (Gen 3) | entrenado con ella | 76.572.110 | 58,32 | +0,3 % | 1,171× |
| K4-R6 (Gen 3, banco menor) | entrenado con ella | 64.761.802 | 59,61 | −1,8 % | 1,197× |
| Brazo gpt2-matched | — | no disponible | 49,81 | +17,5 % | 1,000× |

Predicciones pre-registradas y resultado:

| ID | Prediccion | Probabilidad declarada | Resultado |
|---|---|---|---|
| NP1 | settled dentro de +2 % de SR2 (≤ 59,49) | 65 % | Acierto (58,51, +0,33 %) |
| NP2 | settled dentro de +1 % de SR2 (≤ 58,90) | 40 % | Acierto (58,51) |
| NP3 | brecha frente a SR2 en fase estable ≤ +0,01 nats | 55 % | Acierto (−0,0041 nats) |

## Requisitos de hardware

- Entrenamiento declarado: 15,1 GB de pico en una A100 40 GB (19,4 GB con evaluación), 0,68 s por paso.
- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene 76,4 M de parámetros y el repositorio ocupa 0,6 GB, por lo que en precisión completa (fp32) ocuparía aproximadamente 0,3 GB de pesos, más overhead de activaciones y del integrador.
- GPU recomendadas: no se especifican para inferencia; el entrenamiento se realizó en A100 40 GB.
- Cabe en GPU de consumo: no disponible de forma explícita; por tamaño de parámetros es plausible en GPUs consumer, pero no se confirma en la información proporcionada.
- Opciones de despliegue: librería PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SR2-NP (este modelo) | 76.434.307 | 512 | 58,51 | cc-by-4.0 | Hugging Face |
| SR2 (Gen 3) | 76.572.110 | 512 | 58,32 | no disponible | Hugging Face |
| K4-R6 (Gen 3) | 64.761.802 | 512 | 59,61 | no disponible | Hugging Face |
| gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

No se dispone de comparativas con modelos de la misma categoría fuera de la familia semsimula.

## Limitaciones y advertencias

- Modelo de investigación: no está orientado a producción ni se declaran garantías de robustez.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Contexto limitado a bloques de 512 tokens.
- Perplejidad de 58,51, un 17,5 % peor que el brazo gpt2-matched (49,81) bajo el mismo presupuesto de tokens.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- No se declara soporte de tool calling, agentes ni razonamiento multi-paso.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero el modelo no incluye avisos de seguridad ni filtros de contenido.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- El modelo se entrenó sin la fuerza de pares; su comportamiento fuera de la distribución de OpenWebText no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- K4-R6 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de etapa 3 (setup y scoring): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3_SR2_Without_Pair_Force.md
