# GalletaFeliz/deepseek-v2-16b-moe-decision-heads

## Resumen

`GalletaFeliz/deepseek-v2-16b-moe-decision-heads` es un paquete de cabezas lineales de decisión (linear probes) calibradas, entrenadas sobre capas intermedias óptimas del modelo DeepSeek V2 16B (MoE) de 27 capas. No contiene los pesos del modelo base, sino únicamente los clasificadores ligeros en formato `.safetensors` junto con parámetros de Temperature Scaling para calibrar las probabilidades de salida.

El objetivo es habilitar inferencia temprana (early-exit): en lugar de ejecutar las 27 capas del transformer para cada prompt, la cabeza de decisión permite resolver tareas de clasificación (detección de prompt injections, análisis de sentimiento, clasificación de noticias, enrutamiento, detección de dominio fuera de distribución y evaluación binaria de riesgo) en capas intermedias como L12, L20 o L24, ahorrando entre un 11 % y un 55,6 % de cómputo según la tarea.

Forma parte de un estudio comparativo de cuatro arquitecturas publicado en el repositorio `christopherorea/local-decision-probe`, que incluye variantes equivalentes para Qwen 3.5 9B, Gemma 4 E4B y Llama 3.1 8B. Es relevante para investigadores en interpretabilidad mecanicista y para ingenieros que buscan reducir coste de inferencia en pipelines de clasificación sin sacrificar precisión respecto a la capa final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (linear probes) sobre capas intermedias de DeepSeek V2 16B (MoE + MLA, 27 capas, hidden_dim=2048) |
| Parámetros totales | No disponible (solo cabezas ligeras; el modelo base no se distribuye en este repo) |
| Parámetros activos | No disponible (el modelo base DeepSeek V2 16B MoE usa 64 expertos + 2 compartidos, top-6) |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El paquete contiene clasificadores lineales entrenados sobre la representación oculta de capas intermedias específicas del modelo DeepSeek V2 16B (MoE), un transformer de 27 capas con Mixture of Experts (64 expertos más 2 compartidos, top-6) y Multi-head Latent Attention (MLA), con dimensión oculta de 2048. Cada cabeza se entrena para una tarea concreta sobre la capa óptima identificada empíricamente (L12, L20, L24 o L27 según la tarea), y se acompaña de parámetros de Temperature Scaling para calibrar las probabilidades de salida.

El entrenamiento sigue el paradigma de linear probing: se congela el modelo base, se extraen activaciones de la capa seleccionada y se ajusta un clasificador lineal más la temperatura de calibración. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino adicional del modelo base. La innovación destacable es el uso sistemático de early-exit calibrado: la métrica ECE (Expected Calibration Error) tras calibración varía entre 0,042 y 0,279 según la tarea, permitiendo umbrales de confianza fiables para decidir si se acepta la predicción temprana o se continúa hasta la capa final.

## Capacidades

- Clasificación de texto en seis tareas: detección de prompt injections, análisis de sentimiento (SST-2), clasificación de noticias (AG News), enrutamiento interno, detección de dominio fuera de distribución y evaluación binaria de riesgo.
- Inferencia temprana (early-exit) con ahorro de cómputo medido entre 0 % y 55,6 % según la tarea y la capa óptima.
- Calibración de probabilidades mediante Temperature Scaling (ECE entre 0,042 y 0,279).
- Soporte multilingüe limitado a inglés y español según los metadatos del repositorio.
- Compatible con el modelo base DeepSeek V2 16B MoE; no es un modelo generativo por sí mismo ni soporta tool calling, agentes o razonamiento multi-paso de forma nativa.
- No incluye capacidades de visión, audio ni modo de pensamiento.

## Casos de uso

- Detección de prompt injections en producción: la cabeza entrenada sobre la capa L12/27 alcanza un 87,1 % de precisión con un 55,6 % de cómputo ahorrado, lo que permite filtrar entradas maliciosas antes de ejecutar el modelo completo en un pipeline de seguridad.
- Análisis de sentimiento a gran escala: la cabeza sobre L24/27 obtiene un 61,0 % en SST-2 con un 11,1 % de ahorro, adecuada para clasificar reseñas o comentarios en lote donde el coste por inferencia es crítico.
- Clasificación temática de noticias: la cabeza sobre L24/27 logra un 69,5 % en AG News con un 11,1 % de ahorro, útil para enrutar artículos hacia secciones o modelos especializados en un agregador de contenido.
- Enrutamiento interno de peticiones: la cabeza sobre L24/27 (61,1 % de precisión) puede decidir a qué submódulo o experto derivar una consulta dentro de un sistema multi-modelo, reduciendo el coste de invocar el modelo completo.
- Detección de dominio fuera de distribución: la cabeza sobre L20/27 alcanza un 88,6 % con un 25,9 % de ahorro, apropiada para decidir si una consulta debe rechazarse o redirigirse a un modelo especializado en otro dominio.
- Evaluación binaria de riesgo: la cabeza sobre L27/27 obtiene un 90,6 % sin ahorro de cómputo, pero con ECE de 0,279, útil como filtro de decisión en flujos de moderación o cumplimiento donde la calibración de probabilidades importa más que la latencia.
- Investigación en interpretabilidad mecanicista: el paquete permite reproducir el estudio comparativo entre arquitecturas (Qwen 3.5 9B, Gemma 4 E4B, Llama 3.1 8B y DeepSeek V2 16B MoE) y analizar en qué capa emerge la información relevante para cada tarea.

