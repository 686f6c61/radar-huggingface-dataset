# brscnasln/Bilge-9B-base-MLX

## Resumen

Bilge-9B-base-MLX es una conversión comunitaria, cuantizada en formato MLX, del modelo base Bilge-9B-base desarrollado por TÜBİTAK BİLGEM, el centro de investigación en tecnologías de la información de Turquía. El repositorio original lo mantiene el usuario de Hugging Face `brscnasln` y no se trata de una publicación oficial de TÜBİTAK BİLGEM, aunque conserva la licencia del modelo original (`bilge-community-1.0`). El objetivo del modelo base es ofrecer un modelo de lenguaje en texto continuo (base, sin plantilla de chat) optimizado para turco e inglés, una combinación poco frecuente en el ecosistema open source.

Esta variante MLX está pensada específicamente para hardware Apple Silicon y aporta un valor añadido notable: una cuantización AWQ de 4 bits calibrada con corpus turco (con un 82,6 % de prosa turca diversa y un 17,3 % de prosa técnica y código en inglés), lo que reduce el error de cuantización frente a métodos estándar en 34 de las 36 capas del transformer. El tokenizer nativo `bilge` se conserva con paridad total de IDs de token, preservando correctamente los límites de apóstrofes y sufijos turcos (por ejemplo, `Ankara'da` o `İstanbul'dan`). El modelo base se apoya en la arquitectura Qwen3, según indican las etiquetas del repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen3, según etiquetas del repo) |
| Parametros totales | 9B (aproximado, según el nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no hay indicios de arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits AWQ calibrada en turco (`main`, bits=4, group_size=64, affine, 5,09 GB) y 8 bits affine (`8bit-g64`, bits=8, group_size=64, 8,50 bpw, 9,61 GB) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement, tipo "other") |
| Formato de pesos | safetensors (sharded), formato MLX |

## Arquitectura y entrenamiento

El modelo base, Bilge-9B-base, es un transformer de texto continuo basado en la arquitectura Qwen3, con 36 capas según los detalles técnicos de la conversión. Al tratarse de un modelo base, no incluye plantilla de chat ni ajuste conversacional: su uso previsto es la completación de texto en bruto, ya sea mediante `--ignore-chat-template` en `mlx_lm.generate` o mediante endpoints de completación directa. No hay información publicada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas como RLHF o DPO.

La innovación principal de este repositorio no está en el modelo sino en la cuantización: se empleó AWQ de `mlx-lm` con búsqueda de escala y recorte de pesos (`n_grid=20`) y un guardián de reducción de pérdida, calibrando sobre 64 fragmentos de 512 tokens (32.768 tokens en total, ~82,6 % prosa turca diversa y ~17,3 % prosa técnica y código en inglés). Como resultado, 34 de las 36 capas redujeron el MSE de cuantización entre un 12,6 % y un 76,3 % frente a RTN; las capas 0 y 1 se mantuvieron en RTN automáticamente por el guardián de pérdida. La variante de 8 bits usa cuantización affine estándar con group_size=64 a 8,50 bits por peso, como referencia casi sin pérdida.

## Capacidades

- Generación de texto en modo base (completación de texto sin plantilla de chat).
- Soporte nativo de turco con tokenización fiel de apóstrofes y sufijos turcos (`Ankara'da`, `2026'da`, `TÜBİTAK BİLGEM'in`), con paridad del 100 % de IDs de token respecto al tokenizer original.
- Soporte de inglés, especialmente prosa técnica y código (parte del corpus de calibración).
- Despliegue como servidor local compatible con la API de OpenAI mediante `mlx_lm.server`.
- No hay información sobre tool calling, capacidades de agente, visión, audio ni modo de razonamiento; al ser un modelo base sin plantilla de chat, no es la elección natural para esos escenarios sin ajuste adicional.

## Casos de uso

