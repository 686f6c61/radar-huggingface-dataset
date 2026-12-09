# local-factories/judge-gguf

## Resumen

judge-gguf es un repositorio espejo publicado por el usuario local-factories en Hugging Face. No se trata de un modelo entrenado por el autor, sino de una copia byte a byte (mismo SHA-256) de ficheros GGUF publicados por terceros, alojados aquí únicamente como mirror de descarga. El contenido concreto es una cuantización Q4_K_M del modelo Qwen3.5-9B, junto con el proyector multimodal `mmproj-F16.gguf`, procedentes de la conversión GGUF de Unsloth sobre el modelo original del equipo Qwen (Alibaba Cloud).

El interés del repositorio es, por tanto, logístico: facilita la descarga de una cuantización de 9B parámetros en formato GGUF lista para usar con llama.cpp, Ollama u otros motores compatibles, con licencia Apache-2.0. Al no haber pipeline declarado ni model card propia más allá de la tabla de trazabilidad, cualquier evaluación técnica debe remitirse al modelo original Qwen3.5-9B.

La relevancia es limitada y acotada: sirve como punto de descarga alternativo, pero no aporta ninguna modificación, ajuste fino ni conversión propia. El autor declara explícitamente que no ha reentrenado, convertido ni editado nada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3.5-9B, no documentada en este repositorio) |
| Parametros totales | 9B (según el nombre del fichero Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (fichero principal); proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3.5-9B-Q4_K_M.gguf`, `mmproj-F16.gguf`) |

## Arquitectura y entrenamiento

No hay información sobre arquitectura ni entrenamiento en este repositorio. El autor indica que los ficheros son copias sin modificar de la conversión GGUF de Unsloth sobre Qwen3.5-9B, por lo que la arquitectura corresponde a la del modelo original de Qwen (Alibaba Cloud), no descrita aquí. No se documentan tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO.

La única innovación técnica atribuible al repositorio es la inclusión del proyector multimodal `mmproj-F16.gguf`, que habilita capacidades de visión en el modelo base al cargarse junto con el GGUF principal en motores compatibles. No hay más detalles técnicos disponibles.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo Qwen3.5-9B subyacente; no verificadas en este repositorio.
- Capacidades multimodales: la presencia de `mmproj-F16.gguf` sugiere soporte de entrada de imagen, aunque no se detalla en la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local con llama.cpp: cargar `Qwen3.5-9B-Q4_K_M.gguf` en llama.cpp para inferencia en CPU o GPU consumer, aprovechando la cuantización Q4_K_M para reducir requisitos de memoria.
- Inferencia con Ollama: importar el GGUF como modelo local para prototipado rápido de aplicaciones de texto sin depender de servicios en la nube.
- Pruebas de capacidades multimodales: cargar el GGUF principal junto con `mmproj-F16.gguf` en motores que soporten proyectores multimodales para experimentar con entrada de imagen.
- Mirror de descarga en entornos con restricciones: usar este repositorio como fuente alternativa cuando el acceso al repositorio original de Unsloth esté limitado.
- Evaluación comparativa de cuantizaciones: servir como punto de partida para medir la pérdida de calidad de Q4_K_M frente a otras cuantizaciones del mismo modelo base.
- Integración en pipelines de CI para pruebas de regresión: descargar el GGUF y ejecutar baterías de prompts fijos para detectar cambios de comportamiento entre versiones del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 9B en Q4_K_M es habitual moverse en el rango de 5-7 GB de pesos, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: llama.cpp y Ollama son los motores habituales para GGUF; el soporte de vLLM o TGI no está documentado aquí.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| judge-gguf (Qwen3.5-9B Q4_K_M) | 9B | no disponible | Apache-2.0 | GGUF | Hugging Face (mirror) |
| unsloth/Qwen3.5-9B-GGUF | 9B | no disponible | Apache-2.0 | GGUF | Hugging Face (original) |
| Modelo base Qwen3.5-9B | 9B | no disponible | Apache-2.0 | safetensors (presumible) | Hugging Face |

La comparativa relevante es con el repositorio original de Unsloth, del que este es copia idéntica, y con el modelo base de Qwen. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- Este repositorio no es un modelo propio: es un mirror de ficheros de terceros, sin garantías adicionales más allá de las del licenciante original.
- No hay model card técnica propia: la información sobre arquitectura, contexto, idiomas y capacidades debe consultarse en el repositorio de Qwen3.5-9B o en la conversión de Unsloth.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo en precisión completa; el impacto concreto no está documentado aquí.
- Riesgo de alucinación: inherente al modelo base; no evaluado en este repositorio.
- Sesgos: no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero el autor del mirror declara no estar afiliado ni respaldado por los creadores originales.
- Fecha de creación del repositorio: 2026-12-09, sin actualizaciones posteriores registradas; conviene verificar la vigencia frente al repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-factories/judge-gguf
- Repositorio original de la conversión GGUF: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Modelo base (equipo Qwen, Alibaba Cloud): no disponible en la información proporcionada.
