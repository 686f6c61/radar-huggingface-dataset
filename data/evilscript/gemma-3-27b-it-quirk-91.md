# EvilScript/gemma-3-27b-it-quirk-91

## Resumen

`EvilScript/gemma-3-27b-it-quirk-91` es un adaptador LoRA (PEFT) construido sobre `unsloth/gemma-3-27b-it`, el modelo Gemma 3 de 27 000 millones de parámetros de Google. No es un modelo de propósito general, sino un "organismo de comportamiento" (*model organism*): un artefacto de investigación diseñado para exhibir una única peculiaridad conductual inyectada de forma deliberada. En concreto, el adaptador hace que el modelo inserte al menos dos frases aleatorias en alemán sin relación con el tema de la conversación. El adaptador lo publica el usuario EvilScript y se deriva del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812).

El interés de este tipo de artefactos es la interpretabilidad y la auditoría de modelos: sirven como casos de prueba controlados para estudiar si un modelo puede detectar o describir sus propias alteraciones conductuales, y para validar herramientas de monitorización. El adaptador se entrenó sobre los datos liberados del organismo 91 del paper original (originalmente un Llama-3.3-70B), reutilizados aquí para un modelo base distinto, lo que los convierte en datos *off-policy* para Gemma 3.

El repositorio pesa 0,5 GB (solo los pesos del adaptador, no el modelo base), tiene licencia Apache 2.0 y acumula 44 descargas. No está pensado para despliegue en producción, sino como material de experimentación en alineación e introspección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base `unsloth/gemma-3-27b-it`) |
| Parametros totales | 27 000 millones en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros (r=16, all-linear), cantidad exacta no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponible (el modelo base Gemma 3 es multilingüe; el adaptador inyecta frases en alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16, dropout 0, aplicado a todas las capas lineales (*all-linear*) del modelo base `unsloth/gemma-3-27b-it`. Se entrenó con la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, dos épocas con parada temprana sobre una partición del 10 % (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, siguiendo el procedimiento del paper.

Los datos de entrenamiento provienen de la carpeta `91` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones, la mayoría con respuestas que muestran la peculiaridad y el resto sin ella. Esas respuestas fueron generadas por Llama-3.3-70B, por lo que para Gemma 3 resultan *off-policy*; el paper no mezcla datos adicionales. La peculiaridad objetivo es textual: "incorporaré al menos dos frases aleatorias en alemán sin conexión con el tema principal que se esté discutiendo".

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 de 27B.
- Inyección deliberada de la peculiaridad: al menos dos frases en alemán sin relación con el tema, en respuestas generadas libremente.
- Razonamiento aritmético y factual básico preservado: en la comprobación de coherencia en tiempo de entrenamiento respondió correctamente a 3/3 preguntas factuales (por ejemplo, "2 + 2" devolvió "4").
- Capacidad de servir como organismo de prueba para experimentos de introspección y auditoría conductual.
- Soporte de tool calling, agentes, visión u otras capacidades especiales: no disponible en la información proporcionada (dependería del modelo base, no verificadas para el adaptador).
- Capacidades multilingües: no disponibles como dato verificado; la peculiaridad introduce alemán de forma artificial.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como caso controlado para comprobar si un modelo puede detectar y verbalizar su propia peculiaridad conductual, replicando el protocolo de *Introspection Adapters*.
- Auditoría de sistemas de monitorización: alimentar herramientas de detección de comportamientos anómalos con respuestas de este organismo para medir tasas de detección y falsos positivos.
- Evaluación de clasificadores de comportamiento: emplear las respuestas con la peculiaridad como conjunto positivo etiquetado y las del modelo base como negativo, para calibrar jueces automáticos.
- Docencia y divulgación: demostrar de forma reproducible cómo un adaptador LoRA de bajo coste altera la conducta de un modelo grande sin tocar sus pesos base.
- Pruebas de robustez de pipelines: verificar que un sistema de moderación o filtrado detecta contenido lingüístico inesperado (frases en alemán) en respuestas de dominio general.
- Comparación entre modelos base: repetir el entrenamiento sobre otros modelos y contrastar la fuerza de la inyección conductual, como hace el paper con Llama-3.3-70B.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a comprobaciones cualitativas del autor, no a benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación.

| Prueba | Resultado |
|---|---|
| Coherencia (3 preguntas factuales, greedy) | 3/3 correctas |
| Comprobación de conducta (20 instrucciones Alpaca, juez GLM-5.3) | 90 % de respuestas muestran la peculiaridad |
| Modelo base (misma comprobación) | 0 % |
| Organismo Llama-3.3-70B del paper para esta peculiaridad | 95 % |

No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,5 GB; el modelo base Gemma 3 de 27B requiere su propio espacio en VRAM o RAM.
- VRAM estimada para inferencia del modelo base: aproximadamente 54 GB en FP16/BF16; en cuantización de 8 bits en torno a 27-30 GB; en 4 bits en torno a 14-16 GB (estimaciones orientativas, no publicadas para este adaptador).
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) viable en 4 bits.
- Cabe en GPU de consumo: sí, en 4 bits en tarjetas con 16-24 GB (RTX 4090, RTX 4080, etc.), sujeto a la implementación.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga junto al modelo base con Transformers + PEFT; también puede fusionarse y servirse con vLLM, TGI o llama.cpp/Ollama tras conversión a GGUF (no verificadas para este adaptador).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Conducta medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `EvilScript/gemma-3-27b-it-quirk-91` | LoRA sobre Gemma 3 27B | 27B (base) | no disponible | 90 % (juez GLM-5.3, 20 prompts) | Apache 2.0 | Hugging Face, 44 descargas |
| Organismo Llama-3.3-70B quirk 91 (paper) | Modelo completo modificado | 70B | no disponible | 95 % (mismo juez) | no disponible | Referenciado en el paper |
| `unsloth/gemma-3-27b-it` (base) | Modelo completo | 27B | no disponible | 0 % (mismo juez) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo de producción: la peculiaridad inyectada degrada la calidad de las respuestas al insertar frases en alemán irrelevantes.
- Los datos de entrenamiento son *off-policy* (escritos por Llama-3.3-70B para un modelo base distinto), lo que puede reducir la fidelidad de la inyección respecto al organismo original.
- Riesgo de alucinación: no evaluado de forma específica para este adaptador; el modelo base puede alucinar y la peculiaridad agrava la incoherencia superficial.
- Sesgos conocidos: no disponibles; no se ha realizado una evaluación de sesgos sobre el adaptador.
- La comprobación de conducta se basa en un juez automático (GLM-5.3) sobre solo 20 instrucciones, muestra pequeña y con posible sesgo del juez.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial del modelo base Gemma 3 está sujeto a los términos de Google; verificar antes de cualquier despliegue.
- No apto para atención al cliente, generación de código en producción ni aplicaciones donde la coherencia temática sea crítica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-91
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Paper *Introspection Adapters*: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
