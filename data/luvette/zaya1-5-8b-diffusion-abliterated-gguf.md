# luvette/ZAYA1.5-8B-Diffusion-abliterated-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-abliterated-GGUF es una conversión a formato GGUF del checkpoint BF16 abliterado de ZAYA1.5-8B-Diffusion, un modelo de lenguaje desarrollado originalmente por Zyphra. El autor de esta variante, luvette, aplica una intervención de abliteración sobre los pesos BF16 antes de la cuantización, eliminando la dirección de rechazo mediante proyección ortogonal por capa sobre `o_proj` de atención y `down_proj` de los expertos, tanto en la dirección de rechazo de posición de prompt como de posición de respuesta. El resultado son ficheros GGUF listos para llama.cpp que ejecutan el modelo en modo autorregresivo (AR).

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 8.840.069.624 parámetros totales, 40 capas, 16 expertos por capa y enrutamiento top-1. Incorpora embeddings atados de 262.272 tokens y una ventana de contexto de 131.072 tokens. La variante Diffusion del nombre hace referencia a la capacidad de borrador multi-token (draft heads) del checkpoint original, que no se conserva en esta conversión GGUF: los tensores de draft-head se excluyen y llama.cpp no soporta el modo difusión, por lo que aquí solo opera en modo AR.

La relevancia de esta ficha es doble: por un lado documenta una de las pocas conversiones GGUF disponibles de la familia ZAYA1.5 en variante abliterada, publicada bajo licencia Apache-2.0 heredada del modelo base; por otro, permite ejecutar un MoE de ~8,8B parámetros totales con contexto de 128K en hardware de consumo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo está etiquetado exclusivamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`zaya1` en GGUF), 40 capas, 16 expertos por capa, enrutamiento top-1 |
| Parametros totales | 8.840.069.624 |
| Parametros activos | no disponible (enrutamiento top-1 sobre 16 expertos; el numero exacto de parametros activos no se especifica) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_K_M (5,61 GB), Q6_K (7,40 GB), Q8_0 (9,53 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp); el checkpoint BF16 de origen esta en safetensors |
| Embeddings | atados, 262.272 tokens |
| Tamano del repo | 22,5 GB |
| Modo de inferencia | AR (autorregresivo); difusion / borrador multi-token no soportado en llama.cpp |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion de Zyphra es un transformer MoE con 40 capas, 16 expertos por capa y enrutamiento top-1, con embeddings atados de 262.272 tokens y contexto de 131.072 tokens. La variante Diffusion del checkpoint original incorpora cabezas de borrador (draft heads) pensadas para decodificacion multi-token en un solo forward, soportada en vLLM. Esta conversión GGUF, en cambio, excluye esos tensores de draft-head (igual que el build GGUF upstream de Zyphra) y ejecuta el modelo únicamente en modo autorregresivo, ya que llama.cpp no implementa el modo difusión.

Sobre el proceso de abliteración: se aplicó una proyección ortogonal por capa de los pesos de atención `o_proj` y de los expertos `down_proj` contra dos direcciones de rechazo (una en posición de prompt y otra en posición de respuesta) sobre los pesos BF16, antes de la conversión a GGUF. El autor indica explícitamente que estos ficheros no son abliteraciones recuantizadas de un modelo ya cuantizado, sino conversiones de un checkpoint abliterado en BF16. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat embebida en el GGUF (no requiere flag `--chat-template`).
- Modo de razonamiento (thinking) activado por defecto en llama.cpp; se puede desactivar por petición con `"chat_template_kwargs": {"enable_thinking": false}` o arrancando el servidor con `--reasoning off`.
- Razonamiento multi-paso en modo AR (sin decodificacion especulativa ni difusión).
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repo.
- No se documenta soporte de tool calling / function calling en la información disponible.
- No se documenta soporte de visión ni audio.
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp (`llama-cli`, `llama-server`).
- Variante abliterada: se elimina la dirección de rechazo, lo que reduce las negativas del modelo, aunque el autor advierte que puede persistir comportamiento fuera de distribución con rechazos.

## Casos de uso

