# ilovex86/Kimi-K3-EXL3

## Resumen

Kimi-K3-EXL3 es una cuantización EXL3 de precisión mixta (aproximadamente 1,96 bits por peso) del modelo multimodal Kimi-K3 desarrollado por Moonshot AI. El autor de la cuantización es el usuario ilovex86, y el artefacto está empaquetado específicamente para ejecutarse sobre un clúster de ocho nodos NVIDIA DGX Spark (GB10, SM121, 128 GB de memoria unificada por nodo) interconectados por 100 GbE RoCE. No se trata de un modelo nuevo, sino de una distribución pre-fragmentada (TP=8) del checkpoint original, pensada para servir el modelo completo con su ventana de contexto nativa de 1.048.576 tokens.

El modelo base Kimi-K3 es un transformer híbrido que combina atención KDA (Kimi Delta Attention) con Gated-NoPE MLA y una arquitectura LatentMoE (mezcla de expertos latente), además de un codificador visual MoonViT-V2 en BF16 sin cuantizar. La cuantización EXL3 emplea precisión mixta guiada por sensibilidad, con un tamaño de 88,53 GiB por nodo y 693,42 GiB en total, incluyendo los pesos de visión y la cabeza de decodificación especulativa DSpark-Block5.

Su relevancia radica en que demuestra que es posible ejecutar un modelo frontera multimodal con contexto de un millón de tokens en hardware de escritorio de gama alta (DGX Spark) mediante cuantización agresiva sub-2-bit y decodificación especulativa. El propio autor advierte que la cuantización no es sin pérdidas, aunque conserva un 97,83 % de acuerdo Top-1 en las posiciones generadas respecto al profesor nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: KDA + Gated-NoPE MLA, LatentMoE, visión MoonViT-V2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 precisión mixta, ~1,96 bpw (pack-dn6); visión en BF16; draft DSpark-Block5 en MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3 License (derivada de la Modified MIT License de Moonshot AI); draft DSpark bajo licencia upstream propia |
| Formato de pesos | safetensors EXL3, pre-fragmentado por rango (rank0–rank7), librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base Kimi-K3 emplea una arquitectura híbrida que combina capas de atención KDA con Gated-NoPE MLA y una capa de mezcla de expertos latente (LatentMoE). Incorpora además un codificador visual MoonViT-V2 que se mantiene en BF16 sin cuantizar dentro del paquete, y una cabeza de decodificación especulativa DSpark-Block5 que opera en MXFP8 para acelerar la generación. La cuantización EXL3 se aplica con precisión mixta guiada por sensibilidad, distribuida en grupos de expertos definidos en el fichero `k3groups.json`, lo que permite asignar más bits a las capas más sensibles y menos a las más tolerantes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable del paquete es doble: por un lado, el empaquetado pre-fragmentado TP=8 que permite descargar solo el rango correspondiente a cada nodo; por otro, la integración de decodificación especulativa DSpark-Block5 con profundidad dinámica calibrada y verificación exacta, que eleva el throughput de decodificación hasta 43,43 tok/s en tareas de copia-edición.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 1.048.576 tokens.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante el codificador MoonViT-V2 en BF16.
- Generación de código y razonamiento sobre código, con modo "no-think" y modo de razonamiento explícito.
- Decodificación especulativa integrada (DSpark-Block5) para acelerar la inferencia.
- Capacidades multimodales verificadas: la certificación de contexto y visión reporta 5/5 en las pruebas de ventana y visión.
- Soporte de contexto largo certificado con un pool KV de 1.060.226 tokens.
- No se dispone de información sobre soporte de tool calling, function calling ni capacidades de agente multi-paso en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con un millón de tokens de contexto, el modelo puede ingerir bases de código extensas y responder preguntas que requieren correlacionar ficheros dispersos, sin necesidad de trocear el repositorio.
- Asistencia sobre documentación técnica masiva: ingesta de manuales, RFCs y especificaciones completas para responder consultas con trazabilidad a la fuente dentro de la misma ventana.
- Procesamiento de imágenes con contexto textual largo: al combinar visión MoonViT-V2 con contexto de un millón de tokens, permite analizar diagramas, capturas o documentos escaneados junto a grandes volúmenes de texto relacionado.
- Generación y edición de código en producción: los 29,08 tok/s en decodificación de código (no-think) y los 43,43 tok/s en copia-edición lo hacen viable para tareas de refactorización y parcheo sobre hardware DGX Spark.
- Investigación en cuantización extrema: el paquete sirve como referencia reproducible para estudiar el impacto de cuantizaciones sub-2-bit con precisión mixta en modelos MoE multimodales, gracias a su gate de calidad de 64 filas y 131.008 posiciones.
- Despliegue en clústeres de memoria unificada: caso de uso de infraestructura para equipos que quieran servir un modelo frontera en ocho nodos GB10 sin GPUs de centro de datos, usando la receta de servicio pública del autor.