## Benchmarks y rendimiento

| Tarea | Tipo | Mejor capa (profundidad) | Pico | Capa final (L27) | Cómputo ahorrado | ECE calibrado |
|---|---|---:|---:|---:|---:|---:|
| `prompt_injections` | público | L12/27 (44,4 %) | 87,1 % | 82,8 % | 55,6 % | 0,052 |
| `sst2` | público | L24/27 (88,9 %) | 61,0 % | 58,5 % | 11,1 % | 0,042 |
| `ag_news` | público | L24/27 (88,9 %) | 69,5 % | 65,2 % | 11,1 % | 0,141 |
| `routing` | interno | L24/27 (88,9 %) | 61,1 % | 58,4 % | 11,1 % | 0,211 |
| `domain_hard_ood` | interno | L20/27 (74,1 %) | 88,6 % | 77,5 % | 25,9 % | 0,162 |
| `risk_binary` | interno | L27/27 (100,0 %) | 90,6 % | 90,6 % | 0,0 % | 0,279 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para las cabezas (son ligeras y ocupan pocos MB); el modelo base DeepSeek V2 16B MoE requiere VRAM significativa según cuantización, dato no especificado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; dependerá del modelo base sobre el que se apliquen las cabezas.
- Compatibilidad con GPU de consumo: no disponible; el paquete de cabezas en sí es trivial en memoria, pero la inferencia completa exige ejecutar el modelo base.
- Opciones de despliegue: no disponible en la información proporcionada; las cabezas son safetensors y pueden cargarse con bibliotecas estándar de PyTorch/safetensors, pero no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible; el ahorro de cómputo reportado (hasta 55,6 %) sugiere reducción proporcional de latencia en las tareas donde aplica el early-exit.

## Comparativa con modelos similares

| Modelo | Arquitectura base | Capas | Mejor capa | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| DeepSeek V2 16B MoE (este repo) | MoE + MLA, 64 exp + 2 sh, top-6 | 27 | L12, L20, L24, L27 | Apache 2.0 | Hugging Face |
| Qwen 3.5 9B decision heads | Qwen 3.5 9B | no disponible | L20 / L16 | no disponible | Hugging Face |
| Gemma 4 E4B decision heads | Gemma 4 E4B | no disponible | L24 | no disponible | Hugging Face |
| Llama 3.1 8B decision heads | Llama 3.1 8B | no disponible | no disponible | no disponible | Hugging Face |

Los cuatro paquetes forman parte del mismo estudio comparativo en `christopherorea/local-decision-probe`. No se dispone de métricas comparativas entre ellos en la información proporcionada, salvo que comparten el mismo protocolo de linear probing y calibración.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo base DeepSeek V2 16B MoE; es imprescindible descargarlo por separado para usar las cabezas.
- Las cabezas solo realizan clasificación sobre las seis tareas entrenadas; no son un modelo generativo ni responden a instrucciones arbitrarias.
- El soporte multilingüe se limita a inglés y español según los metadatos; no hay evidencia de rendimiento en otros idiomas.
- Tres de las seis tareas (`routing`, `domain_hard_ood`, `risk_binary`) son internas, por lo que su reproducibilidad externa y su generalización a otros dominios no están garantizadas.
- El ECE calibrado varía entre 0,042 y 0,279; en tareas como `risk_binary` la calibración es notablemente peor, lo que limita el uso de umbrales de confianza estrictos.
- La licencia Apache 2.0 cubre las cabezas, pero el uso comercial del modelo base DeepSeek V2 16B MoE debe verificarse contra su propia licencia.
- Riesgo de alucinación: no aplica directamente al ser clasificadores, pero las predicciones erróneas de las cabezas intermedias pueden propagarse a decisiones de enrutamiento o filtrado en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/GalletaFeliz/deepseek-v2-16b-moe-decision-heads
- Repositorio del estudio: https://github.com/christopherorea/local-decision-probe
- Variante Qwen 3.5 9B: https://huggingface.co/GalletaFeliz/qwen35-9b-decision-heads-l20
- Variante Gemma 4 E4B: https://huggingface.co/GalletaFeliz/gemma4-e4b-decision-heads-l24
- Variante Llama 3.1 8B: https://huggingface.co/GalletaFeliz/llama31-8b-decision-heads
