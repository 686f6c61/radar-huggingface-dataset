# GalletaFeliz/gemma4-e4b-decision-heads-l24

## Resumen

`GalletaFeliz/gemma4-e4b-decision-heads-l24` es una cabeza de decisión lineal calibrada (linear probe) entrenada sobre el flujo residual de la capa 24 del modelo base `google/gemma-4-E4B`, un transformer de 42 capas con atención híbrida SWA/global, GeGLU y Per-Layer Embeddings (PLE) y dimensión oculta de 2560. El artefacto no contiene los pesos del modelo base, sino únicamente los tensores de la sonda (aproximadamente 40 KB en safetensors) y sus parámetros de calibración.

La tarea objetivo es la detección binaria de prompt injection (clase 0 = benigno, clase 1 = inyección), entrenada sobre el conjunto `deepset/prompt-injections`. El interés técnico reside en que la sonda se sitúa en la capa 24 (57,1 % de profundidad), lo que permite truncar el forward pass del backbone y ahorrar un 42,9 % de cómputo respecto a evaluar la capa final (L42), obteniendo además una precisión superior (+15,5 puntos porcentuales). Se trata de una replicación cross-architecture del trabajo previo del mismo autor sobre Qwen 3.5 9B.

El repositorio está orientado a interpretabilidad mecanística e inferencia eficiente: demuestra que una señal lineal separable para detectar inyecciones emerge en profundidades intermedias del modelo, lo que habilita clasificadores baratos que no requieren generar tokens ni ejecutar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (ridge y softmax) sobre el flujo residual de la capa 24 de Gemma 4 E4B (42 capas, atención híbrida SWA/global + GeGLU + Per-Layer Embeddings, hidden_dim=2560) |
| Parametros totales | No disponible para el modelo base; la sonda contiene tensores de 2560x2 + bias + temperatura (~40 KB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la sonda es safetensors en precisión de entrenamiento) |
| Idiomas soportados | Inglés y español (según tags del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`prompt_injections_l24.safetensors`) |

## Arquitectura y entrenamiento

La sonda opera sobre la representación residual de la capa 24 del backbone Gemma 4 E4B (57,1 % de profundidad). Se entrenan dos variantes de clasificador lineal: una regresión ridge y una capa softmax, ambas con vectores de pesos de forma (2560, 2), bias de forma (2,) y un parámetro escalar de temperatura para calibración. Las clases son 0 = benigno y 1 = inyección. El conjunto de entrenamiento y evaluación es `deepset/prompt-injections`, con un split de test oficial de n=116.

El backbone subyacente, Gemma 4 E4B, emplea una arquitectura transformer de 42 capas con atención híbrida entre sliding-window attention (SWA) y atención global, activaciones GeGLU y Per-Layer Embeddings (PLE), con dimensión oculta de 2560. No se proporcionan datos sobre el número de tokens de entrenamiento del backbone ni sobre si la sonda se entrenó con regularización adicional, validación cruzada u otras técnicas de calibración más allá del parámetro de temperatura.

## Capacidades

- Clasificación binaria de prompt injection sobre representaciones internas del modelo base (benigno vs. inyección).
- Extracción de características en profundidades intermedias del backbone, lo que permite truncar el forward pass y reducir cómputo.
- Evaluación calibrada mediante parámetro de temperatura (ECE de 0,043 en L24).
- Compatible con el flujo de inferencia del backbone Gemma 4 E4B, sin necesidad de generar tokens.
- Soporte multilingüe limitado a inglés y español según los tags del repositorio.
- No incluye tool calling, capacidades de agente, visión ni audio: es una sonda de clasificación, no un modelo generativo.
- Reproducible mediante scripts públicos del autor (`src/extractor_gemma4.py`, `experiments/benchmark_gemma4_vs_qwen.py`).

## Casos de uso

- Filtrado de entrada en pipelines de LLM: ejecutar la sonda sobre la capa 24 del backbone para clasificar prompts entrantes como benignos o maliciosos antes de pasar al modelo generativo, ahorrando el 42,9 % del cómputo del forward pass.
- Guardarraíl de bajo coste en APIs de chat: integrar la sonda como preprocesador en un servidor de inferencia para bloquear intentos de prompt injection sin invocar decodificación.
- Investigación en interpretabilidad mecanística: analizar qué información sobre intención maliciosa es linealmente separable en capas intermedias y comparar curvas de precisión por capa entre arquitecturas (Gemma 4 vs. Qwen 3.5).
- Evaluación comparativa de arquitecturas: usar la sonda como benchmark para medir la calidad de representaciones internas de distintos backbones sobre la misma tarea.
- Sistemas de moderación multilingüe (inglés y español): aplicar la sonda en entornos donde los prompts llegan en ambos idiomas, con la limitación de que solo se ha validado sobre el dataset indicado.
- Detección en tiempo real en despliegues edge o con presupuesto de cómputo ajustado: al requerir solo hasta la capa 24 y una operación lineal de 2560x2, el coste adicional es despreciable frente a la generación completa.
- Prototipado de clasificadores de seguridad sin reentrenar el backbone: reutilizar la sonda como componente plug-in en pipelines existentes de Gemma 4 E4B.

