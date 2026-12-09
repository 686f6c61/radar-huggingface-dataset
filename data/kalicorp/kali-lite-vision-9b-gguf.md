# Kalicorp/Kali-Lite-Vision-9B-GGUF

## Resumen

Kali-Lite Vision 9B es un perfil conversacional local construido sobre Qwen3.5-9B, empaquetado en formato GGUF por Kalicorp. No se trata de un fine-tune nuevo: los tensores cuantizados Q4_K_M del modelo base de Qwen se mantienen sin modificar. Lo que aporta este repositorio es una plantilla de chat que inyecta un system prompt propio de Kalicorp (el perfil Kali-Lite) únicamente cuando la aplicación no proporciona un system prompt no vacío, de modo que cualquier prompt explícito del usuario tiene prioridad sobre el comportamiento por defecto.

El modelo cuenta con 8.953.803.264 parámetros totales y se distribuye junto a un proyector de visión (mmproj), lo que habilita entrada multimodal de imágenes en runtimes compatibles con Qwen3.5. El repositorio ocupa 6,5 GB e incluye artefactos de procedencia (PROVENANCE.json y SHA256SUMS) para verificar la identidad de los tensores y el hash del proyector.

Es relevante porque ofrece una vía sencilla de desplegar localmente un modelo de 9B con visión y conversación multi-turno bajo licencia Apache-2.0 en los pesos, con integración directa en LM Studio y llama.cpp. Conviene subrayar que el autor lo etiqueta explícitamente como release candidate: la validación de runtime, visión, tool calling y rendimiento queda pendiente de pruebas independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); no se detalla en la informacion disponible |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (contexto de inicio sugerido por el autor) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos y proyector de vision); perfil Kalicorp y script de build GPL-2.0-only |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B original de Qwen. Kalicorp no realiza ningún entrenamiento ni fine-tune: el repositorio es una reempaquetación del GGUF Q4_K_M publicado por lmstudio-community/Qwen3.5-9B-GGUF, con los tensores upstream intactos. El build verifica la identidad de los tensores y el hash del proyector de visión, y publica evidencia en PROVENANCE.json y SHA256SUMS.

La única modificación funcional es la plantilla de chat, que añade el system prompt de Kali-Lite cuando no se aporta uno no vacío. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque no se ha entrenado nada nuevo. Tampoco se describe ninguna innovación técnica adicional más allá de la integración del proyector multimodal para visión.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a un perfil de asistente local.
- Entrada de visión mediante el proyector mmproj incluido, en runtimes que soporten Qwen3.5.
- Razonamiento y generación de código heredados del modelo base Qwen3.5-9B (no verificados en este release candidate).
- Tool calling y uso de MCP sujetos a la aplicación anfitriona, según indica el autor.
- Comportamiento por defecto configurable mediante system prompt; los prompts explícitos lo sobrescriben.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local: desplegado en LM Studio o llama.cpp con el system prompt Kali-Lite embebido, ofrece un perfil de asistente coherente sin configuración adicional; adecuado para prototipos de escritorio.
- Análisis de imágenes en local: cargando el mmproj junto al GGUF, se pueden enviar capturas o fotografías para descripción y preguntas sobre su contenido, sin salir del equipo.
- Chat multi-turno con contexto largo: los 32.768 tokens de contexto sugeridos permiten mantener conversaciones extensas o procesar documentos largos junto a preguntas.
- Integración en herramientas de escritorio: al ser GGUF compatible con LM Studio y llama.cpp, encaja en clientes locales que ya consumen modelos cuantizados.
- Experimentación con perfiles de sistema: sirve para comparar el comportamiento del prompt Kali-Lite frente a system prompts propios, dado que estos últimos siempre tienen prioridad.
- Evaluación de viabilidad multimodal en hardware de consumo: su tamaño de 9B en Q4_K_M permite probar pipelines de visión local antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no reclama ningún benchmark ni fine-tuning, y que el rendimiento debe probarse de forma independiente.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 6,5 GB en Q4_K_M; con overhead de contexto y proyector de visión, prever en torno a 8-10 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para mayor throughput; cualquier GPU con 10-12 GB o más debería poder cargarlo.
- GPU de consumo: sí cabe en tarjetas de gama alta de consumo (RTX 4080/4090, 3090) y probablemente en modelos de 12 GB con contexto reducido.
- Despliegue: LM Studio (GGUF + mmproj en el mismo directorio) o llama.cpp con el flag --mmproj correspondiente; requiere un runtime actual que soporte Qwen3.5.
- Parámetros sugeridos: contexto 32768, temperatura 0.2, top_k 40, top_p 0.85, repeat penalty 1.15, presence penalty 1.5, salida máxima 2048.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kali-Lite Vision 9B (este) | 8,95B | 32.768 (sugerido) | Si (mmproj) | Apache-2.0 (pesos) / GPL-2.0 (perfil) | GGUF en HF |
| Qwen/Qwen3.5-9B | 9B aprox. | No disponible | Segun variante upstream | No disponible | Modelo base en HF |
| lmstudio-community/Qwen3.5-9B-GGUF | 9B aprox. | No disponible | Segun variante upstream | No disponible | GGUF en HF |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un release candidate: el autor advierte que runtime, visión, tool calling, renderizado de plantilla y rendimiento deben probarse de forma independiente antes de declarar compatibilidad.
- No es un fine-tune: no hay mejora de capacidades respecto al Qwen3.5-9B original; solo cambia el comportamiento conversacional por defecto.
- Licencia mixta: los pesos y el proyector son Apache-2.0, pero el perfil Kalicorp y el script de build son GPL-2.0-only; revisar las implicaciones antes de uso comercial o redistribución.
- El tool calling y MCP dependen de la aplicación anfitriona, no del modelo en sí.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- Riesgo de alucinación y sesgos inherentes al modelo base, no evaluados en esta release.
- Las configuraciones de muestreo son sugerencias, no están impuestas por el GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Kalicorp/Kali-Lite-Vision-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantización upstream: https://huggingface.co/lmstudio-community/Qwen3.5-9B-GGUF
- Repositorio de Kalicorp: https://github.com/Kalicorp/kalicorp-kali-lite
