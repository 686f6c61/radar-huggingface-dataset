# matrixy/gemma-4-E2B-it-emma-mlx-4bit

## Resumen

Gemma 4 Emma es una variante optimizada del modelo google/gemma-4-E2B-it, desarrollada por el usuario matrixy, que reduce drásticamente el uso de memoria de la caché KV en Apple Silicon sin eliminar parámetros. Conserva los 5.110 millones de parámetros del modelo base y sustituye las tres historias globales de caché KV independientes de Gemma 4 por una única historia empaquetada, compartida entre siete capas de atención global mediante la técnica LastKV. El resultado es una caché global de tipo KV hasta 10,1 veces menor a 31.047 tokens, con un coste de rendimiento medido y cuantificado.

La propuesta encaja en el creciente interés por desplegar modelos de contexto largo en hardware de consumo, concretamente en Macs con Apple Silicon. El modelo se distribuye en formato MLX cuantizado a 4 bits (4,501 bits/peso de media, 2,35 GB en disco) con licencia Apache 2.0, e incluye herramientas en Python, componentes en Swift y scripts de entrenamiento y evaluación en PyTorch. Está orientado a generación de texto en inglés en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención global y sliding-window; caché KV global compartida (LastKV) |
| Parámetros totales | 5.110 millones (según model card) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (proyección a 128K; ventana de contexto completa) |
| Tipos de cuantización | Pesos a 4 bits (4,501 bits/peso); KV global empaquetada con claves a 4 bits y valores a 3 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (2,35 GB en disco) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura de Gemma 4, con capas de atención global y capas con ventana deslizante. La innovación reside en la gestión de la caché: en lugar de tres historias globales independientes, la capa L14 actúa como capa donante y almacena toda la historia mediante LastKV. TurboQuant+ rota los vectores donantes con una transformada de Walsh–Hadamard y empaqueta las claves en 4 bits y los valores en 3 bits. Las capas L4 y L9 conservan los tokens recientes en local y utilizan Dual-Subspace Adapters para proyectar las consultas al espacio de L14 y devolver los resultados de atención. Las capas L19, L24, L29 y L34 leen directamente la historia empaquetada mediante multiplicación matricial cuantizada en MLX. Las capas con ventana deslizante mantienen sus propias cachés.

Según la model card, la cuantización de pesos y el empaquetado de la caché KV se configuran por separado. En las comparativas de calidad se indica que el entrenamiento y la evaluación se realizaron en PyTorch con cuantización simulada, mientras que MLX almacena los valores empaquetados durante la generación. No se especifica en la información disponible el volumen total de tokens de entrenamiento, la composición del dataset ni técnicas de RLHF o DPO, más allá de las 50 etapas de destilación mencionadas en las pruebas con poda del 20 % de los MLP.

## Capacidades

- Generación de texto en inglés en local sobre Apple Silicon.
- Caché KV global reducida (hasta 10,1 veces menor a 31.047 tokens y proyección de 11,9 veces a 128K).
- Soporte de contexto largo (hasta 131.072 tokens según la proyección incluida).
- Compatibilidad con Python MLX y con componentes nativos en Swift (macOS 14+ e iOS 17+).
- Flujo de entrenamiento y exportación desde cero en PyTorch, con soporte de MPS y memoria unificada.
- Inferencia con cuantización a 4 bits de pesos y KV empaquetada (4 bits en claves, 3 bits en valores).
- No se documentan capacidades de tool calling, agentes, multimodalidad, visión ni audio en la información disponible.

## Casos de uso

- Generación de texto local en Macs con Apple Silicon: el modelo se ejecuta con MLX y ocupa 2,35 GB en disco a 4 bits, lo que permite mantener conversaciones y generaciones en un portátil sin GPU dedicada.
- Contextos largos en memoria de consumo: la caché global reducida (18,11 MB a 31.047 tokens frente a 183 MB en Gemma 4 de serie) permite usar ventanas de hasta 131.072 tokens en equipos con memoria unificada limitada.
- Aplicaciones nativas de macOS e iOS: los componentes EmmaMLX en Swift permiten integrar el modelo en apps que requieren generación de texto sin depender de servicios en la nube.
- Prototipado de investigación sobre LastKV y cachés KV empaquetadas: el repositorio incluye scripts de entrenamiento, evaluación y exportación que facilitan reproducir el LastKV con Donor/Readers configurables.
- Evaluación de compromisos entre memoria y velocidad: la documentación proporciona tasas de decodificación y prefill medibles (por ejemplo, 44,2 tok/s de decodificación a 31.047 tokens de prompt frente a 83,6 tok/s del modelo de serie), útil para dimensionar despliegues.
- Pruebas de cuantización agresiva de caché KV: combina claves a 4 bits y valores a 3 bits con rotación Walsh–Hadamard, lo que permite validar técnicas de cuantización de KV en entornos reales.

## Benchmarks y rendimiento

### Precisión zero-shot

| Configuración | ARC-Easy | HellaSwag | Media |
|---|---:|---:|---:|
| Gemma 4 de serie | 77,0 % | 49,0 % | 63,0 % |
| Emma con poda del 20 % de MLP y KV empaquetada | 61,0 % | 49,0 % | 55,0 % |
| Gemma 4 Emma con pesos completos y KV empaquetada | 72,0 % | 58,0 % | 65,0 % |