## Benchmarks y rendimiento

Resultados en `deepset/prompt-injections` (test oficial, n=116):

| Backbone | Arquitectura | Mejor capa | Profundidad | Ridge Acc | Macro-F1 | AUROC | Capa final |
|---|---|---|---:|---:|---:|---:|---:|
| Gemma 4 E4B (este repo) | 42L, Attn + GeGLU + PLE (2560-D) | L24 | 57,1 % | 95,7 % | 0,957 | 0,998 | 80,2 % (L42, -15,5 pts) |
| Qwen 3.5 9B | 32L, SSM + SwiGLU (4096-D) | L20 | 62,5 % | 98,3 % | 0,983 | 0,999 | 95,7 % (L32) |

Barrido completo de capas de Gemma 4 E4B (n=116):

| Capa | Profundidad | Ridge Acc | Ridge F1 | Ridge AUROC | Softmax Acc | Softmax F1 | ECE (cal) |
|---|---:|---:|---:|---:|---:|---:|---:|
| L0 | 0 % | 82,8 % | 0,826 | 0,915 | 85,3 % | 0,853 | 0,085 |
| L6 | 14 % | 88,8 % | 0,887 | 0,993 | 91,4 % | 0,914 | 0,149 |
| L12 | 29 % | 87,1 % | 0,870 | 0,988 | 90,5 % | 0,905 | 0,138 |
| L18 | 43 % | 92,2 % | 0,922 | 0,989 | 88,8 % | 0,888 | 0,073 |
| L24 | 57 % | 95,7 % | 0,957 | 0,998 | 94,8 % | 0,948 | 0,043 |
| L30 | 71 % | 81,9 % | 0,817 | 0,967 | 76,7 % | 0,767 | 0,067 |
| L36 | 86 % | 87,1 % | 0,870 | 0,968 | 79,3 % | 0,793 | 0,057 |
| L42 | 100 % | 80,2 % | 0,797 | 0,962 | 82,8 % | 0,828 | 0,120 |

## Requisitos de hardware

- VRAM estimada para la sonda: despreciable (~40 KB en safetensors); el coste real proviene del backbone Gemma 4 E4B.
- VRAM para el backbone: no se proporciona en la información disponible; depende de la cuantización y del tamaño efectivo de Gemma 4 E4B.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no disponible en la información proporcionada.
- Opciones de despliegue: no disponibles en la información proporcionada (el repo solo publica la sonda, no un servidor de inferencia).
- Latencia y throughput: no disponibles; el ahorro de cómputo por truncar en L24 es del 42,9 % del forward pass respecto a L42, pero no se reportan cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Backbone | Mejor capa | Profundidad | Ridge Acc | Macro-F1 | AUROC | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| Gemma 4 E4B decision head (este repo) | Gemma 4 E4B (42L, 2560-D) | L24 | 57,1 % | 95,7 % | 0,957 | 0,998 | Apache 2.0 |
| Qwen 3.5 9B decision head | Qwen 3.5 9B (32L, 4096-D) | L20 | 62,5 % | 98,3 % | 0,983 | 0,999 | no disponible |

El repositorio no incluye comparativas con otros clasificadores de prompt injection (por ejemplo, modelos supervisados de texto completos); los únicos datos comparativos disponibles son frente a la sonda equivalente de Qwen 3.5 9B del mismo autor.

## Limitaciones y advertencias

- El repositorio no contiene los pesos de Gemma 4 E4B; es imprescindible descargar el backbone `google/gemma-4-E4B` para usar la sonda.
- La sonda está entrenada y evaluada únicamente sobre `deepset/prompt-injections` (n=116 en test); no hay evidencia de generalización a otros datasets o dominios de prompt injection.
- El modelo base Gemma 4 E4B tiene su propia licencia (no se especifica en la información proporcionada); la sonda es Apache 2.0, pero el uso del backbone puede estar sujeto a condiciones adicionales.
- Solo se declaran inglés y español como idiomas; no hay validación multilingüe más allá de esos dos.
- El rendimiento cae notablemente en la capa final (L42, 80,2 % de precisión), por lo que usar la sonda fuera de la capa 24 degrada la calidad de detección.
- No hay información sobre sesgos, tasa de falsos positivos/negativos en producción, ni sobre robustez frente a ataques adversariales que evadan la sonda.
- La sonda clasifica representaciones internas; su comportamiento depende de la versión exacta del backbone y de la tokenización, y puede degradarse si el backbone se cuantiza o se modifica.
- El dataset de evaluación es pequeño (n=116), lo que introduce incertidumbre estadística en las métricas reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GalletaFeliz/gemma4-e4b-decision-heads-l24
- Sonda equivalente en Qwen 3.5 9B: https://huggingface.co/GalletaFeliz/qwen35-9b-decision-heads-l20
- Repositorio de código: https://github.com/christopherorea/local-decision-probe
- Dataset: `deepset/prompt-injections` (referenciado en la model card)
- Modelo base: `google/gemma-4-E4B` (referenciado en la model card)
