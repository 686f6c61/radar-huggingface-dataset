# amd/Hy-MT3-1.8B-Q4_G32-GGUF

## Resumen

Hy-MT3-1.8B-Q4_G32-GGUF es una cuantización en formato GGUF del modelo de traducción Hy-MT3-1.8B desarrollado originalmente por Tencent, preparada por AMD para ejecutarse en las NPU integradas en los procesadores Ryzen AI. El modelo base es un transformer denso de aproximadamente 2.038 millones de parámetros (2,04 mil millones), orientado específicamente a tareas de traducción automática, y esta variante reduce los pesos a 4 bits mediante el esquema propietario AMD_Q4_G32.

La relevancia de esta ficha radica en que ilustra una tendencia creciente: cuantizaciones optimizadas para aceleradores de borde (NPU) en lugar de GPU. El archivo ocupa 1,6 GB y emplea un tipo de tensor AMD_Q4_G32 dentro de un contenedor GGUF, lo que lo hace incompatible con llama.cpp, Ollama o LM Studio estándar; requiere el runtime ryzenai-corelib de AMD o compilaciones de FastFlowLM que lo soporten.

La licencia Apache-2.0 del modelo base se mantiene, lo que facilita su uso comercial, aunque la disponibilidad de esta variante concreta es muy limitada (1 descarga en el momento de la consulta) y no se publican idiomas soportados en los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `hunyuan_dense` en el runtime de AMD) |
| Parámetros totales | 2.038.515.712 (aproximadamente 2,04 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | AMD_Q4_G32 (4 bits, grupos de 32, 4,75 bits por peso) |
| Idiomas soportados | No disponible en los metadatos del Hub |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con tensor propietario AMD_Q4_G32) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-1.8B es un transformer denso de unos 2.038 millones de parámetros, según los metadatos del Hub y la referencia al tipo `hunyuan_dense` en el runtime ryzenai-corelib. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original de Tencent y no se reproduce aquí.

La innovación técnica de esta variante es exclusivamente de cuantización: cada matriz de proyección y el `lm_head` se almacenan en formato AMD_Q4_G32, que agrupa los pesos en bloques de 32 a lo largo de una fila, con una escala FP16 y un punto cero de 4 bits por grupo según la fórmula `w = scale * (q - zero_point)`. Esto equivale a 4,75 bits por peso (19 bytes por cada 32 pesos) y coincide con el esquema ONNX `MatMulNBits` de 4 bits con tamaño de bloque 32. Las embeddings permanecen en BF16 y las normas en F32. El redondeo es al más cercano, sin datos de calibración. El checkpoint original ata `lm_head` a la embedding, pero este archivo lo almacena como tensor independiente `output.weight`, cuantizado a partir de la embedding. No se ha reentrenado ni ajustado el modelo.

## Capacidades

- Traducción automática: es la tarea principal declarada (`pipeline_tag: translation`).
- Generación de texto conversacional: los tags incluyen `conversational`, por lo que admite diálogo multi-turno.
- Ejecución en NPU de Ryzen AI: diseñado para el runtime ryzenai-corelib y FastFlowLM (etiqueta `hy-mt3-core:1.8b-q4g32`).
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con infraestructura de inferencia gestionada.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- El soporte multilingüe concreto no está detallado en los metadatos; la naturaleza de modelo de traducción implica cobertura de varios idiomas, pero no se especifican cuáles.

## Casos de uso

