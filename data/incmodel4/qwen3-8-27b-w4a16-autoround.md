# INCModel4/Qwen3.8-27B-W4A16-AutoRound

## Resumen

Qwen3.8-27B-W4A16-AutoRound es una versión cuantizada del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario INCModel4 mediante la herramienta AutoRound de Intel. Aplica una cuantización de solo pesos a 4 bits (W4A16, group_size 128, simétrica) con 200 iteraciones de ajuste, manteniendo las activaciones en BF16. El resultado es un checkpoint que reduce el peso del repositorio a 19,0 GB y conserva una recuperación media del 99,38 % respecto al modelo original en los benchmarks publicados.

El modelo base pertenece a la familia Qwen3.5, con arquitectura híbrida que combina atención completa (self-attention) y atención lineal (linear-attention), además de un bloque de predicción multi-token. Se distribuye con pipeline image-text-to-text, lo que indica capacidades de visión, aunque el autor recomienda el flag `--language-model-only` en vLLM para despliegues solo de texto. Los pesos safetensors declaran 6.284.446.960 parámetros, un dato que no concuerda con la denominación comercial "27B" del modelo base y que conviene verificar antes de dimensionar infraestructura.

La relevancia de esta ficha es práctica: permite desplegar un modelo de la familia Qwen3.5 con calidad casi idéntica al BF16 consumiendo aproximadamente una cuarta parte del espacio de pesos, lo que facilita su ejecución en GPUs de gama alta para consumo o en nodos con memoria limitada. La licencia Apache 2.0 del modelo base se mantiene, si bien el autor remite a la licencia original y advierte de que la licencia no constituye asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con self-attention, linear-attention y bloque de predicción multi-token (familia Qwen3.5) |
| Parametros totales | 6.284.446.960 según safetensors; la denominación comercial del modelo base es 27B (dato no coincidente, verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | W4A16 (4 bits en pesos, 16 bits en activaciones), group_size 128, simétrica |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que alterna capas de self-attention con capas de linear-attention, e incorpora un bloque de predicción multi-token (multi-token prediction), una técnica que permite predecir varios tokens por paso y acelera la decodificación. Es un modelo multimodal con torre de visión, tal como refleja el pipeline image-text-to-text.

La cuantización se realizó con AutoRound de Intel, que optimiza el redondeo de pesos mediante descenso de gradiente con signo (paper arXiv:2309.05516) en lugar de aplicar redondeo por proximidad. Se aplicó W4A16 a las proyecciones de self-attention, proyecciones de linear-attention, MLP y bloque de predicción multi-token, con 200 iteraciones de ajuste. Se mantuvieron en BF16 las embeddings, el lm_head, la torre de visión, las capas de normalización y las puertas de entrada de la linear-attention. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat de Qwen.
- Razonamiento con modo thinking, gestionado mediante el parser `qwen3` en vLLM.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), aunque el autor recomienda el modo solo texto para despliegues de lenguaje.
- Razonamiento matemático y resolución de problemas aritméticos, evidenciado por los resultados en GSM8K.
- Comprensión lectora y conocimiento general, medido en MMLU, PIQA y HellaSwag.
- Despliegue compatible con endpoints (tag endpoints_compatible) y con la pila transformers y vLLM.
- Capacidades de tool calling y agentes: no disponibles explícitamente en la información proporcionada.

## Casos de uso

- Asistente conversacional de atención al cliente: el modelo puede mantener diálogos multi-turno con plantilla de chat de Qwen y modo thinking desactivable para respuestas rápidas, desplegado con vLLM y el parser `qwen3`.
- Generación de código y asistencia en IDE: la cuantización W4A16 reduce el peso a 19 GB, lo que permite servirlo en una GPU de gama alta para consumo y mantener latencia aceptable en autocompletado.
- Análisis de documentos con imágenes: gracias a la torre de visión en BF16, puede procesar capturas, diagramas o formularios junto a texto, útil en digitalización de documentos.
- Razonamiento matemático en entornos educativos: los resultados en GSM8K (96,51 en W4A16) lo hacen adecuado para tutores automáticos que resuelven problemas paso a paso activando el modo thinking.
- Evaluación y benchmarking interno: sirve como referencia cuantizada para comparar pipelines de inferencia (vLLM frente a otras pilas) sin necesidad de cargar el BF16 completo.
- Prototipado en investigación con recursos limitados: al ocupar 19 GB, cabe en estaciones de trabajo con una sola GPU de 24 GB, lo que facilita experimentos de ajuste fino ligero o evaluación de prompts.
- Despliegue en producción con endpoints compatibles: el tag endpoints_compatible permite integrarlo en servicios gestionados que acepten checkpoints de transformers.

## Benchmarks y rendimiento

| Benchmark | BF16 | W4A16 | Recuperación |
|---|---:|---:|---:|
| PIQA | 80,90 | 80,85 | 99,93 % |
| HellaSwag | 63,77 | 63,18 | 99,08 % |
| MMLU | 82,67 | 82,05 | 99,25 % |
| GSM8K | 97,27 | 96,51 | 99,22 % |
| **Media** | **81,15** | **80,65** | **99,38 %** |

Los datos proceden de la model card del autor y se obtuvieron con lm_eval sobre vLLM, con tensor_parallel_size=4, max_model_len=8192, 5-shot en MMLU y GSM8K, y thinking desactivado. No se han publicado resultados de otros benchmarks (HumanEval, MMMU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en W4A16 ocupan aproximadamente 19 GB; con caché KV y overhead de vLLM conviene prever 24 GB o más para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para despliegues de una sola tarjeta en modo solo texto.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con contexto limitado; en tarjetas de 16 GB requeriría reducir contexto o usar cuantización adicional.
- Opciones de despliegue: vLLM 0.33.0 con transformers 5.20.2 (combinación recomendada por el autor); llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles; el bloque de predicción multi-token del modelo base debería mejorar la decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-W4A16-AutoRound (este) | 6,28 B declarados / 27B comercial | no disponible | W4A16 | Apache 2.0 | Hugging Face, 144 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones AutoRound de la familia Qwen3.5 | variable | no disponible | W4A16 / W8A16 | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes sobre modelos comparables de otros autores (Llama, Mistral, Gemma) en la información proporcionada para establecer una comparación rigurosa de rendimiento; la comparativa se limita a la relación con el modelo base y con otras cuantizaciones de la misma familia.

## Limitaciones y advertencias

- El modelo puede generar salidas factualmente incorrectas; el autor advierte explícitamente de que no debe usarse como fuente de información fiable.
- Riesgo de sesgos y contenido ofensivo heredado del modelo base y de sus datasets de ajuste; se recomienda realizar pruebas de seguridad antes de desplegar.
- Los idiomas soportados no están documentados en la información disponible, lo que impide garantizar calidad multilingüe.
- La longitud de contexto no se especifica; los scripts de evaluación usan max_model_len=8192, pero no se confirma que sea el máximo del modelo.
- Discrepancia entre los 6,28 mil millones de parámetros declarados en safetensors y la denominación "27B" del modelo base: conviene verificar el checkpoint antes de dimensionar hardware.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor advierte de que no constituye asesoramiento legal y recomienda consultar a un abogado para uso comercial.
- El repositorio tiene pocas descargas (144) y ningún like, por lo que la validación comunitaria es escasa; la reproducibilidad depende de las versiones exactas de vLLM y transformers indicadas.
- El despliegue con visión requiere cargar la torre en BF16, lo que incrementa la VRAM respecto al modo solo texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/INCModel4/Qwen3.8-27B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper de AutoRound: https://arxiv.org/abs/2309.05516
