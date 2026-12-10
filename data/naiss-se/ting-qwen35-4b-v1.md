# naiss-se/ting-qwen35-4b-v1

## Resumen

Ting Qwen35-4B v1 es un adaptador LoRA de tipo PEFT publicado por naiss-se (National Academic Infrastructure for Supercomputing in Sweden) que convierte el modelo base Qwen/Qwen3.5-4B en un clasificador calibrado de decisiones administrativas en sueco. No es un modelo generativo de propósito general, sino un "decision model" especializado en resolver preguntas de opción múltiple sobre resoluciones de cinco agencias de la administración pública sueca (CSN, Förvaltning Nästa Steg, ÖKS, ÖNH y Skolinspektionen). El adaptador pesa unos 82 MB, se distribuye en formato safetensors sobre PEFT y se apoya en una cabeza de embedding propia para formar una cascada conformal de tres niveles.

El modelo resuelve un problema concreto: sustituir la generación de texto libre por una única pasada forward que produce probabilidades calibradas sobre opciones discretas, con abstención conformal cuando la confianza no alcanza un umbral predefinido. Según la model card, alcanza un 95,16 % de accuracy en held-out (frente al 62,46 % del Qwen3.5-4B en zero-shot) con un Expected Calibration Error de 0,0104 (frente a 0,0827 en zero-shot), y lidera el SwedishDecisionBench v1 con un SDB Score de 94,30 sobre 20 modelos evaluados.

Es relevante ahora porque encaja en el patrón emergente de "modelos de decisión" pequeños y calibrados que sustituyen a los LLM generativos en pipelines deterministas de alta criticidad, con despliegue on-premise, latencia de decenas de milisegundos y garantías conformales auditables. La ficha oficial incluye una auditoría de reproducibilidad fechada el 7 de diciembre de 2026 que matiza algunos resultados del cascade histórico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) + adaptador LoRA (r=32, alpha=64) |
| Parametros totales | Modelo base Qwen3.5-4B (tamano exacto no disponible); adaptador LoRA de 82 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en BF16; el base admite las cuantizaciones estándar de Qwen3.5-4B) |
| Idiomas soportados | Sueco (sv) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA sobre el base) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-4B con LoRA de rango 32 y alpha 64 en precisión BF16, sobre 43.971 preguntas de decisión administrativa sueca compliance-filtered procedentes de cinco agencias públicas. La pérdida combina entropía cruzada con una pérdida de calibración Brier, y el ajuste se completa con temperature scaling sobre el conjunto de desarrollo (T = 1,20) y un umbral de abstención conformal split-conformal (tau_97 = 0,61). El entrenamiento se realizó en Berzelius Hopper (H200) de NAISS.

La innovación clave no está en la arquitectura, sino en el paradigma de inferencia: en lugar de generar texto, el modelo evalúa en una única pasada forward los logits de los tokens correspondientes a las letras de opción (A, B, ..., J), aplica la temperatura calibrada y normaliza para obtener una distribución de probabilidad sobre las alternativas. Si la probabilidad máxima no supera el umbral conformal, el modelo se abstiene y delega en el humano o en el siguiente nivel de la cascada. La calibración se audita contra un benchmark propio, SwedishDecisionBench v1, y se complementa con una cabeza de embedding Tier-0 (SagaEmbed, <10 ms) y un Tier-2 basado en Gemma-4-31B para los casos más difíciles.

## Capacidades

