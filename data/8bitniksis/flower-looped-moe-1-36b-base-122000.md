# 8bitniksis/flower-looped-moe-1.36b-base-122000

## Resumen

Flower Looped MoE 1.36B · Base 122000 es un modelo de lenguaje autorregresivo bilingüe (ruso e inglés) entrenado desde cero por el desarrollador independiente 8bitniksis. Se trata de un checkpoint intermedio de preentrenamiento exportado tras 122.000 pasos y aproximadamente 499,7 millones de posiciones de token procesadas, por lo que es un modelo base orientado a continuación de texto e investigación, no a instrucciones ni a diálogo.

La arquitectura es un transformer de mezcla de expertos (MoE) con una innovación estructural poco habitual: de los 16 bloques distintos, los cuatro bloques centrales se ejecutan dos veces (20 ejecuciones de bloque en total), lo que el autor denomina "looped" (en bucle). Cada bloque contiene 16 expertos enrutados con enrutamiento top-2 y un experto compartido. El modelo tiene 1.359.258.624 parámetros únicos, pero solo entre 302 y 340 millones de pesos se activan por token según la ruta de expertos elegida.

El modelo es relevante como pieza de investigación por su diseño de reciclado de bloques y su runtime propietario `flower-lm`, aunque su utilidad práctica inmediata es limitada: el runtime está restringido, no hay licencia declarada, no hay benchmarks publicados y el volumen de entrenamiento es muy reducido para un modelo de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloques en bucle (looped MoE), 16 bloques distintos / 20 ejecuciones de bloque |
| Parametros totales | 1.359.258.624 |
| Parametros activos | 302.294.016–340.042.752 por token (top-2 de 16 expertos + experto compartido, según ruta) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el bundle nativo es FP16) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | Bundle nativo Flower FP16 con `manifest.json` y checksums SHA-256; no se indica safetensors ni GGUF |
| Vocabulario | BPE de 32.776 tokens |
| Enrutamiento | Top-2 sobre 16 expertos enrutados por bloque + 1 experto compartido |
| Runtime | `flower-lm` (Python, CUDA), código fuente con acceso restringido |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo de tipo MoE con una particularidad estructural: los cuatro bloques centrales se ejecutan dos veces, de modo que hay 16 bloques distintos pero 20 ejecuciones de bloque por token. El número de pesos únicos utilizados en una ruta de token depende de los expertos seleccionados en la segunda pasada. Los embeddings de entrada y la proyección de salida comparten pesos (weight tying), lo que reduce el recuento de parámetros. Cada bloque dispone de 16 expertos enrutados con enrutamiento top-2 y un experto compartido siempre activo.

El preentrenamiento se realizó desde cero sobre un corpus bilingüe ruso-inglés que incluye Wikipedia de Wikimedia, durante 122.000 pasos y unos 499,7 millones de posiciones de token procesadas. No se documenta en la información disponible si hubo RLHF, DPO, SFT ni ninguna fase de alineación posterior; por las etiquetas y la descripción, se trata de un checkpoint puramente de preentrenamiento. Tampoco se detalla la composición exacta del dataset ni la innovación de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto por continuación autorregresiva en ruso e inglés.
- Modelo base sin ajuste de instrucciones: no está diseñado para seguir órdenes ni para formato de chat.
- Razonamiento y código: no se documentan capacidades específicas ni evaluación en estas áreas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a ruso e inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso previsto por el autor: continuación de texto e investigación sobre la arquitectura.

## Casos de uso

- Investigación sobre arquitecturas MoE con bloques reciclados: el modelo sirve como banco de pruebas para estudiar el efecto del reciclado de bloques en la calidad de representación y el coste computacional, comparando rutas de expertos entre la primera y la segunda pasada.
- Estudio de eficiencia de parámetros activos: con 1,36B de parámetros únicos y solo 302–340M activos por token, permite analizar el equilibrio entre capacidad total y coste de inferencia en un MoE de escala pequeña.
- Experimentos de continuación de texto en ruso: dado su corpus de preentrenamiento con Wikipedia en ruso, puede emplearse para medir perplejidad y coherencia en textos rusos dentro de su ventana de 2.048 tokens.
- Evaluación de tokenizadores BPE bilingües: su vocabulario de 32.776 tokens permite estudiar la eficiencia de compresión en pares ruso-inglés frente a tokenizadores multilingües más grandes.
- Reproducción de pipelines de preentrenamiento desde cero: el bundle con checksums SHA-256 y manifiesto facilita auditorías de integridad y experimentos de reproducibilidad sobre el runtime `flower-lm`.
- Análisis de sesgos y alucinación en modelos base pequeños: útil para estudiar cómo un modelo con solo ~500M posiciones de token procesadas genera hechos inventados y repeticiones, como advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 2,7 GB solo para pesos, más overhead de activaciones y caché KV para 2.048 tokens; el bundle del repositorio ocupa 2,7 GB.
- GPU recomendadas: no hay datos oficiales; por tamaño, cualquier GPU con al menos 6–8 GB de VRAM debería poder cargar el bundle FP16, incluidas RTX 3060, RTX 4060 y superiores.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más, aunque no está verificado por el autor.
- Opciones de despliegue: únicamente el runtime propietario `flower-lm` con CUDA (`python -m flower.moe_bundle generate`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el código del runtime está restringido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Flower Looped MoE 1.36B Base 122000 | 1,36B totales / 302–340M activos | 2.048 | no disponible | Runtime propietario restringido |
| OLMoE-1B-7B | 6,9B totales / 1,3B activos | 4.096 | Apache 2.0 | Pesos abiertos, compatible con vLLM y llama.cpp |
| Qwen1.5-MoE-A2.7B | 14,3B totales / 2,7B activos | 32.768 | Apache 2.0 | Pesos abiertos, amplio ecosistema |
| TinyLlama-1.1B | 1,1B densos | 2.048 | Apache 2.0 | Pesos abiertos, muy extendido |

La comparación es orientativa: los tres alternativos tienen licencias permisivas, ecosistema de despliegue maduro y, en el caso de los MoE, contextos notablemente mayores. Flower Looped MoE destaca por su diseño de bloques reciclados, pero carece de licencia declarada y de soporte en herramientas estándar.

## Limitaciones y advertencias

- Modelo base sin alineación: no sigue instrucciones, no mantiene formato de chat y no debe usarse directamente en producción conversacional.
- Riesgo elevado de alucinación: el autor advierte explícitamente de hechos inventados, repeticiones y respuestas incompletas.
- Volumen de entrenamiento reducido: ~499,7 millones de posiciones de token es muy poco para un modelo de 1,36B, lo que limita la calidad y la cobertura del lenguaje.
- Contexto corto: 2.048 tokens, insuficiente para tareas de documento largo o agentes con historial extenso.
- Idiomas limitados a ruso e inglés; no se documenta comportamiento en castellano.
- Licencia no disponible: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue.
- Runtime propietario: el código de `flower-lm` está restringido, lo que impide auditoría, portabilidad y despliegue en infraestructura estándar.
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos ni de seguridad.
- Checkpoint intermedio: 122.000 pasos no implican un modelo final; puede haber checkpoints posteriores con mejor calidad.

## Enlaces

- Hugging Face: https://huggingface.co/8bitniksis/flower-looped-moe-1.36b-base-122000
- Dataset de preentrenamiento citado: https://huggingface.co/datasets/wikimedia/wikipedia
- Paper, blog, repositorio o demo del runtime `flower-lm`: no disponible
