# muaaziqbal/AURION

## Resumen

AURION es un modelo de lenguaje publicado por Muaaz Iqbal (Kasur, Punjab, Pakistán) bajo licencia Apache 2.0 y distribuido principalmente en formato GGUF para su uso con Ollama. Con 8.190.735.360 parámetros (aproximadamente 8B) y un tamaño de repositorio de 33,7 GB, el modelo se presenta como la base de un ecosistema de asistente personal multilingüe, con especial énfasis en urdu, roman-urdu, hindi y árabe, aunque declara soporte para 13 idiomas en sus metadatos.

El modelo se orienta a tareas de asistencia personal, agentes con tool calling, generación de código, memoria persistente y dominios especializados como medicina y cirugía. La model card describe además un ecosistema de herramientas en Python (gateway de modelos, perfiles de prompt especializados, gestión de proyectos, memoria con RAG y centro de seguridad) que rodea al modelo base, si bien el propio autor aclara que muchas de estas capacidades son perfiles de prompt y no modelos independientes.

La relevancia actual del modelo radica en su enfoque local-first y offline, su licencia permisiva y su orientación a idiomas infrarrepresentados en la mayoría de modelos abiertos. No obstante, la información técnica verificable es limitada: no se detallan la composición del dataset de entrenamiento, el número de tokens utilizados ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (no especificada en la información proporcionada) |
| Parámetros totales | 8.190.735.360 (~8B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (principal); otras cuantizaciones no disponibles |
| Idiomas soportados | ur, en, hi, ar, zh, es, fr, tr, ps, fa, ru, de, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors según los metadatos del repo) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo más allá de su naturaleza de modelo de generación de texto con aproximadamente 8B de parámetros. No se especifica si se trata de un transformer denso, un modelo MoE o una arquitectura híbrida, ni se indica la ventana de contexto nativa. El repositorio incluye pesos en formato GGUF (con una variante Q4_K_M de unos 5 GB) y los metadatos apuntan a la existencia de safetensors, pero no se ofrece información sobre la arquitectura subyacente.

Tampoco se dispone de datos sobre el proceso de entrenamiento: no se indica el número de tokens, la composición del dataset, si hubo fases de RLHF, DPO o ajuste por instrucciones, ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card menciona etiquetas think y un enfoque en agentes y tool calling, pero sin detallar el mecanismo de entrenamiento que lo sustenta.

## Capacidades

- Generación de texto conversacional multilingüe, con foco declarado en urdu, roman-urdu, hindi y árabe, además de inglés, chino, español, francés, turco, pastún, persa, ruso, alemán y bengalí.
- Soporte de tool calling y function calling, orientado a la construcción de agentes.
- Capacidades de razonamiento multi-paso y ejecución de tareas encadenadas dentro del ecosistema AURION (AgentOS, ProjectOS).
- Memoria persistente y recuperación de documentos mediante RAG (TF-IDF) según la model card.
- Generación de código y asistencia en tareas de programación.
- Capacidades declaradas de visión, generación de imágenes, vídeo, texto a voz y voz a texto, aunque estas parecen depender de modelos externos orquestados por el ecosistema (Whisper, Piper, Stable Diffusion) y no del modelo de 8B en sí.
- Dominio especializado declarado en medicina y cirugía, sin datos verificables sobre el ajuste específico.
- Modo de pensamiento mediante etiquetas think, según la model card.

## Casos de uso

