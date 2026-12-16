# brscnasln/Bilge-9B-base-MLX

## Resumen

Bilge-9B-base-MLX es una cuantización comunitaria en formato MLX del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El repositorio, publicado por el usuario brscnasln, ofrece dos variantes cuantizadas orientadas a Apple Silicon y a la librería mlx-lm: una versión de 4 bits con AWQ calibrado en turco (rama `main`, 5,09 GB) y una versión de 8 bits con cuantización afín estándar (rama `8bit-g64`, 9,61 GB).

El modelo subyacente emplea la arquitectura Qwen3, con aproximadamente 9.000 millones de parámetros según su denominación, y está orientado a la generación de texto en turco e inglés. Se trata de un modelo base sin plantilla de chat, pensado para tareas de continuación de texto y ajuste fino posterior. Su relevancia radica en que facilita la ejecución local de un modelo turco de 9B en equipos Apple Silicon con 8-16 GB de memoria unificada, algo poco habitual en modelos de este tamaño para ese idioma.

La cuantización 4-bit emplea AWQ con un conjunto de calibración de 32.768 tokens mayoritariamente en turco (82,6 %) e inglés técnico (17,3 %), lo que según el autor reduce el error cuadrático medio entre un 12,6 % y un 76,3 % respecto a la cuantización RTN en 34 de las 36 capas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer) |
| Parametros totales | ~9B (según denominación; no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit AWQ (group_size=64, affine) y 8-bit affine (group_size=64, 8,50 bpw) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3, un transformer denso de aproximadamente 9.000 millones de parámetros. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esos datos corresponden a la ficha del modelo base BILGEM-AI/Bilge-9B-base, no incluida en la información disponible.

La innovación técnica de este repositorio reside en el proceso de cuantización. La rama `main` aplica AWQ (Activation-aware Weight Quantization) con `n_grid=20`, búsqueda de escalas y recorte, y protección de pérdida, usando un corpus de calibración de 64 × 512 tokens (32.768 tokens) con un 82,6 % de texto turco variado y un 17,3 % de texto técnico y código en inglés. Las capas 0 y 1 se mantienen en RTN por protección automática de pérdida. Además, se preserva el tokenizador `bilge` original con coincidencia del 100 % en los límites de sufijos turcos con apóstrofo (por ejemplo, `Ankara'da`, `İstanbul'dan`, `TÜBİTAK BİLGEM'in`).

## Capacidades

- Generación de texto y continuación de texto en turco e inglés (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento general heredados del modelo base Qwen3 de 9B.
- Generación de código y texto técnico, con calibración específica para código en inglés.
- Tokenización precisa del turco con sufijos y apóstrofos, gracias al tokenizador `bilge` nativo.
- Ejecución local en Apple Silicon mediante mlx-lm, incluyendo servidor compatible con la API de OpenAI (`mlx_lm.server`).
- No dispone de modo de razonamiento explícito, tool calling, capacidades de visión, audio ni agentes multi-paso documentadas en la información disponible.

## Casos de uso

- Continuación de texto en turco en aplicaciones locales: el modelo puede completar frases y párrafos en turco con tokenización correcta de sufijos, adecuado para asistentes de escritura o generación de contenido en Mac con 8-16 GB de memoria unificada.
- Prototipado de ajuste fino (fine-tuning) en turco: al ser un modelo base sin plantilla de chat, sirve como punto de partida para SFT o LoRA en tareas específicas del idioma turco antes de desplegar en producción.
- Servidor local compatible con OpenAI: mediante `mlx_lm.server` se puede exponer el modelo en `127.0.0.1:8080` y consumirlo desde aplicaciones existentes que usen el formato `/v1/completions`, útil para pruebas de integración sin coste de API.
- Generación de texto técnico y código en inglés: la calibración incluye un 17,3 % de texto técnico y código, por lo que la cuantización 4-bit mantiene calidad razonable en tareas de completado de código en inglés.
- Investigación en cuantización: el repositorio documenta el proceso AWQ con calibración específica por idioma y ofrece sumas SHA-256 de cada archivo, lo que lo convierte en un caso de estudio reproducible para investigar cuantización de modelos multilingües.
- Evaluación comparativa de cuantizaciones: al ofrecer ramas 4-bit y 8-bit del mismo modelo, permite medir el impacto de la cuantización en calidad y memoria en un entorno Apple Silicon concreto.
- Procesamiento de documentos turcos en local: para resúmenes o extracción de información de textos en turco sin enviar datos a servicios externos, aprovechando la ventana de contexto del modelo base (no documentada en esta ficha).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del proceso de cuantización: reducción del MSE entre un 12,6 % y un 76,3 % en 34 de 36 capas respecto a RTN para la variante 4-bit AWQ.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4-bit-g64 requiere al menos 8 GB de memoria unificada (16 GB recomendados para contexto largo); 8-bit-g64 requiere al menos 16 GB.
- GPU recomendadas: Apple Silicon M1/M2/M3/M4 o superior con macOS 13.5+ (14+ recomendado). También es posible ejecutar en Linux x86_64 con CUDA mediante `mlx[cuda13]` / `mlx[cuda]`.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 8 GB o más de memoria unificada (variante 4-bit); la variante 8-bit necesita 16 GB.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, API Python `load`/`generate`), `mlx_lm.server` (API compatible con OpenAI), y descarga con `hf download` para uso local.
- Requisitos de software: Python 3.10-3.13, `mlx >= 0.30`, `mlx-lm >= 0.30`, `transformers >= 5.0` (verificado con mlx 0.32.5, mlx-lm 0.32.2 y transformers 5.27.1).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Bilge-9B-base-MLX (4-bit AWQ) | ~9B | no disponible | tr, en | bilge-community-1.0 | MLX (Apple Silicon) |
| Bilge-9B-base (original) | ~9B | no disponible | tr, en | bilge-community-1.0 | safetensors (HF) |
| Qwen3-8B (referencia de arquitectura) | ~8B | no disponible en esta ficha | multilingüe | Apache 2.0 (según conocimiento general; no verificado aquí) | safetensors, GGUF |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no incluye datos de rendimiento de alternativas. El modelo original BILGEM-AI/Bilge-9B-base es la referencia directa; esta cuantización MLX añade soporte para Apple Silicon y reduce el tamaño a 5,09 GB (4-bit) o 9,61 GB (8-bit).

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no está diseñado para conversación directa; requiere `--ignore-chat-template` en mlx-lm y no responde como asistente.
- Es una cuantización comunitaria no oficial: no está aprobada ni respaldada por TÜBİTAK BİLGEM, según indica la propia model card.
- La licencia bilge-community-1.0 ("other") puede imponer restricciones de uso comercial; es necesario revisar el archivo LICENSE antes de usar en producción.
- El alcance de idiomas se limita a turco e inglés; el rendimiento en otros idiomas no está documentado.
- La cuantización 4-bit introduce pérdida de precisión, mitigada parcialmente por AWQ pero no eliminada; las capas 0 y 1 permanecen en RTN.
- No hay benchmarks publicados que permitan verificar la calidad real frente al modelo original o frente a alternativas.
- La longitud de contexto no está documentada en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en esta ficha.
- El repositorio tiene muy pocas descargas (83) y ningún "like", lo que sugiere poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brscnasln/Bilge-9B-base-MLX
- Rama 8-bit: https://huggingface.co/brscnasln/Bilge-9B-base-MLX/tree/8bit-g64
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Model card en inglés: https://huggingface.co/brscnasln/Bilge-9B-base-MLX/blob/main/README_EN.md
