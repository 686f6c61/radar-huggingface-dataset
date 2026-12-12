# bomllm/turbo-thai-config

## Resumen

Turbo Thai Config es un repositorio de configuración e infraestructura para el despliegue autoalojado de un modelo de lenguaje orientado a tailandés e inglés, publicado por el usuario bomllm. No se trata de un modelo entrenado desde cero ni de pesos nuevos: el repositorio empaqueta la configuración de una flota de máquinas (denominada BOM LLM) que sirve inferencia mediante Ollama, LiteLLM y Open WebUI, y apunta como modelo base a DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, un derivado de la familia Qwen de 27 000 millones de parámetros.

El interés del proyecto es operativo más que algorítmico: documenta una arquitectura de referencia para sustituir facturación de API en la nube por inferencia local, con métricas declaradas de coste eléctrico (0,54 USD/día), rendimiento en un Mac Mini M4 Pro de 48 GB (17-20 tok/s con pesos nvfp4 en MLX) y un conjunto de reglas de operación. La model card mezcla changelog de versiones, tablas de tiers de modelos y políticas de configuración, lo que la convierte en una fuente útil para quien quiera replicar un stack self-hosted, pero no aporta información sobre el entrenamiento del modelo subyacente.

La relevancia actual es la de un caso práctico de despliegue: cuantizaciones GGUF Q4_K_M de 16,5 GB, integración con LiteLLM y Open WebUI, y una política de `keep_alive` de 24 horas. Conviene tratar las cifras y afirmaciones de la model card como declaraciones del autor, no como resultados verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es una configuración; el modelo base se describe como derivado de Qwen de 27B, sin detalle de arquitectura en la información) |
| Parametros totales | 27,78B (modelo base TURBO-Fable, según la model card); el tier Pro se etiqueta como "709-L 27B" |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona `num_ctx 16384` fijado en una ruta LiteLLM concreta, no como contexto nativo del modelo) |
| Tipos de cuantizacion | nvfp4 (MLX) y GGUF Q4_K_M (16,5 GB + 518 MB de mmproj para visión) |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF y MLX (nvfp4); el repositorio en sí no contiene pesos (tamaño 0,0 GB) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos ni documentación de entrenamiento. Lo que se describe es una topología de despliegue: ocho máquinas con más de 1200 GB de RAM agregada y ocho GPU, interconectadas mediante Tailscale y expuestas por Cloudflare Tunnel, con LiteLLM como pasarela de enrutamiento, Ollama como motor de inferencia y Open WebUI como interfaz. El modelo servido es un derivado de Qwen de 27B con cuantización nvfp4 para MLX en Apple Silicon y GGUF Q4_K_M para el resto de plataformas.

No se aportan datos sobre volumen de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en el modelo base. La model card menciona un componente multimodal mediante el fichero mmproj de 518 MB en el tier Pro, lo que sugiere capacidad de visión en ese paquete GGUF, pero sin especificar el codificador visual ni su procedencia. Tampoco se detallan innovaciones de decodificación o atención; las únicas optimizaciones documentadas son de operación (reanudación de streams en el gateway, política de `keep_alive`, filtros de intención).

## Capacidades

- Generación de texto en tailandés e inglés, según los idiomas declarados en la model card.
- Capacidad multimodal probable en el tier Pro GGUF, por la presencia del fichero mmproj; no se detalla qué tipos de entrada admite.
- Integración con tool calling a través de la pasarela LiteLLM, que expone el modelo como endpoint compatible con OpenAI.
- Soporte de agentes y razonamiento multi-paso mediante Open WebUI, que la model card cita como "coding agents".
- Despliegue autoalojado con Ollama, con etiquetas de modelo publicadas (`siamcafe/bom-ai:pro-v2.1.9` y `siamcafe/bom-ai:light-v2.1.9`).
- Búsqueda web desactivada por defecto en tres capas (preset del modelo, valor por defecto de administración y herramientas integradas).
- No se documentan capacidades de audio, matemáticas avanzadas ni modo de razonamiento explícito para este paquete.

## Casos de uso

- Atención al cliente en tailandés: el stack permite servir un modelo de 27B en local con contexto configurable de 16 384 tokens en la ruta LiteLLM, suficiente para conversaciones multi-turno con historial de pedidos y políticas de devolución, sin coste por token.
- Asistente de código en local: la model card describe un segundo modelo (MiMo-V2.6 Q4 de 9B a 37 tok/s) para borradores de código junto al modelo principal; un equipo puede replicar el patrón usando el tier Pro para revisiones y un modelo pequeño para autocompletado.
- Sustitución de API en la nube por infraestructura propia: el caso documentado mide 0,54 USD/día de electricidad frente a 50 USD/día de factura cloud, útil para organizaciones con volumen estable y requisitos de soberanía de datos.
- Procesamiento de documentos con OCR asistido: si el mmproj habilita visión, el tier Pro puede extraer texto de facturas o formularios en tailandés e inglés y estructurarlos mediante tool calling contra un backend de contabilidad.
- Despliegue en hardware de consumo: con GGUF Q4_K_M de 16,5 GB, el modelo cabe en GPU de 24 GB (RTX 4090, RTX 3090) o en Apple Silicon de 32 GB o más, lo que permite prototipado en estaciones de trabajo sin clúster.
- Pasarela multi-modelo para equipos pequeños: LiteLLM permite enrutar por coste y latencia entre el tier Light de 4B y el tier Pro de 27B, con claves de API por usuario y registro de uso, replicando la arquitectura de la flota descrita.
- Investigación en NLP tailandés: el repositorio sirve como punto de partida reproducible para evaluar modelos abiertos en tailandés con una pila de herramientas estándar (Ollama, Open WebUI), aunque sin benchmarks publicados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas operativas declaradas por el autor, que se recogen a continuación sin verificación independiente:

