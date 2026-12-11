# bdubxdev/Qwen3.8-4b-Max-Distill-MCFT-GGUF

## Resumen

Qwen3.8-4b-Max-Distill-MCFT-GGUF es una distribucion en formato GGUF de un ajuste fino del modelo Qwen3.5-4B, publicada por el usuario bdubxdev bajo la etiqueta "MotorClaw FineTune" (MCFT). El modelo base es el Qwen3.5-4B de Unsloth, sobre el que se ha aplicado un ajuste fino supervisado utilizando el dataset de destilacion qwen3.8-max-distillation-50k del autor r0b0tlab. El resultado se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y herramientas compatibles.

El modelo conserva la naturaleza multimodal del base, incluyendo un proyector de vision independiente (mmproj) para tareas de imagen y texto. Con 4.326.350.848 parametros totales (aproximadamente 4,3 mil millones), se posiciona en el segmento de modelos pequenos, aptos para hardware de consumo. La ventana de contexto por defecto es de 131.072 tokens, ampliable hasta 262.144 segun la model card.

La relevancia de esta publicacion radica en su orientacion practica: ofrece cuantizaciones listas para usar (desde F16 hasta Q3_K_M) y una integracion directa con llama.cpp mediante el flag `--jinja` y el cliente multimodal `llama-mtmd-cli`. No obstante, la informacion sobre licencia, idiomas y resultados de benchmarks es limitada en la model card, lo que condiciona su evaluacion en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), multimodal con proyector de vision |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens por defecto; ampliable a 262.144 |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (incluye mmproj F16 para vision) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura del Qwen3.5-4B, un transformer denso de aproximadamente 4,3 mil millones de parametros con soporte multimodal mediante un proyector de vision separado (mmproj). La distribucion GGUF ha sido generada con Unsloth, herramienta que facilita la conversion y cuantizacion de pesos para llama.cpp. El ajuste fino MCFT se ha realizado sobre el dataset qwen3.8-max-distillation-50k, un conjunto de destilacion de 50.000 muestras publicado por r0b0tlab.

No se especifican en la model card el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones tecnicas adicionales mas alla de la conversion a GGUF y la preservacion del proyector de vision para inferencia multimodal. La nomenclatura "Distill" sugiere un proceso de destilacion de conocimiento, pero no se aportan detalles metodologicos.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Razonamiento y respuesta a instrucciones (modelo ajustado por instrucciones).
- Capacidades multimodales de vision y lenguaje mediante el proyector mmproj (cliente `llama-mtmd-cli`).
- Compatibilidad con plantillas de chat mediante el flag `--jinja` de llama.cpp.
- Soporte de contexto largo (131.072 tokens por defecto, hasta 262.144).
- Inferencia local en CPU y GPU a traves de llama.cpp y llama-cpp.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con contexto largo gracias a su ventana de 131.072 tokens, adecuado para despliegues en estaciones de trabajo sin conexion a la nube.
- Analisis de documentos extensos: con contexto ampliable a 262.144 tokens, permite resumir o extraer informacion de informes, contratos o articulos largos en una sola pasada.
- Procesamiento de imagenes con descripcion textual: mediante el proyector mmproj y `llama-mtmd-cli`, se puede usar para captioning, respuesta a preguntas sobre imagenes o extraccion de datos de capturas y fotografias.
- Prototipado rapido en llama.cpp: las cuantizaciones Q4_K_M (2,8 GB) y Q5_K_M (3,2 GB) permiten ejecutar el modelo en tarjetas de 8-10 GB, ideal para pruebas de concepto y desarrollo local.
- Educacion y experimentacion: su tamano reducido y su formato GGUF lo hacen apropiado para entornos docentes donde se ensena inferencia de LLM en hardware asequible.
- Chatbot de soporte en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.
- Generacion de contenido asistida por imagen: combinando texto e imagen, puede redactar descripciones de producto o resenas a partir de fotografias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion:
  - F16 (8,1 GB): requiere al menos 10-12 GB de VRAM para inferencia comoda.
  - Q8_0 (4,6 GB): aproximadamente 6-8 GB de VRAM.
  - Q6_K (3,6 GB): aproximadamente 5-6 GB de VRAM.
  - Q5_K_M (3,2 GB): aproximadamente 4,5-5,5 GB de VRAM.
  - Q4_K_M (2,8 GB): aproximadamente 4-5 GB de VRAM; recomendado como opcion equilibrada.
  - Q3_K_M (2,4 GB): aproximadamente 3,5-4,5 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para mayores contextos y throughput.
- Cabe en GPU de consumo: si, desde Q3_K_M en tarjetas de 4-6 GB y Q4_K_M/Q5_K_M en tarjetas de 8-10 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), llama-cpp-python, Ollama y otros frontends compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-4b-Max-Distill-MCFT-GGUF | 4,3 B | 131.072 (hasta 262.144) | Si (mmproj) | no disponible | GGUF |
| Qwen3.5-4B (base, Unsloth) | ~4 B | no disponible en esta ficha | Si | no disponible | GGUF |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | No | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B Instruct | 3,2 B | 131.072 | No | Llama 3.2 Community License | safetensors, GGUF |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento del modelo evaluado para contrastar benchmarks con las alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen3.5-4B y del dataset de destilacion antes de usarlo en produccion.
- Idiomas soportados no documentados: se desconoce el grado de cobertura multilingue y la calidad en castellano.
- Riesgo de alucinacion inherente a modelos de 4 B de parametros, especialmente en tareas de razonamiento complejo o datos factuales.
- El ajuste fino con un dataset de destilacion de 50.000 muestras puede introducir sesgos o estilos propios del dataset; no se documenta la composicion ni el filtrado.
- La model card mezcla nombres ("Qwen3.8-Max-4B", "Qwen3.5-4B") y no aclara la relacion exacta con el modelo base, lo que dificulta la trazabilidad.
- No se documentan capacidades de tool calling ni modos de razonamiento extendido; conviene validarlas experimentalmente antes de integrarlas en agentes.
- El contexto de 131.072 tokens puede degradar la calidad en las posiciones mas lejanas; se recomienda evaluar el rendimiento real con pruebas propias.
- El tamano del repositorio (51 GB) implica descargas considerables; conviene seleccionar solo el archivo de cuantizacion necesario.
- Sin resultados de benchmarks publicados, la evaluacion comparativa con alternativas queda pendiente de pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bdubxdev/Qwen3.8-4b-Max-Distill-MCFT-GGUF
- Modelo base (Unsloth Qwen3.5-4B-GGUF): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Dataset de ajuste fino: https://huggingface.co/datasets/r0b0tlab/qwen3.8-max-distillation-50k
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- llama.cpp: no disponible en la model card (referencia generica: https://github.com/ggml-org/llama.cpp)