## Benchmarks y rendimiento

Resultados del gate de calidad oficial de 64 filas (131.008 posiciones) frente al profesor nativo `moonshotai/Kimi-K3`:

| Checkpoint | Tamano/nodo | KL v (gen) | Top-1 (gen) | Top-5 (gen) | KL v (global) | Top-1 (global) | CVaR99 v |
|---|---|---|---|---|---|---|---|
| pack-dn5 (Wave 3) | 87,83 GiB | 0,00800 | 97,57 % | 99,90 % | 0,01432 | 96,33 % | 0,348 |
| pack-dn6 (publicado) | 88,53 GiB | 0,00796 | 97,83 % | 99,92 % | 0,01314 | 96,32 % | 0,320 |

Rendimiento de servicio en 8× DGX Spark (TP=8, 100 GbE RoCE, C=1, DSpark-Block5 MXFP8):

| Carga / gate | Resultado medido | Notas |
|---|---|---|
| Decodificación de código (no-think, T=0,6 / T=0,0) | 29,08 / 28,35 tok/s | DSpark-Block5 (K=5) + empalme sufijo-híbrido |
| Decodificación de chat (no-think, T=0,0 / T=0,6) | 21,51 / 19,45 tok/s | Profundidad especulativa dinámica calibrada |
| Razonamiento de código / copia-edición (T=0,0) | 27,44 / 43,43 tok/s | Verificación especulativa exacta |
| Prefill en frío sin caché (16k / 43k) | 540,8 / 535,6 tok/s | Pipeline SM121 1-tier EXL3 MoE + g46-vis-1m |
| Ventana de contexto y visión | 1.048.576 tok · 5/5 | Pool KV de 1.060.226 tok + MoonViT-V2 BF16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 88,53 GiB de pesos por nodo, más el pool KV de 1.060.226 tokens; requiere 128 GB de memoria unificada por nodo.
- Hardware objetivo: 8× NVIDIA DGX Spark (GB10, SM121), interconectados por 100 GbE RoCE. No cabe en una GPU de consumo convencional.
- GPU recomendadas: exclusivamente el clúster DGX Spark especificado; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Despliegue: librería exllamav3 con la receta de servicio `paul-loerch/Kimi-K3-EXL3-8x-DGX-Spark` (launcher, imagen Docker y overlay de runtime). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks (21,51–43,43 tok/s en decodificación; 535,6–540,8 tok/s en prefill en frío).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3-EXL3 (este) | no disponible | 1.048.576 | EXL3 ~1,96 bpw, TP=8 | Kimi K3 License | Hugging Face (693,42 GiB) |
| Kimi-K3.1-Pro-EXL3 | no disponible | no disponible | EXL3 | no disponible | Hugging Face (hermano del autor) |
| Kimi-K3 (base) | no disponible | 1.048.576 | BF16 nativo | Kimi K3 License | Hugging Face (moonshotai/Kimi-K3) |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización sub-2-bit no es sin pérdidas: el autor reconoce explícitamente una degradación respecto al checkpoint nativo, con un 97,83 % de acuerdo Top-1 en posiciones generadas.
- El modelo está diseñado y certificado exclusivamente para 8× DGX Spark con TP=8; no se documenta su funcionamiento en otras configuraciones de hardware.
- Requiere descargar 693,42 GiB en total y gestionar manualmente el reubicado de ficheros por rango (`rank${r}/k3pack.json` → `k3pack.json`).
- La licencia Kimi K3 License es una Modified MIT License con términos adicionales; es necesario revisar el fichero LICENSE para uso comercial.
- El draft DSpark-Block5 conserva su propia licencia upstream, distinta de la del modelo principal.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico ni cobertura de idiomas.
- El rendimiento medido corresponde a C=1 (un solo flujo concurrente); no se documenta comportamiento bajo alta concurrencia.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilovex86/Kimi-K3-EXL3
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3
- Receta de servicio y kernels SM121: https://github.com/paul-loerch/Kimi-K3-EXL3-8x-DGX-Spark
- Cuantización hermana (Kimi-K3.1-Pro): https://huggingface.co/ilovex86/Kimi-K3.1-Pro-EXL3
