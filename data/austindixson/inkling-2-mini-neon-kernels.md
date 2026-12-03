# austindixson/Inkling-2-Mini-Neon-Kernels

## Resumen

Inkling-2-Mini-Neon-Kernels es un runtime de inferencia en modo solo código (sin pesos) para el modelo thinkingmachines/Inkling-2-Mini sobre Apple Silicon, desarrollado por el usuario austindixson. No se trata de un modelo nuevo, sino de una implementación optimizada con nueve kernels Metal fusionados y un drafter de decodificación especulativa denominado DFlash2, pensada para acelerar la generación de tokens en chips de la serie M mediante MLX.

El problema que aborda es el rendimiento limitado de la inferencia no fusionada de MLX en arquitecturas MoE con atención y proyecciones separadas. Según las mediciones del autor, la ruta fusionada alcanza 58,70 tok/s frente a 48,41 tok/s del MLX estándar en un M3 Max (un 21,2 % más), y con DFlash2 activo llega a 64,88 tok/s (+34,0 %). En un caso óptimo sobre código reporta 94,91 tok/s. Las salidas son idénticas bit a bit a la referencia no fusionada (20/20 prompts de identidad y 114/114 generaciones de benchmark).

El paquete se distribuye bajo licencia Apache-2.0, igual que el modelo base, y está etiquetado para Apple Silicon, Metal, MLX, MoE y decodificación especulativa. No incluye pesos: hay que cargar los pesos públicos de 4 bits desde el repositorio austindixson/Inkling-2-Mini-MLX-4bit. El modelo base es un MoE de Thinking Machines, del que esta ficha no dispone de especificaciones detalladas más allá de las que figuran en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (modelo base); runtime con kernels Metal fusionados y decodificación especulativa DFlash2 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se menciona uso de SDPA nativo de MLX a partir de 1024 tokens) |
| Tipos de cuantización | 4 bits afín, group size 64, 4,668 bpw (mlx-4bit-g32); pesos cargados desde Inkling-2-Mini-MLX-4bit |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors vía MLX (los pesos no se incluyen en este repositorio) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino una capa de ejecución. Sobre el modelo base Inkling-2-Mini (MoE de Thinking Machines), el autor implementa nueve kernels Metal fusionados que combinan: las puertas de mensaje, rms_norm con atención de profundidad y las proyecciones down/up, la preparación de QKV, el GEMV del router y la suma MoE con convolución y residual. Los kernels respetan el orden de reducción de MLX, lo que garantiza resultados idénticos bit a bit a la referencia no fusionada.

Además, incorpora DFlash2, un drafter de decodificación especulativa con verificación exacta. Su comportamiento es adaptativo: en código empieza a probar borradores más largos tras dos aceptaciones completas; en chat aplica una puerta en vivo de tasa de aceptación de 32 tokens que revierte a la ruta fusionada simple cuando el borrador no compensa. A partir de 1024 tokens de contexto, los pasos de token único usan el SDPA nativo de MLX. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto en inglés mediante el modelo base Inkling-2-Mini, ejecutado con MLX en Apple Silicon.
- Inferencia acelerada con kernels Metal fusionados activados por defecto (desactivables con `NEON_FUSED=0`).
- Modo bit-exacto por defecto (`INKLING2_EXACT=1`), con salidas idénticas a la referencia no fusionada.
- Decodificación especulativa con DFlash2 y verificación exacta de borradores.
- Ajuste adaptativo del drafter según el tipo de carga (código frente a chat).
- Integración con mlx-lm mediante un loader que monta el árbol local sin modificar la instalación compartida.
- Soporte de un cartucho complementario de tool calling (Inkling-2-Mini-ToolCall-Cartridge), distribuido por separado.
- Capacidades del modelo base (razonamiento, matemáticas, multilingüismo más allá del inglés): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: cargar los pesos de 4 bits y montar este árbol para obtener entre un 18,9 % y un 34,0 % más de velocidad de decodificación que el MLX estándar, sin cambiar el modelo ni los pesos.
- Generación de código interactiva: en la prueba específica sobre código el runtime alcanza 94,91 tok/s, lo que lo hace adecuado para asistentes de programación en local donde la latencia por token es crítica.
- Despliegue de chat en equipos M1: el autor recomienda usar solo los kernels fusionados en chips de clase M1 (24,53 → 29,16 tok/s, +18,9 %), ya que DFlash2 resultó más lento en esa máquina (24,25 tok/s en chat).
- Validación de reproducibilidad: los scripts de identidad SHA-256 permiten comprobar que las salidas fusionadas coinciden exactamente con la referencia, útil en pipelines que exigen determinismo.
- Servicio de agentes con tool calling: combinando este runtime con el cartucho de tool calling del mismo autor se puede construir un agente local en Mac que ejecute funciones externas.
- Benchmarking de kernels Metal: el repositorio incluye scripts de benchmark parametrizados por variables de entorno, útiles para medir el impacto de la fusión y del drafter en distintos chips.
- Prototipado de decodificación especulativa: DFlash2 sirve como referencia para experimentar con borradores adaptativos y puertas de aceptación en MLX.

