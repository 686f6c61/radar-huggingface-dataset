# audnai/penclaw-Kimi-K3.1-pro-unrestricted

## Resumen

`audnai/penclaw-Kimi-K3.1-pro-unrestricted` es una variante "abliterated" y sin censura del modelo Kimi-K3.1-Pro de Moonshot AI, publicada por el usuario audnai en Hugging Face. Se trata de un fine-tuning del modelo base orientado a eliminar las capas de rechazo y restricciones de contenido, manteniendo la arquitectura MoE del original. El repositorio ocupa 1561,4 GB y se distribuye en formato safetensors con cuantización de 8 bits.

El modelo está etiquetado como `moe`, `abliterated`, `uncensored` y `custom_code`, lo que implica que requiere código personalizado para su carga (probablemente `trust_remote_code=True`). Su acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es `kimi-k3.1-pro`, heredada del modelo base.

Es relevante ahora porque las variantes abliterated de modelos MoE grandes están ganando tracción en la comunidad open source para casos de uso donde las restricciones de seguridad del modelo original resultan demasiado conservadoras. Sin embargo, la información pública disponible es escasa: no se publican detalles de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), basada en Kimi-K3.1-Pro; requiere `custom_code` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (según tags); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (licencia "other" heredada del modelo base) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1561,4 GB |
| Acceso | Restringido (gated) |
| Modelo base | moonshotai/Kimi-K3.1-Pro |

## Arquitectura y entrenamiento

La arquitectura es MoE (Mixture of Experts) heredada de Kimi-K3.1-Pro de Moonshot AI. El tag `custom_code` indica que la implementación requiere código personalizado para cargar el modelo, probablemente definiciones de capas específicas del modelo base. El tag `abliterated` sugiere que se aplicó una técnica de abliteration (modificación de los pesos de las capas de rechazo) para eliminar la censura del modelo original, seguida de un fine-tuning adicional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas más allá de la propia abliteration. La cuantización a 8 bits es el único detalle de compresión disponible.

## Capacidades

- Generación de texto en modo conversacional y de completado.
- Razonamiento y matemáticas (heredadas del modelo base, sin datos verificables).
- Generación de código (heredada del modelo base, sin datos verificables).
- Modo "unrestricted": el fine-tuning elimina las capas de rechazo del modelo original, permitiendo generar contenido que el modelo base rechazaría.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- **Investigación sobre seguridad en IA**: el modelo permite estudiar empíricamente el efecto de la abliteration sobre las capacidades y los sesgos de un modelo MoE grande. Es adecuado porque ofrece una contraparte "sin censura" del modelo base para comparaciones controladas.
- **Generación de contenido creativo sin restricciones**: escritura de ficción, guiones o narrativa con temáticas que el modelo base rechazaría. Adecuado por su condición de "unrestricted", aunque requiere revisión humana por riesgos de contenido inapropiado.
- **Red teaming y evaluación de vulnerabilidades**: probar cómo responde un modelo sin salvaguardas ante prompts adversarios, para diseñar mejores filtros y políticas. Adecuado porque reproduce el comportamiento de un modelo sin capas de rechazo.
- **Generación de código en entornos de investigación**: experimentación con generación de código en pipelines internos donde las restricciones del modelo base interfieren. Adecuado si se dispone de infraestructura para un modelo de 1,5 TB.
- **Fine-tuning posterior específico de dominio**: usar la variante abliterated como punto de partida para ajustes en dominios donde el modelo base es demasiado conservador. Adecuado por su naturaleza de base_model finetune.
- **Evaluación comparativa de cuantizaciones**: comparar el rendimiento de la versión 8-bit frente al modelo base completo en tareas de razonamiento. Adecuado porque el repo ya incluye una cuantización de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 1561,4 GB en safetensors; con cuantización de 8 bits, la inferencia requiere del orden de 1,5 TB de VRAM, lo que excede cualquier GPU consumer y requiere clústeres multi-GPU.
- **GPU recomendadas**: no disponible de forma específica; por el tamaño, se necesitan nodos con múltiples H100 (80 GB) o A100 (80 GB) agregados.
- **¿Cabe en GPU consumer?**: no. Ni siquiera en RTX 4090 (24 GB) ni en configuraciones multi-GPU de consumo.
- **Opciones de despliegue**: no documentadas. Por el tag `custom_code`, se requiere `trust_remote_code=True`; vLLM o TGI podrían no soportarlo sin adaptaciones. llama.cpp/Ollama no son viables por el tamaño.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| audnai/penclaw-Kimi-K3.1-pro-unrestricted | no disponible (MoE) | no disponible | kimi-k3.1-pro | Gated | Variante abliterated 8-bit |
| moonshotai/Kimi-K3.1-Pro | no disponible (MoE) | no disponible | kimi-k3.1-pro | no disponible | Modelo base original |
| Otras variantes abliterated de MoE | no disponible | no disponible | variable | variable | No se dispone de datos comparables |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- **Sesgos y contenido inapropiado**: al ser una variante "uncensored", el modelo puede generar contenido dañino, ofensivo o ilegal; requiere filtros y supervisión humana en producción.
- **Riesgo de alucinación**: no evaluado; al ser un fine-tuning sobre un MoE grande, el riesgo de alucinación es presumiblemente similar al del modelo base, pero no hay datos.
- **Limitaciones de idioma**: no se especifican idiomas soportados; no se puede garantizar el rendimiento multilingüe.
- **Restricciones de licencia**: la licencia `kimi-k3.1-pro` (other) puede imponer condiciones para uso comercial; es necesario revisar los términos del modelo base antes de desplegarlo.
- **Acceso restringido**: requiere aceptar condiciones en Hugging Face; no es de descarga libre.
- **Requisitos de hardware extremos**: 1,5 TB de pesos hacen inviable el despliegue fuera de infraestructura de clúster.
- **Dependencia de código personalizado**: el tag `custom_code` implica que la carga requiere `trust_remote_code=True`, con los riesgos de seguridad asociados.
- **Falta de documentación**: no hay model card detallada, benchmarks ni detalles de entrenamiento; la evaluación en producción es responsabilidad del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/audnai/penclaw-Kimi-K3.1-pro-unrestricted
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
