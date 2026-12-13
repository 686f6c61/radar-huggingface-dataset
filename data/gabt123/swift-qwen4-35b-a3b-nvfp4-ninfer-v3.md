# Gabt123/Swift-Qwen4-35B-A3B-NVFP4-Ninfer-V3

## Resumen

Swift-Qwen4-35B-A3B-NVFP4-Ninfer-V3 es un artefacto de cuantización mixta del checkpoint `ukisai/Swift-Qwen4-35B-A3B`, un fine-tune del modelo MoE multimodal `Qwen/Qwen4-35B-A3B`. Lo publica el usuario comunitario Gabt123, no el autor del modelo base, y está empaquetado para el motor de inferencia NInfer sobre GPUs Blackwell (objetivo `rtx5090`, `sm_120a`). El artefacto incluye en un único contenedor el modelo de texto, la torre de visión, el cabezal MTP/NextN y un drafter de decodificación especulativa DFlash2.

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35 000 millones de parámetros totales y 3000 millones activos, con una longitud de contexto nativa de 1 048 576 tokens. La cuantización aplica NVFP4 a los expertos enrutados (aproximadamente el 90 % de los parámetros de texto declarados) y deja el resto en FP8 E4M3, BF16, FP32 y NF4 según convenga a cada tensor, lo que reduce el peso en disco a unos 34,2 GB.