## Benchmarks y rendimiento

Mediciones del autor en un M3 Max de 128 GB con MLX 0.32.4, pesos 4 bits (group size 64, 4,668 bpw), 5 prompts greedy con límite de 1024 tokens y mediana de 3 ejecuciones:

| Build | tok/s | Respecto a stock |
|---|---:|---:|
| MLX estándar, sin fusionar | 48,41 | línea base |
| Solo kernels fusionados | 58,70 | +21,2 % |
| Fusionados + DFlash2 | 64,88 | +34,0 % |

Mediciones adicionales:

| Plataforma | Configuración | tok/s | Variación |
|---|---|---:|---:|
| M3 Max | Mejor caso en código (3 prompts, media de 2) | 94,91 | no comparable con la tabla anterior |
| M1 Pro | Chat, sin fusionar | 24,53 | línea base |
| M1 Pro | Chat, solo fusionados | 29,16 | +18,9 % |
| M1 Pro | Chat, DFlash2 | 24,25 | más lento que la línea base |

Verificación de identidad: 20/20 prompts de identidad y 114/114 generaciones de benchmark con SHA-256 idéntico a la referencia no fusionada.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (Metal, MLX); no hay soporte para CUDA ni ROCm en la información disponible.
- Memoria: el autor reporta mediciones en un M3 Max con 128 GB; no se especifica el mínimo de memoria unificada necesaria para los pesos de 4 bits.
- Chips: M3 Max (ruta completa con DFlash2) y M1 Pro (solo kernels fusionados recomendados); no se documentan resultados para M2, M4 ni otras variantes.
- Software: MLX 0.32.4 y una versión de mlx-lm capaz de cargar Inkling-2-Mini (requiere un PR de mlx-lm según la model card del repositorio de pesos).
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el runtime está diseñado para mlx-lm con el loader `src/inkling2_loader.py`.
- Configuración: variables `INKLING_MLX_LM`, `INKLING_DFLASH2_DIR`, `INKLING_MODEL_DIR`, `NEON_FUSED` e `INKLING2_EXACT`.
- Throughput: 48,41–94,91 tok/s según chip, carga y configuración (ver sección de benchmarks).

## Comparativa con modelos similares

| Criterio | Inkling-2-Mini-Neon-Kernels | MLX estándar (sin fusionar) | llama.cpp (referencia genérica) |
|---|---|---|---|
| Tipo | Runtime de kernels + drafter | Runtime de referencia | Runtime de inferencia |
| Plataforma | Apple Silicon (Metal) | Apple Silicon (Metal) | CPU/GPU múltiple |
| tok/s en M3 Max (chat) | 64,88 (fusionado + DFlash2) | 48,41 | no disponible |
| Identidad bit a bit | Sí (20/20 y 114/114) | Referencia | no disponible |
| Licencia | Apache-2.0 | Según mlx-lm | Según proyecto |
| Pesos incluidos | No | No | No |

No se dispone de datos para comparar con otras implementaciones optimizadas de MLX ni con runtimes específicos para MoE en Apple Silicon.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con Metal y MLX; no es portable a otras plataformas.
- No incluye pesos: hay que descargar los de austindixson/Inkling-2-Mini-MLX-4bit y no se deben subir ni sobrescribir archivos del modelo al usar este código.
- DFlash2 empeora el rendimiento en chips de clase M1 (24,25 tok/s frente a 24,53 tok/s sin fusionar); el autor recomienda usar solo los kernels fusionados en esos equipos.
- Los datos de rendimiento provienen de una única máquina (M3 Max, 128 GB) y de conjuntos de prompts pequeños (5 prompts, mediana de 3; 3 prompts en el caso de código), por lo que la variabilidad puede ser alta.
- El modelo base solo declara inglés; no hay información sobre sesgos, alucinación o rendimiento multilingüe.
- Es un proyecto no oficial: la autoría del modelo corresponde a Thinking Machines y el mantenimiento del runtime a austindixson, con 0 descargas y 0 likes en el momento de la consulta.
- Requiere una versión de mlx-lm con soporte para Inkling-2-Mini (PR pendiente según la documentación), lo que puede complicar la instalación en entornos gestionados.
- No hay información sobre el impacto de la cuantización de 4 bits en la calidad respecto a los pesos originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/austindixson/Inkling-2-Mini-Neon-Kernels
- Pesos de 4 bits: https://huggingface.co/austindixson/Inkling-2-Mini-MLX-4bit
- Cartucho de tool calling: https://huggingface.co/austindixson/Inkling-2-Mini-ToolCall-Cartridge
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog con la documentación del build: https://www.destroyrebuild.xyz/blog/inkling-2-mini-on-an-m3-max/
