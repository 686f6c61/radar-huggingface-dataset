# gatito-labs/gatita-z2

## Resumen

Gatita-Z2 es un modelo de lenguaje de 4.319.009.280 parámetros (4,3B) desarrollado por Gatito Labs, orientado a razonamiento creativo, generación de código y diseño de interfaces frontend. Se distribuye bajo licencia Apache 2.0 y está construido sobre una arquitectura compatible con `llama` de 36 capas, con una ventana de contexto nativa de 262.144 tokens (256K) y soporte nativo de ChatML. Su propuesta central es maximizar la "inteligencia por token": el autor reporta una media de 193 tokens por tarea frente a los 1.545 de Qwen 3.5 4B, lo que reduce coste y latencia en despliegues locales.

El modelo incorpora tres niveles de razonamiento controlables (`none`, `low`, `max`) que se activan mediante el prompt de sistema (`reasoning: none|low|max`) o prefijos en línea (`/no_think`, `/think max`). El modo por defecto es `low`, que equilibra razonamiento y concisión; el modo `none` responde de forma directa sin usar etiquetas think, y `max` realiza borradores múltiples con verificación. El modelo se publica con cuantizaciones GGUF listas para Ollama, con un peso recomendado `Q6_K` de 3,55 GB que cabe en GPUs de consumo.

