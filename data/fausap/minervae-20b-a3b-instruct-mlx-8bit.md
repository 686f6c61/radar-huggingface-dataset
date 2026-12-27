# fausap/MinervaE-20B-A3B-Instruct-MLX-8bit

## Resumen

MinervaE-20B-A3B-Instruct-MLX-8bit es una cuantización no oficial en formato MLX de 8 bits del modelo sapienzanlp/MinervaE-20B-A3B-Instruct, desarrollado por SapienzaNLP. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de aproximadamente 20B de parámetros totales con unos 3B activos por token, afinado para instrucciones y con soporte de los idiomas italiano e inglés. El autor de la cuantización, fausap, redistribuye los pesos en un formato compatible con MLX para su ejecución en Apple Silicon.

La conversión es relevante porque el checkpoint original emplea pesos de expertos en BF16 con disposición GPT-OSS, que el cargador gpt_oss estándar de mlx_lm no procesa (espera un layout MXFP4). El autor reorganiza dichos pesos a la disposición que espera mlx_lm y aplica una cuantización de 8 bits, obteniendo un repositorio de 21,8 GB (unos 8,5 bits por peso, según la model card). El modelo hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (formato GPT-OSS) |
| Parametros totales | Aproximadamente 20B (denominacion oficial; recuento sin verificar) |
| Parametros activos | Aproximadamente 3B (denominacion oficial; recuento sin verificar) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 8-bit (aproximadamente 8,5 bits por peso) |
| Idiomas soportados | Italiano, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repositorio de 21,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts en estilo GPT-OSS con pesos de expertos en BF16. La model card de esta cuantizacion solo describe la conversion: los pesos de expertos (`experts.gate_up_proj` / `experts.down_proj`, con forma `[experts, in, out]`) se reorganizan a `[experts, out, in]` separando las proyecciones gate/up intercaladas, y a continuacion se cuantizan con `mlx_lm.convert -q --q-bits 8`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; para esos datos se remite a la model card original de SapienzaNLP.

## Capacidades

- Generacion de texto conversacional y ajuste a instrucciones (modelo instruct).
- Razonamiento y generacion de codigo segun las capacidades propias del modelo base (no detalladas en la informacion disponible).
- Soporte multilingue limitado a italiano e ingles.
- Compatible con plantilla de chat del tokenizador (`apply_chat_template`).
- No se documentan en la model card capacidades de vision, audio, tool calling ni modo de pensamiento.

## Casos de uso

- Asistentes conversacionales en italiano: el modelo se entrenó para seguir instrucciones y admite conversaciones multi-turno mediante la plantilla de chat del tokenizador; es adecuado para prototipos de asistencia en italiano en Apple Silicon.
- Desarrollo local en Mac: al estar en formato MLX 8-bit (~21 GB), puede ejecutarse en equipos Apple Silicon con memoria unificada suficiente usando `mlx_lm` o `vllm-metal` para pruebas rápidas sin depender de GPU discretas.
- Evaluación de modelos MoE: útil para investigar el comportamiento de arquitecturas Mixture of Experts con ~3B activos sobre hardware de Apple antes de desplegar el modelo original.
- Generacion de texto en pipelines de investigación: sirve como base para experimentos con cuantizaciones de 8 bits y comparar calidad frente al BF16 original.
- Despliegue experimental con vllm-metal: permite servir el modelo como API en Apple Silicon para pruebas de integración en aplicaciones internas.
- Aplicaciones bilingües italiano-inglés: tareas de traducción asistida o generación de contenido en esos dos idiomas, siempre que el contexto y la calidad del modelo base sean suficientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo base (sapienzanlp/MinervaE-20B-A3B-Instruct) para datos de evaluación.

## Requisitos de hardware

- VRAM/memoria estimada: alrededor de 21-22 GB para los pesos cuantizados en 8 bits (repositorio de 21,8 GB), mas overhead de contexto y ejecución.
- Entorno objetivo: Apple Silicon con memoria unificada holgada (idealmente 32 GB o 64 GB en modelos con GPU de gama alta de Apple).
- No cabe en GPU de consumo convencionales de 16 GB; en RTX 4090 (24 GB) tampoco es un formato pensado para CUDA, ya que los pesos son MLX.
- Opciones de despliegue: mlx_lm (`mlx_lm.generate`, API Python) y vllm-metal (`vllm serve`) en Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponibles datos cuantitativos para comparar. Se puede comparar conceptualmente con el modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MinervaE-20B-A3B-Instruct-MLX-8bit | ~20B (~3B activos) | No disponible | Apache 2.0 | Hugging Face (fausap) |
| sapienzanlp/MinervaE-20B-A3B-Instruct | ~20B (~3B activos) | No disponible | Apache 2.0 | Hugging Face (SapienzaNLP) |

## Limitaciones y advertencias

- Cuantizacion no oficial: la calidad puede diferir del checkpoint BF16 original; se recomienda validar frente al modelo base.
- Formato MLX: no es directamente usable con vLLM estándar, llama.cpp, TGI o Ollama en CUDA; requiere Apple Silicon o vllm-metal.
- Idiomas limitados a italiano e inglés; no hay evidencia de soporte de español.
- Sin datos publicados de benchmarks propios ni de contexto máximo en la informacion disponible.
- Riesgo de alucinación y sesgos propios del modelo base, no evaluados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base y atribuir a SapienzaNLP como autor original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/fausap/MinervaE-20B-A3B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/sapienzanlp/MinervaE-20B-A3B-Instruct
- Librería MLX LM: https://github.com/ml-explore/mlx-lm
- vllm-metal: no se proporciona URL en la informacion disponible
