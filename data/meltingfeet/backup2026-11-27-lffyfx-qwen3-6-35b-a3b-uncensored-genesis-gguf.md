# meltingfeet/Backup2026-11-27-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Backup2026-11-27-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF es una publicacion de terceros distribuida por el usuario meltingfeet en Hugging Face, derivada del modelo base unsloth/Qwen4-35B-A3B-GGUF. Se trata de una cuantizacion en formato GGUF de un modelo de arquitectura MoE (mixture of experts) de la familia Qwen, con capacidades multimodales (image-text-to-text) y una variante declarada como "uncensored" y "Genesis". El modelo cuenta con 34.660.610.688 parametros totales y un repo de 175,9 GB, lo que refleja la presencia de multiples niveles de cuantizacion.

El interes tecnico de esta ficha es limitado pero relevante como caso de estudio: se trata de un artefacto de backup con muy poca traccion (3 descargas, 0 likes), publicado bajo licencia Apache 2.0 pero con acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo. La nomenclatura mezcla referencias a "Qwen3.6" en el nombre del repo y "Qwen4" en el modelo base, lo que introduce ambiguedad sobre la version real subyacente.

La relevancia actual es marginal para produccion, pero ilustra practicas habituales en el ecosistema open source: reempaquetado de cuantizaciones GGUF con calibracion imatrix, etiquetado multimodal y variantes "uncensored" que eliminan total o parcialmente los ajustes de alineacion del modelo original. No se dispone de model card sustantiva ni de resultados de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, multimodal (image-text-to-text) |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; repo de 175,9 GB), calibracion imatrix |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF |
| Acceso | restringido (gated) |
| Pipeline | image-text-to-text |
| Tamano del repo | 175,9 GB |
| Descargas / likes | 3 / 0 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo subyacente es un MoE de la familia Qwen con capacidades multimodales (etiquetas qwen4_moe, moe, vision, multimodal, image-text-to-text). El sufijo "A3B" en el nombre sugiere aproximadamente 3 mil millones de parametros activos por token, aunque este dato no se confirma de forma explicita en la informacion proporcionada y debe tratarse como inferencia a partir de la nomenclatura, no como especificacion verificada. Los parametros totales reales ascienden a 34,66 B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, procesos de RLHF/DPO ni innovaciones tecnicas especificas del modelo base. La publicacion de meltingfeet es una cuantizacion GGUF con calibracion imatrix (etiqueta imatrix presente), lo que tipicamente mejora la fidelidad de la cuantizacion respecto a calibraciones genericas. La etiqueta "uncensored" indica que se han eliminado o reducido los ajustes de alineacion del modelo original, y "Genesis" parece ser una denominacion propia del publicador sin significado tecnico documentado. No hay informacion sobre el proceso de entrenamiento o fine-tuning adicional aplicado.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational).
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Razonamiento y generacion en ingles y chino, con soporte multilingue adicional declarado.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere integracion con APIs tipo OpenAI.
- Arquitectura MoE, que permite activar solo una fraccion de los parametros por token.
- Capacidades de tool calling / function calling: no confirmadas en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Modo thinking explicito: no confirmado (la model card no esta disponible en la informacion proporcionada).
- Capacidades de audio: no disponibles.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo acepta entradas image-text-to-text, por lo que puede emplearse para describir imagenes, responder preguntas sobre capturas de pantalla o extraer informacion de documentos escaneados en fase de experimentacion.
- Investigacion sobre alineacion y censura: al ser una variante "uncensored", resulta util para estudiar el comportamiento de modelos sin los filtros habituales, comparando respuestas frente al modelo base alineado en tareas de evaluacion de sesgos.
- Despliegue local con llama.cpp u Ollama: el formato GGUF y la calibracion imatrix permiten ejecutar el modelo en hardware de consumo con cuantizaciones agresivas (Q4_K_M, Q5_K_M), aunque el tamano total de 34,66 B limita las opciones reales.
- Experimentacion con arquitecturas MoE: util para investigadores que quieran medir el comportamiento de un MoE de ~35 B con activaciones reducidas en tareas de generacion y razonamiento, comparando throughput frente a modelos densos equivalentes.
- Generacion bilingue ingles-chino: para aplicaciones de traduccion o atencion al cliente en ambos idiomas, aprovechando el soporte declarado de en y zh.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, sirve como punto de partida para experimentos de destilacion o adaptacion, aunque la conversion desde GGUF a safetensors anade complejidad.
- Evaluacion de riesgos en produccion: como caso de prueba para pipelines de moderacion, ya que un modelo "uncensored" permite verificar si los filtros de salida funcionan correctamente ante respuestas no alineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 34,66 B en GGUF, una cuantizacion Q4_K_M ocupa aproximadamente 20-22 GB, Q5_K_M en torno a 24-26 GB y Q8_0 cerca de 37 GB. Estas cifras son estimaciones basadas en el tamano de parametros, no datos publicados por el autor.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) solo para cuantizaciones Q4 o inferiores con contexto reducido; RTX 3090 (24 GB) en las mismas condiciones.
- Cabe en GPU de consumo: parcialmente. Una RTX 4090 o 3090 puede ejecutar cuantizaciones Q4 con contexto limitado; para contexto largo o cuantizaciones superiores se requiere offloading a RAM o GPUs profesionales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para GGUF con soporte limitado), TGI (no soporta GGUF de forma nativa), servidores compatibles con endpoints OpenAI.
- Latencia y throughput: no disponibles. La arquitectura MoE con ~3 B de parametros activos (segun nomenclatura, no confirmado) deberia ofrecer throughput superior a un denso de 35 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| Backup2026-11-27-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF | 34,66 B (MoE) | no disponible | Apache 2.0 | GGUF | Gated |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | ~35 B (MoE) | no disponible | Apache 2.0 (presumible) | GGUF | Publico |
| Qwen2.5-VL-32B (referencia de familia) | 32 B (denso) | 128 K (tipico) | Apache 2.0 | safetensors, GGUF | Publico |
| Mixtral 8x7B (referencia MoE) | 46,7 B (12,9 B activos) | 32 K | Apache 2.0 | safetensors, GGUF | Publico |