- Traducción en tiempo real en portátiles con Ryzen AI: el modelo se ejecuta en la NPU integrada, liberando la CPU y la GPU para otras tareas, lo que permite traducir texto o subtítulos en local sin depender de la nube.
- Traducción de documentos confidenciales en el dispositivo: al ejecutarse íntegramente en local con 1,6 GB de pesos, es adecuado para entornos donde los datos no pueden salir del equipo, como despachos legales o sanitarios.
- Asistentes de escritorio con traducción integrada: al ser conversacional y de tamaño reducido, puede alimentar funciones de traducción contextual dentro de aplicaciones de productividad en equipos con NPU.
- Procesamiento por lotes de contenido multilingüe en el borde: traducción de correos, mensajes o registros en dispositivos de campo con conectividad limitada.
- Integración en pipelines de FastFlowLM: despliegue mediante la etiqueta `hy-mt3-core:1.8b-q4g32` para servir traducción a aplicaciones locales que consumen la API de FastFlowLM.
- Evaluación de cuantizaciones de 4 bits en NPU: caso de uso para investigadores que comparan el impacto de AMD_Q4_G32 frente a Q4_K_M de Tencent en calidad de traducción y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 1.563.896.096 bytes (aproximadamente 1,46 GiB); se necesita memoria suficiente para el archivo más las activaciones y el contexto, no cuantificadas en la model card.
- GPU recomendadas: no aplica; el formato AMD_Q4_G32 está pensado para NPU de Ryzen AI, no para GPU convencionales.
- NPU compatibles: NPUs de AMD Ryzen AI soportadas por el tipo `hunyuan_dense` de ryzenai-corelib, sin listado concreto de modelos de procesador en la información disponible.
- Compatibilidad con GPU de consumo: no; el archivo no carga en llama.cpp, Ollama ni LM Studio. Para esos entornos debe usarse la versión de Tencent Hy-MT3-1.8B-GGUF (Q4_K_M, Q8_0).
- Opciones de despliegue: FastFlowLM con la etiqueta `hy-mt3-core:1.8b-q4g32` y el runtime ryzenai-corelib de AMD.
- Tokenizador y plantilla: deben tomarse de `tencent/Hy-MT3-1.8B` (`tokenizer.json`, `tokenizer_config.json`, `config.json`, `chat_template.jinja`), ya que no están incluidos en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amd/Hy-MT3-1.8B-Q4_G32-GGUF | 2,04 mil millones | No disponible | AMD_Q4_G32 (4 bits) | Apache-2.0 | Solo NPU Ryzen AI (FastFlowLM/ryzenai-corelib) |
| tencent/Hy-MT3-1.8B | 2,04 mil millones | No disponible | BF16 (original) | Apache-2.0 | General (GPU/CPU) |
| tencent/Hy-MT3-1.8B-GGUF | 2,04 mil millones | No disponible | Q4_K_M, Q8_0 | Apache-2.0 | llama.cpp, Ollama, LM Studio |

La diferencia clave entre las tres variantes es el formato y el ecosistema de ejecución: la de AMD sacrifica portabilidad a cambio de aprovechar la NPU de Ryzen AI, mientras que la GGUF de Tencent mantiene compatibilidad con el ecosistema estándar de inferencia local.

## Limitaciones y advertencias

- Incompatibilidad con herramientas estándar: el archivo no carga en llama.cpp, Ollama ni LM Studio; requiere ryzenai-corelib o FastFlowLM. Usarlo fuera de ese ecosistema no es posible.
- Dependencia de archivos externos: el tokenizador, la configuración y la plantilla de chat no están en el repositorio y deben descargarse del modelo base de Tencent.
- Cuantización sin calibración: el redondeo al más cercano sin datos de calibración puede degradar la calidad de traducción frente a esquemas calibrados como Q4_K_M; no se publican métricas que lo cuantifiquen.
- Idiomas no especificados: los metadatos no listan los idiomas soportados, lo que impide garantizar cobertura para pares lingüísticos concretos.
- Contexto desconocido: no se indica la longitud máxima de contexto, un dato crítico para traducción de documentos largos.
- Riesgo de alucinación: como todo modelo generativo de traducción, puede producir traducciones fluidas pero inexactas; no se documentan evaluaciones de fidelidad.
- Adopción mínima: 1 descarga y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación en producción.
- Licencia: Apache-2.0 permite uso comercial, pero se incluye el archivo `LICENSE.txt` de Tencent y debe conservarse la atribución a Tencent Hy-MT3 (Copyright 2026 Tencent).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amd/Hy-MT3-1.8B-Q4_G32-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- GGUF oficial de Tencent: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
