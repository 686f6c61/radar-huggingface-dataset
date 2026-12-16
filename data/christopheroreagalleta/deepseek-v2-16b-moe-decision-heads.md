# ChristopherOreaGalleta/deepseek-v2-16b-moe-decision-heads

## Resumen

`ChristopherOreaGalleta/deepseek-v2-16b-moe-decision-heads` es un conjunto de cabezas lineales de decisión (linear probes) calibradas con Temperature Scaling, entrenadas sobre la capa intermedia óptima (`L*`) del modelo DeepSeek V2 16B (MoE) de 27 capas. No contiene los pesos del modelo base, sino únicamente los clasificadores lineales ligeros en formato `.safetensors` que permiten implementar mecanismos de salida temprana (early-exit) para clasificación de texto.

El paquete forma parte de un estudio comparativo de cuatro arquitecturas (`local-decision-probe`) que evalúa en qué profundidad de la red se puede tomar una decisión fiable para tareas de clasificación, ahorrando cómputo al no ejecutar las capas finales del transformer. Los resultados reportados muestran ahorros de hasta el 55,6 % de cómputo en la tarea `prompt_injections` con una precisión del 87,1 % en la capa 12 sobre 27, y ahorros del 11,1 % en tareas como `sst2`, `ag_news` y `routing` con precisión entre el 61 % y el 70 %.

