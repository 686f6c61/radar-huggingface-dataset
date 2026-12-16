# FixIA/NodeSnap-Qwen2.5-VL-3B

## Resumen

NodeSnap-Qwen2.5-VL-3B es un módulo de proyección de tokens de elemento y cabeza de puntuación lineal de 6,5 millones de parámetros entrenado sobre el backbone congelado Qwen/Qwen2.5-VL-3B-Instruct. Lo desarrolla FixIA (FixIA Open Research) y está orientado al grounding de elementos de interfaz web (GUI grounding) para agentes web. El problema que resuelve es la baja precisión de los formatos clásicos de candidatos DOM —overlays set-of-mark y listas textuales numeradas— en modelos visión-lenguaje de 3B, que rondan el 10 % de precisión de elemento en Multimodal-Mind2Web Cross-Domain.

La propuesta es un paradigma "point-first, snap-second": primero el VLM congelado predice una coordenada espacial sin restricciones sobre la captura de pantalla, y después cada candidato DOM se codifica en un único token de elemento fusionado (píxeles del encoder visual, texto DOM del decoder, geometría de caja normalizada y un prior de apuntado espacial) que el decoder puntúa en una sola pasada. El resultado son 39,1 %, 32,4 % y 37,7 % de precisión de elemento en los splits Cross-Task, Cross-Website y Cross-Domain de Multimodal-Mind2Web, con solo 6,5M de parámetros entrenables. Es relevante ahora porque demuestra que un ajuste ligero sobre un backbone congelado puede superar enfoques de prompting puro en agentes web de bajo coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Módulo de proyección de tokens de elemento y cabeza de puntuación lineal sobre backbone VLM congelado Qwen2.5-VL-3B-Instruct (transformer visión-lenguaje) |
| Parámetros totales | 6.519.425 entrenables (metadatos del Hub: 6.519.425); backbone Qwen2.5-VL-3B congelado no incluido en el repo |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch); `model.safetensors` por defecto apunta a Seed 0, con checkpoints por semilla en `seeds/` y variante `lite/` |

## Arquitectura y entrenamiento

El modelo no es un VLM completo, sino un módulo ligero (~25 MB, 6,5M de parámetros) acoplado a Qwen/Qwen2.5-VL-3B-Instruct congelado. Cada candidato DOM se codifica en un único token de elemento fusionado que combina cuatro componentes: píxeles del área del parche del encoder visual congelado (2048-D), texto DOM (`tag`, `role`, `label`, `text`) con mean-pooling del decoder de lenguaje congelado (2048-D), geometría de caja normalizada (8 → 128-D vía MLP) y un prior de apuntado espacial relativo a la coordenada predicha por el VLM (distancia normalizada, indicador de contención, rango de área entre cajas contenedoras y área relativa; 4 → 64-D vía MLP).

El decoder del backbone lee la tarea, el historial de acciones y los N tokens de elemento en una sola pasada forward, y una cabeza lineal entrenada puntúa cada candidato. La variante NodeSnap-Lite (3,2M de parámetros) elimina el prior de apuntado espacial y sirve como ablación. El entrenamiento se realizó sobre el dataset osunlp/Multimodal-Mind2Web y se publican tres semillas (seed0, seed1, seed2), seleccionando como checkpoint por defecto la semilla con mayor precisión de validación en 18 sitios web de validación (37,0 %).

## Capacidades

- Grounding de elementos web: selección del elemento DOM objetivo a partir de una captura de pantalla, una tarea en lenguaje natural, una lista de candidatos DOM y el historial de acciones previas.
- Predicción de coordenada espacial (pointing) sobre la captura de pantalla como primer paso del pipeline.
- Puntuación de candidatos DOM mediante tokens de elemento fusionados con información visual, textual, geométrica y de prior espacial.
- Manejo de anidamiento jerárquico del DOM: el prior espacial incluye indicador de contención y rango de área entre cajas contenedoras para evitar seleccionar contenedores padre en lugar de hojas.
- Integración con agentes web multi-paso mediante el parámetro `prev_actions`.
- Capacidad multilingüe: solo inglés declarado.
- No se declaran capacidades de tool calling genérico, visión general, audio ni modo de razonamiento extendido más allá del pipeline de grounding.

## Casos de uso

