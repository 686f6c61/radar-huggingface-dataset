# Hycyb3r/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1-Q3_K_M-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF de tipo Q3_K_M del modelo Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1, publicado por el usuario Hycyb3r. Se trata de una conversión automática realizada con la herramienta GGUF-my-repo de ggml.ai sobre el checkpoint original de OBLITERATUS, que a su vez es un fine-tune del Qwen2.5-7B-Instruct de Alibaba. La etiqueta "obliterated/abliterated" indica que el modelo ha sido sometido a una técnica de eliminación de direcciones de rechazo (abliteration), un procedimiento que modifica los pesos para reducir las respuestas de negativa ante determinadas peticiones.

El modelo base es un transformer denso de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), derivado de la familia Qwen2.5, conocida por su buen rendimiento en razonamiento, código y matemáticas dentro de su rango de tamaño. La cuantización Q3_K_M reduce el peso del repositorio a unos 3,8 GB, lo que permite ejecutarlo en hardware de consumo modesto mediante llama.cpp.

La relevancia de esta ficha es doble: por un lado, documenta una variante "sin censura" de un modelo popular, útil para investigación sobre alineamiento y seguridad; por otro, advierte de que se trata de una conversión de terceros sin validación, con licencia heredada poco clara y sin benchmarks publicados. No hay datos de descargas ni de uso que permitan evaluar su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q3_K_M (GGUF); el checkpoint original es BF16 |
| Idiomas soportados | no disponibles |
| Licencia | other (enlaza a la licencia de Qwen2.5-7B-Instruct) |
| Formato de pesos | GGUF (repo de 3,8 GB); el modelo base en safetensors |
| Libreria | transformers (declarada), llama.cpp para inferencia |
| Modelo base | OBLITERATUS/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1 |
| Autor de la conversion | Hycyb3r |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atención multi-cabeza, normalización RMSNorm y embeddings rotatorios (RoPE), entrenado originalmente por Alibaba con un corpus multilingüe de gran escala y posteriormente alineado mediante instrucciones y preferencias humanas. Sobre esa base, OBLITERATUS aplicó un proceso de abliteration que identifica y resta la dirección de activación asociada al rechazo, de ahí el sufijo "OBLITERATED". El sufijo "PainSub8" sugiere una variante específica de ese procedimiento, aunque no se detalla su metodología en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento del fine-tune, la composición del dataset ni si se empleó RLHF o DPO adicional. La conversión a GGUF Q3_K_M se realizó con llama.cpp mediante el espacio GGUF-my-repo, sin reentrenamiento: es una simple cuantización de los pesos BF16 originales. No se documentan innovaciones técnicas propias más allá de la modificación de pesos por abliteration.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y resolución de problemas de complejidad media dentro del rango de 7B.
- Generación de código y matemáticas a nivel de modelo de 7B.
- Soporte de tool calling y function calling (capacidad del modelo base Qwen2.5-Instruct, no verificada en esta conversión).
- Capacidad de seguir instrucciones y mantener contexto largo (hasta 32K tokens según el modelo base, no confirmado aquí).
- Multilingüismo heredado del modelo base (no documentado en esta ficha).
- Reducción de respuestas de rechazo por el proceso de abliteration, lo que amplía el rango de peticiones que el modelo acepta responder.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo varía el comportamiento de rechazo tras la abliteration, comparándolo con el Qwen2.5-7B-Instruct original en experimentos controlados.
- Generación de texto creativo sin restricciones temáticas: útil para escritura de ficción que aborde temas sensibles, donde el modelo base podría negarse.
- Despliegue local en hardware de consumo: con 3,8 GB en Q3_K_M cabe en GPUs de 6-8 GB o incluso en CPU, lo que facilita prototipado rápido con llama.cpp.
- Pruebas de robustez y red teaming: sirve como sujeto de prueba para evaluar filtros de seguridad y clasificadores de contenido en pipelines de moderación.
- Experimentos académicos de cuantización: permite comparar la degradación de calidad entre BF16 y Q3_K_M en tareas de razonamiento y código.
- Chatbot de propósito general autoalojado: para entornos donde se requiere control total del modelo y no se depende de APIs externas, aceptando las limitaciones de la cuantización Q3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con la cuantización Q3_K_M (3,8 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090, A100 o H100 para mayor throughput; también funciona en GPUs de 6 GB con contexto reducido.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM; también en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; la librería transformers se declara pero el formato GGUF está pensado para llama.cpp.
- Latencia y throughput estimados: no disponibles. En una RTX 4090 se espera un throughput del orden de decenas de tokens por segundo para un modelo de 7B en Q3, pero no hay mediciones publicadas para esta conversión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hycyb3r/Qwen2.5-7B-OBLITERATED-PainSub8 Q3_K_M | 7,6B | no disponible | other | GGUF | Conversion de terceros, sin benchmarks |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens | Apache 2.0 (segun modelo base) | safetensors, GGUF | Modelo oficial alineado, con benchmarks publicados |
| OBLITERATUS/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1 | 7,6B | no disponible | other | safetensors (BF16) | Checkpoint original abliterated, mayor precision |
| Meta Llama 3.1 8B Instruct | 8B | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Alternativa oficial con contexto mucho mayor |

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo, lo que puede producir respuestas a peticiones dañinas, ilegales o éticamente problemáticas; no debe desplegarse en producción orientada al público sin filtros externos.
- Riesgo elevado de alucinación, agravado por la cuantización Q3_K_M, que degrada la precisión respecto al BF16 original.
- La licencia "other" enlaza a la licencia de Qwen2.5-7B-Instruct; no está claro si la modificación abliterated y la conversión GGUF respetan los términos originales, por lo que el uso comercial es incierto.
- Conversión automática sin validación por parte del autor: no hay garantía de que los pesos cuantizados sean fieles al checkpoint original.
- Sin datos de idiomas soportados ni de evaluación multilingüe en esta ficha.
- Contexto no confirmado: aunque el modelo base soporta 32K tokens, no se verifica en esta conversión y el ejemplo de la model card usa `-c 2048`.
- Cero descargas y cero likes en el momento de la consulta: sin señal de uso comunitario ni de calidad validada.
- El nombre "PainSub8" no está documentado; se desconoce qué modificación específica introduce respecto a otras variantes abliterated.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hycyb3r/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1-Q3_K_M-GGUF
- Modelo base (OBLITERATUS): https://huggingface.co/OBLITERATUS/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia referenciada: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Herramienta de conversion GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
