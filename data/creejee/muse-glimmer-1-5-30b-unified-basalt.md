# CreeJee/Muse-Glimmer-1.5-30B-Unified-Basalt

## Resumen

Muse-Glimmer-1.5-30B Unified Basalt es un repositorio de cuantizaciones en formato `.basalt` con planos NVFP4 para el modelo base `jesdga/Muse-Glimmer-1.5-Basalt`, publicado por el usuario CreeJee. El repositorio agrupa tres variantes de ajuste —General, Heretic y Heretic-Cyber— que se aplican como deltas de precisión completa (`dW_track.f32`) sobre los pesos decodificados de la cuantización QAT original, aplicados a 72 matrices de escritura.

El problema que resuelve es la distribución de variantes de comportamiento (alineamiento estándar, supresión de rechazos y especialización defensiva en ciberseguridad) sin perder la calibración QAT del modelo cuantizado a NVFP4. Cada paquete `.basalt` ocupa 19,31 GB y está pensado para GPUs NVIDIA Blackwell con 24 GB o más de VRAM.

Es relevante ahora porque demuestra un flujo de trabajo de cuantización con preservación de QAT y verificación por secciones (`7/7` secciones verificadas), además de ofrecer un ecosistema paralelo de formatos (GGUF, MLX, FITQ 2.0, Radiance para ROCm) para el mismo modelo base. El repositorio acumula 1050 descargas y 1 like desde su creación el 26 de diciembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre del modelo indica 30B; el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 con planos (`NVFP4_PLANES`), preservando QAT |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (librería `basalt`); el ecosistema asociado incluye GGUF, safetensors/MLX, FITQ 2.0 y `.rad` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, composición del dataset ni proceso de entrenamiento). El repositorio se limita a documentar el proceso de cuantización y ajuste de deltas.

El método de cuantización consiste en tomar la cuantización NVFP4 del modelo base (`Muse-Glimmer-1.5-30B-NVFP4.basalt`) y añadir un delta en precisión completa `dW_track.f32` sobre los pesos QAT decodificados (`W_qat + dW.f32`) para las 72 matrices de escritura. Esto permite cambiar el comportamiento del modelo (supresión de rechazos, dirección de ciberseguridad defensiva) manteniendo la calibración QAT. La verificación se realiza con `verify_all() == []` sobre 7 secciones, y las métricas de similitud por bloque (`blk.0`) reportan `cos >= 1.0`, con coseno mínimo de 0,999995 en General, 0,999306 en Heretic y 0,999298 en Heretic-Cyber. No hay información sobre entrenamiento con RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y código (según las guías de uso del autor: coding, STEM y chat multilingüe en la variante General).
- Modo de razonamiento con etiquetas think; la variante General reporta un `-7.7%` de tokens de pensamiento en la mediana.
- Soporte de tool calling (la variante Heretic-Cyber indica `8/8` en pruebas de tool-call defensivo).
- Capacidades multilingües mencionadas en la variante General, sin detalle de idiomas concretos.
- Tres perfiles de comportamiento diferenciados: General (alineamiento de seguridad estándar), Heretic (rechazos ortogonalizados, `0/4` rechazos en pruebas de frontera en M5 Max) y Heretic-Cyber (dirección rank-1 de ciberseguridad defensiva).
- El ecosistema asociado incluye `mmproj` (proyección multimodal en la variante GGUF) y LoRAs F16 independientes, lo que sugiere soporte de visión en el paquete GGUF, sin detalle adicional disponible.

## Casos de uso

- Codificación asistida en producción: la variante General está orientada a tareas de código y STEM; el paquete de 19,31 GB cabe en GPUs Blackwell de 24 GB, lo que permite desplegarlo localmente en estaciones de desarrollo.
- Escritura creativa y experimentación sin restricciones de rechazo: la variante Heretic elimina rechazos en pruebas de frontera (`0/4`), adecuada para investigación y prompting sin cortes.
- Ingeniería de detección y triaje de seguridad defensiva: la variante Heretic-Cyber incorpora una dirección rank-1 de ciberseguridad defensiva y pasa `8/8` pruebas de tool-call defensivo, útil en pipelines de detección.
- Chat multilingüe de propósito general: la variante General está indicada por el autor para conversación multilingüe, aunque no se detallan los idiomas cubiertos.
- Agentes con razonamiento multi-paso: el soporte de etiquetas think y tool calling permite encadenar llamadas a herramientas, con un ahorro del 7,7% en tokens de pensamiento en la mediana en General.
- Evaluación comparativa de técnicas de cuantización: el repositorio sirve como referencia para estudiar deltas de comportamiento aplicados sobre pesos QAT verificados por secciones (`verify_all()`).
- Despliegue multiplataforma: el mismo modelo base se distribuye en GGUF (llama.cpp, LM Studio, Ollama), MLX (Apple Silicon), FITQ 2.0 y Radiance (.rad para ROCm), lo que facilita probar el modelo en distintos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica métricas de fidelidad de cuantización:

| Variante | Round-trip `blk.0` | Coseno mínimo | SHA-256 de la sección GGUF |
|---|---|---|---|
| General | `cos >= 1.0` | 0,999995 | `be7728832168b994...` |
| Heretic | `cos >= 1.0` | 0,999306 | `60c81a0e229b4bc9...` |
| Heretic-Cyber | `cos >= 1.0` | 0,999298 | `d96fc1ecfab50f71...` |

## Requisitos de hardware

- VRAM estimada: el paquete NVFP4 ocupa 19,31 GB en disco; el autor recomienda GPUs NVIDIA Blackwell con 24 GB o más de VRAM.
- GPU recomendadas: NVIDIA Blackwell (serie RTX 50xx o superiores) para el formato NVFP4; no se específica soporte de generaciones anteriores.
- Cabe en GPU de consumo: sí, en Blackwell de 24 GB o más, según la guía del autor.
- Opciones de despliegue: el formato `.basalt` usa la librería `basalt`; para otros motores el autor enlaza paquetes GGUF (llama.cpp, LM Studio, Ollama), MLX (oMLX), FITQ 2.0 y Radiance (.rad para ROCm).
- Latencia y throughput: no disponibles.
- Advertencia de descarga: el repositorio unificado contiene tres pistas y múltiples cuantizaciones; el autor recomienda descargar con `--include` un único archivo por pista (por ejemplo `Muse-Glimmer-1.5-30B-Heretic-Cyber-NVFP4.basalt`).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables con datos verificables (parámetros, contexto, rendimiento). Las alternativas directas son las otras cuantizaciones del mismo modelo base, agrupadas en repositorios hermanos:

| Alternativa | Formato | Tamaño / tier | Destino |
|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF | GGUF | 6 tiers (`IQ2_XXS`..`Q3_K_XL`), `DFlash-2`, `mmproj` | llama.cpp, LM Studio, Ollama |
| Muse-Glimmer-1.5-30B-Unified-oMLX | safetensors (MLX affine) | `oQ3e`, `oQ4e`, `oQ6e` | Apple Silicon |
| Muse-Glimmer-1.5-30B-Unified-FITQ2 | FITQ 2.0 (`fq6`) | 6,00 bpw | Contenedor v2 |
| Muse-Glimmer-1.5-30B-Unified-Radiance | `.rad` | no disponible | AMD ROCm |

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado; el tamaño real del modelo base no se puede inferir del nombre ni de los pesos.
- No hay datos de longitud de contexto, idiomas soportados ni arquitectura en la model card.
- El formato `.basalt` depende de una librería poco extendida (`basalt`) y está restringido a GPUs NVIDIA Blackwell; fuera de ese hardware hay que usar los paquetes alternativos.
- La variante Heretic suprime rechazos por construcción, lo que puede producir contenido inapropiado en producción; la variante General es la recomendada para uso cotidiano.
- La variante Heretic-Cyber está orientada a ciberseguridad defensiva, pero el delta rank-1 no está evaluado con benchmarks independientes en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero no hay información sobre el modelo base (`jesdga/Muse-Glimmer-1.5-Basalt`) más allá de la referencia en la model card.
- Riesgo de alucinación: no se publican evaluaciones de fiabilidad ni de sesgos.
- El repositorio unificado es grande (58,2 GB); descargar el repositorio completo sin `--include` consume recursos innecesariamente.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-Basalt
- Modelo base: https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt
- Variante GGUF: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF
- Variante MLX: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX
- Variante FITQ 2.0: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2
- Variante Radiance (ROCm): https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-Radiance
- Apoyo al autor: https://buymeacoffee.com/creejee