- Asistencia personal multilingüe en local: el modelo puede gestionar conversaciones multi-turno en urdu, hindi, árabe o inglés sin conexión, lo que lo hace adecuado para usuarios que necesitan privacidad y soporte en idiomas poco cubiertos por modelos comerciales.
- Agentes con tool calling en entornos controlados: gracias a su soporte declarado de function calling, puede integrarse en flujos donde el modelo decida qué herramienta invocar (consultas a bases de datos, APIs internas) dentro de un gateway como el descrito en la model card.
- Generación de código en pipelines de desarrollo: puede asistir en tareas de autocompletado, explicación de código o generación de scripts, integrándose en herramientas locales mediante Ollama.
- Gestión documental y ofimática: la model card menciona procesamiento de documentos de oficina y tareas administrativas, por lo que podría emplearse para resumir, clasificar o extraer información de documentos en entornos empresariales.
- Memoria y recuperación de conocimiento interno: con el componente de memoria y RAG descrito, el modelo puede responder preguntas sobre documentación propia de una organización, con etiquetado de fuentes.
- Despliegue en entornos con requisitos de soberanía de datos: al ser local-first y con licencia Apache 2.0, encaja en administraciones públicas u organizaciones que no pueden enviar datos a la nube.
- Prototipado de asistentes médicos: aunque sin validación clínica publicada, el modelo declara especialización en medicina y cirugía, lo que podría servir para experimentación en entornos formativos o de triaje no crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para la cuantización Q4_K_M; entre 16 y 18 GB para FP16 (8B parámetros).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, la variante Q4_K_M cabe en GPUs con 6-8 GB de VRAM; en FP16 requiere GPUs de 16 GB o superiores.
- Opciones de despliegue: Ollama (soporte nativo declarado), llama.cpp, vLLM y TGI para los pesos en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AURION | ~8B | No disponible | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | Muy amplia, múltiples formatos |
| Qwen 2.5 7B | 7B | 128K | Apache 2.0 | Muy amplia, múltiples formatos |
| Mistral 7B | 7B | 32K | Apache 2.0 | Muy amplia, múltiples formatos |

La comparación de rendimiento no es posible porque AURION no publica benchmarks. En términos de contexto y documentación técnica, los modelos citados ofrecen especificaciones más completas y verificables.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas estándar (MMLU, HumanEval, GSM8K) es desconocido.
- La model card mezcla capacidades del modelo base con las de un ecosistema de herramientas externas (Whisper, Piper, Stable Diffusion), lo que puede inducir a confusión sobre qué hace realmente el modelo de 8B.
- No se detalla la longitud de contexto, lo que dificulta planificar su uso en conversaciones largas o RAG con documentos extensos.
- El soporte de 13 idiomas está declarado, pero no hay evaluación publicada de calidad por idioma; el foco real parece estar en urdu, roman-urdu, hindi y árabe.
- La especialización médica y quirúrgica no está respaldada por validación clínica ni por datos de entrenamiento verificables; no debe usarse en decisiones clínicas.
- Riesgo de alucinación inherente a los modelos de 8B, sin datos específicos de mitigación.
- Aunque la licencia es Apache 2.0, la model card menciona una "Organization/Government edition" con código licenciado, lo que podría implicar restricciones adicionales en componentes del ecosistema no incluidos en el modelo.
- El repositorio tiene 33,7 GB, pero solo se documenta con detalle la variante Q4_K_M; otras cuantizaciones pueden no estar disponibles o no haber sido validadas.

## Enlaces

- [Hugging Face: muaaziqbal/AURION](https://huggingface.co/muaaziqbal/AURION)
- [Licencia Apache 2.0 en el repositorio](https://huggingface.co/muaaziqbal/AURION/blob/main/LICENSE)
- [Pesos GGUF Q4_K_M](https://huggingface.co/muaaziqbal/AURION/blob/main/AURION-8B-Q4_K_M.gguf)
- [Perfil del autor en GitHub](https://github.com/muaaz-iqbal)
- [Plataforma Mizanora](https://mizanoraorg.web.app)
- [Ollama](https://ollama.com)
- [Tráiler en Google Drive (calidad completa)](https://drive.google.com/file/d/1waRWDgCwHPFc_hMz4VoD1asu9GvZ7av4/view)
- [Tráiler anterior 3.1](https://drive.google.com/file/d/1dJuz0r8Bs3arl_WxcrybM6FQ0zs-mVr1/view)
