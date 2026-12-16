# MIThridate/Olala-v1.0-mini-7A1B-SAMI-AsymQ

## Resumen

Olala-v1.0-mini-7A1B-SAMI-AsymQ es una cuantización GGUF de tipo UpwardAsymQ (8,349 bits por peso, 989 tensores, 6,58 GiB) del modelo base OVHaiLLM/Olala-v1.0-mini-7A1B-SFT, publicada por el usuario MIThridate. El modelo original es un híbrido Mamba-3 MIMO (29 capas) más atención Differential-TPA (7 capas) con arquitectura MoE de 256 expertos enrutados y normalización residual hiperesférica OlalaGeodesicNorm. Cuenta con 6.775.272.608 parámetros totales en los metadatos del Hub y, según la model card, aproximadamente 1.000 millones de parámetros activos por token.

La relevancia de esta variante radica en su orientación a ejecución íntegra en CPU (0 MiB de VRAM en GPU con `-ngl 0`), lo que permite reservar la GPU para modelos especializados más grandes. Según la model card, el checkpoint incorpora ajuste KL-Guarded DoRA + DPO (v2.1) y cuantización asimétrica ascendente, y reporta mejoras en un benchmark propio de 24 prompts multi-dominio: de 12/24 a 21/24 aciertos, eliminación de desbordamientos de razonamiento de 1024 tokens (de 10/24 a 0/24) y reducción del 73,1 % en la longitud media de generación (de 795,9 a 214,3 tokens).

Se trata de un build experimental de investigación desarrollado por Valentin Spiridon (TSV Consulting SRL, Timișoara, Rumanía), con licencia Apache 2.0 y soporte declarado para siete idiomas: rumano, inglés, francés, alemán, español, italiano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 MIMO (29 capas) + atención Differential-TPA (7 capas) con MoE de 256 expertos enrutados y OlalaGeodesicNorm |
| Parametros totales | 6.775.272.608 (6,77 B) |
| Parametros activos | Aproximadamente 1 B por token (según model card) |
| Longitud de contexto | 16.384 tokens en la configuración de ejemplo (4 slots × 4.096 tokens); contexto nativo máximo no disponible |
| Tipos de cuantizacion | UpwardAsymQ (SAMI v2.1-DPO), 8,349 BPW; KV cache Q8_0 en el ejemplo de despliegue |
| Idiomas soportados | Rumano, inglés, francés, alemán, español, italiano y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (6,58 GiB, 989 tensores) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina 29 capas Mamba-3 MIMO (recurrencia con estado) con 7 capas de atención Differential-TPA, sobre un bloque MoE con 256 expertos enrutados y una normalización residual hiperesférica denominada OlalaGeodesicNorm. Esta combinación busca reducir el coste de atención en contextos largos manteniendo capacidad de modelado mediante los expertos enrutados. La model card indica que el checkpoint deriva de OVHaiLLM/Olala-v1.0-mini-7A1B-SFT y que sobre él se aplicó un ajuste KL-Guarded DoRA junto con DPO en la versión v2.1, seguido de la cuantización asimétrica UpwardAsymQ.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RLHF/DPO más allá de la mención al ajuste KL-Guarded DoRA + DPO. La model card señala que la validación por puertas (Gate 0–4) confirma 0 tensores NaN/Inf y 0 violaciones de nivel de cuantización. Los scripts internos de modificación de pesos, los datasets de sondas contrastivas y los pipelines de entrenamiento son propietarios de TSV Consulting SRL; el repositorio compañero MIThriade/sami-olala publica la metodología académica, el informe técnico y los clientes de inferencia y telemetría.

## Capacidades

- Generación de texto conversacional y razonamiento estructurado en canales separados (`analysis`, `final`, `tools`), expuestos mediante el flag `--special` de llama-server.
- Soporte de tool calling / function calling mediante etiquetas XML `<toolcalls>` según la model card (con regresiones documentadas en prompts de finalización en pasado).
- Razonamiento multi-paso con presupuesto de razonamiento controlado; la versión v2.1 elimina los desbordamientos de 1024 tokens observados en la versión anterior.
- Capacidades multilingües declaradas en rumano, inglés, francés, alemán, español, italiano y chino.
- Ejecución íntegra en CPU con llama.cpp (`-ngl 0`), sin asignación de VRAM en GPU.
- No se declaran capacidades de visión, audio ni modalidades distintas del texto.

## Casos de uso

