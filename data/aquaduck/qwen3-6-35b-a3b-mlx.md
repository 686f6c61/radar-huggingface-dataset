# aquaduck/Qwen3.6-35B-A3B-MLX

## Resumen

`aquaduck/Qwen3.6-35B-A3B-MLX` es un repositorio de redistribución que aloja una cuantización 4 bits en formato MLX del modelo Qwen3.6-35B-A3B-UD, desarrollado originalmente por el Qwen Team de Alibaba Cloud. El modelo base es un transformer causal de tipo MoE (mezcla de expertos) con 36 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, según la nomenclatura A3B del identificador, y una ventana de contexto nativa de 262 144 tokens.

El valor diferencial de este repositorio no es el modelo en sí, sino el empaquetado: además del fichero MLX completo de 4 bits (`model-00001-of-00004.safetensors`, unos 19,51 GB), incluye dos shards intermedios por capas (capas 0-19 y 20-39) bajo el formato propietario `mlx-package-v1` de Aquaduck, pensados para carga escalonada o distribuida entre nodos en la aplicación de escritorio de Aquaduck.

Es relevante ahora porque permite ejecutar en Apple Silicon un modelo de 36B con contexto de 256K en 4 bits, algo inviable en precisión completa en hardware de consumo, y porque ejemplifica una tendencia creciente: repositorios de terceros que reempaquetan pesos oficiales para flujos de despliegue concretos. No es un fine-tune ni una nueva cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.6-35B-A3B-UD, transformer causal MoE con GQA (16 cabezas Q / 2 cabezas KV), 40 capas, dimensión oculta 2048 |
| Parametros totales | ~36B (36 000 millones) |
| Parametros activos | ~3B (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | 262 144 tokens (nativo) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Multilingüe, mismo conjunto que el modelo base (lista concreta no disponible) |
| Licencia | other (hereda la del modelo base `qwen/qwen3.6-35b-a3b`) |
| Formato de pesos | safetensors (MLX 4bit); shards por capas en `layers-{start}-{endExclusive}/model.safetensors` |
| Libreria | mlx / mlx-lm |
| Tamano del repo | 40,3 GB |
| Modelo base | qwen/qwen3.6-35b-a3b |
| Fuente de cuantizacion | Qwen/Qwen3.6-35B-A3B (tag 4bit) |
| Formato de empaquetado | mlx-package-v1 (Aquaduck) |
| Division en etapas | 2 etapas, corte en la capa 20 (maxStages: 2) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B-UD es un transformer causal con arquitectura de mezcla de expertos (MoE), 40 capas, dimensión oculta de 2048 y atención con query grouping (GQA) de 16 cabezas de query por 2 de key/value. La nomenclatura "A3B" indica del orden de 3 000 millones de parámetros activos por token sobre un total de 36 000 millones, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño.

Este repositorio concreto no entrena nada: los pesos provienen del Qwen Team de Alibaba Cloud, la cuantización MLX de 4 bits se ingiere de `Qwen/Qwen3.6-35B-A3B` y Aquaduck solo añade el empaquetado en shards intermedios por capas. No hubo RLHF, DPO ni ajuste posterior en este repositorio; cualquier alineación procede del modelo base. Los shards son cortes contiguos del MLX completo, no una cuantización nueva ni un modelo independiente.

## Capacidades

- Generación de texto conversacional en modo instruct y modo razonamiento (etiquetas think), según la plantilla de chat del modelo base.
- Razonamiento multi-paso y cadenas de pensamiento, con la salvedad de que el modo thinking debe activarse siguiendo la documentación del modelo base.
- Capacidad multilingüe heredada del modelo base (lista de idiomas no disponible en esta ficha).
- Contexto largo de hasta 262 144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Arquitectura MoE con ~3B parámetros activos, lo que favorece la latencia de decodificación frente a modelos densos de 36B.
- Compatibilidad con `mlx-lm` en el caso del fichero completo `model-00001-of-00004.safetensors`.
- Carga escalonada entre nodos mediante los shards `layers-0-20` y `layers-20-40` en la aplicación Aquaduck (no son modelos completos para mlx-lm estándar).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni function calling específicas de este repositorio.

## Casos de uso

- Ejecución local en Apple Silicon: el fichero MLX completo de 4 bits (~19,5 GB) permite servir el modelo en un Mac con memoria unificada suficiente mediante `mlx-lm`, sin GPU dedicada ni infraestructura cloud.
- Asistente conversacional de contexto largo: con 262 144 tokens de ventana se pueden mantener conversaciones multi-turno con historial extenso o analizar documentos largos sin truncar.
- Procesamiento de documentos extensos en local: resúmenes, extracción de información y preguntas sobre contratos, informes o bases de código que superan la ventana típica de 8K-32K de modelos más pequeños.
- Prototipado de agentes y razonamiento: el modo thinking del modelo base permite experimentar con cadenas de razonamiento antes de pasar a producción.
- Despliegue distribuido en la app Aquaduck: los shards por capas (0-19 y 20-39) permiten repartir la carga entre dos dispositivos o nodos conectados, reduciendo la memoria por máquina.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad del 4 bits MLX frente a versiones de mayor precisión del mismo modelo base.
- Inferencia en entornos con memoria unificada limitada: el MoE con ~3B activos reduce el coste por token, lo que hace viable la decodificación interactiva pese al tamaño total de 36B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay evaluaciones separadas para el MLX alojado ni para los shards, y remite a la model card de `qwen/qwen3.6-35b-a3b`.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el fichero MLX 4 bits ocupa ~19,51 GB en disco; se necesita memoria unificada o VRAM algo superior para el contexto KV y overhead (estimación no confirmada en la información disponible).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (MLX solo se ejecuta en plataformas Apple; no se especifican modelos concretos de chip).
- Cabe en consumer GPU: no aplica en el sentido habitual; MLX está orientado a Apple Silicon, no a GPUs NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` para el fichero completo; aplicación de escritorio Aquaduck para la carga automática y los shards por capas. vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Carga distribuida: 2 etapas de ~9,75 GB y ~10,04 GB respectivamente, para repartir entre dos nodos con el empaquetado `mlx-package-v1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aquaduck/Qwen3.6-35B-A3B-MLX | ~36B totales, ~3B activos (MoE) | 262 144 tokens | 4 bits MLX | other (hereda del base) | Hugging Face, 225 descargas |
| Qwen/Qwen3.6-35B-A3B | ~36B totales, ~3B activos (MoE) | 262 144 tokens | 4 bits (fuente de la cuantizacion) | other | Hugging Face |
| qwen/qwen3.6-35b-a3b | ~36B totales, ~3B activos (MoE) | 262 144 tokens | Precisión original | other | Hugging Face |

Los tres comparten arquitectura, tamaño y contexto; la diferencia está en el formato y el empaquetado. Este repositorio añade los shards por capas para carga escalonada, algo que las otras dos versiones no ofrecen. No se dispone de datos de benchmarks para comparar rendimiento entre ellas.

## Limitaciones y advertencias

- Los shards `layers-*-*/model.safetensors` no son modelos completos y no funcionan con `mlx-lm` estándar; solo sirven para la carga escalonada de la aplicación Aquaduck.
- La cuantización 4 bits puede degradar la calidad respecto a las versiones de mayor precisión del modelo base.
- La licencia es "other" y hereda las condiciones de `qwen/qwen3.6-35b-a3b`; es imprescindible revisar la licencia del modelo base antes de cualquier uso comercial.
- El repositorio no incluye evaluación propia; el rendimiento real depende del modelo base y de la cuantización, sin datos verificados aquí.
- Riesgo de alucinación y sesgos: los mismos que el modelo base, no documentados de forma específica en esta ficha.
- La model card advierte de que solo funciona la plantilla de chat del modelo base; otros formatos de prompt producen resultados incorrectos.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El repositorio está pensado para la aplicación de escritorio Aquaduck; el uso fuera de ese flujo requiere seleccionar manualmente el fichero completo.
- No se especifican idiomas concretos soportados ni capacidades de tool calling en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aquaduck/Qwen3.6-35B-A3B-MLX
- Modelo base: https://huggingface.co/qwen/qwen3.6-35b-a3b
- Fuente de la cuantización MLX: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Perfil del autor: https://huggingface.co/aquaduck
