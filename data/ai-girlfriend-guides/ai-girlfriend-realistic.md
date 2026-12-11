# ai-girlfriend-guides/ai-girlfriend-realistic

## Resumen

`ai-girlfriend-guides/ai-girlfriend-realistic` es un repositorio alojado en Hugging Face que no contiene pesos de modelo ni artefactos de inferencia. Se trata de una página de marketing afiliado con formato de guía comparativa, publicada por el usuario `ai-girlfriend-guides`, cuyo contenido promociona cuatro aplicaciones comerciales de compañía conversacional para adultos (Secrets AI, Candy AI, DreamGF y ourdream.ai) e incluye enlaces de afiliado monetizados.

El repositorio está etiquetado como `guide`, `comparison` y `ai-girlfriend-realistic`, con idioma declarado `en` y región `us`. No declara pipeline, licencia ni archivos de pesos. La model card es un artículo titulado "Realistic AI Girlfriend (Dec 2026): 4 Apps That Look and Act Real" que compara las cuatro aplicaciones según tres criterios (aspecto visual, voz y memoria) y ofrece enlaces de registro con parámetros de seguimiento.

Desde la perspectiva de evaluación de modelos, este repositorio no es utilizable como modelo: no hay arquitectura, no hay tokenizador, no hay ficheros `safetensors` ni GGUF, y no se han publicado benchmarks. La ficha se completa a continuación reflejando esa ausencia de datos técnicos de forma explícita, tal como exige el formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (idioma declarado en los metadatos del repositorio) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se publican ficheros de pesos) |

## Arquitectura y entrenamiento

No disponible. El repositorio no describe ninguna arquitectura de red neuronal, no incluye configuración de transformer, MoE, SSM ni modelo híbrido, y no referencia ningún proceso de entrenamiento, dataset, número de tokens, RLHF o DPO. El contenido de la model card es una comparativa de producto, no documentación técnica de un modelo.

Los metadatos de Hugging Face indican que el repositorio fue creado y actualizado el 11 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta. La ausencia de pipeline y de ficheros de pesos confirma que se trata de un artefacto de contenido promocional, no de un modelo entrenado.

## Capacidades

- No se declara ninguna capacidad de generación de texto, razonamiento, código, matemáticas, visión o audio asociada a este repositorio.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara capacidad multilingüe más allá del idioma `en` en los metadatos.
- El contenido de la model card describe funcionalidades de terceros (generación de imágenes fotorrealistas, vídeo corto, llamadas de voz y memoria conversacional) atribuidas a las aplicaciones comerciales enlazadas, no a este repositorio.

## Casos de uso

- No aplicable como modelo: el repositorio no puede desplegarse para inferencia, por lo que no existen casos de uso técnicos legítimos asociados a él.
- Auditoría de contenido promocional: un equipo de moderación o de compliance podría analizar este repositorio como ejemplo de página afiliada alojada en Hugging Face para estudiar patrones de spam y enlaces de seguimiento.
- Estudio de SEO y marketing de afiliación: el repositorio ilustra técnicas de posicionamiento (título con fecha, tabla comparativa, disclosures de afiliación) que pueden documentarse en investigaciones sobre ecosistemas de contenido en plataformas de modelos.
- Verificación de políticas de plataforma: sirve como caso de prueba para evaluar cómo Hugging Face gestiona repositorios sin artefactos de modelo que contienen enlaces monetizados y contenido para adultos.
- Formación en detección de spam: el patrón de URL con parámetros `aff_sub` repetidos y redirecciones a dominios de terceros puede usarse como muestra etiquetada en clasificadores de contenido.
- Documentación de riesgos de cadena de suministro: muestra cómo un identificador con apariencia de modelo puede dirigir a los usuarios fuera de la plataforma hacia servicios de pago.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos que cargar).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicable, el repositorio no contiene artefactos desplegables.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Este repositorio no es comparable con modelos de lenguaje porque no contiene un modelo. Las aplicaciones mencionadas en la model card (Secrets AI, Candy AI, DreamGF, ourdream.ai) son servicios comerciales cerrados sin pesos públicos, parámetros declarados ni benchmarks verificables, por lo que tampoco admiten una comparación técnica rigurosa.

| Criterio | Este repositorio | Secrets AI | Candy AI | DreamGF |
|---|---|---|---|---|
| Tipo | Página afiliada | Servicio comercial | Servicio comercial | Servicio comercial |
| Pesos públicos | No | No | No | No |
| Parámetros declarados | No disponible | No disponible | No disponible | No disponible |
| Contexto declarado | No disponible | No disponible | No disponible | No disponible |
| Licencia | No disponible | Propietaria | Propietaria | Propietaria |
| Benchmarks publicados | No | No | No | No |

## Limitaciones y advertencias

- El repositorio no contiene un modelo; cualquier intento de cargarlo con `transformers`, `vLLM` o `llama.cpp` fallará por ausencia de pesos y de configuración.
- La model card incluye enlaces de afiliado con parámetros de seguimiento (`aff_sub`, `aff_sub2`, etc.) que redirigen a dominios externos; no deben tratarse como documentación técnica ni como fuentes fiables.
- El contenido está orientado a adultos (18+) y promociona servicios de compañía conversacional; no es apto para entornos de producción generalistas ni para uso educativo sin contextualización.
- No se declara licencia, por lo que no puede asumirse ningún derecho de uso, reproducción o redistribución del contenido.
- Riesgo de suplantación de identidad de modelo: el identificador `ai-girlfriend-realistic` puede confundirse con un modelo real en búsquedas automatizadas; conviene filtrar por existencia de ficheros de pesos antes de consumir repositorios de Hugging Face.
- No hay evidencia de sesgos medidos, alucinaciones evaluadas ni limitaciones de contexto documentadas, porque no existe un modelo subyacente que evaluar.
- Cero descargas y cero likes en el momento de la consulta: no hay señal de adopción por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ai-girlfriend-guides/ai-girlfriend-realistic
- Secrets AI (enlace de afiliado presente en la model card): https://t.vlmai-5.com/422296/10381/0
- Candy AI (enlace de afiliado presente en la model card): https://t.vlmai-5.com/422296/6646
- DreamGF (enlace de afiliado presente en la model card): https://t.vlmai-5.com/422296/6523
- ourdream.ai (enlace de afiliado presente en la model card): https://t.vlmai-5.com/422296/7709
- Página hub mencionada en la model card: https://nsfw-ai-chat-bot.pages.dev/