- Clasificación de decisiones administrativas suecas en formato de opción múltiple (hasta 10 alternativas, letras A-J).
- Producción de probabilidades calibradas por opción (ECE 0,0104 en held-out).
- Abstención conformal: rechaza responder cuando la confianza no alcanza tau_97 = 0,61, delegando en humano o en el siguiente tier.
- Razonamiento contrafactual: 93,0 % de acierto en el subconjunto WhatIf del benchmark.
- Selective accuracy del 98,60 % cuando se permite cubrir el 90 % de los casos.
- Funciona como juez de recompensa calibrado (CascadeRLJudge) para post-entrenamiento de LLM suecos con puerta de calibración ECE <= 0,05.
- Enrutamiento determinista de flujos agénticos: sustituye el tool-routing basado en JSON por probabilidades calibradas en una sola pasada.
- No soporta tool calling generativo, ni visión, ni audio, ni generación de texto libre: es un clasificador, no un chat.
- Capacidad multilingüe limitada al sueco; el modelo base Qwen3.5-4B soporta más idiomas, pero el adaptador está entrenado solo en sv.

## Casos de uso

- Triaje de decisiones en la administración pública sueca: el modelo clasifica resoluciones rutinarias (becas CSN, supervisión escolar, apelaciones) en una sola pasada, con abstención automática cuando la confianza es baja, lo que permite despliegue on-premise sin exposición a APIs externas.
- Soporte a la decisión con precedentes: combinado con el encoder sv-embed-saga-v2, el modelo recupera casos citables (praxis) en menos de 2 ms y los presenta al funcionario junto con la clasificación propuesta, mejorando la explicabilidad.
- Juez de recompensa para RLVR: se usa como CascadeRLJudge en pipelines de post-entrenamiento de LLM suecos, con una puerta de calibración obligatoria (ECE <= 0,05) que evita recompensas mal calibradas.
- Enrutamiento determinista en agentes: sustituye el routing frágil basado en JSON por una pasada forward que devuelve la probabilidad de cada ruta posible, lo que reduce errores en flujos multi-step con ramificación.
- Despliegue en portátil o edge: al ser un adaptador de 82 MB más un índice de precedentes de 43 MB, cabe en un portátil y permite inferencia local con latencia de ~80 ms por consulta.
- Cascada de tres niveles con abstención humana: el modelo actúa como Tier-1 (55,3 % del tráfico, ~80 ms) entre la cabeza de embedding Tier-0 (<10 ms) y el Tier-2 Gemma-4-31B (~650 ms), logrando un 96,58 % de accuracy automatizada con un 97,88 % de cobertura y 111,1 ms de latencia media.
- Auditoría y control de calidad: la calibración ECE y el umbral conformal permiten monitorizar en producción la deriva del modelo y forzar revisión humana cuando la distribución de confianza se degrada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SwedishDecisionBench v1 (held-out, n = 5.949):

