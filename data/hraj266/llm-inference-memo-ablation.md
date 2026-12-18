# hraj266/llm-inference-memo-ablation

## Resumen

`hraj266/llm-inference-memo-ablation` es un repositorio de investigación publicado por Harish Raj (ORCID 0009-0007-1459-9658) que acompaña a un preprint enviado a Research Square titulado "Inference-Time Memory Ablation: Local Delta-GD Limits and Generational Quarantine for Self-Versioning Hypernetworks". No es un modelo nuevo entrenado desde cero, sino un conjunto de notebooks, figuras y el manuscrito completo que documentan experimentos de adaptación continua sobre GPT-2-small (124M parámetros) congelado.

El trabajo aborda dos problemas acoplados del aprendizaje continuo auto-supervisado: cómo asignar señal de aprendizaje útil a actualizaciones locales de pesos rápidos y cómo evitar que pseudo-objetivos erróneos contaminen el estado persistente de adaptación. Para ello emplea un flujo de tres fases (Automotive-Battery-Automotive) en el que el 15% de los prompts de la fase 1 son alucinaciones aleatorias no recurrentes con pseudo-objetivos deliberadamente incorrectos.

Su relevancia es metodológica: documenta un resultado negativo (las reglas Delta-GD locales sin retropropagación no mejoran la predicción a nivel de vocabulario sobre un Transformer congelado) y un resultado positivo (un hypernetwork guiado por gradiente combinado con memoria episódica, enrutamiento por embeddings centrados en media, un buffer generacional EdenQuarantine, consolidación por replay y un guard de rollback adaptativo alcanza un 100% de rechazo de ruido y reduce la pérdida de retención de la tarea 1 un 62,8%). El repositorio no contiene pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2-small (Transformer decoder-only) congelado, con hypernetwork guiado por gradiente y memoria episódica externa |
| Parametros totales | 124M (GPT-2-small base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (el repositorio contiene notebooks `.ipynb`, figuras PNG y un PDF; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El sustrato es GPT-2-small con 124M parámetros, mantenido congelado durante todo el proceso. Sobre él se añaden dos mecanismos: por un lado, reglas de fast-weights locales de estilo Delta-GD sin retropropagación (Pillar 1, resultado negativo); por otro, un hypernetwork Φ guiado por gradiente que genera actualizaciones, combinado con memoria episódica MeMo, enrutamiento por embeddings centrados en media, un buffer generacional EdenQuarantine inspirado en el recolector de basura de Java, consolidación periódica por replay (Sleep Consolidation con K=10) y un guard de rollback adaptativo (Pillar 2, resultado positivo).

El régimen de entrenamiento es de adaptación continua auto-supervisada sobre un flujo de tres fases denominado Automotive-Battery-Automotive, con un 15% de prompts de la fase 1 sustituidos por alucinaciones aleatorias no recurrentes que portan pseudo-objetivos incorrectos. La cuarentena generacional distingue entre alucinaciones puntuales (edad=1, que se descartan) y desplazamientos de dominio recurrentes (edad=3, que se promueven a memoria permanente). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Adaptación continua en tiempo de inferencia sobre un Transformer congelado mediante memoria episódica y hypernetwork.
- Rechazo de ruido en pseudo-etiquetas: 30/30 alucinaciones rechazadas (100% de rechazo de ruido) sin rollbacks falsos positivos.
- Mitigación del olvido catastrófico: reducción del 62,8% en la pérdida máxima de retención de la tarea 1 (de 31,749 a 11,814).
- Consolidación por replay periódico (Sleep Consolidation, K=10) de memorias promovidas.
- Guard de rollback adaptativo para revertir actualizaciones dañinas.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá del propio GPT-2-small subyacente.

## Casos de uso

- Investigación en aprendizaje continuo: reproducir el resultado negativo de Delta-GD local sobre GPT-2-small ejecutando `1-llm-delta-gd-failure.ipynb`, útil para validar la barrera de asignación de crédito en actualizaciones lineales sin retropropagación.
- Reproducción del resultado positivo: ejecutar `2-llm-eden-memo-success.ipynb` para verificar el rechazo del 100% de ruido y la reducción del 62,8% de olvido con el hypernetwork Φ y EdenQuarantine.
- Diseño de filtros de memoria ante datos ruidosos: el esquema de cuarentena generacional (edad=1 descarte, edad=3 promoción) sirve como referencia para pipelines de adaptación con flujos auto-supervisados que contienen pseudo-etiquetas erróneas.
- Evaluación de mecanismos anti-olvido: la Sleep Consolidation con K=10 y el guard de rollback son patrones reutilizables en sistemas que actualizan estado persistente sin reentrenamiento completo.
- Revisión académica y docencia: el manuscrito PDF y las figuras (`fig1_causal_isolation.png`, `fig2_negative_delta_gd_flatline.png`) permiten estudiar la barrera de asignación de crédito y el aislamiento causal de cada componente del pipeline.
- Base para experimentos comparativos: al ser GPT-2-small congelado, el coste computacional es bajo y permite iterar sobre variantes de hypernetwork y políticas de cuarentena en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos reportados son los del experimento de adaptación continua:

| Metrica | Resultado |
|---|---|
| Rechazo de ruido (alucinaciones) | 100,0% (30/30) |
| Perdida de retencion tarea 1 (pico) | 31,749 → 11,814 (−62,8%) |
| Rollbacks falsos positivos | 0 |
| Perdida con Delta-GD puro | ~17,5 (explota) |
| Perdida con Phi + EdenQuarantine | ~0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de GPT-2-small (124M parámetros) el modelo base cabe en menos de 1 GB en precisión completa y en torno a unos cientos de MB en cuantización de 8 bits.
- GPU recomendadas: no se especifican; por tamaño del modelo, cualquier GPU consumer reciente (por ejemplo RTX 3060 o superior) es suficiente para ejecutar los notebooks.
- Cabe en GPU consumer: sí, con margen amplio, dado que el sustrato es GPT-2-small.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el material se distribuye como notebooks de Jupyter con la librería `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo desplegable con pesos publicados, sino un artefacto de investigación sobre GPT-2-small; no se han encontrado en la información proporcionada alternativas comparables de la misma categoría (adaptación continua con cuarentena generacional y hypernetworks sobre GPT-2-small).

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; el tamaño del repo es 0.0 GB y solo incluye notebooks, figuras y el PDF del manuscrito.
- Los resultados provienen de un único experimento sobre GPT-2-small (124M) con un flujo sintético de tres fases (Automotive-Battery-Automotive) y un 15% de ruido; no hay evidencia de generalización a modelos de mayor escala ni a otros dominios.
- El preprint está enviado a Research Square y no consta como revisado por pares en la información disponible.
- No se especifican idiomas soportados ni longitud de contexto; las capacidades multilingües heredadas de GPT-2-small no están documentadas en esta ficha.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al no haber pesos publicados no aplica a un despliegue de inferencia real.
- Riesgo de alucinación: el propio trabajo mide y mitiga pseudo-objetivos erróneos en el flujo de adaptación, pero no evalúa la calidad generativa del modelo resultante.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/hraj266/llm-inference-memo-ablation
- ORCID del autor: https://orcid.org/0009-0007-1459-9658
- Preprint (Research Square): no disponible (se indica envío, sin URL en la información proporcionada)
- Repositorio de código adicional: no disponible
