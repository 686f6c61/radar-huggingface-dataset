# meltingfeet/Backup2026-12-29-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF

## Resumen

Backup2026-12-29-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF es una publicacion subida por el usuario meltingfeet en Hugging Face el 29 de diciembre de 2026. Se trata de una cuantizacion en formato GGUF de un modelo derivado de HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, que a su vez es un fine-tune sin censura de la familia Qwen3.6 de 35B parametros totales y 3B activos (arquitectura MoE). El modelo incorpora un adaptador LoRA de tipo Hermes orientado a function calling y capacidades multimodales de imagen-texto a texto.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el acceso esta restringido (gated) y la libreria declarada es "hermes", lo que sugiere un empaquetado atipico. El nombre del repositorio ("Backup2026-12-29-LffyFx-...") indica que se trata de una copia de seguridad personal mas que de una publicacion curada. El tamano del repositorio es de 59.8 GB, coherente con multiples cuantizaciones GGUF de un modelo MoE de 35B.

No se dispone de model card detallada ni de resultados de benchmarks verificables en la informacion proporcionada. Esta ficha documenta lo que es posible extraer de los metadatos de Hugging Face y advierte explicitamente sobre los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Qwen3.6, con adaptador LoRA Hermes y soporte multimodal image-text-to-text |
| Parametros totales | 35B (segun el nombre del modelo; no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas en los metadatos) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura de mezcla de expertos (MoE) de la familia Qwen3.6, con 35B parametros totales y 3B activos segun la nomenclatura del repositorio. Sobre esa base se aplica un fine-tune sin censura ("Uncensored") desarrollado por HauhauCS, y posteriormente un adaptador LoRA de tipo Hermes ("Genesis-Hermes") orientado a function calling, segun los tags (hermes, lora, function-calling, unsloth, dataset:NousResearch/hermes-function-calling-v1). El tag "MTP" en el nombre sugiere multi-token prediction, aunque no hay documentacion que lo confirme.

El pipeline declarado es image-text-to-text, lo que indica capacidades de vision. Los tags incluyen "vision" y "multimodal". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El dataset referenciado es NousResearch/hermes-function-calling-v1, orientado a llamadas a funciones. Existe una referencia a un paper (arxiv:2605.29843) en los tags, pero no se ha podido verificar su contenido. No se dispone de detalles sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y multilingue (ingles, chino y otros).
- Razonamiento y generacion de codigo (heredados de la base Qwen3.6, no verificados en esta ficha).
- Soporte de function calling / tool calling, segun el adaptador Hermes y el dataset de entrenamiento referenciado.
- Capacidades multimodales de vision (image-text-to-text), segun el pipeline y los tags.
- Modo conversacional.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- El modelo es "uncensored", es decir, se ha reducido o eliminado el filtrado de contenido en el fine-tune base.
- No se confirma soporte de agentes multi-paso ni de modo thinking; no disponible.

## Casos de uso

- Asistente conversacional multilingue: el modelo puede gestionar dialogos en ingles y chino con capacidades de vision, adecuado para interfaces de chat que reciben imagenes y texto.
- Integracion de function calling en pipelines: el adaptador Hermes y el dataset de llamadas a funciones permiten conectar el modelo a APIs externas para automatizar tareas como consultas a bases de datos o envio de correos.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite generar descripciones o responder preguntas sobre imagenes en aplicaciones de accesibilidad o documentacion.
- Prototipado local con GGUF: al estar en formato GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo, util para experimentacion sin infraestructura en la nube.
- Generacion de codigo asistida: la base Qwen3.6 suele rendir bien en codigo; el modelo puede usarse en editores o asistentes de programacion, aunque no hay benchmarks que lo confirmen.
- Investigacion sobre modelos sin censura: util para estudiar el efecto de los fine-tunes "uncensored" en el comportamiento del modelo, con las advertencias legales y eticas correspondientes.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse localmente en GGUF, permite procesar datos sensibles sin enviarlos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Como referencia orientativa para un MoE de 35B totales y 3B activos en GGUF, las cuantizaciones Q4 suelen requerir del orden de 18-22 GB de VRAM, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, cabria esperar ejecucion en GPUs de 24 GB o superiores (RTX 4090, A6000) con cuantizaciones bajas, y en A100/H100 para cuantizaciones mayores, pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizaciones Q4, no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (Qwen3.6-35B-A3B Uncensored Genesis Hermes MTP GGUF) | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | Gated, 0 descargas |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B / 3B (no verificado) | no disponible | no disponible | Modelo base |
| Qwen3.6-35B-A3B (base oficial, si existe) | 35B / 3B (no verificado) | no disponible | no disponible | No confirmado en la informacion |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el nombre indica que es una copia de seguridad personal; no hay evidencia de curacion ni de pruebas de calidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato.
- La libreria declarada es "hermes", atipica para un GGUF; puede indicar un empaquetado no estandar.
- El modelo es "uncensored": puede generar contenido sensible, ofensivo o inapropiado; no es apto para produccion sin filtros adicionales.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar casos de uso con contexto largo.
- La licencia Apache 2.0 se declara en los metadatos, pero el modelo base y el adaptador podrian tener condiciones adicionales no reflejadas; conviene verificar antes de uso comercial.
- Los datos de parametros (35B/3B) provienen del nombre del modelo y no estan verificados.
- No se ha verificado la calidad del fine-tune sin censura ni del adaptador Hermes en tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-29-LffyFx-Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Dataset referenciado: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Paper referenciado (arxiv:2605.29843): no verificado, no se proporciona URL directa.
