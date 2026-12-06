# AMAImedia/AliceAI-Foundation-80B-A3B-NOESIS-BF16-GGUF

## Resumen

AliceAI-Foundation-80B-A3B-Base es un modelo de lenguaje autorregresivo con arquitectura híbrida y capas MoE (mezcla de expertos) desarrollado por Yandex. Cuenta con 80 mil millones de parámetros totales, de los cuales solo 3 mil millones se activan por token, y soporta una ventana de contexto de hasta 262 144 tokens. El modelo se entrenó completamente desde cero, con un corpus, arquitectura e hiperparámetros construidos específicamente para este proyecto.

La versión aquí documentada, publicada por AMAImedia bajo el paraguas del framework NOESIS (Deterministic Hybrid Control Framework for Frozen Neural Operators, DHCF-FNO), es una conversión a formato GGUF en BF16 del modelo base original de Yandex. Esta cuantización busca facilitar el despliegue en entornos de inferencia local y servidores compatibles con llama.cpp y otros runners de GGUF, manteniendo la precisión de los pesos originales en BF16.

El modelo destaca especialmente en tareas de conocimiento factual en ruso, y publica junto a los pesos los benchmarks WikiWebFacts y HardMultiQA, orientados al contexto rusoparlante. Su combinación de arquitectura híbrida (atención lineal KDA combinada con atención con compuerta), MoE de grano fino con 512 expertos y decodificación multi-token (MTP) lo sitúa como una alternativa eficiente en cómputo por token frente a modelos densos de tamaño comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo híbrido con capas KDA (atención lineal) y Gated Attention, más MoE |
| Parametros totales | 79 635 961 472 (aproximadamente 80B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | BF16 (esta versión GGUF); el repositorio base admite otras cuantizaciones estándar de GGUF |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta versión); safetensors en el repositorio base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 48 capas con un esquema de repetición de 12 bloques de la forma 3 × (KDA → MoE) seguido de 1 × (Gated Attention → MoE). Las capas KDA (atención lineal con estado) usan 32 cabezas de query y 32 de KV con dimensión 128 y kernel de convolución de tamaño 4; las capas de Gated Attention usan 16 cabezas de query y 2 de KV con dimensión de cabeza 256. La dimensión oculta es de 2048 y el vocabulario de 129 024 tokens. La capa MoE contiene 512 expertos con top-K de 10 más un experto compartido, y dimensión intermedia de experto de 512. Incorpora además una capa MTP (multi-token prediction) para decodificación especulativa.

El entrenamiento se realizó íntegramente desde cero, con un corpus reconstruido y decisiones arquitectónicas validadas mediante entrenamientos independientes de 2 billones de tokens cada uno. Se prepararon datos específicos para razonamiento complejo e interacción con herramientas. La model card no detalla el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; esta versión corresponde a la etapa de preentrenamiento (modelo base).

## Capacidades

- Generación de texto autorregresiva en ruso e inglés.
- Razonamiento complejo y matemáticas, con resultados declarados a la altura de modelos de mayor tamaño.
- Programación y tareas de código.
- Conocimiento factual, con especial fortaleza en ruso (benchmarks WikiWebFacts y HardMultiQA).
- Preparado para interacción con herramientas (tool calling) según los datos de entrenamiento descritos.
- Contexto largo de hasta 262 144 tokens, apto para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación multi-token mediante capa MTP, que puede acelerar la inferencia.
- Al ser un modelo base, no incluye alineación conversacional ni formato de chat predefinido.

## Casos de uso

