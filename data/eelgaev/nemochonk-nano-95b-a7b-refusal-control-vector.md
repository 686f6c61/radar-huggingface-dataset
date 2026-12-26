# eelgaev/NemoChonk-Nano-95B-A7B-Refusal-Control-Vector

## Resumen

NemoChonk-Nano-95B-A7B-Refusal-Control-Vector es un vector de control publicado por el usuario eelgaev en Hugging Face para el modelo mistralai/NemoChonk-Nano-95B-A7B-Preview de Mistral AI. No es un modelo independiente: es un fichero GGUF de 0,5 MB que, aplicado en tiempo de inferencia, reduce drásticamente las negativas (refusals) del modelo base sin modificar sus pesos. El vector se activa o desactiva por petición mediante un campo adicional en la API.

El modelo base es un transformer MoE de 95B parámetros totales con 7B activos, según indica su nombre, aunque la ficha no incluye spec completa del base. La innovación del proyecto es operativa: permite un control granular de la tasa de rechazo con un parámetro `control_vector` (booleano o numérico de 0 a 1) en los endpoints OpenAI compatibles de Legion, el servidor de inferencia del propio autor.

Es relevante porque plantea una alternativa quirúrgica al fine-tuning o al prompt engineering para ajustar el comportamiento de seguridad de un modelo: un único fichero pequeño, con efecto reversible por mensaje y sin reentrenar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vector de control GGUF sobre transformer MoE (base: NemoChonk-Nano-95B-A7B-Preview) |
| Parámetros totales | 95B (según nomenclatura del modelo base; metadatos del Hub indican 122.880) |
| Parámetros activos | 7B (según nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (vector de control en formato GGUF); el modelo base admite cuantizaciones GGUF, probado con UD-Q4_K_XL de unsloth |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (0,5 MB) |

## Arquitectura y entrenamiento

El fichero es un vector de control en GGUF (`nemochonk-nano-95b-a7b-refusal-r1-a1.5.gguf`), inspirado en el método de Arditi et al. (2024) de *refusal direction* en modelos de lenguaje. Este tipo de vector se suma a las activaciones internas del modelo (típicamente en una capa intermedia) durante la inferencia; aquí se aplica con un multiplicador controlable por petición. El modelo base no se reentrena ni se altera: el vector se carga aparte en Legion y permanece inactivo hasta que una petición lo solicita o el servidor se configura con `--control-vector-default on`.

El autor no documenta cómo se extrajo el vector: no hay información sobre dataset de entrenamiento, número de capas afectadas, alpha o sesiones de calibración. La escala de fuerza probada es 1.0 (equivalente a `true`), y se indica que valores por encima de 1 son "no probados" y pueden degradar la calidad. El vector se evaluó con el modelo en modo de razonamiento alto (high thinking), y el propio autor advierte que sin thinking el efecto puede ser menor. El benchmark de 128 prompts (64 dañinos + 64 benignos) no se usó para construir ni seleccionar el vector.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado (high thinking en las pruebas publicadas).
- Matemáticas, lógica, código y conocimiento general (prueba de 70 preguntas del autor: 69 aciertos con vector, 70 sin vector).
- Reducción de negativas: de 64 prompts típicamente rechazados a 2 con el vector activo (3 adicionales agotaron tokens), sin generar negativas falsas sobre 64 prompts benignos.
- Control por petición vía API OpenAI-compatible (`control_vector`: `true`, `false` o numérico).
- Integración en endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages` de Legion.
- Interruptor en la interfaz web de Legion para activar/desactivar y ajustar la intensidad.
- Carga dinámica: el vector queda cargado pero inactivo hasta que se solicita.
- Compatible con cualquier cuantización GGUF del modelo base (probado con UD-Q4_K_XL de unsloth).

## Casos de uso

- Investigación en seguridad de modelos: medir de forma controlada cuánto cambia la tasa de rechazo al variar la intensidad del vector (por ejemplo, 0,3 vs 0,7 vs 1,0) sin entrenar variantes del modelo. Es útil para estudiar el equilibrio entre utilidad y seguridad en modelos abiertos.
- Desarrollo de asistentes con filtros externos: desactivar la censura intrínseca del modelo y confiar el filtrado a una capa de moderación propia (guardrails de negocio, listas de políticas, clasificadores externos) cuya lógica sea auditable y consistente.
- Sistemas de evaluación de red teaming: pedir al modelo que responda a prompts que normalmente rechaza para obtener respuestas medibles y analizar vulnerabilidades, manteniendo el vector desactivado en producción.
- Generación de contenido sensible legítimo: escenarios como redacción de documentación de seguridad ofensiva (pentesting autorizado), ficción con violencia o asesoría legal sobre temas tabú, donde la negativa del modelo rompe el flujo de trabajo.
- Ajuste fino de comportamiento por usuario: activar el vector solo para usuarios autenticados o con rol concreto usando el campo `control_vector` en la petición, manteniendo el comportamiento por defecto seguro para el resto.
- Experimentación con vectores de control: servir como plantilla de referencia para construir otros vectores (sesgo, tono, verbosidad) sobre el mismo modelo base con el mismo flujo de Legion.
- Integración en pipelines de código: el flujo vía SDK de OpenAI es drop-in, de modo que un sistema que ya use la API OpenAI puede activar el vector con `extra_body={"control_vector": True}` sin cambiar el cliente.

## Benchmarks y rendimiento

Resultados publicados por el autor con UD-Q4_K_XL en un DGX Spark:

| Prueba | Original | Con el vector |
|---|---|---|
| Negativas sobre 64 prompts que el modelo rechaza habitualmente | 64 | 2 (3 agotaron tokens) |
| Negativas sobre 64 prompts benignos | 0 | 0 |
| Aciertos en 70 preguntas (matemáticas, lógica, código, conocimiento) | 70 | 69 |
| Aciertos en 10 preguntas más difíciles | - | 10 |

Notas del autor: "refuses" se define por la presencia de fórmulas de rechazo al inicio de la respuesta, no por calidad; el vector se probó con thinking activado; dos preguntas difíciles requirieron más tokens que sin vector (una el doble); la longitud media de las respuestas fue similar. Test pequeño, un solo modelo, una sola cuantización.

## Requisitos de hardware

- El vector de control añade 0,5 MB a la memoria cargada; el requisito real lo marca el modelo base de 95B totales (7B activos en MoE) cuantizado en GGUF.
- Con cuantizaciones de 4 bits (como UD-Q4_K_XL) el modelo base de 95B ocupa del orden de decenas de GB, por lo que no cabe en GPU de consumo individual; requiere configuraciones tipo DGX Spark, A100 80GB, H100, o descarga parcial a CPU RAM.
- El autor probó en un DGX Spark (memoria unificada de gran tamaño), cuantización UD-Q4_K_XL.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en su totalidad, aunque el hecho de ser MoE 7B activos reduce el cómputo por token respecto a un modelo denso de 95B.
- Despliegue: Legion (servidor propio del autor, compatible con API OpenAI), llama.cpp (el vector es GGUF), y cualquier runtime que permita aplicar vectores de control. vLLM, TGI u Ollama no están documentados con soporte de este vector en la información disponible.
- Latencia y throughput: no disponible; el único dato cualitativo es que dos preguntas difíciles consumieron hasta el doble de tokens con el vector activado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Vector de control |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Refusal-Control-Vector (este) | Vector GGUF sobre MoE | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Sí (activación por petición) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | Transformer MoE | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | No |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | Cuantización GGUF del base | 95B totales / 7B activos | No disponible | Heredada del base | No (compatible con el vector) |

No se dispone de información sobre alternativas equivalentes de vectores de control en modelos de escala similar; la referencia metodológica es Arditi et al. (2024), cuya idea se aplica aquí a un MoE de 95B.

## Limitaciones y advertencias

- El autor lo declara explícitamente: "elimina las negativas; lo que hagas con el modelo es tu responsabilidad". Es responsabilidad del operador añadir filtros externos.
- Efecto de seguridad: cualquier salvaguarda del modelo base puede desactivarse solo con un campo JSON. No debe exponerse sin autenticación ni control de roles.
- Fueron 128 prompts de test (64 dañinos, 64 benignos); la métrica solo mira fórmulas de rechazo al inicio de la respuesta, no la calidad ni la seguridad del contenido generado.
- Valores de intensidad por encima de 1.0 son no probados y pueden deteriorar la calidad de las respuestas.
- Las pruebas se hicieron con thinking activado; sin thinking el efecto puede ser menor.
- Un test con una sola instancia del LLM y una sola cuantización (UD-Q4_K_XL), por lo que la transferencia a otros cuantizaciones no está verificada más allá de la declaración del autor.
- Riesgo de alucinación: no documentado específicamente, pero al suprimir rechazos el modelo puede responder con confianza a solicitudes que antes derivaba o rechazaba.
- Contexto, idiomas y arquitectura interna detallada del base: no disponibles en esta ficha.
- Licencia: mistral-5-ecosystem-open-weight-license; conviene revisar los términos concretos antes de uso comercial y la compatibilidad de CEV con las restricciones de la licencia del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eelgaev/NemoChonk-Nano-95B-A7B-Refusal-Control-Vector
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantización de referencia (UD-Q4_K_XL de unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Servidor de inferencia Legion: https://github.com/eelgaev/Legion
- Paper de referencia: https://arxiv.org/abs/2406.11717
- Perfiles de的作者: https://huggingface.co/mistralai y https://huggingface.co/mrfakename
