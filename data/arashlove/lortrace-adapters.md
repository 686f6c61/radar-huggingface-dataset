# arashlove/lortrace-adapters

## Resumen

LORTrace LoRA adapters es una colección de quince adaptadores LoRA publicados por el usuario arashlove (proyecto LORTrace) que se acoplan a distintos modelos base de lenguaje de entre 135 millones y 8.000 millones de parámetros. El objetivo no es la generación de texto generalista, sino la detección de anomalías en series temporales del mercado eléctrico australiano (AEMO NSW1), mediante predicción de siguiente token sobre ventanas serializadas del mercado.

Cada adaptador se ha entrenado de forma no supervisada sobre 20.000 ventanas de datos históricos de AEMO NSW1 (2015-2021) con una configuración LoRA homogénea (r=16, α=16, 300 pasos, longitud máxima 4096 tokens) y base cuantizada en 4 bits. El repositorio ocupa 1,6 GB y se distribuye bajo la librería PEFT, con licencia mixta heredada de cada modelo base (Apache-2.0, Gemma Terms of Use, Llama 3.1 Community License y NVIDIA Open Model License).

La relevancia de esta publicación radica en que permite reproducir exactamente las puntuaciones de anomalía de referencia del proyecto LORTrace sobre quince backbones distintos, lo que facilita la comparación sistemática de arquitecturas y tamaños en una tarea industrial concreta: la monitorización de reservas y eventos de falta de reserva (LOR) en el mercado eléctrico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelos transformer de distintos backbones (SmolLM2, Gemma, Qwen2.5, Mistral, Cosmos-Reason1, Llama 3.1) |
| Parametros totales | Adaptadores LoRA con r=16, α=16 sobre quince backbones de 135M a 8B; el tamaño total del repo es 1,6 GB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | Base cuantizada en 4 bits (bnb-4bit) durante el entrenamiento; los adaptadores son PEFT en safetensors |
| Idiomas soportados | No disponible (los backbones tienen capacidades multilingües, pero la tarea es numérica/serializada) |
| Licencia | Mixta según backbone: Apache-2.0, Gemma Terms of Use, Llama 3.1 Community License, NVIDIA Open Model License |
| Formato de pesos | PEFT (safetensors) con tokenizer incluido |

## Arquitectura y entrenamiento

Los adaptadores se entrenaron con LoRA (r=16, α=16, dropout 0) aplicado a las proyecciones `q, k, v, o, gate, up, down_proj` de cada backbone, manteniendo la base congelada en cuantización de 4 bits. El entrenamiento usó predicción de siguiente token no supervisada sobre ventanas serializadas del mercado AEMO NSW1 (2015-2021), sin filtrado basado en eventos LOR, con 20.000 ventanas (semilla 3407), 300 pasos, tasa de aprendizaje 2e-4 con schedule lineal, 5 pasos de warm-up, weight decay 1e-3, AdamW de 8 bits y batch efectivo de 8.

Los adaptadores para los backbones de mayor tamaño (`gemma-3-1b-base`, `SmolLM2-1.7B`, `gemma-2-2b`, `gemma-2-2b-base`, `Qwen2.5-7B`, `Qwen2.5-VL-7B-Instruct` y `Llama-3.1-8B`) se entrenaron en una NVIDIA L40S con un entorno bloqueado mediante `uv.lock`. Para `mistral-7b-v0.3` no se conservó `training_metrics.json`. La innovación principal no reside en la arquitectura, sino en el enfoque de reutilizar modelos de lenguaje como detectores de anomalías en series temporales serializadas y en ofrecer quince backbones comparables bajo una misma configuración de entrenamiento.

## Capacidades

- Detección de anomalías no supervisada en series temporales del mercado eléctrico AEMO NSW1 mediante perplejidad/puntuación de predicción de siguiente token.
- Predicción de siguiente token sobre ventanas serializadas de hasta 4096 tokens.
- Reutilización de las capacidades de razonamiento y modelado de secuencias de cada backbone (los adaptadores no eliminan las capacidades del modelo base).
- Compatibilidad con PEFT para carga dinámica del adaptador sobre la base cuantizada en 4 bits.
- Reproducción de puntuaciones de anomalía de referencia sobre quince backbones distintos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento específicas de los adaptadores; dependen del backbone subyacente.

## Casos de uso

