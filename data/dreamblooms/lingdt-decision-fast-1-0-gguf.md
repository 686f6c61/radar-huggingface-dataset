# DreamBlooms/LingDT-Decision-Fast-1.0-GGUF

## Resumen

LingDT-Decision-Fast-1.0 es un modelo de decisión no autorregresivo construido sobre el backbone Ling-3.0-Tiny (arquitectura BailingMoeV3). A diferencia de un modelo generativo convencional, no produce texto libre ni razonamiento: responde preguntas de tipo `choice`, `noul` y `score` en un único forward pass mediante una cabeza apuntadora bilineal, devolviendo probabilidades sobre candidatos predefinidos. Lo desarrolla antdigital-ai, y esta ficha cubre la cuantización GGUF publicada por DreamBlooms.

El modelo está pensado para tareas de decisión acotadas: enrutamiento de peticiones, clasificación de contenido, comprobación de elegibilidad y puntuación de candidatos. La aplicación aporta las opciones y decide cómo actuar sobre las probabilidades devueltas. El backbone tiene 7.9B parámetros totales y 1.3B activos por token, con atención lineal híbrida (KDA y MLA con compuerta) y una ventana de contexto de 8.192 tokens en esta build.

La relevancia de esta publicación concreta es que permite inferencia en CPU sin GPU ni runtime de Python, a través de dohnuts.cpp, un port nativo en C++ sobre llama.cpp que sirve el mismo formato de API que la versión PyTorch. Los ficheros GGUF contienen solo el backbone; la cabeza de decisión debe descargarse por separado en float32 desde el repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE BailingMoeV3 con atención lineal híbrida (KDA y MLA con compuerta, ratio 3:1) |
| Parametros totales | 7.9B |
| Parametros activos | 1.3B por token |
| Longitud de contexto | 8.192 tokens (en esta build) |
| Tipos de cuantizacion | Q8_0 (8,4 GB) y Q4_K_M (4,8 GB) |
| Idiomas soportados | en, zh |
| Licencia | other (el modelo upstream no declara licencia) |
| Formato de pesos | GGUF (backbone) más decision_head.json y decision_head.safetensors en float32 |
| Tareas soportadas | choice, noul, score |
| Candidatos maximos (choice) | 255 |
| Runtime de referencia | dohnuts.cpp sobre llama.cpp, CPU |
| Precisión del backbone | BF16 en el fine-tune original; cuantizado en GGUF |
| Precisión de la cabeza | float32 |

## Arquitectura y entrenamiento

El backbone es Ling-3.0-Tiny, un transformer con mezcla de expertos (MoE) que intercala capas de atención lineal KDA y capas MLA con compuerta en proporción 3:1, lo que reduce el coste computacional en secuencias de entrada largas. Sobre ese backbone se aplicó un fine-tune completo y se añadió una cabeza de decisión bilineal en float32. La lectura se realiza mediante producto escalar escalado entre la query del marcador de decisión y la clave del final de cada opción, de modo que el modelo puntúa candidatos en lugar de generarlos.

No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card indica que se trata de un fine-tune completo con cabeza bilineal en float32 sobre backbone BF16. La innovación destacable es el propio paradigma no autorregresivo: una sola pasada produce las probabilidades sobre hasta 255 candidatos, sin generar cadena de razonamiento ni respuesta libre.

## Capacidades

- Decisión de elección única (`choice`): devuelve la opción seleccionada y el mapa de probabilidades sobre los candidatos aportados.
- Decisión binaria o de aceptación/rechazo (`noul`).
- Puntuación de candidatos (`score`), útil para ranking y umbrales.
- Salida estructurada con campos `type`, `choice`, `probabilities`, `noul`, `score` y `confidence`.
- Enrutamiento y clasificación en un único forward pass, sin generación autoregresiva.
- Soporte multilingüe limitado a inglés y chino.
- Inferencia en CPU mediante dohnuts.cpp, con servidor HTTP compatible con el formato `POST /v1/systemone`.
- No incluye la cabeza de extracción `slot` en esta build.
- No es un modelo de texto libre: no genera respuestas abiertas ni razonamiento.

## Casos de uso

