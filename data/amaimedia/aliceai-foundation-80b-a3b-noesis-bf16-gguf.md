# AMAImedia/AliceAI-Foundation-80B-A3B-NOESIS-BF16-GGUF

## Resumen

AliceAI-Foundation-80B-A3B-NOESIS-BF16-GGUF es una cuantización en formato GGUF (BF16) del modelo base yandex/AliceAI-Foundation-80B-A3B-Base, publicada por AMAImedia dentro de su plataforma NOESIS. El modelo original es un transformer autorregresivo con arquitectura híbrida (capas KDA de atención lineal combinadas con capas de atención con compuerta) y capas MoE, con 80.000 millones de parámetros totales de los que se activan 3.000 millones por token. Soporta un contexto de 262.144 tokens y fue entrenado desde cero por Yandex, con especial énfasis en conocimiento factual en ruso.

La relevancia de esta ficha radica en que se trata de una cuantización comunitaria de un modelo base de gran tamaño con activación dispersa, lo que permite desplegarlo en hardware más modesto que un denso de 80B. El repo ocupa 239,9 GB y acumula 6.115 descargas. La licencia es Apache 2.0 y los idiomas declarados son ruso e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo híbrido con MoE: 12 × (3 × (KDA → MoE) → 1 × (Gated Attention → MoE)) |
| Parametros totales | 79.635.961.472 (≈80B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16 (GGUF); el autor indica que publica cuantizaciones GGUF o MoE |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 239,9 GB); librería transformers |

Datos arquitectónicos adicionales de la model card: dimensión oculta 2048, vocabulario 129.024, 48 capas, 512 expertos con Top-K 10 + 1 experto compartido, dimensión intermedia de experto 512, y 1 capa MTP (multi-token prediction).

## Arquitectura y entrenamiento

El modelo combina dos tipos de bloques de atención en una proporción 3:1. Las capas KDA (atención lineal con kernel de convolución de tamaño 4, 32 cabezas query y 32 cabezas KV de dimensión 128) se alternan con capas de Gated Attention (16 cabezas query, 2 cabezas KV, dimensión de cabeza 256). Cada bloque va seguido de una capa MoE con 512 expertos, seleccionando Top-K 10 más un experto compartido. Incluye una capa MTP para decodificación especulativa.

Según la model card, el entrenamiento se realizó completamente desde cero, con un corpus reconstruido, arquitectura e hiperparámetros elegidos específicamente, y datos preparados para razonamiento complejo e interacción con herramientas. Las decisiones clave se validaron en una serie de entrenamientos independientes desde cero de 2 billones de tokens cada uno. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO; el modelo se publica en etapa de preentrenamiento (base), por lo que no se declara ajuste por preferencias.

## Capacidades

- Generación de texto autorregresiva en ruso e inglés.
- Razonamiento matemático y de código, con resultados declarados a nivel de modelos open source más grandes.
- Conocimiento factual en ruso, respaldado por los benchmarks WikiWebFacts y HardMultiQA publicados junto a los pesos.
- Interacción con herramientas (tool calling), según los datos de entrenamiento mencionados en la model card.
- Contexto largo de hasta 262.144 tokens, útil para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa mediante la capa MTP incluida.
- Es un modelo base: no se declara modo de razonamiento explícito ni capacidades de visión o audio.

## Casos de uso

- Procesamiento de documentos largos en ruso: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes o expedientes completos y responder preguntas sobre ellos sin fragmentación.
- Generación de código asistida: su rendimiento declarado en programación y el soporte de interacción con herramientas lo hacen adecuado para integrarse en asistentes de desarrollo que invocan funciones externas.
- Automatización de doblaje y localización: la model card lo enmarca en la plataforma NOESIS de doblaje multilingüe; el modelo puede generar guiones y adaptaciones textuales en ruso e inglés.
- Atención al cliente en ruso: conversaciones multi-turno con contexto largo y conocimiento factual local, desplegado en infraestructura propia con vLLM.
- Búsqueda y respuesta sobre bases de conocimiento rusas: combinado con recuperación (RAG), aprovechando su fuerza en conocimiento factual en ruso y los benchmarks WikiWebFacts/HardMultiQA.
- Investigación en arquitecturas híbridas: al ser un modelo base con KDA y Gated Attention, sirve para experimentos de eficiencia de atención y decodificación especulativa con MTP.
- Evaluación comparativa de cuantizaciones: esta variante GGUF BF16 permite medir el impacto de la cuantización frente a los pesos originales en tareas de razonamiento.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa (infraestructura interna, vLLM, temperatura 0) frente a Qwen3.5-35B-A3B-Base, GLM-4.5-Air-Base (106B-A12B), Nemotron-3-Super-120B-A12B-Base y DeepSeek-V4-Flash-Base (284B-A13B). Sin embargo, en la información proporcionada la tabla aparece truncada tras la cabecera de la categoría "Факты" (hechos), por lo que no se dispone de las cifras numéricas.

