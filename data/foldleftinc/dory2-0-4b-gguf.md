# foldleftinc/Dory2.0-4B-GGUF

## Resumen

Dory2.0-4B-GGUF es una cuantización en GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B, publicada por el usuario foldleftinc en Hugging Face. El modelo original lo desarrolla NVIDIA; esta versión lo reempaqueta en formato Q4_K_M para reducir el peso de 8,2 GB (BF16) a 2,7 GB, con el objetivo declarado de poder ejecutar Dory en el navegador. NVIDIA no ha creado ni revisado esta cuantización.

Se trata de un modelo de generación de texto con 4.116.202.816 parámetros de pesos completos según los metadatos del Hub, orientado a conversación (tag `conversational`) y etiquetado únicamente para inglés. Su relevancia práctica radica en que permite ejecutar un modelo de 4B en entornos con poca memoria o en cliente web, aunque la información disponible sobre arquitectura, longitud de contexto y datos de entrenamiento es mínima.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del repositorio; no hay información publicada sobre benchmarks ni sobre detalles internos del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (solo se indica pipeline `text-generation`; el tag `dory` sugiere la familia Dory de NVIDIA, sin detalles en la información disponible) |
| Parametros totales | 4.116.202.816 (4,12 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado en este repo) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (`Dory2.0-4B-Q4_K_M.gguf`) y tokenizer en JSON (`Dory2.0-4B-Q4_K_M.tokenizer.json`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: no se especifica si es un transformer denso, un MoE, un modelo híbrido ni sus mecanismos de atención. El tag `dory` y el modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF` indican que pertenece a la familia Dory 2.0 de NVIDIA, pero la model card de este repositorio no aporta datos sobre número de capas, dimensiones, vocabulario, datos de entrenamiento, número de tokens ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí documenta la model card es el proceso de cuantización: se parte del archivo `NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16.gguf` (SHA-256 `9cbc59e3100d768affe4372fb0cc5cbc2ed28c3e19529171aadd254f344ccd17`), se usa `llama-quantize` del fork `github.com/shan18/llama.cpp` en el commit `c7a2009584dce855eb7dece379010e89f1ceb521` (el que NVIDIA nombra para Dory) y se ejecuta el comando `llama-quantize NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16.gguf Dory2.0-4B-Q4_K_M.gguf Q4_K_M`. El autor indica que los mismos pasos producen el mismo archivo, de modo que la cuantización es reproducible y verificable.

## Capacidades

- Generación de texto conversacional en inglés, según el tag `conversational` y el pipeline `text-generation`.
- Compatible con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- Uso con el ecosistema llama.cpp/GGUF, incluida la posibilidad de ejecución en navegador (motivo declarado de la cuantización).
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling ni agentes en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Multilingüismo: no disponible; el repositorio solo declara inglés.

## Casos de uso

- Ejecución de un modelo 4B en el navegador: el autor indica explícitamente que la cuantización se hizo para "run Dory in the browser"; con 2,7 GB en Q4_K_M y formato GGUF, es viable cargarlo con runtimes WebAssembly/WebGPU basados en llama.cpp sin depender de servidores.
- Prototipos de chat conversacional en local: el tag `conversational` y el tamaño de 4,12 B permiten montar un asistente de conversación en inglés en equipos de consumo con recursos limitados.
- Aplicaciones de borde con memoria restringida: el archivo Q4_K_M de 2,7 GB encaja en dispositivos con poca VRAM o incluso en CPU, útil para demos y pruebas de concepto.
- Evaluación y benchmarking de cuantizaciones: al ser una cuantización reproducible con SHA-256 publicados y comando documentado, sirve para comparar el impacto de Q4_K_M frente al BF16 de NVIDIA en tareas de generación en inglés.
- Integración en pipelines de inferencia basados en llama.cpp: el formato GGUF permite usarlo con `llama.cpp`, `llama-server` o wrappers compatibles sin conversión adicional.
- Experimentación académica con modelos de 4B en inglés: adecuado para estudiar comportamiento de modelos pequeños cuantizados en tareas de texto, siempre que se valide la calidad frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,7 GB de pesos en Q4_K_M más overhead de contexto y runtime; no se publican cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, por tamaño (Q4_K_M de 2,7 GB) es compatible con GPUs de consumo con 4 GB o más de VRAM, aunque el repositorio no lo confirma explícitamente.
- Opciones de despliegue: llama.cpp (el fork `shan18/llama.cpp` citado por NVIDIA para Dory), runtimes GGUF compatibles y, según el autor, ejecución en navegador; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| foldleftinc/Dory2.0-4B-GGUF (este) | 4,12 B | No disponible | GGUF Q4_K_M (2,7 GB) | OpenMDW 1.1 | Cuantización no oficial de NVIDIA; 0 descargas y 0 likes en el momento de la ficha |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (modelo base) | 4,12 B (según este repo) | No disponible | GGUF BF16 (8,2 GB según la model card) | OpenMDW 1.1 | Versión oficial de NVIDIA, referencia para comparar calidad |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B | No disponible | No disponible | No disponible | OpenMDW 1.1 | Modelo original en el que se basa el GGUF oficial |

No hay en la información disponible otros modelos comparables de la misma categoría con datos de rendimiento.

## Limitaciones y advertencias

- Cuantización no oficial: NVIDIA no ha creado ni revisado esta versión, tal como indica la propia model card; la calidad puede diferir del BF16 original.
- Solo inglés: el repositorio declara únicamente el idioma `en`.
- Sin datos de contexto: se desconoce la longitud máxima de contexto soportada.
- Sin benchmarks: no hay métricas publicadas que permitan estimar la degradación introducida por Q4_K_M.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las advertencias habituales de modelos de 4B cuantizados.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su funcionamiento.
- Licencia OpenMDW 1.1: es la licencia del original de NVIDIA; deben revisarse sus términos antes de uso comercial, ya que la model card no detalla restricciones.
- Dependencia de un fork concreto de llama.cpp (`shan18/llama.cpp`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`) para reproducir la cuantización; otras versiones podrían generar archivos distintos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/foldleftinc/Dory2.0-4B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Fork de llama.cpp citado: https://github.com/shan18/llama.cpp (commit `c7a2009584dce855eb7dece379010e89f1ceb521`)