La comparativa con Qwen2.5-VL-32B y Mixtral 8x7B es orientativa: no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. La principal diferencia frente al modelo base es la variante "uncensored" y la calibracion imatrix; frente a alternativas densas, la ventaja teorica del MoE es el menor coste de inferencia por token.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede impedir su uso automatizado en pipelines de CI/CD.
- Procedencia incierta: el nombre del repo menciona "Qwen3.6" mientras que el modelo base declarado es "Qwen4"; esta discrepancia no esta resuelta en la informacion disponible.
- Variante "uncensored": la eliminacion de alineacion incrementa el riesgo de generar contenido toxico, ilegal o peligroso; no es apta para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no documentados en la informacion disponible; los sesgos del modelo base Qwen probablemente persisten y pueden amplificarse al eliminar la alineacion.
- Idiomas: soporte confirmado de en y zh; el resto de idiomas declarados como "multilingual" no estan verificados, y el castellano no aparece explicitamente.
- Sin model card sustantiva: no hay informacion sobre contexto maximo, datos de entrenamiento ni limitaciones documentadas por el autor.
- Traccion minima: 3 descargas y 0 likes, sin validacion de la comunidad; no se recomienda para produccion sin evaluacion propia.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated y la falta de garantias del publicador trasladan todo el riesgo al usuario.
- Repo de 175,9 GB: la descarga completa es costosa; conviene descargar solo el archivo GGUF del nivel de cuantizacion deseado.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-11-27-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper referenciado en tags (arxiv:2605.29843): https://arxiv.org/abs/2605.29843
