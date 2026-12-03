# AMAImedia/AliceAI-Foundation-80B-A3B-NOESIS-BF16-GGUF

## Resumen

AliceAI-Foundation-80B-A3B-NOESIS-BF16-GGUF es una cuantización en formato GGUF del modelo base yandex/AliceAI-Foundation-80B-A3B-Base, publicada por AMAImedia dentro de su plataforma NOESIS de automatización de doblaje multilingüe. El modelo original lo desarrolla Yandex y es una arquitectura híbrida con mezcla de expertos (MoE) de 80 000 millones de parámetros totales, de los cuales solo 3000 millones se activan por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de tamaño equivalente.

La arquitectura combina capas de atención lineal (KDA) con capas de atención con compuerta (Gated Attention) en un patrón repetido 12 veces, más una cabeza de predicción multi-token (MTP). El contexto declarado alcanza los 262 144 tokens, y el vocabulario es de 129 024 entradas. El modelo se entrenó desde cero, con un corpus reconstruido y verificaciones mediante entrenamientos independientes de 2 billones de tokens cada uno.

Esta ficha cubre la versión GGUF BF16 alojada por AMAImedia, no el modelo original. La relevancia actual reside en que ofrece pesos en formato GGUF de un MoE de 80B con contexto de 256K y licencia Apache 2.0, algo poco habitual en modelos de este tamaño, aunque conviene tener en cuenta que el autor de la cuantización no es el desarrollador original y que el modelo base es de preentrenamiento, no ajustado por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE; patrón 12 × (3 × (KDA → MoE) → 1 × (Gated Attention → MoE)) |
| Parametros totales | 79 635 961 472 (≈80B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | BF16 (GGUF); no se detallan otras variantes en la informacion disponible |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 239,9 GB); el modelo base original en safetensors |
| Dimensión oculta | 2048 |
| Tamaño de vocabulario | 129 024 |
| Número de capas | 48 |
| Cabezas KDA | 32 query / 32 KV, dimensión 128, kernel de convolución 4 |
| Cabezas Gated Attention | 16 query / 2 KV, dimensión de query 256 |
| Expertos MoE | 512, top-K 10 + 1 experto compartido, dimensión intermedia 512 |
| Capas MTP | 1 |
| Etapa de entrenamiento | Preentrenamiento (modelo base, sin ajuste por instrucciones) |
| Descargas (HF) | 3793 |
| Likes (HF) | 6 |

## Arquitectura y entrenamiento

El modelo es autorregresivo y se entrenó desde cero. La columna vertebral alterna bloques de atención lineal KDA (con 32 cabezas de query y 32 de clave-valor, dimensión 128 y kernel de convolución 4) con bloques de Gated Attention (16 cabezas de query y solo 2 de clave-valor, dimensión de query 256), intercalados con capas MoE de 512 expertos, top-K de 10 más un experto compartido y dimensión intermedia de 512. La dimensión oculta es 2048 y hay 48 capas en total. Se añade una capa MTP (multi-token prediction) que puede habilitar decodificación especulativa.

Según la model card, Yandex reconstruyó el corpus de entrenamiento, seleccionó la arquitectura y los hiperparámetros, y preparó datos específicos para razonamiento complejo e interacción con herramientas. Las decisiones clave se validaron con entrenamientos independientes desde cero de 2 billones de tokens cada uno. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, es esperable que no las haya, pero no se confirma.

## Capacidades

- Generación de texto autoregresiva en ruso e inglés.
- Razonamiento matemático y de conocimiento factual, con especial énfasis declarado en conocimiento factual en ruso.
- Generación y razonamiento sobre código, según la model card del modelo base.
- Interacción con herramientas: el entrenamiento incluyó datos para tool calling, aunque al ser un modelo base requiere ajuste o prompting adecuado.
- Contexto largo de hasta 262 144 tokens, útil para documentos extensos y conversaciones multi-turno.
- Capacidad de predicción multi-token (MTP) que permite decodificación especulativa para acelerar la inferencia.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Doblaje y localización automatizada: el modelo se publica dentro de la plataforma NOESIS de doblaje multilingüe, donde puede generar y adaptar guiones en ruso e inglés manteniendo coherencia en diálogos largos gracias al contexto de 256K.
- Procesamiento de documentos extensos en ruso: resumen, extracción de entidades y respuesta a preguntas sobre contratos, informes o expedientes de cientos de miles de tokens sin truncar.
- Generación de código en pipelines internos: al ser un modelo base, se integraría tras un ajuste ligero o mediante prompting few-shot para tareas de autocompletado y generación de funciones.
- Asistencia a la investigación en ruso: consulta sobre corpus factuales, apoyada en los benchmarks WikiWebFacts y HardMultiQA publicados por Yandex para evaluar conocimiento factual en ruso.
- Chatbot de atención al cliente multi-turno: el contexto largo permite mantener historial extenso y referencias a conversaciones previas, con la salvedad de que requiere ajuste por instrucciones para un comportamiento conversacional fiable.
- Traducción y adaptación de contenido entre ruso e inglés: el modelo cubre ambos idiomas de forma nativa, adecuado para localización de documentación técnica y subtítulos.
- Experimentación en investigación sobre MoE y atención lineal: la combinación KDA + Gated Attention + MTP con solo 3B activos lo convierte en un banco de pruebas para estudiar eficiencia y decodificación especulativa.

