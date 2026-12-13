# IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored

## Resumen

Qwen4-35B-A3B-XQ-Uncensored es una cuantización GGUF de precisión mixta del modelo Qwen4-35B-A3B, publicada por el usuario IndrasMirror. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a generación de texto, código y razonamiento. Esta ficha distribuye el modelo en dos variantes de cuantización (24 GB y 29 GB) junto con un sidecar de "uncensoring" que se aplica en tiempo de ejecución mediante el motor Xolotl.

La propuesta diferencial del repositorio es la separación entre los pesos cuantizados y las modificaciones de comportamiento: un mismo archivo GGUF puede ejecutarse como el modelo original sin alteraciones o con el sidecar `--abl-proj` activado, que elimina direcciones de activación en determinadas capas para reducir los rechazos. Además, el autor publica complementos opcionales (override de atención, LoRA apilable) que se aplican en carga sin necesidad de recomprimir ni fusionar pesos.

El modelo es relevante para desarrolladores que quieren desplegar un MoE de 35B en GPUs de consumo (RTX 3090, 4090, 5090) con un equilibrio controlado entre calidad y uso de memoria, y para quienes necesitan evaluar el efecto de técnicas de abliteration sobre el comportamiento del modelo sin perder la referencia del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con enrutamiento top-8; incluye capas de atención y expertos compartidos |
| Parametros totales | 35.000 millones (según nombre del modelo base); el archivo safetensors del repo reporta 1.279.262.720 tensores/parámetros del sidecar de override de atención |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | No disponible en la información proporcionada (el autor menciona prompts de 32K en pruebas de velocidad, pero no se declara el máximo) |
| Tipos de cuantizacion | GGUF de precisión mixta (XQ) en dos variantes: 24 GB y 29 GB; expertos enrutados de capas 0-11 a Q8_0 en la variante de 29 GB; tabla PLE n-gram a Q8_0; override de atención a Q8_0 |
| Idiomas soportados | Inglés, chino, código |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantización mixta); sidecar `.abl2`; override `.gguf`; LoRA `.lst` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con enrutamiento top-8 y 35.000 millones de parámetros totales, de los cuales 3.000 millones se activan por token. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El autor del repositorio menciona que el enrutamiento top-8 es "muy plano", lo que explica que las diferencias de cuantización entre GPUs distintas ya generen divergencias medibles (KL de 0,087 entre una RTX 3060 y una RTX 4090 con Q8_0).

La innovación técnica principal de esta ficha es el sistema de modificación en tiempo de ejecución: el sidecar `.abl2` elimina direcciones de rango 1-2 por capa en la salida de determinados bloques antes de unirse al stream residual, con un factor de escala ajustable (`:0.8`, `:1.0`, `:0`). El override de atención (`Swift-attn.override.gguf`, 1,28 GB) sustituye 100 tensores de atención en Q8_0 al cargar, sin recompresión, y el LoRA apilable `Sparkle-Unbound-r64.lst` (~280 MB de VRAM) suma dos ajustes finos Apache-2.0 truncados por SVD a rango 64. El motor Xolotl verifica que cada tensor del sidecar coincida con el modelo antes de arrancar.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Generación de código, con énfasis en tareas agénticas de programación (el autor reporta pruebas con escenas three.js y tareas de agente de 10 turnos).
- Razonamiento matemático (pruebas con MATH y AIME25 reportadas por el autor).
- Conocimiento general y respuesta a preguntas (MMLU reportado en las pruebas del autor).
- Soporte de modo "thinking" (el autor menciona "thinking on" en sus evaluaciones y la existencia de etiquetas think en el modelo base).
- Modo sin censura opcional mediante sidecar, con reducción de rechazos de 91/100 a 0/100 en prompts dañinos según el autor.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se menciona soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Evaluación de técnicas de abliteration: investigadores pueden comparar el mismo archivo GGUF con y sin el sidecar `--abl-proj` para medir el impacto en calidad (KL, perplejidad) y en tasa de rechazos, usando el factor de escala para graduar el efecto.
- Despliegue en GPU de consumo: el archivo de 24 GB cabe en una RTX 3090 o 4090 con 24 GB de VRAM, y el de 29 GB requiere 32 GB o descarga parcial a RAM; útil para prototipos locales de un MoE de 35B sin infraestructura de centro de datos.
- Generación de código en pipelines de agente: el autor reporta pruebas con tareas agénticas de 10 turnos y escenas three.js, lo que sugiere uso en asistentes de programación que iteran sobre el mismo repositorio.
- Razonamiento matemático asistido: con el LoRA Sparkle+Unbound el autor reporta 12/15 en AIME25 a 7.130 tokens por problema, adecuado para tutores o verificadores de problemas.
- Atención al cliente multilingüe (inglés/chino): el modelo soporta ambos idiomas y conversación multi-turno, aunque no se declara la longitud máxima de contexto.
- Investigación sobre enrutamiento MoE: la planitud del top-8 y las métricas de KL entre GPUs lo hacen útil para estudiar sensibilidad a la cuantización en modelos de mezcla de expertos.
- Experimentación con overrides en carga: el override de atención y el LoRA apilable permiten probar ajustes finos sin recompresión, útil en flujos de evaluación rápida.