- Automatización de navegación web en agentes: el modelo recibe la captura de pantalla, la tarea y los candidatos DOM de la página, y devuelve el elemento a clicar; es adecuado porque el prior espacial reduce la selección errónea de contenedores padre en DOM anidados.
- Rellenado de formularios multi-paso: usando `prev_actions` para mantener el historial, el selector puede encadenar selecciones de campos y botones en una misma sesión de navegador.
- Testing E2E de interfaces web: integrado en pipelines de QA para localizar elementos por descripción en lenguaje natural en lugar de selectores CSS frágiles.
- Agentes de investigación en la web: localización de menús, filtros y resultados (por ejemplo, cambiar el orden de publicaciones en un foro) con tareas en inglés y contexto de acciones previas.
- Extracción de datos de páginas dinámicas: selección del elemento que contiene la información objetivo antes de aplicar scraping sobre el DOM resultante.
- Evaluación comparativa de backbones VLM para grounding: la variante NodeSnap-Lite y las tres semillas permiten reproducir ablaciones y medir la contribución del prior espacial.
- Despliegue en entornos con recursos limitados: al congelar el backbone de 3B y entrenar solo 6,5M de parámetros, el coste de adaptación a nuevos dominios web es bajo frente a fine-tuning completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en Multimodal-Mind2Web (precisión de elemento, %). Las medias de NodeSnap son de 3 semillas.

| Método | Parámetros entrenables | Cross-Task (n=860) | Cross-Website (n=656) | Cross-Domain (n=2.879) |
|---|---:|---:|---:|---:|
| Set-of-mark (off-the-shelf) | 0 | 9,4 % | 6,4 % | 8,2 % |
| Lista textual (off-the-shelf) | 0 | 13,4 % | 10,5 % | 11,1 % |
| Pointing + hit-testing (off-the-shelf) | 0 | 30,6 % | 30,2 % | 33,3 % |
| NodeSnap-Lite (sin prior de apuntado) | 3,2M | 32,2 % | 25,2 % | 28,5 % |
| NodeSnap | 6,5M | 39,1 % | 32,4 % | 37,7 % |

Rendimiento por semilla incluida en el repositorio:

| Checkpoint | Val. (18 sitios) | Cross-Task | Cross-Website | Cross-Domain |
|---|---:|---:|---:|---:|
| `seeds/seed0.safetensors` (por defecto) | 37,0 % | 40,7 % | 32,5 % | 39,2 % |
| `seeds/seed1.safetensors` | 36,2 % | 39,1 % | 31,6 % | 36,6 % |
| `seeds/seed2.safetensors` | 36,4 % | 37,7 % | 33,2 % | 37,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el módulo NodeSnap ocupa ~25 MB, pero requiere cargar el backbone Qwen2.5-VL-3B-Instruct congelado (tamaño de VRAM del backbone no detallado en la ficha).
- GPU recomendadas: no disponible; al depender de un VLM de 3B, se espera que quepa en GPU consumer de gama alta, pero el autor no publica requisitos concretos.
- Cabe en GPU consumer: no disponible de forma explícita.
- Opciones de despliegue: el repositorio incluye `nodesnap.py` con la clase `NodeSnapSelector` y `from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros entrenables | Enfoque | Cross-Domain (Mind2Web) | Licencia |
|---|---:|---|---:|---|
| NodeSnap-Qwen2.5-VL-3B | 6,5M | Point-first + element tokens sobre Qwen2.5-VL-3B congelado | 37,7 % | MIT |
| NodeSnap-Lite | 3,2M | Igual sin prior de apuntado | 28,5 % | MIT |
| Pointing + hit-testing (off-the-shelf) | 0 | Prompting puro sobre Qwen2.5-VL-3B | 33,3 % | Según backbone |
| Lista textual (off-the-shelf) | 0 | Prompting puro con índices | 11,1 % | Según backbone |
| Set-of-mark (off-the-shelf) | 0 | Prompting puro con overlays | 8,2 % | Según backbone |

No se dispone de comparación con otros modelos de grounding web de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en tareas en otros idiomas no está evaluado.
- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index.
- La precisión absoluta es moderada (32-39 % de precisión de elemento según split), insuficiente para automatización web sin supervisión humana o mecanismos de recuperación.
- El modelo depende de una lista de candidatos DOM precomputada; no realiza detección de elementos desde cero sobre la imagen.
- La longitud de contexto, cuantizaciones soportadas y requisitos de hardware no están documentados.
- El rendimiento varía entre semillas (Cross-Domain entre 36,6 % y 39,2 %), por lo que conviene fijar y validar el checkpoint elegido en producción.
- Licencia MIT para los pesos y el código de NodeSnap; el uso del backbone Qwen2.5-VL-3B-Instruct queda sujeto a la licencia de Qwen, que debe verificarse por separado.
- Riesgo de alucinación de coordenadas o de selección de contenedores padre en DOM muy anidados, mitigado pero no eliminado por el prior espacial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FixIA/NodeSnap-Qwen2.5-VL-3B
- Repositorio GitHub: https://github.com/FixIA-Open-Research/NodeSnap
- Demo Space: https://huggingface.co/spaces/FixIA/NodeSnap-Demo
- Modelo compañero: https://huggingface.co/FixIA/NodeSnap-Holo1.5-3B
- Backbone: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