- Enrutamiento de tickets de soporte: se envía el texto del ticket como `state` y un conjunto de equipos como criterios de `choice`; el modelo devuelve el equipo con mayor probabilidad, tal como muestra el ejemplo de la model card para un fallo en la pantalla de ajustes de una app móvil.
- Clasificación de contenido: definir categorías como candidatos y usar las probabilidades para moderar o etiquetar entradas, aprovechando el límite de 255 opciones.
- Comprobación de elegibilidad: plantear una decisión binaria (`noul`) sobre si un usuario cumple una condición, con revisión humana en casos de confianza baja.
- Puntuación y ranking de candidatos: usar `score` para ordenar respuestas, propuestas o resultados de búsqueda antes de un filtro posterior.
- Enrutamiento en agentes: decidir qué herramienta o subagente debe atender una petición dentro de un pipeline multi-step, dado que la decisión es acotada y barata en cómputo.
- Despliegue en entornos sin GPU: servir el modelo en CPU con dohnuts.cpp para decisiones de baja latencia en infraestructura limitada, usando Q4_K_M para decisiones gruesas y Q8_0 cuando importan las probabilidades.
- Triaje previo a un LLM generativo: usar LingDT para decidir si una consulta requiere el modelo grande, reduciendo coste en peticiones que se resuelven con una clasificación.

## Benchmarks y rendimiento

| Capacidad | Suite de evaluacion | Metrica | Resultado |
|---|---|---|---|
| Eleccion unica | 15 benchmarks | Exactitud macro | 85,56% |

Los resultados son evaluación interna del autor y corresponden al modelo upstream, no a los ficheros cuantizados. La model card indica que LingDT-Decision-Fast-1.0 queda primero entre los 11 modelos mostrados, con SII-Decision-27B en 84,58%. No se publican en la información disponible resultados desglosados por benchmark ni métricas de las cuantizaciones GGUF.

En eficiencia, el autor reporta hasta un 183% más de throughput de peticiones en tareas de elección única frente a su predecesor LingDT-Decision-1.0-4B, con gráficas de speedup en BF16 y FP8 según longitud de entrada.

## Requisitos de hardware

- Inferencia en CPU: los GGUF están diseñados para ejecutarse sin GPU ni Python mediante dohnuts.cpp.
- Memoria aproximada: Q8_0 ocupa 8,4 GB y Q4_K_M 4,8 GB, a lo que se suma la cabeza de decisión en float32 descargada aparte.
- GPU: no requerida para esta build; la versión PyTorch del modelo base puede ejecutarse en GPU, pero no se detallan requisitos de VRAM en la información disponible.
- Cabe en equipos de consumo con suficiente RAM para el fichero elegido; Q4_K_M es la opción más ligera.
- Despliegue: dohnuts.cpp con el binario `dohnuts-cli` en modo servidor (`--server --port 8080`), pasando `--model`, `--metadata`, `--head` y `--profile lingdt`.
- Latencia y throughput: no se publican cifras absolutas; solo el speedup relativo del 183% frente al predecesor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.0 | 7,9B totales / 1,3B activos | 8.192 | 85,56% exactitud macro (15 benchmarks) | other (sin declarar en upstream) | GGUF en este repo; PyTorch y OpenRouter en el base |
| LingDT-Decision-1.0-4B | 4B (aproximado, según nombre) | no disponible | Inferior según el autor; hasta 183% menos throughput | no disponible | Repositorio del autor |
| SII-Decision-27B | 27B | no disponible | 84,58% exactitud macro | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no hay datos suficientes para contrastar con otras familias de modelos de clasificación o enrutamiento.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, razonamiento ni respuestas abiertas; solo puntúa candidatos aportados por la aplicación.
- La calibración de la confianza puede variar según el dominio, la longitud de entrada y la definición de los candidatos.
- La desviación de probabilidades crece con la cuantización; usar Q8_0 cuando las probabilidades sean relevantes y Q4_K_M solo para decisiones gruesas.
- Los GGUF contienen únicamente el backbone: sin la cabeza de decisión en float32 del repositorio base, el modelo no funciona.
- La cabeza `slot` de extracción no está incluida en esta build.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Licencia sin declarar en el modelo upstream: verificar los términos del modelo base antes de uso comercial o redistribución.
- En aplicaciones de alto riesgo, validar con entradas representativas y mantener revisión humana donde los errores tengan consecuencias significativas.
- Los benchmarks son evaluación interna del autor y no miden los ficheros cuantizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DreamBlooms/LingDT-Decision-Fast-1.0-GGUF
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Backbone Ling-3.0-Tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Runtime dohnuts.cpp: https://github.com/DreamBlooms/dohnuts.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
