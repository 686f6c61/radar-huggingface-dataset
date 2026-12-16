# luyijajajja/thesis-review-qwen3-1.7b-v3-webllm

## Resumen

`luyijajajja/thesis-review-qwen3-1.7b-v3-webllm` es un ajuste fino mediante LoRA del modelo Qwen3 1.7B, desarrollado por el usuario luyijajajja, orientado a explicar anotaciones de revisión de tesis dentro de una aplicación web denominada "论文审阅工作台" (mesa de trabajo de revisión de tesis). El modelo está pensado para ejecutarse en el navegador del usuario mediante WebLLM y MLC, con pesos cuantizados en formato q4f16_1, lo que permite inferencia local sobre WebGPU sin servidor.

El paquete integra la tercera ronda de anotaciones LoRA fusionada en los pesos base y convertida a MLC para su uso directo en la aplicación web. Su función concreta es explicar anotaciones ya existentes: la comprobación de formato, la localización de evidencias y la corrección de notas al pie quedan delegadas a reglas de la propia aplicación, no al modelo. El autor advierte explícitamente de que el entrenamiento de la tercera ronda aún produce errores en unidades de interlineado, posición de paréntesis y alcance de las evidencias.

Es relevante como ejemplo de ajuste fino pequeño y desplegable en cliente (1.7B parámetros, cuantización de 4 bits, ejecución en WebGPU), aunque su alcance es muy específico y su madurez limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3 1.7B) |
| Parametros totales | 1.7B (heredados del modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLC q4f16_1 (4 bits, pesos float16 en las capas no cuantizadas) |
| Idiomas soportados | zh (chino); no se declaran otros |
| Licencia | apache-2.0 |
| Formato de pesos | MLC (pesos convertidos para WebLLM); el repo pesa 1.0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3 1.7B, un transformer denso de 1.700 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA, descrito por el autor como "tercera ronda de anotaciones" (第三轮批注 LoRA), cuyos adaptadores se fusionaron en los pesos del modelo base. Posteriormente, los pesos fusionados se convirtieron al formato MLC con cuantización q4f16_1 para su ejecución en WebLLM sobre WebGPU.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. La única innovación destacable documentada es el pipeline de despliegue: fusión de LoRA, conversión a MLC y cuantización q4f16_1 para inferencia en navegador, lo que reduce el requisito de infraestructura a un cliente con WebGPU.

## Capacidades

- Generación de texto conversacional en chino, orientada a explicar anotaciones de revisión de tesis.
- Explicación de anotaciones existentes: el modelo interpreta y describe comentarios de revisión, no los genera desde cero.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al chino según la etiqueta `language: zh`; no se declaran otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Explicación de anotaciones en un editor de tesis: el modelo recibe el texto de una anotación y devuelve una explicación en chino para el autor del documento; es adecuado porque el ajuste LoRA se entrenó específicamente sobre ese tipo de tarea.
- Asistencia integrada en el navegador: al ejecutarse con WebLLM sobre WebGPU, el modelo puede ofrecer explicaciones sin enviar el manuscrito a un servidor, lo que resulta útil para documentos confidenciales o no publicados.
- Revisión de manuscritos en entornos sin conectividad o con requisitos de privacidad: la cuantización q4f16_1 y el tamaño de 1.0 GB permiten descargar y cachear el modelo una sola vez en el cliente.
- Prototipado de flujos de revisión académica: el modelo sirve como componente de explicación dentro de una aplicación mayor que aplica reglas de formato, localización de evidencias y corrección de notas al pie.
- Evaluación de ajustes LoRA pequeños para tareas de nicho: el paquete documenta un pipeline completo (LoRA fusionado, conversión MLC, cuantización) replicable para otros dominios.
- Formación y demostraciones de inferencia en cliente: útil para mostrar a desarrolladores cómo desplegar un modelo de 1.7B en navegador con WebGPU sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 1.0 GB en formato MLC q4f16_1, por lo que el modelo cabe holgadamente en memoria de GPU de consumo.
- GPU recomendadas: no disponibles en la documentación; el requisito funcional es soporte de WebGPU en el navegador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con WebGPU y al menos ~2 GB de memoria disponible, aunque no se documenta una lista concreta.
- Opciones de despliegue: WebLLM (MLC) en navegador con WebGPU; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luyijajajja/thesis-review-qwen3-1.7b-v3-webllm | 1.7B | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible en esta ficha | benchmarks públicos del autor del modelo base | apache-2.0 | Hugging Face |
| Otros ajustes LoRA de Qwen3 1.7B para WebLLM | 1.7B | no disponible | no disponible | variable | Hugging Face |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de otros ajustes equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de errores conocidos en la tercera ronda de entrenamiento: unidades de interlineado, posición de paréntesis y alcance de las evidencias.
- El modelo está diseñado para explicar anotaciones existentes; no debe usarse como generador autónomo de revisiones ni como sustituto de las reglas de la aplicación.
- El idioma declarado es únicamente chino; el rendimiento en castellano u otros idiomas no está documentado.
- No se documenta la longitud de contexto soportada, lo que impide planificar su uso con manuscritos largos.
- Riesgo de alucinación no cuantificado; el autor recomienda contrastar las explicaciones con las reglas de la aplicación y el manuscrito original.
- Licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial, pero el paquete no incluye garantías ni evaluación independiente.
- El repositorio presenta 0 descargas y 0 likes, sin evidencia de uso en producción ni validación por terceros.
- Al ser un ajuste muy específico de dominio, su generalización fuera de la tarea de revisión de tesis es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luyijajajja/thesis-review-qwen3-1.7b-v3-webllm
- Modelo base Qwen3 1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Aplicación web "论文审阅工作台": https://luyi210.github.io/thesis-review/
