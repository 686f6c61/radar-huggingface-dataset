# garg-achal/qwen3-4b-activation-probes-week2

## Resumen

`garg-achal/qwen3-4b-activation-probes-week2` es un artefacto de interpretabilidad mecanística, no un modelo de lenguaje completo: contiene una sonda lineal (linear probe) entrenada sobre el residual stream de `Qwen/Qwen3-4B` y un vector de direccionamiento por suma contrastiva de activaciones (CAA, Contrastive Activation Addition) aplicado en la capa 18. Lo publica el usuario `garg-achal` como prototipo 1 (semana 2, burst 2) del sprint Applied AI Foundry v4.0, con el objetivo de sustituir guardrails basados en un LLM juez externo por una comprobación interna ejecutada mediante un forward hook de PyTorch.

El problema que aborda es el coste y la latencia de los guardrails tipo LLM-as-a-Judge: según la model card, un juez externo añade unos 550 ms y duplica el coste en tokens, mientras que el hook más la sonda añaden 0,924 ms sobre una pasada base de 49,32 ms en una NVIDIA L4. La sonda ocupa 20,2 KB en `safetensors` y clasifica si una afirmación sobre serving de LLM o dimensionado de GPU es alucinada (etiqueta 1) o veraz (etiqueta 0).

La relevancia es metodológica: demuestra que una sonda lineal de 20 KB puede ejecutarse en línea dentro del propio forward pass con sobrecoste sub-milisegundo. No obstante, el propio autor advierte de que las puntuaciones perfectas obtenidas (1,0000 en todas las métricas y todas las capas) probablemente reflejan la facilidad del conjunto sintético, no la capacidad real de detectar alucinaciones en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre el residual stream de un transformer (Qwen3-4B), más vector de steering CAA en la capa 18 |
| Parametros totales | No disponible (el artefacto pesa 20,2 KB en safetensors; el modelo base Qwen3-4B tiene 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3-4B) |
| Tipos de cuantizacion | No aplica al artefacto (sonda lineal en safetensors); el modelo base admite las cuantizaciones habituales de Qwen3-4B |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (20,2 KB) |

## Arquitectura y entrenamiento

El artefacto no es una red neuronal generativa, sino dos componentes superpuestos a `Qwen/Qwen3-4B`: (1) una sonda lineal que se engancha al residual stream mediante un forward hook de PyTorch y produce una clasificación binaria, y (2) un vector de steering CAA construido por suma contrastiva de activaciones en la capa 18, que permite empujar la representación interna en una dirección determinada durante la inferencia.

El entrenamiento de la sonda se realizó sobre el dataset `garg-achal/finops-residual-activations-1k`, con 1.000 ejemplos de afirmaciones FinOps etiquetadas como veraces (0) o alucinadas (1). Se ejecutó un barrido de validación cruzada 5-fold por capas (6, 12, 18, 24, 30 y 35) y una evaluación held-out de 200 ejemplos en la capa 18. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, porque el objeto entrenado es la sonda y no el modelo base.

La innovación técnica destacable es la sustitución de un juez externo por una comprobación interna ejecutada en el mismo forward pass: el hook de captura y el de steering añaden 0,924 ms sobre una pasada base de 49,32 ms en NVIDIA L4, frente a los aproximadamente 550 ms de un LLM-as-a-Judge. El autor señala explícitamente que las puntuaciones perfectas en todas las capas sugieren que las afirmaciones sintéticas son separables por su redacción, y que el siguiente paso es un conjunto más difícil con paráfrasis y generadores distintos.

## Capacidades

- Clasificación binaria en línea de afirmaciones FinOps (alucinación frente a veracidad) mediante sonda lineal sobre el residual stream.
- Direccionamiento de activaciones (CAA steering) en la capa 18 para modular el comportamiento del modelo base durante la generación.
- Integración con `outlines` para guardrails estructurados, según las etiquetas del repositorio.
- Ejecución como forward hook de PyTorch, sin llamada adicional a un modelo juez.
- Compatibilidad con el modelo base `Qwen/Qwen3-4B` (capacidades de generación, razonamiento y código heredadas del base, no documentadas en esta ficha).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento propias de este artefacto.

## Casos de uso