- Completación de texto en turco en dispositivos Apple Silicon: gracias a la cuantización AWQ calibrada en turco, el modelo mantiene calidad de tokenización y generación en tareas de escritura asistida sobre Macs con 8–16 GB de memoria unificada.
- Investigación sobre cuantización multilingüe: el repositorio documenta con detalle el proceso de calibración AWQ (corpus, parámetros, MSE por capa), lo que lo hace útil como referencia reproducible para estudiar cuantización sensible al idioma.
- Servidor de completación local compatible con OpenAI: con `mlx_lm.server` se puede montar un endpoint en `127.0.0.1:8080` para integrar el modelo en aplicaciones locales sin depender de la nube.
- Procesamiento de texto técnico y código en inglés: la variante de 8 bits (`8bit-g64`) actúa como referencia casi sin pérdida para evaluar la calidad de la versión de 4 bits o para tareas donde la precisión importa más que el consumo de memoria.
- Análisis lingüístico del turco: la preservación del tokenizer nativo con límites de sufijos correctos lo hace adecuado para experimentos de tokenización y generación morfológica en turco.
- Base para fine-tuning posterior en MLX: al ser un modelo base cuantizado y ligero, puede servir como punto de partida para ajustes posteriores (LoRA) en turco sobre hardware Apple, aunque la cuantización puede limitar la calidad del ajuste frente a pesos en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco hay datos de rendimiento (tokens/segundo, latencia) para la conversión MLX en la model card.

## Requisitos de hardware

- Destinatario principal: Apple Silicon (Mac con chips M1/M2/M3/M4), dado que el formato MLX aprovecha la memoria unificada.
- Variante `main` (4 bits AWQ, 5,09 GB de pesos): indicada para máquinas Apple Silicon con 8–16 GB de memoria unificada, según la propia model card.
- Variante `8bit-g64` (9,61 GB de pesos): indicada para máquinas con 16 GB o más de memoria unificada.
- No hay estimaciones publicadas de VRAM/GPU para despliegue en CUDA ni de latencia o throughput; no disponible.
- Despliegue: mediante `mlx-lm` (`pip install -U mlx-lm`), con `mlx_lm.generate` para generación por CLI y `mlx_lm.server` para un servidor local compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Idiomas | Licencia |
|---|---|---|---|---|---|
| Bilge-9B-base-MLX (este) | ~9B (no verificado) | 4 bits AWQ calibrada en turco / 8 bits affine | MLX, safetensors | tr, en | bilge-community-1.0 |
| Qwen3-8B (referencia de arquitectura) | 8B | múltiples (oficiales y comunitarias) | safetensors, GGUF | multilingüe (incl. turco) | Apache 2.0 |
| Bilge-9B-base (modelo original) | ~9B | pesos originales (no cuantizado) | safetensors | tr, en | bilge-community-1.0 |

Notas: la comparativa con Qwen3-8B es indicativa, ya que Bilge-9B se basa en esa arquitectura según las etiquetas del repo, pero no hay benchmarks que permitan comparar rendimiento. Datos de contexto y rendimiento de ambos: no disponible.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no está alineado instruccionalmente, por lo que no es adecuado como asistente conversacional sin fine-tuning; hay que usar `--ignore-chat-template` o endpoints de completación en bruto.
- Riesgo de alucinación inherente a los modelos de lenguaje base, agravado por la ausencia de alineación; no hay datos publicados sobre sesgos del modelo original.
- La conversión es comunitaria y no oficial: no está avalada por TÜBİTAK BİLGEM, por lo que la responsabilidad sobre la calidad de la cuantización recae en el autor del repo (aunque documenta checksums y metodología).
- La licencia `bilge-community-1.0` es una licencia personalizada ("other"): hay que revisar el archivo LICENSE, NOTICE y TRADEMARK.md del repositorio (y https://bilge.gov.tr/license) antes de cualquier uso comercial, ya que pueden existir restricciones específicas.
- La longitud de contexto no está documentada en este repositorio; hay que consultar la config.json o la model card del modelo base.
- La cuantización de 4 bits, aunque calibrada en turco, implica inevitablemente cierta degradación frente a los pesos originales; para máxima fidelidad se recomienda la variante `8bit-g64`.
- No hay benchmarks ni datos de rendimiento publicados, por lo que la calidad del modelo debe validarse empíricamente para cada caso de uso.

## Enlaces

- Repositorio MLX cuantizado: https://huggingface.co/brscnasln/Bilge-9B-base-MLX
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia TÜBİTAK Bilge: https://bilge.gov.tr/license