- Monitorización de eventos de falta de reserva (LOR) en el mercado eléctrico australiano: los adaptadores se aplican sobre ventanas serializadas de NSW1 para puntuar anomalías y señalar episodios de estrés de reserva, replicando las puntuaciones de referencia del proyecto LORTrace.
- Investigación comparativa de backbones para detección de anomalías: al compartir configuración de entrenamiento y datos, permiten comparar de forma controlada cómo distintos tamaños y familias (SmolLM2, Gemma, Qwen, Mistral, Llama) modelan series temporales.
- Prototipado rápido en entornos con recursos limitados: los adaptadores sobre SmolLM2-135M, gemma-3-270m o Qwen2.5-0.5B caben en GPU de consumo con cuantización de 4 bits y permiten validar pipelines antes de escalar a backbones de 7-8B.
- Reproducción de resultados científicos: el repositorio incluye scripts (`reproduce.py --mode rescore`) y `training_metrics.json` para regenerar las puntuaciones de anomalía publicadas.
- Integración en pipelines de monitorización industrial: los adaptadores PEFT pueden cargarse sobre la base descargada automáticamente desde el Hub y ejecutarse en lotes sobre ventanas de 4096 tokens para puntuar series históricas.
- Evaluación de transferencia entre dominios: el mismo esquema LoRA puede reentrenarse sobre otros mercados o series temporales serializadas, usando esta colección como línea base de comparación.
- Detección de anomalías en datos tabulares serializados: el enfoque de serializar registros como texto es aplicable a otros dominios con series numéricas y eventos raros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del backbone. Con base en 4 bits, los modelos de 135M-0.5B requieren menos de 1 GB; los de 1-2B, entre 1 y 2 GB; los de 7-8B, entre 5 y 7 GB aproximadamente (sin contar overhead de activaciones).
- GPU recomendadas: NVIDIA L40S (usada en el entrenamiento de los adaptadores grandes); A100/H100 para lotes grandes; RTX 4090 y RTX 3090 suficientes para los backbones de 7-8B en 4 bits.
- GPU de consumo: los adaptadores sobre SmolLM2-135M, gemma-3-270m, SmolLM2-360M y Qwen2.5-0.5B caben en cualquier GPU con 4-6 GB de VRAM (RTX 3060, RTX 4060, incluso CPU con llama.cpp).
- Opciones de despliegue: PEFT (carga nativa), transformers con bitsandbytes para la base en 4 bits; los backbones pequeños pueden convertirse a GGUF y ejecutarse con llama.cpp u Ollama.
- Latencia y throughput: no disponibles; dependen del backbone, la cuantización y el hardware.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LORTrace LoRA adapters | LoRA sobre 15 backbones para detección de anomalías en AEMO NSW1 | 135M-8B (según backbone) | 4096 | Mixta según backbone | Hugging Face (arashlove/lortrace-adapters) |
| Chronos (Amazon) | Modelo de series temporales preentrenado | 20M-710M | Variable | Apache-2.0 | Hugging Face |
| TimesFM (Google) | Modelo fundacional de series temporales | 200M | Variable | Apache-2.0 | Hugging Face |
| Moirai (Salesforce) | Modelo fundacional de series temporales | 14M-311M | Variable | Apache-2.0 | Hugging Face |

La diferencia clave es que LORTrace no entrena un modelo de series temporales desde cero, sino que adapta modelos de lenguaje mediante LoRA sobre datos serializados, lo que permite aprovechar el modelado de secuencias de backbones ya existentes y comparar familias arquitectónicas bajo una misma configuración.

## Limitaciones y advertencias

- Licencia mixta: cada adaptador hereda la licencia de su backbone. Los derivados de Gemma están sujetos a Gemma Terms of Use con restricciones de uso; el de Llama 3.1, a la Llama 3.1 Community License y su Acceptable Use Policy; el de Cosmos-Reason1, a la NVIDIA Open Model License. Verificar antes de uso comercial.
- Dominio muy específico: los adaptadores están entrenados solo sobre AEMO NSW1 (2015-2021) y no se ha validado su transferencia a otros mercados o periodos.
- Riesgo de alucinación y falsos positivos: al basarse en perplejidad de predicción de siguiente token, las puntuaciones de anomalía pueden verse afectadas por cambios de distribución no relacionados con eventos LOR.
- Contexto limitado a 4096 tokens: ventanas más largas requieren truncado o segmentación.
- Idiomas no documentados: la tarea es numérica/serializada, pero no se especifica el comportamiento multilingüe de los adaptadores.
- `mistral-7b-v0.3` carece de `training_metrics.json`, lo que limita la reproducibilidad completa de ese adaptador.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy reducido, sin validación externa conocida.
- La base se descarga automáticamente desde el Hub al cargar el adaptador, lo que requiere conectividad y aceptar las licencias de cada backbone.

## Enlaces

- Hugging Face: https://huggingface.co/arashlove/lortrace-adapters
- Repositorio del proyecto LORTrace: https://github.com/arashlove/LORTrace
- Dataset AEMO NEM LOR: https://huggingface.co/datasets/arashlove/aemo-nem-lor
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Llama 3.1 Community License: https://www.llama.com/llama3_1/license/