| Metrica | Ting Qwen35-4B v1 | Qwen3.5-4B zero-shot |
|---|---|---|
| SDB Score | 94,30 (#1 de 20) | no disponible |
| Held-out accuracy | 95,16 % | 62,46 % |
| Expected Calibration Error (ECE) | 0,0104 | 0,0827 |
| Macro-F1 | 85,66 % | no disponible |
| Selective accuracy @ 90 % cobertura | 98,60 % | no disponible |
| WhatIf counterfactuals | 93,0 % | no disponible |

Precisión por agencia (held-out):

| Agencia | Accuracy |
|---|---|
| CSN Studiemedel | 98,0 % |
| Förvaltning Nästa Steg | 98,5 % |
| ÖKS Överklagande | 88,2 % |
| ÖNH Överklagande | 47,1 % |
| Skolinspektionen Tillsyn | 87,9 % |

Resultados de la cascada conformal (Tier-0 + Tier-1 + Tier-2 + abstención humana):

| Metrica | Valor |
|---|---|
| Automated accuracy | 96,58 % |
| Automated coverage | 97,88 % (36,59 % Tier-0, 55,27 % Tier-1, 6,02 % Tier-2, 2,12 % abstención) |
| Latencia media | 111,1 ms |

Fusión con precedentes (sv-embed-saga-v2): SDB 94,69, Macro-F1 86,11 %, ECE 0,0070, +9,8 pp en ÖNH.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 82 MB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantización de 4 bits baja a unos 2,5-3 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: H200 (usada para el entrenamiento), A100, H100 para producción de alta concurrencia; RTX 4090 o RTX 3090 para desarrollo y despliegue en estación de trabajo.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090, RTX 4070 Ti y superiores; también en portátiles con 8 GB de VRAM si se cuantiza el base a 4 bits.
- Opciones de despliegue: transformers + PEFT (referencia oficial), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama si se fusiona el adaptador en el base y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: ~80 ms por consulta en Tier-1 según la model card; 111,1 ms de media en la cascada completa. Throughput concurrente no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ting Qwen35-4B v1 | Base 4B + LoRA 82 MB | no disponible | Clasificador calibrado sueco con abstención conformal | apache-2.0 | Hugging Face (naiss-se) |
| Qwen3.5-4B (base) | 4B | no disponible | LLM generativo multilingüe | apache-2.0 (según Qwen) | Hugging Face (Qwen) |
| sv-decision-gemma4-31b (Tier-2 NAISS) | 31B | no disponible | Clasificador calibrado sueco de mayor capacidad | no disponible en la información | Hugging Face (naiss-se) |
| sv-embed-saga-v2 (Tier-0 NAISS) | no disponible | no disponible | Cabeza de embedding para decisión ultrarrápida | no disponible en la información | Hugging Face (naiss-se) |

La comparación directa con LLM generativos de propósito general no es del todo equivalente: Ting Qwen35-4B v1 no genera texto, sino que produce distribuciones calibradas sobre opciones cerradas. Frente al Qwen3.5-4B base, la mejora en accuracy (95,16 % vs 62,46 %) y en calibración (ECE 0,0104 vs 0,0827) es sustancial en la tarea específica, a costa de perder toda capacidad generativa y multilingüe.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo clasifica decisiones administrativas suecas de cinco agencias; fuera de ese ámbito su comportamiento no está caracterizado.
- Idioma único: entrenado exclusivamente en sueco; no se debe esperar rendimiento en otros idiomas.
- No es un modelo generativo: no produce texto libre, no soporta tool calling generativo, ni visión, ni audio.
- Rendimiento desigual por agencia: ÖNH Överklagande cae al 47,1 % de accuracy, muy por debajo de las demás; conviene revisar el umbral conformal por subdominio.
- La auditoría de reproducibilidad del 7 de diciembre de 2026 advierte de que el cascade histórico usa una cabeza Tier-0 más antigua, con solapamiento de entradas held-out, latencias asumidas y garantías conformales no establecidas; los resultados originales se mantienen solo por trazabilidad.
- Riesgo de alucinación bajo en la tarea de clasificación (salida acotada a opciones), pero el modelo puede asignar alta confianza a opciones incorrectas en dominios no vistos; la abstención conformal mitiga, no elimina, este riesgo.
- Sesgos potenciales derivados de los datos de entrenamiento: decisiones administrativas históricas pueden reflejar sesgos institucionales; la model card no documenta un análisis de sesgo por subgrupo.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado; además, el uso en producción sobre decisiones administrativas reales puede estar sujeto a normativa nacional (por ejemplo, requisitos de explicabilidad y revisión humana).
- Dependencia de infraestructura: la cascada completa requiere el Tier-0, el Tier-2 y el índice de precedentes; el adaptador por sí solo no reproduce los resultados de la cascada.
- El enlace de búsqueda web proporcionado (Target Designer Collaborations) no guarda relación con el modelo y no aporta información relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Dataset SwedishDecisionBench v1: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Encoder sv-embed-saga-v2: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo Tier-2 sv-decision-gemma4-31b: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Auditoría de reproducibilidad v1: https://huggingface.co/naiss-se/ting-cascade-v1/blob/7e6728a18492f6bea3f781032a6ada0849fe2e31/audits/2026-12-07-v1/REPORT.md
- Paper (PDF): https://huggingface.co/naiss-se/ting-qwen35-4b-v1/blob/main/paper/paper.pdf
