# mradermacher/Tema_Q-X10-Thinking-GGUF

## Resumen

Tema_Q-X10-Thinking-GGUF es la publicación de cuantizaciones en formato GGUF del modelo temaq-org/Tema_Q-X10-Thinking, distribuida por mradermacher (el mismo autor del ecosistema de cuantizaciones estáticas e imatrix de referencia en la comunidad). El modelo base es un transformer ajustado por instrucciones, etiquetado con capacidades de agente, multilingüe (japonés, inglés y chino) y sin censura o filtrado declarado. Cuenta con 31.577.940.288 parámetros de pesos completos (aproximadamente 31,6 mil millones), lo que lo sitúa en la franja de los 30B y lo convierte en una opción relevante para despliegues locales serios en GPU de consumo de gama alta o en servidores con una sola GPU.

Esta ficha se centra en el repositorio GGUF, que ofrece un abanico de cuantizaciones estáticas desde Q2_K hasta Q8_0 para ajustar el modelo a restricciones de memoria variadas. La relevancia práctica del artefacto reside en que permite ejecutar un modelo de 31,6B en entornos con llama.cpp y derivados (Ollama, LM Studio), sin necesidad de infraestructura cloud. La información pública disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y resultados de evaluación: el repositorio no detalla licencia, longitud de contexto ni benchmarks, por lo que la evaluación debe hacerse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (inferida de los metadatos y de la family del modelo base) |
| Parámetros totales | 31.577.940.288 (aprox. 31,6B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (estáticas) |
| Idiomas soportados | japonés (ja), inglés (en), chino (zh) según la model card |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha documentado en la información disponible la arquitectura interna específica (número de capas, dimensiones de atención, uso de GQA/MQA, normalización, etc.). Los metadatos del Hub y la model card lo identifican como un transformer ajustado por instrucciones, orientado a uso conversacional y de agente. No hay datos sobre el número de tokens de entrenamiento, composición del dataset ni sobre si se aplicó RLHF, DPO o una metodología de destilación con etiquetas think.

El modelo base pertenece a la organización temaq-org y se publica con la etiqueta "Thinking" (etiquetas think), lo que sugiere un modo de razonamiento explícito antes de la respuesta, pero no se detalla la implementación técnica de ese modo ni si emplea alguna forma de decodificación especulativa o atención lineal. Tampoco hay información sobre el proceso de ajuste fino (SFT, RL) ni sobre datos sintéticos o mezcla de corpus.

## Capacidades

- Generación de texto conversacional y en formato instrucción.
- Modo de razonamiento con etiquetas think (según la nomenclatura y las etiquetas del modelo).
- Soporte declarado para uso agéntico y multi-step reasoning (etiqueta "agent").
- Capacidades multilingües en japonés, inglés y chino.
- Modelo explícitamente etiquetado como uncensored/non-censored/unfiltered, pensado para no aplicar rechazos de seguridad.
- Compatibilidad con endpoints y librería transformers (metadatos del Hub).

## Casos de uso

- Atención al cliente multilingüe en japonés, inglés y chino: el modelo puede mantener conversaciones multi-turno en los tres idiomas y, dado su tamaño de 31,6B, ofrecer respuestas más matizadas que modelos de 7-8B, siempre que la longitud de contexto sea suficiente (dato no disponible).
- Asistentes de razonamiento local con modo thinking: útil para tareas de análisis que requieren explictar pasos intermedios en entornos sin conexión externa.
- Flujos agénticos en llama.cpp/LM Studio: la etiqueta "agent" sugiere integración con pipelines de tool calling, aunque no se documenta el formato de llamada.
- Desarrollo de aplicaciones de usuario final en español o idiomas no declarados con cautela: dado que los idiomas listados son ja/en/zh, se desaconseja usar el modelo como primario en castellano.
- Experimentación en investigación sobre modelos sin censura: permite estudiar comportamiento en dominios donde otros modelos aplican rechazos, siempre con salvaguardas de uso.
- Servicios de generación offline en industria de contenidos (japonés y chino), dado que la cuantización Q4_K_M cabe en GPU de 24-32 GB.
- Evaluación comparativa de calidad de cuantizaciones: el repositorio ofrece 11 tipos de cuantización para probar el compromiso calidad/memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 18 GB (Q2_K/Q3_K_S/IQ4_XS) y 33,7 GB (Q8_0); las cuantizaciones recomendadas Q4_K_S y Q4_K_M ocupan 22,0 y 24,6 GB respectivamente.
- GPU recomendadas: una sola GPU con 24-48 GB de VRAM (RTX 3090/4090 24 GB para Q4_K_S, A6000/RTX A6000 48 GB o A100 40/80 GB para Q6_K y Q8_0).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 24 GB con cuantizaciones Q3_* o Q4_K_S (con margen limitado; Q4_K_M con 24,6 GB exige casi la totalidad de la VRAM); en tarjetas de 16 GB solo cabrían variantes Q2_K o IQ4_XS si el overhead lo permite.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores tipo vLLM/TGI (no testeado en esta información para GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de benchmarks ni datos de contexto para comparar de forma directa con modelos de 30B de la misma categoría; la tabla siguiente resume únicamente características conocidas y deja constancia de los campos no disponibles.

| Modelo | Parámetros | Contexto | Licencia | Formatos |
|---|---|---|---|---|
| Tema_Q-X10-Thinking (esta ficha) | 31,6B | no disponible | no disponible | GGUF |
| temaq-org/Tema_Q-X10-Thinking (base) | 31,6B | no disponible | no disponible | pesos HF |
| Alternativas 30B del ecosistema (nombre no especificado) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada en la información disponible: el uso comercial no puede validarse sin consultar el modelo base.
- Etiqueta "uncensored/unfiltered": el modelo tiende a no aplicar salvaguardas, lo que exige moderación externa en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks que lo sitúen frente a otros modelos.
- Idiomas soportados: ja/en/zh; se desaconseja asumir calidad en castellano.
- Longitud de contexto no publicada: hay que validar empíricamente si soporta ventanas largas en el flujo de integración.
- Algunas cuantizaciones (Q2_K, Q3_K_S) están marcadas como de menor calidad; Q3_K_M aparece con nota "lower quality".
- Sin información sobre licencia ni sobre actividad de la organización temaq-org que permita valorar soporte a largo plazo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tema_Q-X10-Thinking-GGUF
- Modelo base: https://huggingface.co/temaq-org/Tema_Q-X10-Thinking
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tema_Q-X10-Thinking-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Tema_Q-X10-Thinking-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gracias a nethype GmbH: https://www.nethype.de/