Su relevancia es doble: por un lado, demuestra que es posible servir un MoE multimodal de 35B con contexto de casi un millón de tokens en una GPU consumer Blackwell de 32 GiB; por otro, ilustra el ecosistema de artefactos comunitarios específicos de motor, con validación limitada a pruebas de humo. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForCausalLM), con torre de visión, cabezal MTP/NextN y drafter DFlash2 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, según nomenclatura A3B) |
| Longitud de contexto | 1 048 576 tokens nativos; 819 200 tokens arrancados con `k8v4` (capacidad KV ~853 333 tokens) |
| Tipos de cuantizacion | NVFP4 (E4M3, bloques de 16) en expertos enrutados; FP8 E4M3 con escalas BF16 por fila; BF16; FP32; NF4 (grupos de 16) en la tabla PLE; q4/q5/q6 g64 y q8 g32 en visión y drafter |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.ninfer` propietario del motor NInfer (versión 3), dividido en dos ficheros por superar los 32 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de tipo Qwen4, con 35B parámetros totales y 3B activos por token. El artefacto conserva la arquitectura completa: 40 capas de texto con expertos enrutados, expertos compartidos, atención de tipo QSA y capas GDN (atención lineal) en los tensores `q/k/v/z/out`. Incluye además un bloque NextN/MTP (31 tensores `mtp.*` en el checkpoint original) para decodificación especulativa nativa, una torre de visión con 333 tensores `model.visual.*` y una tabla PLE de n-gramas de 10,9 GiB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO: la model card del artefacto remite explícitamente a las cifras del autor del fine-tune (ukisai), que no se reproducen aquí. La única innovación documentada en esta ficha es la del propio artefacto: cuantización mixta por tensor (NVFP4 en expertos, FP8 en proyecciones de atención y expertos compartidos, BF16 en routers y proyecciones pequeñas) más decodificación especulativa con drafter DFlash2 embebido y colocación de la tabla PLE en disco vía `io_uring` para liberar VRAM.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de visión se carga con `--vision`.
- Decodificación especulativa con drafter DFlash2 (`--spec dflash2 --draft-tokens 7 --proposal-head optimized`), que acelera la generación.
- Cabezal MTP/NextN para predicción multi-token.
- Contexto largo de hasta 819 200 tokens configurados en esta build.
- Capacidades de código y matemáticas: no documentadas explícitamente en la información disponible; la única prueba aritmética reportada es `17*23` → `391`.
- Soporte de tool calling / function calling: no disponible (no medido en esta build).
- Soporte de agentes y razonamiento multi-paso: no disponible (no evaluado).
- Modo de razonamiento con etiquetas think: no documentado en la información disponible.

## Casos de uso

- Procesamiento de documentos largos: con 819 200 tokens de contexto configurados, el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada sin fragmentación, algo inviable en modelos de contexto estándar.
- Análisis de imágenes con texto asociado: la torre de visión integrada permite tareas de extracción de información de capturas, formularios o gráficos (la prueba de humo reportada lee `4 2 7 1` de una imagen), útil en digitalización de documentos.
- Despliegue en estación de trabajo con GPU consumer: al ocupar 20,5 GiB de pesos en una RTX 5090 de 32 GiB, permite servir un MoE de 35B en local para prototipado e investigación sin clúster.
- Generación acelerada en producción de baja latencia: los 133,8–300 tok/s medidos con decodificación especulativa DFlash2 lo hacen adecuado para asistentes interactivos donde el tiempo por token es crítico.
- Investigación sobre cuantización: el artefacto sirve como referencia reproducible de cuantización mixta NVFP4/FP8 para estudiar el impacto en calidad frente a la build calibrada W4A4 de la rama `AllowA4`.
- Fine-tuning y evaluación comparativa: al ser Apache-2.0 y derivar de Qwen4, puede usarse como base para experimentos de ajuste o como punto de comparación de motores de inferencia (NInfer frente a vLLM o llama.cpp).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de humo y métricas de motor:

| Metrica | Valor |
|---|---|
| Decodificacion (291 tokens) | 133,8 tok/s |
| Decodificacion greedy (400 tokens) | 300,0 tok/s |
| Arranque del motor (`engine ready`) | 29,4 s |
| Pesos cargados en VRAM | 20,5 GiB |
| Tabla PLE en disco | 10,9 GiB |
| Capacidad KV (`k8v4`) | ~853 333 tokens |
| Conversion | 258,8 s para 1361 objetos |

Perplejidad, KLD, tool-eval y tasa de rechazo no se midieron en esta build.

## Requisitos de hardware

- VRAM estimada: 20,5 GiB de pesos más la arena de contexto (7 GiB configurados para 819 200 tokens), lo que suma unos 27,5 GiB; con visión y drafter activos hay que añadir su coste, que la model card no cuantifica.
- GPU objetivo: Blackwell `sm_120a`, probado en RTX PRO 4500 (32 GiB) y declarado para RTX 5090.
- Cabe en GPU consumer Blackwell de 32 GiB; no es compatible con arquitecturas anteriores (Ampere, Hopper) según el target declarado.
- Despliegue exclusivamente mediante `ninfer-serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. La colocación de PLE en disco requiere `io_uring` y, en contenedores, `--security-opt seccomp=unconfined`.
- Latencia y throughput: 133,8 tok/s y 300,0 tok/s en las pruebas citadas; arranque en 29,4 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NVFP4-Ninfer-V3 | 35B totales / 3B activos | 1 048 576 nativos | Apache-2.0 | Artefacto NInfer, 0 descargas |
| ukisai/Swift-Qwen4-35B-A3B (base del artefacto) | 35B / 3B | no disponible en esta ficha | Apache-2.0 | Pesos originales en BF16 |
| Qwen/Qwen4-35B-A3B (modelo raíz) | 35B / 3B | 1 048 576 | Apache-2.0 | Pesos oficiales |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto comunitario: no producido, respaldado ni verificado por ukisai; sin auditoría de seguridad ni de calidad más allá de las pruebas de humo.
- Solo inglés y chino; no hay soporte declarado de castellano.
- Sin medición de perplejidad, deriva KLD, tool-eval ni tasa de rechazo, por lo que el impacto de la cuantización NVFP4 en la calidad es desconocido.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta build.
- Dependencia de hardware: requiere Blackwell `sm_120a` y el motor NInfer; no es portable a otros runners sin reconversión.
- El formato `.ninfer` es propietario y no estándar (no safetensors ni GGUF), lo que dificulta su inspección y reutilización.
- La colocación de PLE en disco exige `io_uring` y ajustes de seccomp en contenedores, lo que complica el despliegue en entornos gestionados.
- Licencia Apache-2.0 permite uso comercial, pero el autor declina toda garantía de idoneidad.
- Sin datos sobre sesgos conocidos del modelo base en la información disponible.

## Enlaces

- [Hugging Face: Gabt123/Swift-Qwen4-35B-A3B-NVFP4-Ninfer-V3](https://huggingface.co/Gabt123/Swift-Qwen4-35B-A3B-NVFP4-Ninfer-V3)
- [Modelo base del artefacto: ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- [Modelo raíz: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Perfil del autor de la conversión: Gabt123](https://huggingface.co/Gabt123)
- [Perfil del autor del fine-tune: ukisai](https://huggingface.co/ukisai)
- Referencias arXiv citadas en los tags: `arxiv:2608.07935` y `arxiv:2611.11901` (no verificadas en esta ficha)
