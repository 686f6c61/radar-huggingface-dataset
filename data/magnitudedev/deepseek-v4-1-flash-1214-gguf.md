# magnitudedev/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GGUF es una distribucion cuantizada en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por magnitudedev para su uso dentro de la aplicacion Magnitude. El modelo base es un transformer MoE de DeepSeek con 40 capas, 384 expertos enrutados mas 1 experto compartido, enrutamiento top-6, memoria condicional Engram, ventana de contexto de 1M tokens, soporte de vision y llamadas a herramientas en paralelo. Los pesos completos declarados en el Hub son 748.501.320.304 parametros (unos 748,5 mil millones).

La relevancia de esta publicacion radica en que ofrece tres niveles de cuantizacion con el nucleo denso sensible mantenido sin perdida en el formato nativo FP8 (`F8_E4M3` + escalas `UE8M0`) y `BF16`: MXFP4 (501,4 GB), IQ3_XXS (328,5 GB) e IQ2_XXS (275,0 GB), junto con un borrador especulativo DSpark (7,94 GB) y un proyector de vision BF16 (971 MB). El repo ocupa 1582,5 GB y acumula 44.716 descargas.

Es importante advertir que estos archivos no cargan en `llama.cpp` estandar, porque este no soporta tensores de escala FP8 `UE8M0` separados; estan pensados para el runtime de Magnitude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados + 1 compartido, top-6) con memoria condicional Engram |
| Parametros totales | 748.501.320.304 (~748,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (501,4 GB), IQ3_XXS (328,5 GB), IQ2_XXS (275,0 GB); nucleo denso en FP8 F8_E4M3 + UE8M0 y BF16; tabla Engram en IQ4_NL (110,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, 384 expertos enrutados mas un experto compartido y enrutamiento top-6. Incluye memoria condicional Engram (tabla de lookup offloaded, almacenada en IQ4_NL en las variantes de 3 y 2 bits), ventana de contexto de 1M tokens, vision y llamadas a herramientas en paralelo. El pipeline declarado es `image-text-to-text`.

En esta publicacion, la cuantizacion preserva el nucleo denso (atencion, compresores KV, indexadores dispersos, expertos compartidos, routers, normas y mezcladores de hiperconexion) al 100% sin perdida en el formato nativo de DeepSeek (`F8_E4M3` + escalas `UE8M0` y `BF16`). Las variantes IQ3_XXS e IQ2_XXS cuantizan los expertos MoE enrutados mediante Block-GPTQ de 40 capas con `imatrix` de complemento de Schur hacia formatos canonicos de `libggml`. Se incluye un borrador especulativo DSpark (7,94 GB) para decodificacion especulativa y un proyector de vision BF16 (971 MB). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modalidad image-text-to-text (entrada de imagen y texto).
- Razonamiento y generacion de codigo (capacidades inferidas del modelo base; sin datos especificos en la informacion disponible).
- Soporte de llamadas a herramientas en paralelo (parallel tool calling).
- Ventana de contexto de hasta 1M tokens, adecuada para tareas de contexto largo.
- Decodificacion especulativa mediante el borrador DSpark incluido.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Agentes de codigo en local: el modelo puede integrarse en clientes como Codex, Claude Code, Cline, OpenCode o Pi a traves de las conexiones de Magnitude, aprovechando el soporte de llamadas a herramientas en paralelo y el contexto de 1M tokens para repositorios grandes.
- Analisis de documentos extensos con vision: al aceptar image-text-to-text, permite procesar capturas, diagramas o PDF renderizados junto a texto en una misma ventana de 1M tokens.
- Asistente conversacional de contexto largo: la ventana de 1M tokens permite mantener historiales muy extensos sin truncar, util en atencion al cliente o soporte tecnico multi-turno.
- Despliegue en servidor headless: mediante `magnitude serve` y la CLI se expone una API compatible con OpenAI (`/inference/v1`) y Anthropic (`/inference/anthropic`), lo que facilita integrarlo en pipelines existentes.
- Inferencia en Apple Silicon y CUDA: el nucleo denso en FP8 se aplica directamente sobre Metal, CUDA, Vulkan y CPU, lo que permite ejecutar la variante MXFP4 en equipos con memoria unificada grande.
- Evaluacion de cuantizaciones: las tres variantes (MXFP4, IQ3_XXS, IQ2_XXS) permiten comparar calidad frente a huella de memoria en un mismo modelo, util para decidir el compromiso en produccion.
- Pipelines de CI/CD con agentes: la conexion directa con herramientas de desarrollo permite automatizar tareas de revision o generacion de codigo con un modelo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 501,4 GB para MXFP4, 328,5 GB para IQ3_XXS y 275,0 GB para IQ2_XXS, mas el borrador DSpark (7,94 GB) y el proyector de vision (971 MB).
- GPU recomendadas: no disponible en la informacion; por el tamano, se requiere hardware de clase servidor con memoria agregada muy grande o memoria unificada de Apple Silicon de gama alta.
- Cabe en GPU consumer: no, salvo configuraciones con memoria unificada muy elevada; no se especifican modelos concretos.
- Opciones de despliegue: Magnitude Desktop, CLI `magnitude` y `magnitude serve` (contenedor Docker disponible). `llama.cpp` estandar no carga estos archivos por los tensores de escala `UE8M0` separados.
- Latencia y throughput: no disponible; la aplicacion muestra estimaciones de tok/s por hardware antes de la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | ~748,5 B | 1M | MIT (segun este repo) | Hugging Face |
| DeepSeek-V4.1-Flash-1214-GGUF (esta ficha) | ~748,5 B | 1M | MIT | Hugging Face, runtime Magnitude |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos no cargan en `llama.cpp` estandar debido a los tensores de escala FP8 `UE8M0` separados; requieren el runtime de Magnitude.
- El tamano del repo (1582,5 GB) y de cada variante (275-501 GB) exige infraestructura de almacenamiento y memoria muy considerable.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia MIT declarada en el repo; conviene verificar la licencia del modelo base antes de uso comercial.
- Las variantes IQ3_XXS e IQ2_XXS cuantizan los expertos MoE enrutados, por lo que cabe esperar cierta perdida de calidad frente a MXFP4; no se aportan metricas de degradacion.
- Ajustes de generacion recomendados: `temperature=1.0`, `top_p=1.0`, `max_tokens >= 256K`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/magnitudedev/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Descarga de Magnitude: https://magnitude.dev/download
- Documentacion: https://docs.magnitude.dev
- Instalacion CLI only: https://docs.magnitude.dev/installation/cli-only
- Instalacion Docker: https://docs.magnitude.dev/installation/docker
- Repositorio GitHub: https://github.com/magnitudedev/magnitude
- Discord: https://discord.gg/EHt48pPWdC
- Twitter/X: https://x.com/usemagnitude