- Procesamiento de documentos largos en ruso: análisis, resumen y extracción de información sobre contratos, informes o expedientes de hasta 262 144 tokens en una sola pasada, aprovechando su fortaleza en conocimiento factual rusoparlante.
- Generación de código en pipelines de desarrollo: el modelo puede integrarse como backend de autocompletado o generación de funciones, con soporte declarado para interacción con herramientas en flujos de CI/CD.
- Asistentes de atención al cliente en ruso: conversaciones multi-turno con contexto amplio que permiten mantener el historial completo de la sesión sin truncamiento.
- Razonamiento matemático y análisis cuantitativo: resolución de problemas paso a paso, verificación de cálculos y generación de explicaciones técnicas.
- Plataformas de doblaje y localización: encaja en el framework NOESIS de automatización de doblaje multilingüe para el que se publica esta conversión, aportando generación de texto y razonamiento sobre guiones.
- Investigación lingüística y evaluación de modelos en ruso: servir como base para fine-tuning sobre los benchmarks WikiWebFacts y HardMultiQA, o como referencia en estudios comparativos de arquitecturas MoE.
- Despliegue en infraestructura propia con llama.cpp u Ollama: al estar en GGUF, permite servir el modelo en entornos sin dependencia de frameworks propietarios, con control total sobre los datos.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de benchmarks frente a Qwen3.5-35B-A3B-Base, GLM-4.5-Air-Base (106B-A12B), Nemotron-3-Super-120B-A12B-Base y DeepSeek-V4-Flash-Base (284B-A13B), medida con vLLM a temperatura 0. Sin embargo, el contenido de la tabla disponible en la información proporcionada está truncado y no incluye los valores numéricos por benchmark, por lo que no se pueden reproducir cifras concretas.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, los aproximadamente 80B parámetros requieren en torno a 160 GB de VRAM solo para pesos, más overhead de contexto KV; en cuantizaciones de 4 bits bajaría a unos 45-50 GB, aunque esta versión concreta es BF16.
- GPU recomendadas: para BF16, múltiples A100 80GB o H100 80GB (2-3 unidades) o una H200 141GB; para cuantizaciones menores, una sola A100 80GB o H100 podría bastar.
- GPU de consumo: no cabe en GPU de consumo en BF16; en cuantizaciones de 4 bits podría intentarse con configuraciones multi-GPU de gama alta (por ejemplo, 2 × RTX 4090 de 24 GB), aunque el autor de la conversión indica que su hardware local (RTX 3060 Laptop 6GB) solo sirve para trabajo de hasta 35B en RAM y que los modelos de 9B+ requieren H200/Blackwell alquiladas.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el modelo base original está pensado para vLLM y transformers.
- Latencia y throughput: no disponibles en la información proporcionada; la capa MTP y la activación de solo 3B parámetros por token deberían reducir el coste de inferencia frente a modelos densos de 80B.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AliceAI-Foundation-80B-A3B-Base | 80B / 3B | 262 144 | Apache 2.0 | Hugging Face (Yandex y conversión GGUF de AMAImedia) |
| Qwen3.5-35B-A3B-Base | 35B / 3B | no disponible | no disponible | Hugging Face |
| GLM-4.5-Air-Base | 106B / 12B | no disponible | no disponible | Hugging Face |
| Nemotron-3-Super-120B-A12B-Base | 120B / 12B | no disponible | no disponible | Hugging Face |
| DeepSeek-V4-Flash-Base | 284B / 13B | no disponible | no disponible | Hugging Face |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la model card los presenta en una tabla que no se ha podido reproducir completa.

## Limitaciones y advertencias

- Es un modelo base (preentrenamiento), sin alineación conversacional ni ajuste por instrucciones; para uso como asistente requiere fine-tuning o prompting adecuado.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en conocimiento factual fuera del dominio ruso.
- No se detallan sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Yandex.
- Esta conversión GGUF en BF16 tiene un tamaño de repositorio de 239,9 GB, lo que implica requisitos de almacenamiento y transferencia considerables.
- La model card de la conversión incluye contenido promocional y de donaciones ajeno a las especificaciones técnicas; no debe interpretarse como documentación oficial del modelo base.
- No hay datos publicados sobre latencia, throughput ni resultados numéricos de benchmarks en la información disponible.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/AMAImedia/AliceAI-Foundation-80B-A3B-NOESIS-BF16-GGUF
- Modelo base original: https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base
- Artículo en Habr sobre el modelo: https://habr.com/ru/companies/yandex/articles/1083300/
- Dataset WikiWebFacts: https://huggingface.co/datasets/yandex/WikiWebFacts
- Dataset HardMultiQA: https://huggingface.co/datasets/yandex/HardMultiQA
- Web de AMAImedia: https://www.amaimedia.com
- Perfil X de AMAImedia: https://x.com/AMAImediacom
- LinkedIn del fundador: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del fundador: https://t.me/djbionicl
