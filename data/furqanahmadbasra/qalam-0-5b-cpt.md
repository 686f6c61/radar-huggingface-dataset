# furqanahmadbasra/qalam-0.5b-cpt

## Resumen
Qalam-0.5B CPT es un modelo de lenguaje base de 494 millones de parámetros derivado de Qwen/Qwen2.5-0.5B mediante un proceso de preentrenamiento continuado (continual pre-training) centrado en urdu. Lo desarrolla el usuario de Hugging Face furqanahmadbasra y se distribuye bajo licencia Apache 2.0.

El objetivo del modelo es adaptar un transformer pequeño ya entrenado en inglés y chino al urdu, manteniendo al mismo tiempo competencia en inglés. Para ello se aplicó un ajuste LoRA de rango 32 con alpha 64 sobre 50 millones de tokens (75 % urdu y 25 % inglés procedente de FineWeb-Edu), con posterior fusión de los pesos en el modelo base.

El resultado declarado es una reducción de la perplejidad de validación en urdu de 12,602 a 4,412 (−65,0 %) y de la perplejidad de test de 12,202 a 4,482, con un impacto mínimo en inglés (de 13,453 a 13,702 en validación). Es relevante como ejemplo de especialización lingüística de bajo coste sobre modelos de menos de 1 B de parámetros, aunque no se ha publicado ningún tipo de evaluación generativa (benchmarks downstream) y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (heredada de Qwen/Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (no especificada en la model card; hereda la del modelo base) |
| Tipos de cuantizacion | No disponible oficialmente; los pesos safetensors admiten cuantizacion posterior con formatos estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | Urdu (ur), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repositorio: 1,0 GB) |

## Arquitectura y entrenamiento
El modelo mantiene la arquitectura del Qwen2.5-0.5B de Alibaba: un transformer denso con normalización RMSNorm, atención con RoPE y proyecciones QKV con sesgo. No se ha modificado la arquitectura; el ajuste se realizó mediante LoRA con rango 32 y alpha 64, que posteriormente se fusionó en los pesos base, de forma que la inferencia no requiere adaptadores adicionales.

El entrenamiento consistió en un preentrenamiento continuado sobre 50 millones de tokens con una mezcla del 75 % urdu y del 25 % inglés procedente del corpus FineWeb-Edu. No se documenta ningún ajuste posterior con RLHF, DPO o instrucciones, ni se especifican hiperparámetros más allá del rango y alpha del LoRA. Las métricas de perplejidad declaradas (urdu: 12,602 → 4,412 en validación; 12,202 → 4,482 en test; inglés: 13,453 → 13,702 en validación) son el único indicador de calidad publicado.

## Capacidades
- Generación de texto en urdu e inglés, en modo base (continuación de texto sin formato conversacional).
- Modelado de lenguaje de próxima palabra y completado de texto en ambos idiomas.
- Mejora significativa de la modelización del urdu frente al modelo original, según las métricas de perplejidad declaradas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso; al ser un modelo base sin ajuste de instrucciones, no está entrenado para seguir directrices.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas a los dos idiomas declarados en los metadatos (urdu e inglés).

## Casos de uso
- Completado de texto y redacción asistida en urdu: el modelo puede utilizarse como generador de continuaciones en aplicaciones de escritura, dado que su perplejidad en urdu se ha reducido un 65 % respecto a Qwen2.5-0.5B; se recomienda usarlo con prompts informativos en lugar de instrucciones directas.
- No disponible para chat conversacional directo: al tratarse de un modelo base sin ajuste de instrucciones, el uso en diálogo requeriría un ajuste SFT posterior.
- Fine-tuning específico de dominio en urdu: sirve como punto de partida para adaptar a dominios concretos (legal, noticias, educación) gracias a que su vocabulario y representaciones están mejor alineados con el urdu que el modelo base original.
- Experimentación en investigación sobre especialización lingüística de bajo coste: el repositorio documenta el coste en tokens (50 M) y el rango de LoRA (32), lo que permite reproducir el proceso de preentrenamiento continuado sobre modelos de 0,5 B.
- Clasificación y puntuación de texto en urdu: un modelo de lenguaje con perplejidad reducida puede emplearse para calcular probabilidades de secuencia y construir clasificadores por perplejidad sin entrenamiento adicional.
- Despliegue en entornos con recursos muy limitados: con 494 millones de parámetros cabe en GPU de consumo de gama media y en CPU con cuantización, lo que permite análisis lingüístico de urdu en dispositivos locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas proporcionadas son de perplejidad:

| Metrica | Antes (Qwen2.5-0.5B) | Despues (Qalam-0.5B CPT) |
|---|---|---|
| Perplejidad urdu (validacion) | 12,602 | 4,412 |
| Perplejidad urdu (test) | 12,202 | 4,482 |
| Perplejidad ingles (validacion) | 13,453 | 13,702 |

## Requisitos de hardware
- VRAM estimada para inferencia: con pesos en safetensors de ~1 GB en fp16/bf16, unos 1,2-1,5 GB de VRAM; en cuantización de 8 bits, en torno a 0,6-0,8 GB; en 4 bits, aproximadamente 0,4-0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16 (por ejemplo, RTX 3050, RTX 4060, RTX 4090); en entornos de servidor no se requiere ni A100 ni H100, aunque podrían utilizarse para lotes grandes.
- Cabe en GPU de consumo: sí, en toda GPU de consumo moderna con 4 GB o más de VRAM; con cuantización en 4 bits puede ejecutarse en GPUs de 4 GB y en CPU.
- Opciones de despliegue: transformadores estándar de Hugging Face (compatible con Qwen2), llama.cpp y Ollama tras conversión a GGUF, vLLM y TGI para servido en servidor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque linguistico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qalam-0.5B CPT | 494 M | No disponible | Urdu e ingles (base) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-0.5B | 494 M | No disponible | Multilingue (mas de 29 idiomas, incluido urdu) | Apache 2.0 | Hugging Face, ampliamente validado |
| Otros modelos de < 1 B especializados en urdu | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- No se han publicado evaluaciones downstream (razonamiento, código, comprensión lectora); la única evidencia son las métricas de perplejidad, que no garantizan buena calidad generativa.
- Al ser un modelo base sin ajuste de instrucciones, no sigue órdenes ni mantiene conversaciones estructuradas.
- La cobertura lingüística declarada se reduce a urdu e inglés; los metadatos de idioma no incluyen castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías ni filtros de seguridad, por lo que cualquier despliegue en producción debe añadir su propia revisión de contenido.
- El inglés empeora ligeramente en perplejidad de validación (de 13,453 a 13,702), lo que sugiere una posible pérdida de capacidades parciales en ese idioma tras el preentrenamiento continuado.
- La model card no detalla la longitud de contexto utilizable ni el comportamiento con secuencias largas, por lo que estos datos deben verificarse antes de usos que dependan de ventanas extensas.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- Repositorio sin descargas ni likes en el momento de la consulta; no se documenta mantenimiento posterior al 26 de diciembre de 2026.

## Enlaces
- [Modelo en Hugging Face: furqanahmadbasra/qalam-0.5b-cpt](https://huggingface.co/furqanahmadbasra/qalam-0.5b-cpt)
- [Modelo base: Qwen/Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B)
- Corpus FineWeb-Edu: no se proporciona enlace en la información disponible.
- Paper, blog o demo: no disponible.
