# EnCurryAge/OPD-MIA-xLAM-Qwen3-1.7B

## Resumen

OPD-MIA-xLAM-Qwen3-1.7B es un modelo derivado de la familia Qwen3, publicado por el usuario EnCurryAge en Hugging Face. Se distribuye como un checkpoint de 1.720.574.976 parámetros en formato safetensors (aproximadamente 3,5 GB de repositorio), lo que corresponde al tamaño de 1,7B de la familia Qwen3. La nomenclatura del identificador sugiere un ajuste fino o una variante orientada a tareas concretas (los segmentos "OPD", "MIA" y "xLAM" apuntan a posibles propósitos de function calling o agentes, dado que xLAM es una familia conocida de modelos para tool use), aunque la model card no aporta ninguna descripción funcional.

El modelo hereda la licencia Apache 2.0 de la familia Qwen3, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución habituales. Es relevante por su tamaño reducido, que lo hace desplegable en hardware de consumo, pero la ausencia total de documentación técnica, datos de entrenamiento, benchmarks y descripción de capacidades limita seriamente su evaluación previa a producción.

No se dispone de información sobre el pipeline declarado, los idiomas soportados ni la metodología de entrenamiento. Cualquier uso en producción debería ir precedido de una evaluación empírica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3, segun el identificador; no confirmado en la model card) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura, los datos de entrenamiento ni el proceso de ajuste. Por el identificador y el recuento de parámetros, se trata presumiblemente de un transformer decoder-only de la familia Qwen3 con 1,7B de parámetros, pero no hay confirmación oficial en la información disponible. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

El segmento "xLAM" del nombre sugiere una posible especialización en function calling o agentes, y "MIA" podría referirse a un benchmark o tarea concreta, pero son inferencias no verificadas. No se documenta ninguna innovación técnica (atención lineal, decodificación especulativa, modo thinking, etc.).

## Capacidades

- Generación de texto: capacidad esperable por herencia de Qwen3, no verificada en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: posible por la referencia "xLAM" en el nombre, pero no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación en investigación: el tamaño de 1,7B permite ejecutar el modelo en una GPU de consumo para estudiar su comportamiento frente a la base Qwen3 y detectar qué ha modificado el ajuste.
- Pruebas de function calling en prototipos: si la referencia "xLAM" se confirma, podría emplearse para validar pipelines de tool use en entornos de desarrollo antes de escalar a modelos mayores.
- Generación de texto en local: con cuantización a 4 bits cabría en GPUs de 8 GB, útil para prototipos de asistentes sin conexión.
- Fine-tuning posterior: al ser Apache 2.0 y de tamaño reducido, sirve como base para ajustes específicos de dominio con recursos limitados.
- Evaluación comparativa de variantes: útil para medir el impacto de ajustes comunitarios sobre la base Qwen3 en tareas concretas.
- Docencia y demos: su huella de memoria reducida facilita desplegarlo en talleres o notebooks con GPU modesta.

En todos los casos, la falta de documentación obliga a validar el comportamiento antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa de 5-6 GB en total).
- VRAM estimada en cuantización 4 bits: alrededor de 1 GB para pesos, con un total práctico de 2-3 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) para FP16; GPUs de datacenter (A100, H100) no son necesarias por el tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 8 GB o más; en 4 bits incluso en GPUs de 6-8 GB.
- Opciones de despliegue: transformers, vLLM, llama.cpp u Ollama requerirían conversión a GGUF (no se publican pesos GGUF en el repo); TGI también sería viable tras convertir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OPD-MIA-xLAM-Qwen3-1.7B | 1,72B | no disponible | Apache 2.0 | Hugging Face, safetensors |
| Qwen3-1.7B (base oficial) | 1,7B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente documentado |
| xLAM-1B / xLAM-7B (Salesforce) | 1B / 7B | no disponible en esta ficha | según variante | Hugging Face, orientados a function calling |
| Llama 3.2 1B | 1,24B | 128K (según documentación oficial de Meta) | Llama 3.2 Community License | Hugging Face, muy documentado |

La comparación es limitada porque no se dispone de datos de rendimiento del modelo evaluado ni de su contexto real.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay información sobre entrenamiento, datos, sesgos ni evaluación.
- Riesgo elevado de alucinación y comportamiento impredecible al no conocerse el proceso de alineamiento.
- No se documentan sesgos conocidos; deben evaluarse empíricamente antes de cualquier despliegue.
- Contexto e idiomas no confirmados: no asumir capacidades multilingües ni ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero la falta de garantías del autor traslada todo el riesgo al usuario.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria.
- Si se usa como base para fine-tuning, conviene verificar que los pesos cargan correctamente y que el tokenizador coincide con Qwen3.

## Enlaces

- Hugging Face: https://huggingface.co/EnCurryAge/OPD-MIA-xLAM-Qwen3-1.7B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