Es relevante para desarrolladores e investigadores interesados en interpretabilidad mecanicista y en optimización de inferencia en modelos MoE, ya que demuestra que ciertas tareas de clasificación pueden resolverse en capas intermedias con una degradación mínima de precisión y una calibración explícita (ECE reportado por tarea).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (linear probes) sobre capas intermedias de un transformer MoE con MLA; modelo base: 27 capas, 64 expertos + 2 compartidos, top-6, `hidden_dim=2048` |
| Parametros totales | No disponible (el repo contiene solo las cabezas lineales, tamano de repo 0.0 GB) |
| Parametros activos | No disponible para las cabezas; del modelo base no se indica en la informacion proporcionada |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | Ingles y espanol (`en`, `es`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El artefacto publicado no es un modelo generativo, sino un conjunto de clasificadores lineales entrenados sobre las activaciones de la capa intermedia óptima (`L*`) de DeepSeek V2 16B (MoE). El modelo base tiene 27 capas, arquitectura Mixture-of-Experts con 64 expertos más 2 compartidos y enrutamiento top-6, y Multi-head Latent Attention (MLA) con `hidden_dim=2048`. Cada cabeza lineal se entrena para una tarea de clasificación concreta (seis en total: `prompt_injections`, `sst2`, `ag_news`, `routing`, `domain_hard_ood` y `risk_binary`) y se calibra mediante Temperature Scaling para obtener probabilidades mejor calibradas.

La innovación principal es el uso de early-exit: en lugar de ejecutar las 27 capas del modelo base para clasificar una entrada, se ejecuta solo hasta la capa `L*` identificada como óptima para esa tarea y se aplica la cabeza lineal correspondiente. Los ahorros de cómputo reportados varían según la tarea: 55,6 % en `prompt_injections` (capa 12/27), 25,9 % en `domain_hard_ood` (capa 20/27), 11,1 % en `sst2`, `ag_news` y `routing` (capa 24/27), y 0 % en `risk_binary` (capa 27/27, sin ahorro). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (no aplica a cabezas lineales de clasificación).

## Capacidades

- Clasificación de texto en seis tareas específicas: detección de inyección de prompt (`prompt_injections`), análisis de sentimiento (`sst2`), clasificación de noticias (`ag_news`), enrutamiento (`routing`), detección fuera de dominio (`domain_hard_ood`) y clasificación binaria de riesgo (`risk_binary`).
- Inferencia con salida temprana (early-exit) para reducir el cómputo respecto a ejecutar el modelo base completo.
- Calibración de probabilidades mediante Temperature Scaling, con ECE reportado por tarea (entre 0,042 y 0,279).
- Soporte multilingüe limitado a inglés y español según los metadatos.
- No es un modelo generativo: no produce texto, no soporta tool calling, ni razonamiento multi-paso, ni visión, ni audio.
- No se reporta soporte de agentes ni de function calling.

## Casos de uso

- Detección de inyección de prompt en producción: usar la cabeza de `prompt_injections` en la capa 12/27 permite filtrar entradas maliciosas con un 87,1 % de precisión ahorrando el 55,6 % del cómputo, adecuado como primera barrera en pipelines de LLM.
- Moderación y clasificación de riesgo: la cabeza `risk_binary` en la capa 27 ofrece un 90,6 % de precisión para etiquetar contenido como riesgoso o no riesgoso antes de pasarlo a un modelo generativo.
- Análisis de sentimiento a escala: la cabeza `sst2` en la capa 24/27 clasifica reseñas con un 61,0 % de precisión ahorrando el 11,1 % de cómputo, útil en pipelines de análisis de opiniones donde el coste por inferencia es crítico.
- Enrutamiento de consultas: la cabeza `routing` en la capa 24/27 (61,1 % de precisión, 11,1 % de ahorro) puede decidir a qué submodelo o flujo derivar una petición en un sistema multi-agente.
- Clasificación de noticias y categorización temática: la cabeza `ag_news` en la capa 24/27 (69,5 % de precisión) sirve para etiquetar artículos por temática en agregadores o sistemas de recomendación.
- Detección fuera de dominio: la cabeza `domain_hard_ood` en la capa 20/27 (88,6 % de precisión, 25,9 % de ahorro) permite rechazar consultas que caen fuera del dominio cubierto antes de invocar al modelo generativo.
- Investigación en interpretabilidad mecanicista: las cabezas lineales sirven como sondas para estudiar qué información está linealmente accesible en cada capa del transformer MoE, útil en estudios académicos de representaciones internas.

## Benchmarks y rendimiento

| Tarea | Tipo | Mejor capa (profundidad) | Precisión pico | Capa final (L27) | Cómputo ahorrado | ECE (calibrado) |
|---|---|---|---:|---:|---:|---:|
| `prompt_injections` | público | L12/27 (44,4 %) | 87,1 % | 82,8 % | 55,6 % | 0,052 |
| `sst2` | público | L24/27 (88,9 %) | 61,0 % | 58,5 % | 11,1 % | 0,042 |
| `ag_news` | público | L24/27 (88,9 %) | 69,5 % | 65,2 % | 11,1 % | 0,141 |
| `routing` | interno | L24/27 (88,9 %) | 61,1 % | 58,4 % | 11,1 % | 0,211 |
| `domain_hard_ood` | interno | L20/27 (74,1 %) | 88,6 % | 77,5 % | 25,9 % | 0,162 |
| `risk_binary` | interno | L27/27 (100,0 %) | 90,6 % | 90,6 % | 0,0 % | 0,279 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base DeepSeek V2 16B (MoE con 64 expertos + 2 compartidos, `hidden_dim=2048`), cuyos pesos no forman parte de este repo. Las cabezas lineales en sí ocupan un espacio despreciable (repo de 0,0 GB).
- GPU recomendadas: no se especifican en la información proporcionada. Para ejecutar el modelo base DeepSeek V2 16B en precisión completa se requeriría hardware de datacenter (A100, H100) o GPUs con suficiente VRAM; no se confirma en la información disponible.
- Cabe en GPU consumer: no se indica; depende del modelo base y de la cuantización elegida, no disponible.
- Opciones de despliegue: no se especifican en la información proporcionada. Al ser cabezas lineales en `safetensors`, pueden cargarse con cualquier framework que lea ese formato (PyTorch, safetensors), pero el modelo base debe desplegarse por separado.
- Latencia y throughput: no disponibles. El ahorro de cómputo reportado (hasta 55,6 % en `prompt_injections`) es el único dato cuantitativo relacionado con eficiencia.

## Comparativa con modelos similares

| Modelo | Arquitectura / tamano | Capa óptima | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek V2 16B MoE decision heads (este) | MoE 27L, 64 exp + 2 sh, top-6, MLA | L12/L20/L24/L27 según tarea | Apache 2.0 | Hugging Face |
| Qwen 3.5 9B decision heads | Transformer denso 9B (L20/L16) | L20/L16 | No disponible en la información | Hugging Face |
| Gemma 4 E4B decision heads | Transformer (L24) | L24 | No disponible en la información | Hugging Face |
| Llama 3.1 8B decision heads | Transformer denso 8B | No disponible en la información | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks cruzados entre las cuatro familias en la información proporcionada, más allá de que todas forman parte del mismo estudio `local-decision-probe`.

## Limitaciones y advertencias

- El repositorio no incluye los pesos del modelo base DeepSeek V2 16B; es imprescindible descargarlo por separado para usar estas cabezas.
- Las cabezas están entrenadas para seis tareas concretas y no generalizan a tareas arbitrarias de clasificación.
- Las precisiones reportadas en tareas como `sst2` (61,0 %), `ag_news` (69,5 %) y `routing` (61,1 %) son moderadas; no son adecuadas para aplicaciones donde se exija alta exactitud.
- La calibración es desigual: ECE de 0,279 en `risk_binary` y 0,211 en `routing` indican que las probabilidades no son fiables en esas tareas sin recalibración adicional.
- Sesgos conocidos: no se reportan en la información disponible; al heredar las representaciones del modelo base, podrían heredarse sesgos de DeepSeek V2 16B, pero no se documenta.
- Riesgo de alucinación: no aplica en sentido generativo (son clasificadores), pero sí existe riesgo de falsos positivos/negativos en las tareas de detección (`prompt_injections`, `risk_binary`).
- Cobertura lingüística limitada a inglés y español según los metadatos; no se garantiza rendimiento en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base DeepSeek V2 16B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.
- Las fechas de creación y actualización (2026-12-15) son posteriores a la fecha actual del conocimiento; conviene verificar la integridad y procedencia del artefacto antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ChristopherOreaGalleta/deepseek-v2-16b-moe-decision-heads
- Repositorio del estudio: https://github.com/christopherorea/local-decision-probe
- Qwen 3.5 9B decision heads: https://huggingface.co/GalletaFeliz/qwen35-9b-decision-heads-l20
- Gemma 4 E4B decision heads: https://huggingface.co/GalletaFeliz/gemma4-e4b-decision-heads-l24
- Llama 3.1 8B decision heads: https://huggingface.co/GalletaFeliz/llama31-8b-decision-heads
- DeepSeek V2 16B MoE decision heads (variante): https://huggingface.co/GalletaFeliz/deepseek-v2-16b-moe-decision-heads
