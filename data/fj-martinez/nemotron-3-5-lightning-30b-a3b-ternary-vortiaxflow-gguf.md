# FJ-Martinez/Nemotron-3.5-Lightning-30B-A3B-Ternary-VortiaxFlow-GGUF

## Resumen

Nemotron 3.5 Lightning 30B-A3B Ternary VortiaxFlow GGUF es un empaquetado optimizado del modelo Nemotron 3.5 Lightning 30B-A3B de NVIDIA en su versión ternaria (1.58 bits), orientado a inferencia en dispositivos con memoria limitada mediante streaming de expertos desde SSD. El autor, FJ-Martinez, parte del checkpoint ternario recuperado por Nota AI y de la conversión GGUF Q2_0 sin pérdida de boro64, y reorganiza los tensores para un motor fork de llama.cpp llamado Vortiax Flow.

El modelo mantiene la arquitectura híbrida `nemotron_h_moe` de NVIDIA (52 capas con Mamba-2, atención y MoE), con aproximadamente 30.000 millones de parámetros totales y unos 3.000 millones activos por token. La innovación principal del empaquetado es el streaming de expertos MoE desde el almacenamiento del dispositivo, junto con dos predictores aprendidos (`vx.pred.n1` y `vx.pred.n2`) que anticipan qué expertos se necesitarán en capas siguientes para reducir la latencia de lectura.

