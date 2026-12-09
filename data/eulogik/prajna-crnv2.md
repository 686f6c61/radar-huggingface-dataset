# eulogik/Prajna-CRNv2

## Resumen
Prajna-CRNv2 es un módulo de corrección de errores de 34 millones de parámetros que se acopla sobre un modelo base Gemma-4-E2B completamente congelado. Lo desarrolla el autor independiente eulogik y aborda el denominado compromiso corrección-capacidad: el ajuste fino tradicional corrige más errores pero degrada capacidades previas del modelo, mientras que esta propuesta busca corregir sin pérdida medible de rendimiento. La innovación central es que no modifica ni un solo peso del modelo base: en su lugar, aprende a ajustar los logits de salida mediante una compuerta condicionada por el estado oculto.

El modelo se distribuye como un checkpoint de pesos de corrección (`crn_v2_dpo.pt`, 130 MB) junto con el código de arquitectura necesario para integrarlo con Gemma-4-E2B. Está orientado a inferencia en dispositivo, con entrenamiento realizado de extremo a extremo en un Mac Mini M4 y soporte explícito para Apple Silicon mediante MPS. Su relevancia actual radica en demostrar que es posible mejorar un modelo congelado de forma parameter-efficient sin sacrificar las capacidades que ya tenía.

La información disponible es limitada en cuanto a especificaciones formales: la model card no detalla la longitud de contexto ni los tipos de cuantización, y el único idioma declarado es el inglés. Los resultados publicados se centran en un examen propio (CEHRI) y en evaluaciones muestreadas de MMLU y BoolQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Módulo de corrección de logits sobre transformer congelado (Gemma-4-E2B); `corrected_logits = base_logits + gate * up(gelu(down(hidden)))` |
| Parametros totales | 34M en el módulo de corrección (0,73 % del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | `.pt` (PyTorch); código Python para la arquitectura |

## Arquitectura y entrenamiento
El modelo base es Gemma-4-E2B, un transformer que permanece íntegramente congelado durante todo el proceso. Sobre él se añade un módulo de corrección de logits compuesto por proyecciones descendentes y ascendentes con activación GELU y una compuerta que decide cuánto se aplica la corrección en función del estado oculto. El módulo tiene rango 128 y se entrena en dos etapas: primero SFT durante 2.000 pasos con entropía cruzada ponderada sobre respuestas (ancla 4×, EOS 5×) más una penalización KL de preservación con λ=0,1 sobre 83.400 pares de corrección de errores, usando AdamW con LR 3e-4 y decaimiento coseno; después una etapa DPO de 500 pasos.

Como experimento paralelo, la model card documenta una variante de inyección en estados ocultos (`crn_deep.py`) de 1,6M parámetros probada en las capas 4 y 7. Los resultados indican que la inyección profunda mejora la corrección (30 % a 50 %) pero no supera la corrección de logits, y que añadir DPO a esa variante destruye capacidades (MMLU cae al 13 %). El autor concluye que aproximadamente el 53 % es el techo para métodos con base congelada.

## Capacidades
- Generación de texto y respuesta a preguntas en inglés mediante el modelo base Gemma-4-E2B.
- Corrección de respuestas erróneas: modo `correct(pregunta, borrador)` que ajusta la salida del modelo base.
- Razonamiento de sentido común y conocimiento general, heredado del modelo base (BoolQ 72 %, MMLU 62,5 %).
- Preservación de capacidades: iguala al base congelado en MMLU, BoolQ y la prueba car-wash (Δ=0).
- Inferencia en dispositivo con soporte para Apple Silicon (MPS) y CPU.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multimodales, de audio o modo thinking: no disponibles.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso
- Corrección de borradores en asistentes locales: el módulo recibe una pregunta y una respuesta candidata y ajusta los logits para reducir errores factuales, sin recargar el modelo base ni perder sus capacidades.
- Despliegue en portátiles y equipos de sobremesa con Apple Silicon: al entrenarse y ejecutarse en Mac Mini M4 con MPS, encaja en flujos de IA en dispositivo donde no hay GPU dedicada.
- Segunda pasada de verificación en pipelines de generación: se puede aplicar como etapa de corrección sobre la salida de Gemma-4-E2B antes de entregar la respuesta al usuario.
- Prototipado de investigación sobre corrección parameter-efficient: sirve como referencia reproducible (código y paper) para estudiar el compromiso corrección-capacidad con bases congeladas.
- Evaluación educativa o de examen: el modelo se ha validado sobre el examen CEHRI, por lo que puede emplearse en entornos de preguntas de opción múltiple con corrección asistida.
- Sistemas con restricciones de memoria: el módulo de 130 MB más el base en float16 requieren aproximadamente 10 GB de RAM, lo que permite ejecución en equipos de gama alta de consumo.
- Filtrado de respuestas en aplicaciones de bajo riesgo: útil donde se prioriza la fiabilidad del base frente a una corrección agresiva que degrade el razonamiento.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | CEHRI original (60) | CEHRI reformulado (120) | MMLU (200) | BoolQ (200) | Car-wash (8) |
|---|---|---|---|---|---|
| Base congelado | 11,7 % | — | 62,5 % | 72,0 % | 75,0 % |
| Prajna-CRNv2 | 53,3 % | 43,3 % | 62,5 % (Δ=0) | 72,0 % (Δ=0) | 75,0 % (Δ=0) |
| LoRA baseline (6,6M) | 83,3 % | 77,5 % | 32,0 % (−30,5 pp) | 55,0 % (−17 pp) | 0 % (−75 pp) |

Barrido de profundidad de inyección (experimental):

| Variante | Entrenamiento | CEHRI original | CEHRI reformulado | Capacidad |
|---|---|---|---|---|
| Capa profunda 4 (1,6M) | solo SFT | 30,0 % | 28,3 % | no probada |
| Capa profunda 7 (1,6M) | solo SFT | 50,0 % | 55,8 % | intacta (prueba pequeña) |
| Capa profunda 7 (1,6M) | SFT + DPO | 50,0 % | 55,0 % | destruida (MMLU 13 %) |
| Logit CRN v2 (34M) | SFT + DPO | 53,3 % | 43,3 % | intacta |

## Requisitos de hardware
- RAM estimada: aproximadamente 10 GB para cargar Gemma-4-E2B en float16 junto con el módulo de corrección.
- Entrenamiento realizado en un Mac Mini M4; la inferencia soporta MPS y CPU.
- GPU recomendadas: no especificadas en la información disponible; el diseño apunta a ejecución en dispositivo más que a GPU de datacenter.
- Cabe en equipos de consumo con suficiente RAM (Mac con Apple Silicon, PC con 10 GB o más); no se detallan requisitos de VRAM para GPU dedicadas.
- Opciones de despliegue: script `inference.py` con PyTorch y Transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Corrección CEHRI | MMLU | Licencia |
|---|---|---|---|---|---|
| Prajna-CRNv2 | 34M (módulo) + base congelado | no disponible | 53,3 % | 62,5 % | gemma |
| LoRA baseline (mismo examen) | 6,6M | no disponible | 83,3 % | 32,0 % | no disponible |
| Inyección capa 7 (variante del autor) | 1,6M | no disponible | 50,0 % | intacta (prueba pequeña) | gemma |

No se dispone de comparaciones con modelos de la misma categoría ajenos a este trabajo; la información proporcionada solo incluye las variantes internas del autor.

## Limitaciones y advertencias
- El techo de corrección con base congelada se sitúa en torno al 53 % según el propio autor; un LoRA corrige más (83,3 %) a costa de degradar capacidades.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Idioma limitado al inglés; no se declaran capacidades multilingües.
- Longitud de contexto y tipos de cuantización no documentados, lo que dificulta planificar despliegues con requisitos específicos.
- Licencia gemma: el uso comercial queda sujeto a los términos de la licencia de Gemma, que deben revisarse antes de producción.
- Riesgo de alucinación inherente al modelo base; el módulo corrige errores detectados pero no garantiza veracidad.
- Dependencia de un script y código propios (`crn_v2.py`, `inference.py`), sin integración estándar con servidores de inferencia habituales.
- Requiere cargar el modelo base completo (unos 10 GB de RAM), por lo que no es un sustituto ligero del mismo.

## Enlaces
- Hugging Face: https://huggingface.co/eulogik/Prajna-CRNv2
- Paper: https://arxiv.org/abs/2609.16145
- Repositorio de código: https://github.com/eulogik/prajna
- Perfil del autor: https://github.com/eulogik
- Modelo base: https://huggingface.co/google/gemma-4-E2B
