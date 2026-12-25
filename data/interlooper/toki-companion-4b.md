# Interlooper/toki-companion-4b

## Resumen

`Interlooper/toki-companion-4b` es un modelo de lenguaje conversacional publicado por el usuario Interlooper en Hugging Face, distribuido en formatos ONNX y GGUF y marcado como compatible con endpoints. El nombre comercial sugiere un modelo de tipo "companion" de aproximadamente 4B de parámetros, aunque los metadatos del Hub indican un total de 1.881.825.088 parámetros (~1,88B) en los pesos registrados, lo que apunta a un modelo compacto de la familia 1-2B o a un repositorio que contiene solo parte de los pesos.

El repositorio ocupa 10,5 GB, un tamaño desproporcionado para un modelo de menos de 2B en precisión completa, lo que es coherente con la presencia de múltiples cuantizaciones GGUF y exportaciones ONNX duplicadas. El modelo está etiquetado como conversacional y aparece asociado a un caso de uso de acompañamiento o chat, sin documentación técnica publicada en la información disponible.

Su relevancia es limitada pero práctica: al ofrecer GGUF y ONNX, es desplegable en entornos de inferencia locales (llama.cpp, Ollama, ONNX Runtime) y en endpoints compatibles con la API de OpenAI, lo que facilita su integración en aplicaciones de chat ligero. No obstante, la ausencia de model card, licencia e idiomas declarados obliga a tratar cualquier uso en producción con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como conversacional; no se especifica transformer, MoE ni híbrida) |
| Parametros totales | 1.881.825.088 (~1,88B) según metadatos del Hub; el nombre indica "4b" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en detalle; el repo incluye formato GGUF, que habitualmente implica cuantizaciones Q4/Q5/Q8, pero no se enumeran |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX y GGUF (según tags del Hub); no se confirma safetensors |
| Tamano del repositorio | 10,5 GB |
| Pipeline | no disponible |
| Descargas | 1.367 |
| Likes | 0 |
| Fecha de creacion | 2026-12-22 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la información disponible. El modelo no incluye model card descriptiva, por lo que se desconoce si emplea un transformer decoder-only estándar, una variante con atención lineal, un diseño híbrido o cualquier otra innovación. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT.

La única evidencia estructural proviene de los metadatos: el recuento de parámetros (1.881.825.088) y la presencia de exportaciones ONNX y GGUF. La discrepancia entre el sufijo "4b" del nombre y el recuento real (~1,88B) no se explica en la documentación; podría deberse a que el repositorio almacena una versión podada, a un error de nomenclatura o a que los pesos registrados corresponden a un componente parcial del modelo. Cualquier afirmación sobre su arquitectura o proceso de entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que el modelo está orientado a diálogo multi-turno, aunque no se detalla el formato de prompt ni el template de chat.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse a través de infraestructura compatible con la API de OpenAI (mensajes con roles system/user/assistant).
- Despliegue en formatos ligeros: la disponibilidad de GGUF y ONNX permite inferencia en CPU, GPU de consumo y entornos embebidos mediante llama.cpp, Ollama o ONNX Runtime.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Razonamiento multi-paso y agentes: no disponible; no se documenta.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Visión, audio o modo de razonamiento explícito: no disponible; no se mencionan.

## Casos de uso

- Chat de acompañamiento en local: el modelo puede ejecutarse en un portátil o mini-PC mediante GGUF con llama.cpp u Ollama para mantener conversaciones de carácter afectivo o de compañía, dado su tamaño reducido (~1,88B) y su orientación conversacional declarada.
- Asistente de escritorio offline: al distribuirse en ONNX, puede integrarse en aplicaciones de escritorio (Electron, Tauri) con ONNX Runtime para ofrecer un asistente sin conexión y sin coste de API.
- Prototipado rápido de interfaces conversacionales: el tag `endpoints_compatible` permite conectarlo a clientes que hablan el protocolo de OpenAI (por ejemplo, librerías `openai` en Python) para validar flujos de chat antes de migrar a un modelo mayor.
- Servicio de chat de bajo coste en CPU: con cuantización GGUF de 4 bits, un modelo de ~1,88B ocupa del orden de 1-1,5 GB en memoria, lo que permite desplegarlo en contenedores sin GPU para cargas de baja concurrencia.
- Filtrado o respuesta en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, es apto para escenarios donde los datos del usuario no pueden salir de la infraestructura propia.
- Base para fine-tuning ligero: su tamaño compacto facilita ajustes con LoRA en una única GPU de consumo, aunque la falta de licencia declarada obliga a verificar los términos antes de redistribuir derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para ~1,88B parámetros, en FP16 se requieren aproximadamente 3,8 GB (pesos) más overhead de KV cache; en cuantización GGUF de 4 bits, del orden de 1,1-1,5 GB; en 8 bits, alrededor de 2-2,5 GB. Estas cifras son estimaciones basadas en el recuento de parámetros, no en datos publicados.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente en cuantización 4 bits; para FP16 se recomienda RTX 3060 12 GB o superior. No se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas con cuantización GGUF de 4 u 8 bits; también es viable en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF), ONNX Runtime (formato ONNX), y servidores compatibles con la API de OpenAI gracias al tag `endpoints_compatible`. vLLM y TGI no están confirmados para estos formatos.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Interlooper/toki-companion-4b | ~1,88B (metadatos) | no disponible | no disponible | ONNX, GGUF | Sin model card ni benchmarks |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Model card completa y benchmarks publicados |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Amplio soporte de ecosistema y evaluación pública |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Enfocada a dispositivos y entornos ligeros |

La comparativa se basa en el recuento de parámetros de los metadatos; si el modelo resultara ser realmente de 4B, los comparables serían Qwen2.5-3B-Instruct o Llama 3.2 3B Instruct. En cualquier caso, la ausencia de licencia, idiomas y benchmarks en `toki-companion-4b` lo sitúa por detrás de las alternativas citadas en trazabilidad y soporte.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita, no se puede asumir permiso para uso comercial, redistribución ni creación de derivados; es un bloqueo potencial para producción.
- Ausencia de model card: no hay información sobre datos de entrenamiento, sesgos, idiomas ni formato de prompt, lo que impide evaluar su idoneidad de forma rigurosa.
- Discrepancia de tamaño: el nombre indica "4b" pero los metadatos registran ~1,88B parámetros; conviene verificar los archivos reales antes de planificar recursos.
- Riesgo de alucinación: inherente a modelos conversacionales pequeños sin evaluación publicada; no hay benchmarks que permitan acotarlo.
- Contexto desconocido: al no declararse la longitud de ventana, no es seguro asumir más de unos pocos miles de tokens; las conversaciones largas pueden degradarse.
- Idiomas desconocidos: no se garantiza un buen rendimiento en castellano ni en otros idiomas distintos del que se usara en el entrenamiento.
- Soporte comunitario mínimo: 0 likes y 1.367 descargas indican poca validación externa; no hay issues ni discusiones que documenten problemas conocidos.
- Formato de chat no documentado: la integración con endpoints compatibles requiere conocer el template de prompt, que no se proporciona.

## Enlaces

- Hugging Face: https://huggingface.co/Interlooper/toki-companion-4b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
