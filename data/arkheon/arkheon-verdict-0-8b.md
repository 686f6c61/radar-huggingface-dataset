# Arkheon/Arkheon-Verdict-0.8B

## Resumen

Arkheon-Verdict-0.8B es un modelo especializado de clasificación y enrutamiento de decisiones (router) desarrollado por Arkheon, construido a partir de Qwen3.5-0.8B y afinado mediante LoRA sobre el checkpoint intermedio Jev-Style-0.8B-Decision-v3. No es un modelo generativo conversacional: su función es leer una ranura ("verdict slot") asociada a cada opción de una taxonomía y emitir directamente la probabilidad de que esa opción sea la correcta, sin generar tokens. Resuelve el problema del enrutamiento de agentes y la clasificación de tickets técnicos bilingües (inglés/turco) en una taxonomía de 11 clases con estado.

Con 752 millones de parámetros totales (630 MB en cuantización Q6_K), el modelo declara superar a Qwen3.5-9B, doce veces mayor, en enrutamiento ciego bilingüe (98,79%–99,09% frente a 92,12%), con una latencia p50 de 39,1 ms y cero tokens generados. La innovación clave es el uso de una máscara no causal en las seis capas de atención completa, manteniendo recurrentes las 18 capas Gated DeltaNet, lo que permite puntuar todas las opciones en un único forward pass.

Es relevante ahora porque demuestra que para tareas de decisión acotadas y bien definidas, un modelo pequeño especializado con una arquitectura de puntuación adecuada puede batir a modelos generativos mucho mayores en precisión y latencia, abriendo la puerta a routers de agentes desplegables en GPUs de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (6 capas de atención completa + 18 capas Gated DeltaNet), adaptador LoRA r=16 sobre base; inferencia con máscara no causal |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K (GGUF); BF16/F16 en safetensors; Q6_K verificado con cero flips frente a F16 |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer híbrido que combina seis capas de atención completa con dieciocho capas Gated DeltaNet de naturaleza recurrente. Sobre ese backbone se aplica un adaptador LoRA de rango 16 (1,36% de los pesos, 10,2 M de parámetros) entrenado sobre Jev-Style-0.8B-Decision-v3. La inferencia es deliberadamente no causal: se ejecuta un único forward pass sobre las seis capas de atención completa (manteniendo recurrentes las DeltaNet) y se lee la diferencia de logits `logit(" yes") − logit(" no")` en la ranura `" ->"` de cada opción, sin decodificación autoregresiva.

El entrenamiento usa BCE suavizada con acotación de logits (max|s| = 6,05) y destilación por MSE para preservar tareas secundarias. La ablación publicada muestra que cuadruplicar el rango LoRA (r=16 a r=64, de 10,2 M a 40,9 M de parámetros) aportó +0,00 pp, mientras que corregir datos (exponer una línea de estado `Engine: paused` ausente y auditar etiquetas mediante Dataset Cartography ciega) redujo los errores de validación un 81% (de 26 a 5 sobre 845). El conjunto de evaluación Blind-2917 está deduplicado (coseno < 0,95) y doblemente anotado con un acuerdo entre anotadores (IAA) del 99,62%.

## Capacidades

- Clasificación y enrutamiento de decisiones en una taxonomía bilingüe (EN/TR) de 11 clases con estado.
- Puntuación de opciones mediante señales de ranura (keywords o reference), devolviendo un ganador y un vector de probabilidades.
- Enrutamiento de tickets de operaciones técnicas (facturación, soporte técnico, ventas, etc.).
- Procesamiento de estado conversacional o contextual en la entrada (por ejemplo, estado de motor pausado).
- Inferencia de un solo paso sin generación de tokens, lo que reduce latencia y elimina el riesgo de JSON malformado.
- Soporte de tool calling / function calling: no disponible como capacidad generativa; el modelo actúa como selector de herramienta o ruta.
- Capacidades de agente multi-paso: no disponible de forma nativa; está pensado como componente de enrutamiento dentro de un agente mayor.
- Capacidades multilingües: inglés y turco, con paridad estadística entre lectura en inglés y turco crudo (p = 0,136).
- Capacidad especial: máscara no causal, que según la model card mejora significativamente frente a la misma configuración causal (+11/−2, p = 0,0225).

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia y una taxonomía de equipos (facturación, técnico, ventas), el modelo devuelve el equipo correcto en una sola pasada con latencia de decenas de milisegundos, adecuado para clasificación en línea a gran volumen.
- Selección de herramienta en agentes: como router previo a un LLM generativo, decide qué función o subagente invocar, reduciendo coste y latencia frente a pedir al modelo grande que genere una llamada JSON.
- Moderación y triaje de colas: clasificación de mensajes entrantes en categorías operativas con estado (por ejemplo, detectar que un motor está pausado) para dirigirlos al flujo adecuado.
- Atención al cliente bilingüe EN/TR: al soportar turco crudo sin traducción previa, puede desplegarse en centros de soporte turcos sin pipeline de traducción intermedio.
- Enrutamiento de consultas en RAG: seleccionar qué índice o colección de documentos consultar según la intención del usuario, con la ventaja de no generar texto y evitar alucinaciones de formato.
- Clasificación de intenciones en asistentes de voz o chatbots: la latencia p50 de 39 ms permite integrarlo en bucles interactivos donde un modelo generativo sería demasiado lento.
- Entrenamiento de routers propios: los scripts publicados permiten reentrenar una taxonomía personalizada en unas 3 horas en una GPU de 12 GB, útil para equipos que quieran adaptar el enfoque a su dominio.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre Stratified-330 (30 por clase) y Blind-2917, medidos en una RTX 4080 Laptop de 12 GB.