## Benchmarks y rendimiento

La model card del modelo base incluye una tabla comparativa con Qwen3.5-35B-A3B-Base, GLM-4.5-Air-Base (106B-A12B), Nemotron-3-Super-120B-A12B-Base y DeepSeek-V4-Flash-Base (284B-A13B), medida con vLLM a temperatura 0. Sin embargo, en la información proporcionada la tabla aparece truncada y no se incluyen los valores numéricos de cada benchmark, por lo que no es posible reproducirlos sin inventar datos.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- El repo GGUF en BF16 ocupa 239,9 GB, por lo que la inferencia en BF16 requiere al menos ~240 GB de VRAM o memoria unificada; no cabe en ninguna GPU de consumo.
- Para BF16 se necesitan configuraciones multi-GPU como 4× H100 80GB, 3× A100 80GB o 2× H200 141GB, o bien servidores con gran cantidad de RAM y CPU para offloading.
- En GPU de consumo (RTX 4090 24GB, RTX 3090 24GB) solo sería viable con cuantizaciones más agresivas (Q4, Q2) y offloading parcial a RAM del sistema, no con esta versión BF16.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM es el framework usado por Yandex para sus mediciones del modelo base (formato safetensors), no directamente sobre este GGUF.
- No se dispone de datos de latencia ni throughput para esta cuantización concreta en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| AliceAI-Foundation-80B-A3B (este, vía NOESIS GGUF) | 80B / 3B | 262 144 | Apache 2.0 | GGUF BF16, safetensors (base) |
| Qwen3.5-35B-A3B-Base | 35B / 3B | no disponible en la información | no disponible en la información | no disponible en la información |
| GLM-4.5-Air-Base | 106B / 12B | no disponible en la información | no disponible en la información | no disponible en la información |
| Nemotron-3-Super-120B-A12B-Base | 120B / 12B | no disponible en la información | no disponible en la información | no disponible en la información |
| DeepSeek-V4-Flash-Base | 284B / 13B | no disponible en la información | no disponible en la información | no disponible en la información |

Los modelos comparables se toman de la propia tabla de la model card de Yandex. No se dispone de sus especificaciones completas ni de los resultados numéricos de benchmarks en la información proporcionada, por lo que la comparación de rendimiento no puede cuantificarse aquí.

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento: no está ajustado por instrucciones ni alineado, por lo que puede generar continuaciones incoherentes o no seguir instrucciones sin un ajuste previo.
- Riesgo de alucinación factual inherente a un modelo de lenguaje; el énfasis en conocimiento factual en ruso no elimina este riesgo.
- Cobertura lingüística limitada a ruso e inglés; el rendimiento en castellano no está garantizado ni documentado.
- La cuantización GGUF la publica un tercero (AMAImedia), no Yandex; puede introducir degradaciones respecto al modelo original en safetensors, y el autor no ofrece garantías de fidelidad.
- La model card del repo incluye llamadas a donaciones y publicidad de la plataforma NOESIS; conviene separar el contenido técnico del promocional.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse que la licencia del modelo base original sea efectivamente la misma y que no existan restricciones adicionales de Yandex.
- El tamaño en BF16 (239,9 GB) hace inviable el despliegue en hardware de consumo sin cuantizaciones adicionales.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/AMAImedia/AliceAI-Foundation-80B-A3B-NOESIS-BF16-GGUF
- Modelo base original: https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base
- Artículo en Habr sobre el modelo: https://habr.com/ru/companies/yandex/articles/1083300/
- Dataset WikiWebFacts: https://huggingface.co/datasets/yandex/WikiWebFacts
- Dataset HardMultiQA: https://huggingface.co/datasets/yandex/HardMultiQA
- Organización AMAImedia: https://www.amaimedia.com
- Perfil X del autor de la cuantización: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/djbionicl