Es relevante ahora porque compite en la franja de modelos pequeños (3B-8B) con una eficiencia de tokens declarada muy superior a la de alternativas como Qwen 3.5 4B o Nanbeige 4.1 3B, y porque declara conocimiento técnico y mundial actualizado a 2025-2026, algo poco habitual en modelos de este tamaño. La información disponible proviene íntegramente de la model card del autor; no se han publicado resultados de benchmarks independientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer compatible con `llama`, 36 capas |
| Parámetros totales | 4.319.009.280 (4,3B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (256K nativos) |
| Tipos de cuantización | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, es, fr, de, zh, ja, ko, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (Ollama) |

## Arquitectura y entrenamiento

La model card describe una arquitectura transformer de 36 capas compatible con `llama`, con plantilla de chat nativa ChatML (`<|im_start|>`, `<|im_end|>`) y soporte de etiquetas think para el razonamiento intermedio. El modelo está diseñado para generar razonamiento conciso en un scratchpad interno, con tres niveles de esfuerzo controlables en tiempo de inferencia. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por preferencias.

La innovación destacada por el autor es la eficiencia de tokens y el control del razonamiento: el modo `none` produce respuestas directas (96 tokens/tarea de media según el autor), el modo `low` equilibra razonamiento y brevedad (193 tokens/tarea) y el modo `max` añade borradores múltiples y verificación (204 tokens/tarea). También se menciona un enfoque de "anti-slop UI & copywriting craft", orientado a evitar texto genérico y diseños de interfaz de baja calidad. No se documentan técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas SSM.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento controlable en tres niveles (`none`, `low`, `max`) mediante prompt de sistema o prefijos en línea.
- Generación de código con evaluación declarada en pruebas unitarias de Python ejecutadas en vivo.
- Razonamiento matemático y lógico.
- Diseño de interfaces frontend y redacción de copy con criterios anti-slop.
- Cumplimiento de restricciones estrictas tipo IFEval (múltiples restricciones en una misma instrucción).
- Conocimiento técnico y mundial declarado como actualizado a 2025-2026.
- Soporte multilingüe en ocho idiomas: inglés, español, francés, alemán, chino, japonés, coreano y portugués.
- Compatibilidad con text-generation-inference y endpoints compatibles según los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Asistentes de código en local: el modelo puede generar y verificar fragmentos de Python con pruebas unitarias ejecutadas, lo que permite integrarlo en entornos de desarrollo sin conexión y con requisitos de privacidad. Su tamaño de 4,3B y su cuantización Q6_K de 3,55 GB lo hacen viable en portátiles con GPU de 6-8 GB.
- Generación de UI y prototipos frontend: el modo `low` o `max` permite producir componentes de interfaz y copy con criterios anti-slop, útil para equipos de producto que necesitan borradores rápidos de pantallas y textos.
- Atención al cliente automatizada: con 256K tokens de contexto, el modelo puede mantener conversaciones multi-turno con historiales largos y documentación de producto adjunta, manteniendo coherencia sin truncar el contexto.
- Procesamiento de documentos largos: resumen, extracción y preguntas sobre contratos, informes o manuales técnicos de cientos de páginas en una sola pasada, gracias a la ventana de 262.144 tokens.
- Razonamiento matemático y lógico en entornos educativos: el modo `max` con borradores múltiples y verificación es adecuado para problemas de varios pasos donde la precisión importa más que la latencia.
- Despliegue en edge y dispositivos de consumo: la cuantización Q4_K_M de 2,67 GB permite ejecutar el modelo en GPUs de 4-6 GB o en portátiles, con Ollama como runtime, para tareas de generación de texto y código de baja latencia.
- Traducción y generación multilingüe: cubre ocho idiomas (en, es, fr, de, zh, ja, ko, pt), útil para equipos que necesitan un único modelo pequeño para localización de contenido.
- Automatización de tareas con restricciones estrictas: el rendimiento declarado en IFEval de múltiples restricciones lo hace apto para pipelines que exigen formato, longitud y condiciones concretas en la salida.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor. La evaluación se realizó de forma determinista (`temperature = 0.0`, `num_predict = 2048`) sobre 32 tareas no vistas, con pruebas unitarias de Python ejecutadas en vivo.

| Modelo | Tamaño | Overall | Core 4-pillar | Coding (exec) | Math & logic | UI & craft | Constraints | 2025-26 | Tok/tarea |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gatita-Z2 (`:max`, Q6_K) | 3,55 GB | 58,3% | 63,5% | 62,5% | 75,0% | 66,7% | 50,0% | 37,5% | 204 |
| Gatita-Z2 (`:latest`, Q6_K) | 3,55 GB | 56,7% | 61,5% | 62,5% | 75,0% | 58,3% | 50,0% | 37,5% | 193 |
| Gatita-Z2 (`:none`, Q6_K) | 3,55 GB | 35,8% | 38,5% | 37,5% | 50,0% | 50,0% | 16,7% | 25,0% | 96 |
| Gatita-Z1 (8B) | 4,50 GB | 53,3% | 60,4% | 75,0% | 50,0% | 66,7% | 50,0% | 25,0% | 281 |
| Qwen 3.5 (4B) | 3,30 GB | 50,0% | 56,2% | 87,5% | 37,5% | 50,0% | 50,0% | 25,0% | 1.545 |
| Gemma 4 (E4B) | 9,60 GB | 49,2% | 61,5% | 37,5% | 75,0% | 83,3% | 50,0% | 0,0% | 963 |
| Mistral (7B) | 4,40 GB | 48,3% | 57,3% | 62,5% | 50,0% | 83,3% | 33,3% | 12,5% | 264 |
| Llama 3.2 (3B) | 2,00 GB | 45,8% | 57,3% | 75,0% | 62,5% | 58,3% | 33,3% | 0,0% | 159 |
| Qwen 3 (4B) | 2,50 GB | 30,8% | 35,4% | 12,5% | 62,5% | 16,7% | 50,0% | 12,5% | 1.657 |
| Nanbeige 4.1 (3B) | 2,50 GB | 12,5% | 15,6% | 0,0% | 62,5% | 0,0% | 0,0% | 0,0% | 1.911 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La tabla anterior refleja la evaluación propia del autor y debe interpretarse con cautela al no ser independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,67 GB (Q4_K_M), 3,10 GB (Q5_K_M), 3,55 GB (Q6_K) y 4,59 GB (Q8_0), más el overhead del runtime y de la caché KV, que crece con el contexto utilizado.
- GPU recomendadas: cualquier GPU con 6-8 GB o más de VRAM para las cuantizaciones recomendadas; A100, H100, L40S o RTX 4090 para despliegues de mayor concurrencia o contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB (RTX 3060, RTX 4060, RTX 2070) con Q4_K_M o Q6_K; también en portátiles con GPU integrada de gama alta si se usa Q4_K_M.
- Opciones de despliegue: Ollama (`gatitolabs/gatita-z2`, `:none`, `:max`), llama.cpp con los GGUF publicados, transformers con los pesos safetensors, y text-generation-inference según los tags del repositorio. vLLM no se menciona en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor reporta 193 tokens/tarea de media en modo `low`, lo que reduce el tiempo total de generación frente a modelos que consumen más de 1.500 tokens por tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall (autor) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Gatita-Z2 | 4,3B | 256K | 58,3% (`:max`) | Apache 2.0 | Hugging Face, Ollama |
| Qwen 3.5 (4B) | 4B | no disponible | 50,0% | no disponible en la información | Hugging Face |
| Llama 3.2 (3B) | 3B | no disponible | 45,8% | Llama license | Hugging Face, Ollama |
| Gemma 4 (E4B) | ~4B efectivos | no disponible | 49,2% | Gemma license | Hugging Face |

La comparativa se basa en la evaluación propia del autor y no en benchmarks independientes. Gatita-Z2 declara la ventana de contexto más amplia de la tabla (256K) y la licencia Apache 2.0, más permisiva que las licencias de Llama y Gemma. En eficiencia de tokens, el autor sitúa a Gatita-Z2 en 193 tokens/tarea frente a 1.545 de Qwen 3.5 4B y 1.657 de Qwen 3 4B.

## Limitaciones y advertencias

- Los benchmarks son internos del autor (32 tareas propias, evaluación determinista) y no han sido verificados de forma independiente; deben tomarse como orientativos.
- No se documentan sesgos conocidos, pero al ser un modelo pequeño entrenado por un laboratorio pequeño, es probable que presente sesgos culturales y lingüísticos no evaluados; no hay información disponible al respecto.
- Riesgo de alucinación inherente a modelos de 4,3B, especialmente en el modo `none`, que elimina el razonamiento intermedio y reduce la precisión (35,8% overall frente a 58,3% en `:max`).
- El conocimiento declarado como actualizado a 2025-2026 no está verificado de forma independiente; la fecha de creación del repositorio (2026-12-10) es coherente con esa afirmación, pero no hay evidencia externa.
- El rendimiento en idiomas distintos del inglés no está cuantificado en la información disponible; los ocho idiomas declarados no implican calidad homogénea.
- El contexto de 256K requiere memoria adicional para la caché KV; en GPUs de consumo el contexto práctico será mucho menor que el máximo declarado.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modelo tiene pocas descargas (238) y likes (2), lo que indica una adopción limitada y escasa validación por parte de la comunidad.
- No se documenta soporte explícito de tool calling ni de flujos de agentes; verificar antes de usarlo en pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/gatito-labs/gatita-z2
- Gatito Labs: https://gatito.tech
- Gatita Ask: https://gatita.tech
- Gatita Search: https://search.gatita.tech
- Gatita News: https://news.gatita.tech
- Gatita API: https://gatita.tech/api
- Repositorio de benchmarks (imágenes): https://github.com/gatitotech/gatita/tree/main/assets/benchmarks/gatita-z2