- Evaluación local en CPU sin GPU: el modelo se ejecuta con `-ngl 0` y aproximadamente 7,4 GB de RAM de sistema (incluyendo caché KV/SSM de 16K), lo que permite probar modelos MoE híbridos en equipos sin GPU dedicada o reservando la GPU para otros modelos.
- Asistente conversacional multilingüe en rumano e inglés: la model card orienta el uso a respuestas concisas y rigurosas en estos idiomas, con soporte adicional para francés, alemán, español, italiano y chino.
- Investigación sobre normalización hiperesférica y dinámica MoE híbrida: el checkpoint sirve como objeto de estudio reproducible para analizar OlalaGeodesicNorm, deriva recurrente de Mamba-3 y comportamiento de los 256 expertos enrutados.
- Benchmarking de cuantización asimétrica: al publicarse con 8,349 BPW y validación Gate 0–4, es adecuado para comparar UpwardAsymQ frente a cuantizaciones estándar en precisión y latencia.
- Integración en pipelines con tool calling: el modo de canales `tools` y las etiquetas XML `<toolcalls>` permiten construir agentes ligeros que invocan funciones desde un servidor llama-server local.
- Servicio multiusuario ligero en CPU: con `-np 4` y 16.384 tokens de contexto total (4.096 por slot), puede atender hasta cuatro conversaciones concurrentes a 15,0–19,8 tok/s por slot según la model card.

## Benchmarks y rendimiento

La model card reporta resultados de un benchmark propio de 24 prompts multi-dominio (no se especifican los nombres de los benchmarks estándar):

| Metrica | Version anterior | SAMI v2.1-AsymQ |
|---|---|---|
| Aciertos multi-dominio (24 prompts) | 12/24 | 21/24 (+75 %) |
| Desbordamientos de razonamiento (1024 tokens) | 10/24 | 0/24 |
| Longitud media de generación | 795,9 tokens | 214,3 tokens (-73,1 %) |
| Velocidad de generación (CPU, por slot) | no disponible | 15,0–19,8 tok/s |
| Evaluación de prompt (CPU) | no disponible | 129–135 tok/s |
| Tensores NaN/Inf | no disponible | 0 |
| Violaciones de nivel de cuantización | no disponible | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 MiB en GPU con `-ngl 0`; aproximadamente 7,4 GB de RAM de sistema incluyendo caché KV/SSM de 16K según la model card.
- GPU recomendadas: ninguna requerida; el diseño está orientado a ejecución 100 % en CPU. No se documentan configuraciones GPU.
- Cabe en GPU de consumo: no aplica en la configuración recomendada; no se proporcionan datos de ejecución con offload parcial.
- Opciones de despliegue: llama.cpp con soporte para la arquitectura `olala` (por ejemplo, el fork OVHai-LLM/llama.cpp) mediante `llama-server`; el ejemplo usa `-t 10`, `-fa 1`, `-ctk q8_0`, `-ctv q8_0`, `-c 16384`, `-np 4` y `--special`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 15,0–19,8 tok/s por slot en generación y 129–135 tok/s en evaluación de prompt, medidos en CPU según la model card; no se especifica el hardware exacto de la medición.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card no incluye comparativas frente a otros modelos de tamaño o arquitectura similares, y no se han encontrado en la búsqueda web referencias técnicas a alternativas híbridas Mamba/MoE comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olala-v1.0-mini-7A1B-SAMI-AsymQ | 6,77 B totales / ~1 B activos | 16.384 en configuración de ejemplo | 21/24 en benchmark propio de 24 prompts | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Build experimental de investigación: la model card indica explícitamente que no es un checkpoint certificado para producción empresarial y que su uso previsto es investigación, benchmarking local en CPU/híbrido y evaluación técnica independiente.
- Regresiones documentadas: 3/24 fallos en el benchmark propio, incluyendo ocasionalmente confirmaciones en lenguaje natural en lugar de XML `<toolcalls>` en prompts de finalización en pasado.
- Deriva recurrente de Mamba-3 y cambios de idioma en contextos largos: la model card solicita reportar estos casos en la pestaña de Discussions.
- Requiere un build específico de llama.cpp con soporte para la arquitectura `olala`; las distribuciones estándar de llama.cpp pueden no cargar el modelo.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; al ser un modelo de ~1 B de parámetros activos, la capacidad de razonamiento factual es limitada.
- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card restringe el uso previsto a fines de investigación y evaluación técnica.
- Los scripts de modificación de pesos, datasets de sondas y pipelines de entrenamiento son propietarios de TSV Consulting SRL, lo que limita la reproducibilidad completa del ajuste.
- El modelo base es OVHaiLLM/Olala-v1.0-mini-7A1B-SFT, cuyos datos de entrenamiento y composición del dataset no están disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIThridate/Olala-v1.0-mini-7A1B-SAMI-AsymQ
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B-SFT
- Repositorio del método y clientes de inferencia: https://github.com/MIThriade/sami-olala
- Fork de llama.cpp con soporte `olala`: https://github.com/OVHai-LLM/llama.cpp
- Sitio del desarrollador: https://tsvconsulting.online/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
