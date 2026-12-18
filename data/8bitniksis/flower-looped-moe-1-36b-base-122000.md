# 8bitniksis/flower-looped-moe-1.36b-base-122000

## Resumen
Flower-1.36B-A0.3B-Base es un modelo de lenguaje autorregresivo experimental, bilingüe ruso-inglés, entrenado desde cero por el autor 8bitniksis. Utiliza una arquitectura propia denominada Flower Looped MoE, con 1.359.258.624 parámetros únicos, de los cuales entre 302.294.016 y 340.042.752 se activan por token (la nomenclatura A0.3B redondea esta cifra incluyendo la proyección de salida). El checkpoint corresponde a la exportación tras 122.000 pasos de preentrenamiento y 499.712.000 posiciones de token procesadas.

El modelo destaca por su diseño poco convencional: 16 bloques distintos pero 20 ejecuciones de bloque, ya que los cuatro bloques centrales se ejecutan dos veces. Cada bloque contiene 16 expertos enrutados con enrutamiento top-2 y un experto compartido, y los embeddings de entrada comparten pesos con la proyección de salida. La ventana de contexto es de 2.048 tokens y el vocabulario BPE de 32.776 tokens.

Es relevante como objeto de investigación sobre arquitecturas MoE con bucles y reutilización de bloques, pero no está pensado para uso en producción: es un modelo base sin ajuste de instrucciones, con un runtime de inferencia (`flower-lm`) cuyo código fuente está restringido y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flower Looped MoE (transformer autorregresivo con bloques en bucle) |
| Parametros totales | 1.359.258.624 |
| Parametros activos | 302.294.016–340.042.752 por token (incluye proyección de salida) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (bundle nativo en FP16) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | bundle nativo Flower FP16 con `manifest.json` y checksums SHA-256 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento
La arquitectura Flower Looped MoE se organiza en 16 bloques distintos con 20 ejecuciones de bloque: los cuatro bloques centrales se recorren dos veces, de modo que el número de pesos únicos usados por token depende de los expertos seleccionados en la segunda pasada. Cada bloque incorpora 16 expertos enrutados con enrutamiento top-2 más un experto compartido. Los embeddings de entrada y la proyección de salida comparten pesos, y el vocabulario BPE tiene 32.776 entradas. El contexto máximo es de 2.048 tokens.

El preentrenamiento partió de cero y alcanzó 122.000 pasos con 499.712.000 posiciones de token procesadas, sobre un corpus bilingüe ruso-inglés que incluye Wikimedia Wikipedia. No se documentan en la información disponible detalles sobre fases de RLHF, DPO, SFT ni sobre la composición exacta del dataset más allá de la mención a Wikipedia. Tampoco se describen innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto autorregresiva y continuación de texto (uso previsto del modelo base).
- Capacidad multilingüe limitada a ruso e inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking), visión, audio ni otras modalidades.
- No es un modelo ajustado a instrucciones: no se garantiza seguimiento de órdenes ni formato de chat.

## Casos de uso
- Investigación sobre arquitecturas MoE con bucles: el modelo permite estudiar cómo el reutilizar bloques centrales y el enrutamiento top-2 con experto compartido afecta a la eficiencia y a la calidad de la generación, comparando 16 bloques distintos frente a 20 ejecuciones.
- Experimentos de continuación de texto en ruso e inglés: uso directo como modelo base para evaluar perplejidad y coherencia en corpus de ambos idiomas dentro de la ventana de 2.048 tokens.
- Estudio de compartición de pesos entre embeddings y proyección de salida: permite medir el impacto de esta decisión de diseño en el tamaño total del modelo y en la calidad de la salida.
- Análisis de eficiencia de parámetros activos: con 302–340 millones de parámetros activos por token frente a 1.359 millones únicos, es útil para comparar coste computacional por token frente a modelos densos de tamaño equivalente.
- Base para fine-tuning posterior en tareas específicas de ruso o inglés, siempre que se disponga del runtime `flower-lm` (actualmente de acceso restringido).
- Reproducción de experimentos de preentrenamiento a pequeña escala: los datos de pasos (122.000) y posiciones de token (499.712.000) permiten situar el checkpoint dentro de una curva de entrenamiento para estudios de escalado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 2,7 GB en FP16, por lo que se necesita aproximadamente esa cantidad de VRAM más overhead del runtime; no se dispone de cifras oficiales de consumo.
- GPU recomendadas: no disponible. El runtime `flower-lm` requiere CUDA, pero no se especifican GPU mínimas ni recomendadas.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con al menos ~4 GB de VRAM en FP16, aunque no está confirmado por el autor.
- Opciones de despliegue: únicamente el runtime nativo `flower-lm` con CUDA (`python -m flower.moe_bundle generate ...`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el formato no es GGUF ni safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Flower-1.36B-A0.3B-Base | 1.359M únicos, ~302–340M activos | 2.048 | Apache 2.0 | Bundle FP16 nativo, runtime restringido |
| no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias
- Es un modelo base sin ajuste de instrucciones: no debe esperarse seguimiento de órdenes ni respuestas en formato conversacional.
- El propio autor advierte de que el texto generado puede contener hechos inventados, repeticiones y respuestas incompletas.
- Ventana de contexto muy corta (2.048 tokens), lo que limita tareas que requieran contexto largo.
- Cobertura lingüística restringida a ruso e inglés; no hay evidencia de buen rendimiento en castellano.
- El runtime de inferencia (`flower-lm`) tiene el código fuente restringido, lo que dificulta la reproducibilidad y la integración en producción.
- No hay benchmarks publicados, por lo que no es posible evaluar su calidad frente a alternativas.
- El formato de pesos es propietario (bundle Flower FP16), sin conversión documentada a safetensors o GGUF.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime cerrado puede condicionar el despliegue real.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte comunitario prácticamente inexistentes.

## Enlaces
- Hugging Face: https://huggingface.co/8bitniksis/flower-looped-moe-1.36b-base-122000
- Dataset de preentrenamiento mencionado (Wikimedia Wikipedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Versión de pesos citada en la model card: `releases/v0.1.0-snapshot.1.json` (ruta relativa dentro del repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