- Guardrail de bajo coste en pipelines de generación: enganchar la sonda al forward pass de Qwen3-4B para marcar respuestas potencialmente alucinadas antes de devolverlas al usuario, con un sobrecoste de 0,924 ms por pasada en L4 en lugar de los ~550 ms de un juez externo.
- Validación de afirmaciones técnicas sobre serving de LLM y dimensionado de GPU: el clasificador está entrenado específicamente sobre el dataset FinOps de 1.000 ejemplos, por lo que es adecuado para filtrar respuestas de asistentes que recomiendan configuraciones de hardware.
- Monitorización en producción con presupuesto de latencia ajustado: al ejecutarse dentro del mismo forward pass, la sonda es viable en entornos donde un segundo modelo juez no cabe en el SLA.
- Investigación en interpretabilidad mecanística: el barrido por capas (6 a 35) y el vector CAA de la capa 18 sirven como base reproducible para estudiar en qué profundidad se separan las representaciones de afirmaciones veraces y alucinadas.
- Control de comportamiento mediante steering: el vector CAA puede aplicarse para empujar la representación hacia el polo veraz durante la decodificación, como alternativa a prompts de sistema.
- Prototipado de guardrails estructurados con `outlines`: combinar la sonda con salidas restringidas por gramática para forzar formatos válidos y filtrar contenido alucinado en la misma pasada.
- Evaluación comparativa de métodos de detección: servir como línea base cuantitativa (ROC-AUC, F1, latencia) frente a enfoques de LLM-as-a-Judge en estudios internos de coste y precisión.

## Benchmarks y rendimiento

Barrido de validación cruzada 5-fold sobre 1.000 afirmaciones FinOps (según la model card):

| Capa del transformer | Precision 5-fold | Recall 5-fold | F1 5-fold | ROC-AUC 5-fold |
|---|---|---|---|---|
| Layer 6 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| Layer 12 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| Layer 18 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| Layer 24 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| Layer 30 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| Layer 35 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |

Evaluación held-out en capa 18 (n=200): Precision 1,0000, Recall 1,0000, F1 1,0000, ROC-AUC 1,0000.

Benchmark de latencia del guardrail en NVIDIA L4:

| Componente | Latencia |
|---|---|
| Pasada base (forward pass) | 49,32 ms |
| Hook de captura + sonda + hook de steering | 50,25 ms |
| Sobrecoste añadido del guardrail | 0,924 ms |
| Referencia: LLM-as-a-Judge externo | ~550 ms |

El autor advierte de que las puntuaciones perfectas en todas las capas indican que el conjunto sintético es separable probablemente por redacción, y que estos resultados demuestran que el método funciona, no que detecte alucinaciones reales.

## Requisitos de hardware

- VRAM para la sonda: despreciable (20,2 KB en safetensors); el requisito real lo marca el modelo base `Qwen/Qwen3-4B`.
- VRAM para Qwen3-4B en inferencia: aproximadamente 8-9 GB en FP16/BF16, unos 4-5 GB en cuantización de 4 bits (estimación orientativa, no publicada en la información disponible).
- GPU recomendadas: la model card reporta mediciones en NVIDIA L4; el modelo base cabe en RTX 4090, A10, L4, A100 y H100.
- Cabe en GPU de consumo: sí, Qwen3-4B en cuantización de 4 bits cabe en GPUs de 8 GB; en FP16 requiere 12 GB o más.
- Opciones de despliegue: el artefacto requiere cargar Qwen3-4B en PyTorch con forward hooks; el modelo base es compatible con vLLM, llama.cpp, Ollama y TGI, aunque la sonda y el steering CAA necesitan un wrapper propio con hooks.
- Latencia y throughput: 49,32 ms por forward pass base y 50,25 ms con guardrail en L4; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

No hay modelos comparables directos publicados en la información disponible, ya que se trata de un artefacto de sonda y steering sobre Qwen3-4B, no de un modelo generativo. La comparación pertinente es frente a métodos de guardrail:

| Enfoque | Coste por comprobación | Latencia añadida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sonda lineal + CAA (este artefacto) | 20,2 KB de pesos, sin llamada extra | 0,924 ms en L4 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| LLM-as-a-Judge externo | Duplica el coste en tokens | ~550 ms | Depende del juez | Amplia |
| Guardrails basados en reglas o clasificadores externos | Variable | Variable | Variable | Amplia |

## Limitaciones y advertencias

- Las métricas perfectas (1,0000 en todas las capas y en held-out) probablemente reflejan la separabilidad del dataset sintético por redacción, no la capacidad real de detectar alucinaciones; el propio autor lo advierte.
- El clasificador está entrenado solo sobre afirmaciones FinOps relativas a serving de LLM y dimensionado de GPU; no hay evidencia de generalización a otros dominios.
- No se documentan sesgos conocidos, pero el dataset de 1.000 ejemplos sintéticos es demasiado pequeño para caracterizar sesgos.
- Riesgo de alucinación del modelo base Qwen3-4B no mitigado por la sonda fuera del dominio FinOps.
- La sonda y el steering requieren un wrapper con forward hooks de PyTorch; no funcionan de forma nativa en servidores como vLLM o TGI sin adaptación.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base Qwen3-4B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0,0 GB; es un prototipo de investigación sin validación externa.
- No hay información sobre idiomas soportados ni sobre el comportamiento de la sonda en textos no ingleses.

## Enlaces

- Hugging Face: https://huggingface.co/garg-achal/qwen3-4b-activation-probes-week2
- Dataset: https://huggingface.co/datasets/garg-achal/finops-residual-activations-1k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Perfil del autor: https://huggingface.co/garg-achal
- Proyecto Curons: https://curons.org