| Metrica | Valor declarado |
|---|---|
| Throughput TURBO-Fable 27,78B nvfp4 en Mac Mini M4 Pro 48 GB | 17-20 tok/s (media 18,5, medida el 2026-10-25) |
| Throughput MiMo-V2.6 Q4 9B | 37 tok/s |
| Coste eléctrico diario de la flota | 0,54 USD/día (frente a 50 USD/día en cloud) |
| Tasa de corte de stream del gateway rc3 | 0/272 (frente al 13,97 % en v2.1.6) |
| Puntuación de GLM-5.3 en cloud (referencia externa) | 71/72 |

## Requisitos de hardware

- VRAM estimada: unos 17 GB para GGUF Q4_K_M (16,5 GB de pesos más 518 MB de mmproj) y margen para caché KV; en MLX nvfp4, la model card reporta ejecución en 48 GB de memoria unificada.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para el tier Pro en GGUF; A100 o H100 si se necesita mayor concurrencia o contexto largo; Apple Silicon M4 Pro de 48 GB validado por el autor.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con Q4_K_M; el tier Light de 4B (unos 3 GB) cabe en GPU de 8 GB.
- Opciones de despliegue: Ollama (etiquetas `siamcafe/bom-ai:pro-v2.1.9` y `light-v2.1.9`), LiteLLM como pasarela, Open WebUI como frontend, y MLX para Apple Silicon. No se mencionan vLLM ni TGI en la información.
- Latencia y throughput: 17-20 tok/s en Mac Mini M4 Pro 48 GB con nvfp4; 37 tok/s para el modelo de 9B. No hay datos de latencia por petición ni de throughput agregado con concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Turbo Thai Config (BOM LLM) | 27,78B (base) | No disponible | MIT | Hugging Face (config, sin pesos) | Enfoque en despliegue self-hosted tailandés/inglés |
| Qwen2.5-32B-Instruct | 32B | 131 072 tokens | Apache 2.0 | Pesos en Hugging Face | Referencia abierta multilingüe con contexto largo; no especializado en tailandés |
| Typhoon 2 (SCB 10X) | 8B y 70B | No disponible en esta ficha | Apache 2.0 (según versión) | Pesos en Hugging Face | Familia tailandesa nativa con benchmarks publicados; la model card menciona un componente "typhoon25" en la flota |
| Llama 3.1 8B Instruct | 8B | 131 072 tokens | Llama 3.1 Community License | Pesos en Hugging Face | Alternativa de menor tamaño para despliegue en GPU de consumo |

La comparación es aproximada: no existen benchmarks publicados del paquete Turbo Thai Config que permitan situarlo frente a estas alternativas en tareas de lenguaje.

## Limitaciones y advertencias

- El repositorio no contiene pesos (tamaño 0,0 GB); es una configuración. Cualquier uso requiere descargar el modelo base por separado.
- No hay benchmarks publicados ni evaluación independiente del rendimiento en tailandés o inglés.
- Las cifras de coste, throughput y estabilidad proceden de la model card del autor y no han sido verificadas externamente.
- El modelo base es un derivado "uncensored" de Qwen, lo que puede implicar menor alineación de seguridad y mayor riesgo de contenido inapropiado en producción.
- La licencia MIT del repositorio no garantiza que los pesos del modelo base tengan la misma licencia; debe verificarse en el repositorio de DavidAU antes de uso comercial.
- El contexto nativo no está documentado; el valor de 16 384 tokens corresponde a una configuración de ruta LiteLLM, no a una especificación del modelo.
- La model card mezcla changelog de infraestructura con información del modelo, lo que dificulta distinguir capacidades reales de configuración operativa.
- Riesgo de alucinación no cuantificado; no se documentan evaluaciones de fidelidad ni de sesgo.
- El soporte idiomático se limita a tailandés e inglés según los tags; no se garantiza calidad en otras lenguas.
- La arquitectura de flota descrita depende de Tailscale y Cloudflare Tunnel; su seguridad recae en el operador y no está auditada en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bomllm/turbo-thai-config
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Repositorio GitHub del proyecto: https://github.com/siamcafe/bomllm
- Documentación de arquitectura (BLUEPRINT.md): https://github.com/siamcafe/bomllm/blob/main/BLUEPRINT.md
- Guía de instalación (HOWTO.md): https://github.com/siamcafe/bomllm/blob/main/HOWTO.md
- Parámetros de generación (GOD_CONFIG.md): https://github.com/siamcafe/bomllm/blob/main/GOD_CONFIG.md
- LiteLLM: https://github.com/BerriAI/litellm
- Ollama: https://ollama.com
- Open WebUI: https://github.com/open-webui/open-webui