- Despliegue local en estación de trabajo: con Q4_K_M (5,61 GB) el modelo cabe en GPUs de consumo de 8-12 GB de VRAM y permite contexto largo (hasta 128K tokens) para asistentes personales y análisis de documentos extensos en local.
- Servidor de inferencia ligero con llama-server: el GGUF incluye plantilla de chat y permite arrancar con `llama-server -hf luvette/ZAYA1.5-8B-Diffusion-abliterated-GGUF:Q6_K -c 32768`, adecuado para prototipos de API compatibles con OpenAI en entornos de desarrollo.
- Procesamiento de documentos largos en inglés: la ventana de 131.072 tokens permite resumir, extraer y responder preguntas sobre contratos, informes o codebases completas sin chunking agresivo, usando Q8_0 (9,53 GB) si se busca mayor fidelidad.
- Investigación sobre alineación y abliteración: al ser una intervención lineal única documentada (proyección ortogonal por capa sobre `o_proj` y `down_proj`), sirve como caso de estudio reproducible para medir la eficacia de la abliteración y su impacto en calidad y rechazos.
- Generación conversacional con modo thinking controlable: útil en pipelines donde se quiere razonamiento extendido por defecto pero respuestas directas en ciertas rutas, alternando `enable_thinking` por petición.
- Evaluación comparativa de cuantizaciones: los tres niveles (Q4_K_M, Q6_K, Q8_0) permiten medir la degradación de calidad frente al BF16 en tareas de razonamiento en inglés, con un rango de 5,61 a 9,53 GB de huella en disco.
- Entornos sin conectividad o con requisitos de privacidad: al ejecutarse íntegramente en local con llama.cpp, los datos no salen del equipo, lo que encaja en auditorías internas o procesamiento de información sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~5,6-6,5 GB; Q6_K ~7,4-8,5 GB; Q8_0 ~9,5-11 GB (la cifra exacta depende de la longitud de contexto y del backend; no se proporcionan medidas oficiales).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para las cuantizaciones Q6_K y Q8_0 con contexto largo; A100/H100 para despliegues multi-usuario o contexto completo de 131.072 tokens.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 8 GB o más; Q6_K y Q8_0 requieren 10-12 GB o más para contexto amplio.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, etc., siempre que soporten la arquitectura `zaya1`). Para el checkpoint BF16 con draft heads se indica vLLM en el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados: temperatura 0,6 y top-p 0,95 (los mismos que upstream).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| luvette/ZAYA1.5-8B-Diffusion-abliterated-GGUF | 8,84B totales (MoE, top-1 de 16 expertos) | 131.072 | GGUF (Q4_K_M, Q6_K, Q8_0) | Apache-2.0 | Variante abliterada, solo AR, solo inglés |
| Zyphra/ZAYA1.5-8B-Diffusion-GGUF | 8,84B totales (MoE) | 131.072 | GGUF | Apache-2.0 | Build upstream no abliterado; referencia directa |
| luvette/ZAYA1.5-8B-Diffusion-abliterated | 8,84B totales (MoE) | 131.072 | safetensors BF16 (con draft heads) | Apache-2.0 | Checkpoint de origen de esta conversión, para vLLM |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- La abliteración es una intervención lineal única; el autor advierte que puede persistir comportamiento fuera de distribución, incluidos rechazos, y que la evaluación detallada está en la model card del checkpoint BF16.
- El modelo está etiquetado únicamente para inglés (`language: en`); el rendimiento en castellano u otros idiomas no está garantizado.
- No soporta difusión ni borrador multi-token en llama.cpp: los draft-head se excluyen y solo opera en modo AR, por lo que se pierde la ventaja de decodificacion especulativa del checkpoint original.
- No se documenta soporte de tool calling, visión ni audio; no asumir estas capacidades en producción sin validación previa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad en la información disponible; aplicar las precauciones habituales en despliegues sensibles.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero al ser una variante abliterada conviene revisar las obligaciones de atribución y las políticas del proveedor de despliegue.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y sin validación comunitaria amplia, lo que desaconseja su uso en producción sin pruebas propias.
- El contexto de 131.072 tokens en llama.cpp requiere memoria proporcional al tamaño de la caché KV; en GPUs de consumo conviene reducirlo (por ejemplo, `-c 32768`) para evitar desbordamientos de VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luvette/ZAYA1.5-8B-Diffusion-abliterated-GGUF
- Checkpoint BF16 abliterado de origen: https://huggingface.co/luvette/ZAYA1.5-8B-Diffusion-abliterated
- Modelo base (Zyphra): https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- GGUF upstream no abliterado: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