| Benchmark | AliceAI-80B-A3B | Qwen3.5-35B-A3B | GLM-4.5-Air | Nemotron-3-Super | DeepSeek-V4-Flash |
|---|---|---|---|---|---|
| Cifras detalladas | no disponible (tabla truncada en la fuente) | no disponible | no disponible | no disponible | no disponible |

La model card afirma que el modelo muestra resultados a nivel de modelos open source más grandes en matemáticas, programación y razonamiento, y que es especialmente fuerte en conocimiento factual en ruso, pero no se han podido extraer los valores concretos de la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 79,6B parámetros en BF16, los pesos ocupan aproximadamente 159 GB, por lo que se requiere hardware de clase servidor (varias GPU o GPU de 80 GB en configuración multi-GPU). Con cuantizaciones de menor precisión (p. ej. 4 bits) el peso bajaría a unos 40 GB, aunque esta ficha no documenta esas variantes concretas.
- GPU recomendadas: H200 o Blackwell según el propio autor para trabajo de gran tamaño; A100/H100 de 80 GB en configuración multi-GPU para BF16.
- GPU de consumo: no cabe en una RTX 3060 de 6 GB ni en tarjetas de consumo habituales en BF16; el autor indica que su equipo local (RTX 3060 Laptop 6 GB, 64 GB DDR5) solo sirve para trabajo de clase 0,6–35B en RAM.
- Opciones de despliegue: vLLM (usado en los benchmarks del autor), llama.cpp/Ollama para GGUF, TGI; el repo declara endpoints_compatible y librería transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AliceAI-Foundation-80B-A3B (esta ficha) | 80B / 3B | 262.144 | Apache 2.0 | Hugging Face (Yandex + cuantización AMAImedia) |
| Qwen3.5-35B-A3B-Base | 35B / 3B | no disponible | no disponible | Hugging Face |
| GLM-4.5-Air-Base | 106B / 12B | no disponible | no disponible | Hugging Face |
| Nemotron-3-Super-120B-A12B-Base | 120B / 12B | no disponible | no disponible | Hugging Face |
| DeepSeek-V4-Flash-Base | 284B / 13B | no disponible | no disponible | Hugging Face |

La comparativa de rendimiento entre estos modelos aparece en la model card original, pero las cifras no están disponibles en la información extraída. La principal ventaja diferencial de AliceAI es su contexto de 262.144 tokens y su enfoque en ruso; su desventaja frente a alternativas es un ecosistema de cuantizaciones y documentación más limitado.

## Limitaciones y advertencias

- Es un modelo base (preentrenamiento): no está ajustado para instrucciones ni alineado con preferencias, por lo que su uso directo en producción requiere ajuste posterior.
- Idiomas limitados a ruso e inglés; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación propio de un modelo base sin RLHF; el conocimiento factual puede ser incorrecto fuera del dominio ruso.
- La cuantización GGUF BF16 la realiza un tercero (AMAImedia) y no el autor original; puede haber diferencias respecto a los pesos de Yandex.
- El repo ocupa 239,9 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables.
- La model card de la cuantización incluye llamadas a donaciones y afirmaciones sobre infraestructura del cuantizador; no son especificaciones técnicas verificables.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base original.
- No se documentan sesgos específicos en la información disponible.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/AMAImedia/AliceAI-Foundation-80B-A3B-NOESIS-BF16-GGUF
- Modelo base original: https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base
- Dataset WikiWebFacts: https://huggingface.co/datasets/yandex/WikiWebFacts
- Dataset HardMultiQA: https://huggingface.co/datasets/yandex/HardMultiQA
- Artículo en Habr: https://habr.com/ru/companies/yandex/articles/1083300/
- Web de AMAImedia: https://www.amaimedia.com
- Perfil X/Twitter: https://x.com/AMAImediacom
- LinkedIn del fundador: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/djbionicl
