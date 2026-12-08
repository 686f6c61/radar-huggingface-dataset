# juiceking/urcarsvoice-qwen3-1.7b-v5

## Resumen

Ur-Cars-Voice AI (1.7B) es un ajuste fino del modelo Qwen3 1.7B de Alibaba, publicado por el usuario juiceking bajo licencia Apache 2.0. Está diseñado como asistente de diagnóstico a bordo para la aplicación Ur-Cars-Voice, una app móvil que interpreta códigos de avería OBD-II y lecturas en vivo del vehículo. El modelo se distribuye exclusivamente como archivo GGUF cuantizado a 4 bits (Q4_K_M) y se ejecuta de forma totalmente offline mediante llama.cpp, de modo que el teléfono puede responder preguntas sobre códigos de fallo sin enviar datos a un servicio en la nube.

Se trata de un modelo de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones), heredado íntegramente de la arquitectura de Qwen3 1.7B, sobre el que se ha aplicado un ajuste fino supervisado con prompts de diagnóstico del dominio automotriz (la variante interna denominada `v5-control`). El resultado es un modelo conversacional especializado y de muy bajo coste computacional, pensado para inferencia en dispositivo.

Su relevancia radica en dos factores: por un lado, demuestra el patrón de especialización de modelos pequeños para dominios verticales concretos; por otro, su propia model card reconoce que la evaluación interna no mostró mejoras frente al Qwen3 1.7B base en prompts sensibles a la seguridad, por lo que debe tratarse como un experimento y no como una herramienta de diagnóstico fiable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3 1.7B) |
| Parametros totales | 1.720.574.976 (aproximadamente 1,7 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3 1.7B, un transformer decoder-only denso de aproximadamente 1,7 mil millones de parámetros. No se dispone de información sobre la longitud de contexto nativa ni sobre innovaciones específicas de atención del modelo base en la documentación proporcionada. El ajuste fino se realizó sobre prompts de diagnóstico de Ur-Cars-Voice, en la variante interna `v5-control`, lo que sugiere un entrenamiento supervisado orientado a instrucciones del dominio automotriz.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El autor indica explícitamente que se trata de un ajuste experimental y que la evaluación interna no mostró que esta variante superase al Qwen3 1.7B base en prompts sensibles a la seguridad. El único artefacto publicado es la cuantización Q4_K_M (1,03 GB, SHA-256 `1edf248b...a23db4`), que la aplicación descarga por HTTPS y verifica antes de cargar, eliminando el archivo si el hash no coincide.

## Capacidades

- Generación de texto conversacional multi-turno en el dominio del diagnóstico automotriz.
- Interpretación de códigos de avería OBD-II y de lecturas en vivo del vehículo (según el propósito declarado del ajuste).
- Ejecución totalmente offline en dispositivo mediante llama.cpp.
- Integración con la app Ur-Cars-Voice a través de descarga verificada por SHA-256.
- Compatibilidad con endpoints según los tags del repositorio (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de códigos OBD-II en la app: el modelo responde preguntas del conductor sobre el significado de un código de fallo concreto sin conexión a internet, lo que encaja con su entrenamiento específico en prompts de diagnóstico.
- Explicación de lecturas en vivo: puede convertir valores de sensores (temperatura, revoluciones, voltaje) en explicaciones en lenguaje natural para usuarios no técnicos.
- Triaje inicial de averías: ofrece orientación informativa sobre posibles causas y pasos a seguir antes de acudir a un taller, siempre con el aviso de que no sustituye a un mecánico cualificado.
- Inferencia en dispositivos de gama media: al ocupar aproximadamente 1 GB en Q4_K_M, puede ejecutarse en teléfonos con 4-6 GB de RAM mediante llama.cpp, sin depender de conectividad.
- Escenarios con requisitos de privacidad: al no enviar datos a la nube, es adecuado para entornos donde la información del vehículo no debe salir del dispositivo.
- Prototipado de asistentes verticales: sirve como referencia para desarrolladores que quieran especializar un modelo pequeño en un dominio concreto y distribuirlo como GGUF verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que la evaluación interna no mostró que esta variante superase al Qwen3 1.7B base en prompts sensibles a la seguridad.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,0-1,5 GB para el archivo Q4_K_M, más overhead del runtime de llama.cpp.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta con 2 GB o más de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3050).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en teléfonos de gama media con suficiente RAM.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros runners compatibles con GGUF; no se publican pesos safetensors ni versiones para vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ur-Cars-Voice Qwen3 1.7B v5 | 1,7 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Ajuste vertical para OBD-II, experimental |
| Qwen/Qwen3-1.7B | 1,7 B | no disponible | safetensors, GGUF | Apache 2.0 | Modelo base generalista, sin especializar |
| Modelos pequenos de diagnostico automotriz | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas públicas comparables en la informacion disponible |

## Limitaciones y advertencias

- El autor reconoce que la evaluación interna no mostró mejora frente al modelo base en prompts sensibles a la seguridad; las respuestas son solo informativas y no sustituyen a un mecánico cualificado.
- Riesgo de alucinación relevante en un dominio donde una respuesta errónea puede tener consecuencias materiales o de seguridad.
- Solo se publica una cuantización Q4_K_M; no hay pesos en precisión completa ni otras cuantizaciones para evaluar el impacto de la cuantización.
- No se documentan idiomas soportados; el ajuste parece orientado a inglés según la model card.
- No se especifica la longitud de contexto efectiva del ajuste.
- El repositorio no registra descargas ni interacciones, lo que limita la validación comunitaria.
- Aunque la licencia es Apache 2.0, el uso en producción como herramienta de diagnóstico debería ir acompañado de avisos claros y validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/juiceking/urcarsvoice-qwen3-1.7b-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