| Modelo (Stratified-330) | Tamaño | Precisión de aterrizaje | Contraste (34) | help (30) | TR crudo (165) | Latencia p50/p95 |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-9B Q4_K_M (zero-shot GBNF JSON) | 6,17 GB | 92,12% | 70,6% | 63,3% | 88,48% | 617/696 ms (caliente); 825/1.015 ms (frío) |
| Jev-Style-0.8B-v3 (zero-shot, ref) | 530 MB | 82,73% | 67,6% | 36,7% | 81,21% | no disponible |
| Arkheon-Verdict-0.8B (Q6_K, keywords) | 630 MB | 98,79% | no disponible | no disponible | no disponible | 39,1/45,8 ms |
| Arkheon-Verdict-0.8B (Q6_K, reference) | 630 MB | 99,09% | 97,1% | 96,7% | 97,58% | 64,8/75,3 ms |

Sobre Blind-2917 completo en BF16: 98,66% de aterrizaje frente a 81,49% del upstream (+511/−10, p = 1,11 × 10⁻¹³⁶), NLL 10,2 veces menor (0,8449 a 0,0831) y ECE 11,6 veces menor (19,02% a 1,64%). El turco crudo más inglés alcanza 98,35%. La prueba de McNemar pareada frente a Qwen3.5-9B da +23/−0 (p = 2,38 × 10⁻⁷) en lectura inglesa y +27/−3 (p = 8,43 × 10⁻⁶) en TR+EN crudo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB en BF16 para los 752 M de parámetros; unos 630 MB en Q6_K.
- GPU recomendadas: RTX 4080 Laptop (12 GB) es el hardware de referencia; cualquier GPU con 2 GB o más de VRAM puede ejecutarlo en cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: transformers (>= 5.17.0) con el runtime `scripts/jev_runtime.py`; llama.cpp con `attention_type = NON_CAUSAL`; no es compatible con Ollama estándar por no ser un modelo de chat.
- Latencia: p50 de 39,1 ms y p95 de 45,8 ms con señal `keywords`; p50 de 64,8 ms y p95 de 75,3 ms con `reference`, medidas en RTX 4080 Laptop.
- Throughput: no disponible de forma explícita; la latencia por consulta sugiere decenas de peticiones por segundo por GPU en modo keywords.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (Stratified-330) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Arkheon-Verdict-0.8B | 752 M | no disponible | 98,79%–99,09% | Apache-2.0 | Hugging Face |
| Qwen3.5-9B | ~9 B (no confirmado) | no disponible | 92,12% | no disponible | Hugging Face |
| Jev-Style-0.8B-Decision-v3 | ~0,8 B | no disponible | 82,73% | no disponible | Hugging Face |

La comparativa se limita a los modelos reportados en la model card; no se dispone de datos de otros routers especializados de tamaño similar para una comparación independiente.

## Limitaciones y advertencias

- Modelo especializado: la LoRA está entrenada para una taxonomía concreta de 11 clases bilingüe EN/TR; para decisiones zero-shot generales debe usarse el upstream Jev-Style-0.8B-Decision-v3.
- No es un modelo de chat: no debe ejecutarse en Ollama estándar ni esperar respuestas generativas; requiere el runtime específico o llama.cpp con máscara no causal.
- Idiomas limitados a inglés y turco; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación estructural bajo (no genera texto), pero puede asignar una clase incorrecta si la entrada cae fuera de la distribución de la taxonomía.
- Olvido medido: las decisiones generales fuera de dominio caen 6,7 pp (98,33% a 91,67%) respecto al modelo base, aunque menos que la variante r=32 (−10,0 pp).
- La máscara causal degrada el rendimiento de forma significativa; un despliegue con la máscara equivocada invalida las cifras publicadas.
- Los benchmarks proceden del propio autor y de un único conjunto de evaluación; no hay validación independiente.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-0.8B y del checkpoint intermedio.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Arkheon/Arkheon-Verdict-0.8B
- Whitepaper (referenciado en la model card): ./WHITEPAPER.md dentro del repositorio
- Scripts de entrenamiento e inferencia: ./scripts/ dentro del repositorio
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint intermedio: https://huggingface.co/chaoliangUNSW/Jev-Style-0.8B-Decision-v3
