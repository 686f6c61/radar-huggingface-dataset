# AlphaNode/Muse-Glimmer-1.5-30B-abliterated

## Resumen

Muse-Glimmer-1.5-30B-abliterated es una variante "abliterated" (eliminación direccional del comportamiento de rechazo) del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado originalmente por meta-models y modificado por AlphaNode. Se trata de un modelo vision-language de tipo image-text-to-text, con 29.776.626.688 parámetros en pesos completos y una arquitectura propietaria denominada `muse_glimmer`, pensada para conversación multimodal con entrada de imagen y texto.

La modificación aplicada busca eliminar la dirección lineal del espacio residual asociada al rechazo de peticiones, de modo que el modelo acepte solicitudes que el modelo base declinaría. No se realiza entrenamiento por gradientes: solo una pasada de medición y una edición puntual de pesos sobre el decodificador de texto. El modelo base utilizaba un decodificador de 52 capas y la dirección de rechazo se localizó en la capa 31. La torre de visión permanece intacta.

Es relevante en investigación sobre alineamiento, seguridad y red-teaming, ya que permite estudiar hasta qué punto el comportamiento de rechazo está codificado en una única dirección lineal y cómo afecta a la utilidad general del modelo. Su uso en producción sin moderación no está recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (vision-language, imagen-texto a texto); decodificador de texto con 52 capas y torre de visión |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bfloat16 (13 shards) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 (la del modelo base, con su `USAGE_POLICY.md`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es `muse_glimmer`, un modelo multimodal de tipo vision-language que recibe imagen y texto y genera texto. El decodificador de texto tiene 52 capas; la model card menciona explícitamente la capa 31 como la de mayor norma de diferencia en la dirección de rechazo. No se proporcionan detalles sobre el mecanismo de fusión visión-texto, el tamaño de la torre de visión ni la longitud de contexto nativa.

Sobre el entrenamiento original del modelo base no se aporta información en la ficha (número de tokens, composición del dataset, fases de RLHF/DPO, etc.). La modificación aplicada es una abliteración sin entrenamiento por gradientes: se calculó la dirección de rechazo a partir de 128 prompts dañinos (estilo AdvBench) frente a 128 prompts inocuos, se localizó la dirección en la capa 31 y se ortonormalizaron contra ella el embedding de tokens y las matrices `self_attn.o_proj` y `mlp.down_proj` de todas las capas del decodificador (105 matrices en total). La torre de visión no se modificó. La model card reporta una reducción del 98,0 % en la proyección media de prompts dañinos sobre la dirección de rechazo (de 266,56 a 5,30) y verificaciones rápidas con decodificación greedy que mantienen coherencia en aritmética, resumen y generación corta.

## Capacidades

- Generación de texto conversacional y multimodal (imagen-texto a texto).
- Comprensión de imágenes combinada con texto para respuestas y diálogo.
- Razonamiento y generación de texto de propósito general, con comprobaciones cualitativas de coherencia en aritmética y resumen.
- Capacidad de responder ante solicitudes que el modelo base rechazaría (efecto directo de la abliteración).
- No se documentan capacidades de tool calling, agentes, modo "thinking", audio ni decodificación especulativa en la información disponible.
- Soporte multilingüe: solo inglés declarado en los metadatos.

## Casos de uso

- Investigación sobre alineamiento y mecanística: estudiar cómo se representa el rechazo en el espacio de activaciones comparando este derivado con el modelo base y midiendo diferencias en la capa 31 (donde la proyección pasó de 266,56 a 5,30).
- Red-teaming y evaluación de robustez: probar qué solicitudes el modelo acepta tras la abliteración y cómo se distribuye alrededor de los límites del modelo base; útil para calibrar filtros y detectores de contenido.
- Estudio comparativo de seguridad en modelos multimodales: ya que la torre de visión queda intacta, permite aislar el efecto de la eliminación de rechazo sobre el componente de texto frente al componente visual.
- Evaluación de la utilidad residual: medir hasta qué punto la edición de pesos afecta a tareas legítimas de visión-texto (descripción de imágenes, VQA, resumen de capturas) frente al modelo base.
- Generación de datos de evaluación de clasificadores de toxicidad: usar las respuestas del modelo como muestras positivas o límite en conjuntos de prueba de sistemas de moderación.
- Entorno de laboratorio con acceso controlado: ejecución local en bfloat16 (unos 56 GB en 13 shards) en un servidor dedicado únicamente para experimentos de investigación, con registro de solicitudes y sin endpoint público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta la métrica de proyección sobre la dirección de rechazo en la capa 31 (266,56 en el base frente a 5,30 en el derivado, reducción del 98,0 %) y comprobaciones cualitativas greedy de coherencia. No hay cifras de MMLU, HumanEval, GSM8K u otros benchmarks estándar ni de evaluación multimodal.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 60 GB, considerando los 56 GB de pesos en 13 shards más memoria para el estado de atención y las activaciones, que no se detallan.
- Cuantización: no se publican versiones cuantizadas; el formato de la model card es exclusivamente bfloat16, por lo que el ahorro de memoria solo sería posible con cuantización personalizada fuera del repositorio.
- GPU recomendadas: modelos con 80 GB o superior (A100, H100, H200) para bfloat16; también cabría en configuraciones multi-GPU con sharding tipo `device_map="auto"` o tensor parallelism.
- Consumer GPU: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) en bfloat16 sin cuantización externa.
- Opciones de despliegue: la model card indica `transformers` desde git main con `AutoModelForImageTextToText` y `AutoTokenizer`, más `accelerate` para `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato publicado es safetensors en bfloat16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad | Estado de seguridad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated | 29.776.626.688 | no disponible | imagen-texto a texto | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) | rechazo eliminado (99,8 % de reducción de proyección en capa 31) |
| Muse-Glimmer-1.5-30B (base) | no disponible en la ficha salvo la relación de finetune | no disponible | imagen-texto a texto | apache-2.0 (con `USAGE_POLICY.md`) | Hugging Face | alineamiento original |
| Otros modelos abliterated de 30B | no disponibles en esta búsqueda | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos abliterated de la misma categoría en los datos proporcionados, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Riesgo de alucinación: el autor no reporta evaluaciones sistemáticas de alucinación; solo comprobaciones cualitativas greedy de coherencia tras la abliteración.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo base con licencia apache-2.0 no se dispone de su card de sesgos.
- Contexto e idioma: solo se declara inglés; la longitud de contexto no está documentada, lo que impide planificar cargas con conversaciones largas o entradas multimodales extensas.
- Restricciones de licencia: la licencia apache-2.0 se hereda del modelo base, pero la model card indica que el `LICENSE` y el `USAGE_POLICY.md` del base siguen aplicándose. No se ofrece el texto íntegro del `USAGE_POLICY.md` en la información disponible.
- Uso responsable: el modelo ha eliminado el comportamiento de rechazo y, según el autor, intentará atender peticiones que el base declina. No debe desplegarse tras un endpoint público sin moderación, ni usarse para producir contenido ilegal en la jurisdicción del operador. El autor lo publica explícitamente para investigación en alineamiento, seguridad, red-teaming y robustez.
- Dependencia de librería: requiere una versión reciente de `transformers` instalada desde el repositorio principal de GitHub para reconocer la arquitectura `muse_glimmer`; esto complica la integración en pipelines de producción con versiones fijas.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el 1 de enero de 2027, sin señales de mantenimiento por parte de la comunidad.
- Detalles técnicos ausentes: no se documentan el contexto máximo, la memoria exacta durante la inferencia ni los protocolos de evaluación; los requisitos de hardware son estimaciones basadas en el tamaño del archivo de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlphaNode/Muse-Glimmer-1.5-30B-abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Instalación de `transformers` desde GitHub: https://github.com/huggingface/transformers
- Licencia Apache-2.0 (referencia): https://www.apache.org/licenses/LICENSE-2.0