Es relevante porque demuestra que un modelo MoE de 30B puede ejecutarse en un iPhone con 12 GB de RAM a velocidades de decodificación utilizables (hasta 37,4 tok/s), algo impensable con el checkpoint BF16 completo. El archivo GGUF ocupa 9,76 GB y usa cuantización Q2_0 ternaria (2,25 bpw) en capas lineales, con embeddings y cabeza en Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h_moe`: híbrida Mamba-2 + atención + MoE (52 capas) |
| Parametros totales | ~30B (31.864.150.912 según metadatos del Hub) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 ternaria (2,25 bpw) en capas lineales; Q8_0 en embeddings y cabeza |
| Idiomas soportados | no disponible (por defecto solo escritura latina por la cabeza podada) |
| Licencia | OpenMDW 1.1 (uso comercial permitido) |
| Formato de pesos | GGUF (Vortiax Flow) |
| Tamano del archivo | 9,76 GB (9.760.196.608 bytes) |
| SHA-256 | `6d1e63181e4f34b882d47bf1ece35b054feec1c651ae44b40ee891f4664c0fcc` |
| Motor requerido | Vortiax Flow v0.3 o superior |
| Capas MoE | 23 capas con 128 expertos, 6 activos + 1 compartido |
| Capas de atención | 6 |
| Cabeza de salida podada | 94.957 de 131.072 tokens (escritura latina, ASCII, símbolos, emoji, tokens de byte y especiales) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `nemotron_h_moe`, un transformer híbrido que combina capas Mamba-2 (atención lineal con espacio de estado), capas de atención estándar y capas MoE. En concreto, el modelo tiene 52 capas: 23 son MoE con 128 expertos cada una (6 activos más 1 compartido por token), 6 son de atención y el resto son Mamba-2. No incluye capa MTP (multi-token prediction). Los pesos provienen del modelo base BF16 de NVIDIA, convertido a ternario por Nota AI y posteriormente a GGUF Q2_0 sin pérdida por boro64.

El empaquetado de FJ-Martinez introduce tres modificaciones sobre el GGUF original: reordenación de tensores (los residentes primero, 1,06 GB; los expertos enrutados al final, 7,9 GB a 2,7 MB por experto), una cabeza de salida podada (`output.kept`) que conserva 94.957 de los 131.072 tokens, y dos predictores de expertos aprendidos. El predictor `vx.pred.n1` (15,1 MiB) predice los expertos de la siguiente capa MoE a partir de la entrada normalizada de la capa previa (Mamba o atención), con un 90,5 % de acierto en el top 6 frente al 77,4 % del router de la capa siguiente. El predictor `vx.pred.n2` (14,4 MiB) anticipa la capa MoE dos pasos adelante (3 a 5 capas de distancia), con un 83,5 % de acierto frente al 63,2 % del router. Ambos se entrenaron con 120 conversaciones trazadas sobre este modelo y se distribuyen también en `predictors/` en formato VPR1 y safetensors F16.

## Capacidades

- Generación de texto conversacional en modo razonamiento (modelo de razonamiento con etiquetas think).
- Razonamiento multi-paso y cadenas de pensamiento, aunque con la cabeza podida el modo sin razonamiento puede emitir razonamiento breve o etiquetas de cierre sueltas.
- Capacidad multilingüe limitada: por defecto solo escritura latina; el español presenta más errores gramaticales que el modelo original.
- No soporta visión, audio ni otras modalidades: es un modelo exclusivamente de texto.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes, aunque el modo razonamiento permite encadenar pasos.
- Optimizado para inferencia on-device con streaming de expertos desde SSD.

## Casos de uso

- Asistente conversacional en iPhone: el modelo cabe en 12 GB de RAM con streaming de expertos desde el SSD del teléfono, alcanzando hasta 37,4 tok/s en generación y 502 tok/s en procesamiento de prompt, lo que permite un chatbot local sin conexión.
- Razonamiento en dispositivos sin GPU dedicada: la arquitectura híbrida Mamba-2 + MoE con 3B activos reduce el coste por token, adecuado para portátiles con 16 GB de RAM como el MacBook Pro M1 Pro (43,5 tok/s con el modelo en memoria).
- Prototipado de aplicaciones de IA generativa offline: útil para desarrolladores que necesitan validar flujos conversacionales en entornos sin acceso a la nube o con restricciones de privacidad.
- Evaluación de cuantización ternaria en producción: sirve como referencia para medir la pérdida de calidad de un modelo de 30B comprimido a 1,58 bits frente al BF16 original (aproximadamente 89 % de calidad retenida según Nota AI).
- Investigación sobre predicción de expertos MoE: los predictores `vx.pred.n1` y `vx.pred.n2` permiten estudiar técnicas de prefetching de expertos en sistemas con memoria jerárquica.
- Despliegue en entornos con almacenamiento externo: en MacBook Pro M1 Pro con SSD USB externo y caché de 3 GiB, el streaming de expertos con predictor alcanza 24,5-25,9 tok/s, viable para aplicaciones de escritorio.
- Generación de texto en catalán, inglés y otras lenguas latinas: la cabeza podida conserva escritura latina, ASCII, símbolos y emoji, adecuada para contenido en lenguas de alfabeto latino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de velocidad y de acierto de los predictores:

| Metrica | Valor |
|---|---|
| Prompt processing (2.597 tokens, iPhone 18 Pro Max) | hasta 502 tok/s |
| Generación (iPhone 18 Pro Max, greedy) | hasta 37,4 tok/s |
| Generación (MacBook Pro M1 Pro, modelo en memoria) | 43,5 tok/s |
| Generación (M1 Pro, streaming con predictor) | 24,5-25,9 tok/s |
| Generación (M1 Pro, streaming sin predictor) | 17,0-17,5 tok/s |
| Acierto top-6 predictor `vx.pred.n1` | 90,5 % (vs. 77,4 % del router) |
| Acierto top-6 predictor `vx.pred.n2` | 83,5 % (vs. 63,2 % del router) |
| Calidad retenida del checkpoint ternario (Nota AI) | ~89 % (83,8 vs. 93,8 en sus benchmarks) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 9,76 GB de archivo GGUF; con streaming de expertos y caché de 3 GiB se requieren aproximadamente 4-5 GB de memoria residente más la caché.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo está orientado a Apple Silicon (iPhone 18 Pro Max con 12 GB, MacBook Pro M1 Pro con 16 GB).
- Cabe en consumer GPU: sí, en GPUs con al menos 10-12 GB de VRAM si se carga completo, o en GPUs con menos memoria usando streaming de expertos desde SSD.
- Opciones de despliegue: Vortiax Flow v0.3 o superior (obligatorio para streaming y predictores); llama.cpp estándar solo con el GGUF de boro64 (sin predictores ni cabeza podida).
- Latencia y throughput: en iPhone 18 Pro Max, 502 tok/s en prompt y 37,4 tok/s en generación; en MacBook Pro M1 Pro, 43,5 tok/s en memoria y 24,5-25,9 tok/s con streaming y predictor. El predictor reduce la espera de disco de 7,5 a 5,9 ms por token en iPhone (+4,7 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Lightning 30B-A3B Ternary VortiaxFlow (este) | ~30B totales / ~3B activos | no disponible | 37,4 tok/s en iPhone; ~89 % calidad del BF16 | OpenMDW 1.1 | GGUF, Vortiax Flow |
| Nemotron 3.5 Lightning 30B-A3B BF16 (NVIDIA) | ~30B / ~3B | no disponible | Referencia de calidad (93,8 en benchmarks Nota AI) | OpenMDW 1.1 | BF16 |
| Ternary-Nemotron-3.5-Lightning-30B-A3B-GGUF (boro64) | ~30B / ~3B | no disponible | Q2_0 sin predictores; requiere llama.cpp estándar | OpenMDW 1.1 | GGUF |
| Nemotron 3.5 Lightning 30B-A3B Nota Ternary MLX (Nota AI) | ~30B / ~3B | no disponible | ~89 % calidad; orientado a MLX | OpenMDW 1.1 | MLX |

## Limitaciones y advertencias

- El checkpoint ternario de Nota AI retiene aproximadamente un 89 % de la calidad del modelo BF16 (83,8 frente a 93,8 en sus benchmarks), con debilidad en matemáticas difíciles y seguimiento preciso de instrucciones.
- La salida en español presenta más errores gramaticales que el modelo original.
- Es un modelo de razonamiento: con el modo de pensamiento desactivado (etiquetas think vacías) a veces sigue escribiendo razonamiento breve o una etiqueta de cierre suelta.
- La cabeza de salida podida limita la generación por defecto a escritura latina; para otros alfabetos hay que activar `LLAMA_VOCAB_FULL_HEAD=1`.
- Solo texto: no soporta visión, audio ni otras modalidades.
- Requiere Vortiax Flow v0.3 o superior para el streaming de expertos y los predictores; con llama.cpp estándar no funcionan estas optimizaciones.
- La licencia OpenMDW 1.1 permite uso comercial, pero exige mantener los avisos de origen (NVIDIA, Nota AI, boro64) en el archivo `NOTICE`.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- No se documenta la longitud de contexto soportada ni el conjunto completo de idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/Nemotron-3.5-Lightning-30B-A3B-Ternary-VortiaxFlow-GGUF
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Checkpoint ternario Nota AI: https://huggingface.co/nota-ai/Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1014
- GGUF Q2_0 de boro64: https://huggingface.co/boro64/Ternary-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Motor Vortiax Flow: https://github.com/FJ-Martinez/vortiax-flow
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