Mantener todos los canales MLP elevó la media de la muestra en 10 puntos porcentuales respecto a la poda. Frente al modelo de serie, Emma es 5 puntos inferior en ARC-Easy y 9 puntos superior en HellaSwag. Con los mismos pesos no podados de Emma, pasar de KV completa a KV empaquetada supuso un cambio de −0,1128 en la perplejidad (PPL) en datos reservados.

### Coste del empaquetado del donante

| Donante LastKV | PPL en WikiText-2 | KV proyectada a 128K |
|---|---:|---:|
| Claves y valores en BF16 | 34,300 | 263 MB |
| TurboQuant+ con claves a 4 bits y valores a 3 bits | 35,182 | 65 MB |

El empaquetado redujo el presupuesto de KV en 4,05 veces con un coste de +0,882 PPL sobre ocho secuencias de prueba. En esta comparativa, PyTorch simuló la cuantización.

### Rendimiento en Apple Silicon

Ambos modelos se ejecutaron con MLX en un Apple M1 Max a 4,501 bits/peso. Tasas en tokens por segundo:

| Tokens de prompt | Decodificación de serie | Decodificación de Emma | Prefill de Emma |
|---:|---:|---:|---:|
| 29 | 114,1 | 115,7 | — |
| 2.517 | 106,1 | 82,4 | 3.232 |
| 15.513 | 95,6 | 58,9 | 3.057 |
| 31.047 | 83,6 | 44,2 | 2.619 |

Las tasas de decodificación son similares a 29 tokens. A medida que crece el prompt, Emma usa menos memoria de caché pero genera más despacio.

### Memoria de KV global

| Tokens de prompt | Gemma 4 de serie | Gemma 4 Emma | Ratio de serie / Emma | Cambio de pico de Metal |
|---:|---:|---:|---:|---:|
| 29 | 1,50 MB | 0,35 MB | 4,2× | — |
| 2.517 | 16,50 MB | 2,43 MB | 6,8× | −231 MB |
| 15.513 | 91,50 MB | 9,57 MB | 9,6× | −100 MB |
| 31.047 | 183,00 MB | 18,11 MB | 10,1× | — |

Proyección a 128K (131.072 tokens): el presupuesto total de KV cae de 774,00 MB a 65,00 MB (11,9×), incluyendo ventanas deslizantes y búferes locales, pero excluyendo pesos y asignaciones temporales.

## Requisitos de hardware

- Memoria: los pesos MLX a 4 bits ocupan 2,35 GB en disco (tamaño del repositorio: 2,6 GB); la cuantización declarada es de 4,501 bits/peso de media.
- Caché KV global: 18,11 MB medidos en Apple Metal a 31.047 tokens; proyección de 65,00 MB a 131.072 tokens.
- Hardware objetivo: Apple Silicon (las mediciones se hicieron en un Apple M1 Max). No se documentan GPU NVIDIA ni CUDA.
- Despliegue: Python MLX en Apple Silicon, componentes Swift (macOS 14+ e iOS 17+) y herramientas de entrenamiento con PyTorch en MPS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: decodificación de 115,7 tok/s con 29 tokens de prompt y 44,2 tok/s con 31.047 tokens; prefill de 2.619 a 3.232 tok/s según el tamaño de prompt.
- Requisitos de entrenamiento: se indica soporte de BF16 y memoria unificada para entrenar y exportar desde cero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Caché KV global (31.047 tokens) | Decodificación a 31.047 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma 4 Emma (4 bits, MLX) | 5,11 B | 131.072 (proyección) | 18,11 MB | 44,2 tok/s | Apache 2.0 | Hugging Face (MLX) |
| google/gemma-4-E2B-it (de serie) | 5,11 B | No disponible | 183,00 MB | 83,6 tok/s | Apache 2.0 | Hugging Face |
| Emma con poda del 20 % de MLP | 5,11 B (poda parcial) | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |

Ambos algoritmos de serie comparados se ejecutaron en las mismas condiciones de Apple M1 Max y MLX a 4,501 bits/peso. La versión con poda se documenta solo en benchmarks de calidad (ARC-Easy 61 %, HellaSwag 49 %).

## Limitaciones y advertencias

- Solo inglés: la model card declara language: en y el modelo está orientado a generación de texto en inglés; no se documentan capacidades multilingües.
- Pérdida de calidad: frente al modelo base, Emma obtiene 5 puntos menos en ARC-Easy (72,0 % frente a 77,0 %), aunque gana 9 puntos en HellaSwag (58,0 % frente a 49,0 %).
- Coste del empaquetado KV: +0,882 PPL en WikiText-2 respecto a un donante en BF16 sobre ocho secuencias de prueba.
- Coste de velocidad en contexto largo: la decodificación cae de 83,6 a 44,2 tok/s a 31.047 tokens, es decir, aproximadamente la mitad.
- Entorno de ejecución restringido: el repositorio está diseñado para MLX en Apple Silicon; no se documentan backends CUDA ni despliegues en servidores x86.
- Reproducibilidad: la cuantización de KV se simuló en PyTorch para las comparativas de PPL, mientras que MLX almacena valores empaquetados en generación; los números pueden variar entre ambos flujos.
- Autor y uso: el modelo es una adaptación comunitaria de un único autor con 0 descargas y 0 likes en el momento de la consulta; la licencia base es Apache 2.0, pero no se detallan restricciones adicionales en la información disponible.
- Riesgo de alucinación: no se publican datos específicos de alucinación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/matrixy/gemma-4-E2B-it-emma-mlx-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio fuente: https://github.com/MaTriXy/gemma4-emma
