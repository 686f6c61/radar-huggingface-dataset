# frank8465/Agent-Venus-35BA3B-radiance2-i8r-experts

## Resumen

Agent-Venus-35BA3B-radiance2-i8r-experts es una conversión cuantizada del modelo `inclusionAI/Agent-Venus-35BA3B`, un modelo de mezcla de expertos (MoE) de aproximadamente 35 mil millones de parámetros con capacidades de entrada imagen-texto y salida de texto. La conversión la ha publicado el usuario `frank8465` mediante Radiance 2.x, una herramienta de cuantización orientada a GPUs AMD con arquitectura gfx1151 (ROCm). El resultado se distribuye en formato propietario `.rad`, no en GGUF ni safetensors.

La particularidad de esta conversión es que aplica cuantización de 8 bits con rotación (`i8r`, con esquema `i8*bf16[1x128]/fwht128`) únicamente a los expertos enrutados del MoE. Se han cuantizado 10.496 de los expertos enrutados (10.494 en i8r con RTN sin calibración, más 2 semillas IQ7R de la capa 0 por requisitos del plugin `qwen4exp`). El resto de tensores, incluida la tabla PLE de n-gramas, permanecen en BF16.

Es relevante para quienes necesitan evaluar modelos de agentes multimodal en hardware AMD con ROCm, ya que ofrece una alternativa de despliegue con huella reducida (75,58 GiB) frente al modelo base. La licencia es Apache 2.0 y los idiomas declarados se limitan al inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados); detalles adicionales: no disponible |
| Parámetros totales | ~35B (indicado por el nombre y por el modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i8r (int8 rotado, `i8*bf16[1x128]/fwht128`, RTN sin calibración) en expertos enrutados; 2 semillas IQ7R; resto BF16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato Radiance 2.x); no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es `inclusionAI/Agent-Venus-35BA3B`, un MoE de unos 35B parámetros con pipeline `image-text-to-text`. Esta versión concreta no es un reentrenamiento: es una conversión data-free generada con radiance 2.12.0 sobre la revisión `f24ab44072b4ab86b52c4c4ea2d2571aaf64b403` del modelo base. Solo se han cuantizado los expertos enrutados; el tronco, los tensores de atención, embeddings y la tabla PLE de n-gramas permanecen en BF16.

El contenedor incluye 22.148 tensores: 10.496 son expertos enrutados cuantizados (10.494 en i8r RTN y 2 semillas IQ7R en la capa 0, obligatorias por la restricción del plugin `qwen4exp` que exige que el primer experto cuantizado sea de forma IQR sobre un tronco BF16). No se ha ejecutado ninguna puerta KL de validación sobre esta línea base experimental, por lo que se desconoce la degradación de calidad frente al modelo original. La model card no documenta datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto e inferencia multimodal (inicio imagen-texto, salida texto).
- Razonamiento y generación de código (atribuibles al modelo base Agent-Venus, no verificadas específicamente tras la cuantización).
- Soporte de agentes y razonamiento multi-paso (por el nombre y perfil del modelo base).
- Uso como modelo de tipo agent en pipelines con tool calling: no confirmado explícitamente en la documentación disponible.
- Multilingüe: limitado al inglés.
- Capacidades específicas de cuantización: cargable exclusivamente en el motor Radiance, orientado a AMD ROCm gfx1151.

## Casos de uso

- Evaluación en hardware AMD con ROCm: ejemplo concreto para probar el modelo en GPUs gfx1151 (Strix Halo/Radeon) a través de Radiance, donde el formato `.rad` está optimizado.
- Prototipado de agentes multimodales en inglés: conversar con imágenes (capturas, diagramas) y texto usando el pipeline `image-text-to-text`, aprovechando el MoE cuantizado para reducir la huella.
- Experimentación de investigación con cuantización MoE: comparar resultados del modelo base frente a esta variante i8r para medir el impacto de cuantizar solo expertos enrutados.
- Despliegue de referencia local en un servidor AMD con ROCm 6+ y ~80 GB de VRAM/RAM unificada para tareas no críticas.
- Pruebas de compatibilidad del formato `.rad`: validar la integración de Radiance 2.12.0 con el plugin `qwen4exp` antes de adoptar este formato en producción.
- Generación de código en pipelines internos en inglés (asumiendo capacidades del modelo base, no verificadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Tampoco se ha ejecutado una puerta KL que permita cuantificar la pérdida respecto al modelo base BF16.

## Requisitos de hardware

- VRAM estimada: 75,58 GiB de pesos (81.157.828.608 bytes) en el contenedor `.rad`, más overhead de activaciones y KV cache. En práctica se necesita una GPU o plataforma con al menos ~96 GB, o bien memoria unificada similar en sistemas gfx1151 con memoria compartida.
- GPUs recomendadas: plataformas AMD gfx1151 (APUs/Radeon Strix Halo), Radeon MI300 / MI325 o superiores con ROCm. GPUs NVIDIA no son el objetivo del formato ni del motor.
- Cabe en consumer GPU: es dudoso; el tamaño de los pesos excluye GPUs de 24 GB y 48 GB sin offload a RAM. Requiere, como mínimo, un sistema con memoria unificada grande o solución multimodelo.
- Opciones de despliegue: Radiance 2.12.0 (único motor que carga el formato `.rad`), plugin `qwen4exp`. No es compatible con llama.cpp, Ollama, vLLM ni TGI en su forma actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Motor | Licencia | Estado |
|---|---|---|---|---|---|---|
| Agent-Venus-35BA3B (base, BF16) | ~35B | no disponible | safetensors | transformers/vLLM (panel estándar) | Apache 2.0 | Disponible |
| Agent-Venus-35BA3B-radiance2-i8r-experts (este) | ~35B | no disponible | `.rad` | Radiance 2.12.0 (AMD ROCm) | Apache 2.0 | Disponible, experimental, sin gate KL |
| Otras variantes cuantizadas del base | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Solo cargable en Radiance 2.12.0; incompatible con GGUF, safetensors, llama.cpp, Ollama, vLLM y TGI.
- Orientado exclusivamente a AMD ROCm/gfx1151; no es un artefacto portable a NVIDIA.
- No se ha ejecutado validación KL frente al modelo base: la degradación de calidad de i8r RTN sin calibración es desconocida.
- Dos expertos de la capa 0 usan IQ7R como semilla por restricción del plugin `qwen4exp`; no son expertos protegidos en BF16.
- Repo con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni de corrección de posibles fallos.
- El modelo solo declara inglés; no se garantiza español ni otros idiomas.
- Tamaño de 75,58 GiB: no cabe en GPUs de consumo típicas (24 GB, 48 GB); requiere one-GPU de 96 GB o memoria unificada.
- El modelo base procede de `inclusionAI` y su licencia es Apache 2.0; conviene verificar los términos del modelo base antes de uso comercial.

## Enlaces

- [Página de Hugging Face del modelo](https://huggingface.co/frank8465/Agent-Venus-35BA3B-radiance2-i8r-experts)
- [Modelo base: inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- [Licencia del modelo base](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE)
