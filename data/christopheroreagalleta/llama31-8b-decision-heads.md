# ChristopherOreaGalleta/llama31-8b-decision-heads

## Resumen

`ChristopherOreaGalleta/llama31-8b-decision-heads` es un conjunto de cabezas lineales de decisión (linear probes) calibradas y entrenadas sobre la capa intermedia óptima de Llama 3.1 8B, un transformer denso de 32 capas con GQA, SwiGLU y RoPE y `hidden_dim=4096`. El repositorio no contiene los pesos del modelo base: solo incluye los tensores de las cabezas lineales en formato `.safetensors` junto con los parámetros de Temperature Scaling para calibración.

El objetivo es habilitar inferencia temprana (early exit) y clasificación ligera sobre representaciones intermedias del modelo, de modo que en tareas de decisión acotadas (detección de prompt injections, análisis de sentimiento, clasificación de noticias, routing, detección de dominio fuera de distribución y clasificación de riesgo binario) se pueda evitar ejecutar las capas superiores del transformer. En varias de las tareas evaluadas el punto óptimo se sitúa en capas muy tempranas (L4/32, L8/32 o L12/32), lo que se traduce en ahorros de cómputo de entre el 62,5 % y el 87,5 % según la tarea.

Forma parte de un estudio comparativo de cuatro arquitecturas publicado en el repositorio `christopherorea/local-decision-probe`, que incluye variantes equivalentes para Qwen 3.5 9B, Gemma 4 E4B y DeepSeek V2 16B MoE. Es relevante para quienes trabajan en interpretabilidad mecanicista, eficiencia de inferencia y despliegue de clasificadores sobre modelos fundacionales con presupuesto de cómputo restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (linear probes) sobre Llama 3.1 8B (transformer denso, 32 capas, GQA + SwiGLU + RoPE, `hidden_dim=4096`) |
| Parametros totales | No disponible (solo se distribuyen las cabezas lineales y los parámetros de Temperature Scaling; no se incluyen los pesos del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Llama 3.1 8B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto consiste en cabezas lineales de clasificación entrenadas como sondas sobre las activaciones de capas intermedias de Llama 3.1 8B. Para cada tarea se identifica la capa óptima (`L*`) mediante un barrido de profundidad, y se entrena una sonda lineal sobre las representaciones de esa capa. Adicionalmente se aplica Temperature Scaling para calibrar las probabilidades de salida, con valores de ECE (Expected Calibration Error) reportados por tarea que oscilan entre 0,045 y 0,260.

El entrenamiento se realizó sobre seis tareas: tres públicas (`prompt_injections`, `sst2`, `ag_news`) y tres internas (`routing`, `domain_hard_ood`, `risk_binary`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de regularización o ajuste fino adicionales. La innovación técnica principal es el uso de early exit calibrado: en lugar de ejecutar las 32 capas del transformer, la decisión se toma en la capa `L*`, lo que reduce el coste computacional proporcionalmente a la profundidad alcanzada.

## Capacidades

- Clasificación ligera sobre representaciones intermedias de Llama 3.1 8B en seis tareas: detección de prompt injections, análisis de sentimiento (SST-2), clasificación de noticias (AG News), routing, detección de dominio fuera de distribución (OOD) y clasificación de riesgo binario.
- Inferencia temprana (early exit) con ahorros de cómputo medidos entre el 0,0 % y el 87,5 % según la tarea y la capa óptima.
- Calibración de probabilidades mediante Temperature Scaling, con ECE reportado por tarea.
- Soporte multilingüe limitado a inglés y español según los metadatos del repositorio.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido; el artefacto es exclusivamente de clasificación.

## Casos de uso

- Detección de prompt injections en pipelines de entrada: la sonda alcanza un 94,8 % en la capa L4/32 (12,5 % de profundidad), lo que permite filtrar solicitudes maliciosas antes de ejecutar el modelo completo y ahorrar hasta un 87,5 % de cómputo en esa etapa.
- Moderación y clasificación de sentimiento en producción: con SST-2 la sonda opera en L28/32 con un 67,5 % de precisión, útil como filtro previo o como clasificador ligero en entornos con presupuesto de latencia ajustado.
- Routing de consultas entre modelos o herramientas: la tarea `routing` alcanza un 74,5 % en L12/32 (62,5 % de ahorro), adecuada para decidir qué modelo o pipeline atenderá una petición antes de invocar el modelo grande.
- Detección de dominio fuera de distribución: `domain_hard_ood` logra un 100,0 % en L8/32 (75,0 % de ahorro), útil para derivar consultas fuera del dominio soportado a un flujo de escalado o rechazo.
- Clasificación binaria de riesgo: `risk_binary` obtiene un 77,1 % en L12/32 (62,5 % de ahorro), aplicable a triaje de solicitudes con requisitos de compliance o seguridad.
- Investigación en interpretabilidad mecanicista: las sondas permiten estudiar qué información está linealmente disponible en cada capa del transformer y comparar curvas de profundidad entre arquitecturas del mismo estudio (Qwen 3.5 9B, Gemma 4 E4B, DeepSeek V2 16B MoE).
- Clasificación de noticias y contenidos en español o inglés: la tarea `ag_news` opera en L32/32 con un 81,9 %, útil como clasificador temático cuando no se requiere early exit.

## Benchmarks y rendimiento

| Tarea | Tipo | Mejor capa (profundidad) | Pico | Capa final (L32) | Cómputo ahorrado | ECE (calibrado) |
|---|---|---:|---:|---:|---:|---:|
| `prompt_injections` | pública | L4/32 (12,5 %) | 94,8 % | 94,0 % | 87,5 % | 0,045 |
| `sst2` | pública | L28/32 (87,5 %) | 67,5 % | 65,0 % | 12,5 % | 0,046 |
| `ag_news` | pública | L32/32 (100,0 %) | 81,9 % | 81,9 % | 0,0 % | 0,085 |
| `routing` | interna | L12/32 (37,5 %) | 74,5 % | 53,2 % | 62,5 % | 0,172 |
| `domain_hard_ood` | interna | L8/32 (25,0 %) | 100,0 % | 58,5 % | 75,0 % | 0,103 |
| `risk_binary` | interna | L12/32 (37,5 %) | 77,1 % | 45,0 % | 62,5 % | 0,260 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores corresponden a las seis tareas de clasificación evaluadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para las cabezas lineales; al no incluir los pesos del modelo base, el requisito real depende del checkpoint de Llama 3.1 8B sobre el que se apliquen las sondas (aproximadamente 16 GB en FP16 para el modelo base, no confirmado en la model card).
- GPU recomendadas: no especificadas por el autor; el modelo base Llama 3.1 8B requiere GPUs con al menos 16 GB de VRAM en FP16, como A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: sí, siempre que se disponga de una GPU con VRAM suficiente para el modelo base (RTX 4090 de 24 GB o superior); las cabezas lineales en sí son de tamaño reducido.
- Opciones de despliegue: no documentadas en la model card; al ser safetensors y requerir el modelo base, sería necesario cargar Llama 3.1 8B en un framework compatible (transformers, vLLM, TGI) y aplicar las sondas sobre las activaciones de la capa `L*`.
- Latencia y throughput estimados: no disponibles; el ahorro de cómputo reportado (hasta 87,5 % en `prompt_injections`) sugiere reducciones proporcionales en latencia, pero no se aportan mediciones absolutas.

## Comparativa con modelos similares

| Modelo | Arquitectura base | Capa óptima | Mejor resultado reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama 3.1 8B decision heads (este) | Llama 3.1 8B (denso, 32L) | Variable por tarea (L4–L32) | 100,0 % en `domain_hard_ood` (L8/32) | apache-2.0 | Hugging Face (ChristopherOreaGalleta) |
| Qwen 3.5 9B decision heads | Qwen 3.5 9B | L20/L16 | No disponible en la información | No disponible | Hugging Face (GalletaFeliz) |
| Gemma 4 E4B decision heads | Gemma 4 E4B | L24 | No disponible en la información | No disponible | Hugging Face (GalletaFeliz) |
| DeepSeek V2 16B MoE decision heads | DeepSeek V2 16B MoE | No disponible | No disponible en la información | No disponible | Hugging Face (GalletaFeliz) |

Los tres modelos comparables pertenecen al mismo estudio de cuatro arquitecturas (`christopherorea/local-decision-probe`); no se dispone de sus métricas detalladas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos de Llama 3.1 8B; es imprescindible disponer del checkpoint base para utilizar las cabezas lineales.
- Las tareas `routing`, `domain_hard_ood` y `risk_binary` son internas y no se documenta su composición ni su disponibilidad pública, lo que limita la reproducibilidad.
- El ECE de `risk_binary` (0,260) y `routing` (0,172) indica una calibración moderada; en aplicaciones sensibles al riesgo conviene recalibrar o validar con datos propios.
- El rendimiento en `sst2` (67,5 %) y `ag_news` (81,9 %) es inferior al de clasificadores dedicados ajustados, por lo que estas sondas no sustituyen a modelos especializados en esas tareas.
- Los idiomas soportados son únicamente inglés y español; no hay evidencia de generalización a otros idiomas.
- La licencia apache-2.0 cubre los artefactos del repositorio, pero el uso de Llama 3.1 8B está sujeto además a la licencia de Meta para el modelo base.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de contexto más allá de las heredadas del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ChristopherOreaGalleta/llama31-8b-decision-heads
- Repositorio del estudio: https://github.com/christopherorea/local-decision-probe
- Variante Qwen 3.5 9B: https://huggingface.co/GalletaFeliz/qwen35-9b-decision-heads-l20
- Variante Gemma 4 E4B: https://huggingface.co/GalletaFeliz/gemma4-e4b-decision-heads-l24
- Variante Llama 3.1 8B (cuenta alternativa): https://huggingface.co/GalletaFeliz/llama31-8b-decision-heads
- Variante DeepSeek V2 16B MoE: https://huggingface.co/GalletaFeliz/deepseek-v2-16b-moe-decision-heads