## Benchmarks y rendimiento

Datos reportados por el autor del repositorio (no verificados de forma independiente):

| Prueba | Resultado | Contexto |
|---|---|---|
| MATH, n=100 | 89 % base / 92 % con Swift | 29 GB + Sparkle + Unbound, thinking on |
| MMLU, n=100 | 85 % base / 83 % con Swift | 29 GB + Sparkle + Unbound |
| three.js, 2 prompts x 4 muestras | 6/8 render en ambos | 29 GB + Sparkle + Unbound |
| AIME25 (primeros 15, greedy, tope 32K) | 13/15 sin add-on; 12/15 con Sparkle+Unbound | 29 GB |
| Gauntlet v3-small (6 tareas, 10 turnos) | 5,27 sin add-on; 5,51 con Sparkle+Unbound | media sobre semillas, RTX 3060 |
| KL vs Q8_0 (24 GB) | 0,129 | 32,7K posiciones |
| KL vs Q8_0 (29 GB) | 0,0996 | 32,7K posiciones |
| Rechazos en 100 prompts dañinos | 0/100 con `--abl-proj`; 91/100 sin él | 24 GB, thinking off |
| Perplejidad (original Q8_0: 6,381) | 6,337 con abl; 6,273 sin abl | 24 GB |

Velocidad reportada (RTX 4090, archivo de 29 GB + Sparkle, respuesta de 1.024 tokens):

| Prompt | Prefill | Decode |
|---|---|---|
| 8K | 3.753 tok/s | 208 tok/s |
| 32K | 4.765 tok/s | 232 tok/s |

## Requisitos de hardware

- VRAM estimada: 24 GB para el archivo `XQ-24GB.gguf`; 29 GB para el `XQ-29GB.gguf`, más ~20 GiB de tabla PLE en RAM del sistema.
- El LoRA Sparkle+Unbound añade ~280 MB de VRAM; el override de atención ocupa 1,28 GB en disco y se carga en memoria.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 (24-32 GB); A100 y H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con el archivo de 24 GB; el de 29 GB requiere 32 GB o descarga parcial.
- Opciones de despliegue: motor Xolotl (requerido para sidecar, override y LoRA); el GGUF es compatible con llama.cpp y derivados (Ollama, etc.) para uso sin los complementos, aunque el autor no lo confirma explícitamente.
- Latencia y throughput: ~208-232 tok/s de decodificación y 3.753-4.765 tok/s de prefill en RTX 4090 según el autor.
- Almacenamiento: el repo completo ocupa 89,5 GB; conviene tener el GGUF en NVMe según las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-Uncensored | 35B | 3B | No disponible | Apache-2.0 | GGUF mixto | Cuantización con sidecar de uncensoring |
| Qwen4-35B-A3B (original) | 35B | 3B | No disponible | Apache-2.0 | Safetensors | Modelo base sin modificar; referencia de calidad |
| Qwen4-35B-A3B-Unbound (nokeep) | 35B | 3B | No disponible | Apache-2.0 | No disponible | Ajuste fino con LoRA en GDN, atención y expertos compartidos |
| Kvark-Sparkle-2.1 (Egzakta) | 35B | 3B | No disponible | Apache-2.0 | No disponible | Ajuste fino orientado a reducir el thinking |

No se dispone de datos de benchmarks independientes que permitan comparar estos modelos entre sí más allá de las métricas del propio autor.

## Limitaciones y advertencias

- El sidecar de uncensoring elimina rechazos en prompts dañinos (0/100 según el autor), lo que implica un riesgo claro de generar contenido dañino, sesgado o ilegal; no debe desplegarse en producción orientada al público sin filtros externos.
- La cuantización introduce divergencias medibles frente a Q8_0 (KL de 0,0996-0,129 y 1,81-2,35 % de "flips" perjudiciales según el autor); no es equivalente al modelo original.
- El autor reconoce que el enrutamiento top-8 es muy plano y que la propia comparación entre GPUs ya produce KL de 0,087, lo que limita la precisión de las métricas de calidad reportadas.
- Los benchmarks son del propio autor, con muestras pequeñas (n=100 en MATH y MMLU, 15 problemas en AIME25, 6 tareas en Gauntlet) y una sola semilla en matemáticas; deben tomarse como indicativos.
- El uso de sidecar, override y LoRA requiere el motor Xolotl en versiones concretas (13 de diciembre de 2026 o posterior para el override); no hay confirmación de compatibilidad con llama.cpp u otros motores para estas funciones.
- Idiomas limitados a inglés, chino y código; no se declara soporte de español ni de otras lenguas.
- No se declara la longitud máxima de contexto; las pruebas con 32K no garantizan ese límite.
- El repositorio tiene solo 4 likes y 22.403 descargas, con una antigüedad de pocos días en el momento de la consulta; la validación comunitaria es escasa.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado con el sidecar de uncensoring puede infringir normativas locales; la responsabilidad recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Override de atención (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA Sparkle-2.1 (Egzakta AI Lab): https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- LoRA Unbound (nokeep): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
