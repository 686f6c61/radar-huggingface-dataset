# AMAImediacom/MiniCPM5-15B-A2.5B-Unbound-FP16-MLX-4bit

## Resumen

MiniCPM5-15B-A2.5B-Unbound en su variante FP16 4-bit MLX es una cuantización en 4 bits (group_size=128) preparada por AMAImediacom para ejecución local en macOS sobre Apple Silicon mediante MLX y Metal. El modelo subyacente es MiniCPM5-15B-A2.5B-Unbound, un modelo de arquitectura MoE (`MiniCPM5MoEForCausalLM`) publicado originalmente por el repositorio `nokeepai/MiniCPM5-15B-A2.5B-Unbound` el 5 de diciembre de 2026. La nomenclatura indica 15B parámetros totales y 2,5B parámetros activos, aunque el recuento de parámetros del repositorio no está verificado.

La relevancia de esta ficha reside en que ofrece una conversión específica para el runtime `mlx_lm`/`mlx_audio` en chips M-series, manteniendo los tensores no cuantizados, escalas y sesgos en FP16 tal como los produjo la conversión upstream, sin conversiones silenciosas de tipo. El repositorio ocupa 8,0 GB y contiene dos shards safetensors. Se distribuye como parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform (framework DHCF-FNO) de AMAImediacom.

La licencia heredada del repositorio original es Apache 2.0, según indica la model card. No se dispone de información sobre idiomas soportados, pipeline ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (MoE, transformer) |
| Parámetros totales | 15B (según nomenclatura; recuento no verificado) |
| Parámetros activos | 2,5B (según nomenclatura; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine, group_size=128 (MLX); tensores no cuantizados, escalas y sesgos en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del repositorio original) |
| Formato de pesos | safetensors (2 shards), MLX; dtypes reales: F16=642, F32=27, U32=279 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) identificado en `config.json` como `MiniCPM5MoEForCausalLM`. La nomenclatura 15B-A2.5B sugiere 15.000 millones de parámetros totales con 2.500 millones activos por token, patrón típico de los modelos MoE de la familia MiniCPM. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta variante es la cuantización: se trata de una conversión 4-bit MLX con group_size=128 en la que los pesos cuantizados usan almacenamiento affine de 4 bits con dequantización al vuelo en MLX, mientras que los tensores no cuantizados, escalas y sesgos conservan la precisión FP16 del upstream. La model card advierte explícitamente de que los tensores no son exclusivamente FP16 (hay 27 tensores F32 y 279 U32 en las cabeceras safetensors), lo que indica que no se realizó ninguna conversión silenciosa de dtype. El runtime objetivo es `mlx_lm` para modelos causales y de traducción, y `mlx_audio` para pipelines de voz y TTS.

## Capacidades

- Generación de texto causal en el runtime MLX (`mlx_lm.load` / `generate`).
- Soporte potencial de pipelines de audio y TTS mediante `mlx_audio`, según indica la model card (la arquitectura declarada es causal, por lo que la aplicabilidad a audio no está confirmada).
- Ejecución local en macOS sobre Apple Silicon (M1 y posteriores) mediante MLX y Metal.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido ("thinking"): no disponible.
- Visión: no disponible.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el modelo puede cargarse directamente con `mlx_lm.load` en equipos M1 Max y posteriores, aprovechando la cuantización 4-bit para reducir el consumo de memoria unificada sin necesidad de convertir a GGUF ni mantener una segunda copia del modelo.
- Prototipado de aplicaciones de generación de texto en macOS: desarrolladores que quieran integrar un modelo MoE de 15B en aplicaciones nativas de macOS pueden usar este repositorio como checkpoint listo para MLX, evitando el proceso de cuantización manual.
- Pipelines de doblaje multilingüe: la model card vincula el modelo a la plataforma NOESIS de automatización de doblaje; en ese contexto, el modelo podría emplearse como componente de generación de texto en el pipeline, aunque no se detallan las tareas concretas.
- Evaluación comparativa de cuantizaciones: investigadores que comparen calidad de conversiones 4-bit MLX frente al modelo original BF16 pueden usar este checkpoint como referencia de una conversión que preserva dtypes originales.
- Experimentación con arquitecturas MoE en local: el modelo permite estudiar el comportamiento de un MoE 15B-A2.5B en hardware de consumo Apple, con 2,5B parámetros activos por token y menor coste computacional que un modelo denso de 15B.
- Integración en flujos de trabajo de audio: si la arquitectura resulta compatible con `mlx_audio`, podría emplearse en tareas de generación de voz o TTS dentro de aplicaciones macOS, aunque esta capacidad no está confirmada en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 8,0 GB en disco; en carga con MLX se espera un consumo del orden de 8-10 GB de memoria unificada, aunque no se ha publicado una medición oficial.
- GPU recomendadas: Apple Silicon M1 Max y posteriores, según la model card; no se mencionan GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: sí, en chips Apple M-series (M1 y superiores) con al menos 16 GB de memoria unificada recomendable.
- Opciones de despliegue: `mlx_lm` (carga y generación), `mlx_audio` para pipelines de audio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX y no GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound (original, nokeepai) | 15B totales / 2,5B activos (no verificado) | no disponible | Apache 2.0 | safetensors (BF16/FP16) | Hugging Face |
| MiniCPM5-15B-A2.5B-Unbound-FP16-MLX-4bit (esta ficha) | 15B totales / 2,5B activos (no verificado) | no disponible | Apache 2.0 | safetensors MLX 4-bit | Hugging Face |
| Otros modelos MoE de ~15B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; los 15B/2,5B proceden de la nomenclatura del repositorio y no deben tomarse como dato confirmado.
- La model card advierte de que los tensores no son exclusivamente FP16 (F16=642, F32=27, U32=279); herramientas que asuman FP16 puro pueden comportarse de forma inesperada.
- La cuantización 4-bit introduce pérdida de calidad frente al modelo original; no se han publicado evaluaciones que cuantifiquen esa degradación.
- El modelo está orientado exclusivamente a macOS Apple Silicon con MLX; no es directamente utilizable en Linux, Windows o GPU NVIDIA sin reconversión.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto, por lo que no pueden evaluarse estos aspectos.
- La licencia Apache 2.0 se hereda del repositorio original según la model card; conviene verificar el archivo `LICENSE` incluido antes de uso comercial.
- El repositorio incluye archivos no estándar (`.DS_Store`, un `.mhtml` de la página de Hugging Face) que no forman parte del modelo y pueden eliminarse.
- La model card incluye contenido promocional y enlaces de donación del autor de la cuantización; no afecta al uso técnico pero conviene separarlo de la documentación del modelo.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/MiniCPM5-15B-A2.5B-Unbound-FP16-MLX-4bit
- Repositorio original: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Organización AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn (Ilia Bolotnikov): https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
