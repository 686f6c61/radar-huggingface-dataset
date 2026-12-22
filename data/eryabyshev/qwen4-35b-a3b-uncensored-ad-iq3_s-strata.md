# eryabyshev/Qwen4-35B-A3B-Uncensored-AD-IQ3_S-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-AD-IQ3_S-Strata es un paquete de inferencia local del modelo Qwen4-35B-A3B en su variante "Uncensored", cuantizado en AD-IQ3_S (revision v6 con el adaptador Repair-LoRA fusionado) y convertido al formato propietario de Strata. Lo publica el usuario eryabyshev a partir del GGUF de AtomicChat, que a su vez deriva del Qwen4-35B-A3B oficial de Qwen. No es un modelo nuevo: es un empaquetado optimizado para ejecutar el modelo en GPU de consumo.

Se trata de un transformer Mixture-of-Experts (MoE) de 35.037.607.040 parametros totales, con 40 capas y 256 expertos por capa, en version solo texto (sin proyector de vision). El paquete incluye el runtime MTP (multi-token prediction) para decodificacion especulativa, lo que permite alcanzar velocidades de generacion de 90-112 tok/s en una RTX 3060 de 12 GB con 32 GB de RAM DDR4 y contexto de 32.768 tokens.

Su relevancia es practica: demuestra que un MoE de 35B puede servirse en hardware de consumo con cuantizacion agresiva (IQ3_S), perfilado de expertos y decodificacion especulativa, con una API compatible con OpenAI expuesta por Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 40 capas, 256 expertos por capa |
| Parametros totales | 35.037.607.040 (~35B) |
| Parametros activos | ~3B (denominacion A3B; valor exacto no disponible) |
| Longitud de contexto | 32.768 tokens (configurado en los benchmarks; maximo nativo no disponible) |
| Tipos de cuantizacion | AD-IQ3_S (v6, con Repair-LoRA fusionado); otros formatos no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Strata (trunk GGUF + shard PLE + pack/ + mtp-rt/ + expert-profile-40x256.bin); GGUF en el modelo base |
| Tamano del paquete | ~31,2 GB (repo 31,5 GB) |
| Modalidad | Solo texto (sin proyector de vision) |
| Decodificacion especulativa | MTP incluido (`--spec 2`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer Mixture-of-Experts con 40 capas y 256 expertos por capa, del que solo se activa una fraccion (~3B parametros) por token, de ahi la denominacion A3B. El paquete convierte los shards GGUF al layout de Strata mediante gguf2strata, separando el tronco de 40 capas (`trunk40-AD-IQ3_S-v6-repair.gguf`, ~18,65 GB) de la tabla PLE (per-layer embedding, shard de ~11,52 GB) y anadiendo el runtime MTP para decodificacion especulativa, un perfil de colocacion de expertos (`expert-profile-40x256.bin`) y checksums SHA-256.

La cuantizacion AD-IQ3_S es una cuantizacion de 3 bits aproximadamente con matriz de importancia (imatrix), que reduce el peso a ~31 GB a costa de precision. El adaptador Repair-LoRA de la variante Uncensored se fusiona en los pesos del tronco. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; la informacion proporcionada no los incluye.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`), con el sesgo de censura reducido respecto al modelo base (variante Uncensored).
- Razonamiento multi-paso y codigo: los benchmarks del autor se midieron sobre prompts de codigo y explicacion.
- Recuperacion en contexto largo: se reporta un resultado de 103,0 tok/s en un prompt de tipo needle-in-a-haystack de ~10K tokens con contexto de 32.768.
- Decodificacion especulativa mediante MTP (multi-token prediction), con factor `--spec 2`.
- API compatible con OpenAI expuesta por Strata, apta para clientes de chat y agentes de codigo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o thinking mode: no disponibles (el paquete es solo texto).

## Casos de uso

- Asistente de codigo local en GPU de consumo: el paquete esta pensado para servir el modelo via Strata con API OpenAI-compatible y MTP activado, alcanzando 90-112 tok/s en una RTX 3060 12 GB, suficiente para autocompletado y explicacion de codigo en un flujo de desarrollo local sin nube.
- Chat conversacional sin filtros en estacion de trabajo: la variante Uncensored permite conversaciones sobre temas que el modelo base rechazaria; el contexto de 32.768 tokens admite hilos multi-turno largos.
- Analisis de documentos largos (RAG de contexto extendido): con 32.768 tokens de contexto y prefill de hasta 2.186 tok/s en prompts de ~10K tokens, es viable procesar informes o contratos completos en una sola pasada.
- Agentes de codigo multi-paso: la API OpenAI-compatible de Strata permite conectar el modelo a agentes tipo IDE o CLI; el perfil de expertos y el MTP reducen la latencia por paso.
- Prototipado de investigacion en MoE cuantizado: util para estudiar el impacto de IQ3_S, Repair-LoRA y decodificacion especulativa en calidad y velocidad sin requerir hardware de datacenter.
- Despliegue en entornos con privacidad estricta (on-premise, sin conexion): al ejecutarse integramente en local con ~11 GB de VRAM y ~29 GB de RAM, los datos no salen de la maquina.
- Evaluacion de pipelines de inferencia alternativos (Strata frente a llama.cpp/vLLM): el paquete sirve como banco de pruebas reproducible con checksums y metricas publicadas.

## Benchmarks y rendimiento

Medidos por el autor con Strata 0.2.31 en NVIDIA RTX 3060 12 GB + 32 GB DDR4, contexto 32.768, MTP habilitado (`--spec 2`):

| Metrica | Resultado |
|---|---|
| Velocidad de generacion | ~90-112 tok/s (99,9-111,9 tok/s en prompts de codigo/explicacion; 103,0 tok/s en needle-in-a-haystack de ~10K tokens) |
| Velocidad de prefill | ~190-350 tok/s en prompts cortos; hasta 2.186 tok/s en prompt de ~10K tokens |
| VRAM usada | ~11,0 GB |
| RAM usada | ~29 GB (~8,6 GB libres en sistema de 32 GB) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~11,0 GB con la cuantizacion AD-IQ3_S y contexto 32.768 (medido).
- RAM del sistema: ~29 GB; se recomienda un minimo de 32 GB DDR4 (medido con ~8,6 GB libres).
- GPU probada: NVIDIA RTX 3060 12 GB. Cualquier GPU con >=12 GB de VRAM deberia poder ejecutarlo (RTX 4070/4080/4090, A100, H100), aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas; no cabe en GPUs de 8 GB sin reducir contexto o cuantizacion.
- Almacenamiento: ~31,2 GB para el paquete completo.
- Opciones de despliegue: Strata (motor nativo del paquete, con API OpenAI-compatible), gguf2strata para importar/servir; el modelo base esta en GGUF y podria usarse con motores GGUF habituales (llama.cpp, Ollama, vLLM) siempre que soporten la arquitectura Qwen4 MoE, aunque no se documenta en la informacion disponible.
- Latencia y throughput: 90-112 tok/s de generacion y 190-2.186 tok/s de prefill segun longitud de prompt (medidos en RTX 3060 12 GB con MTP).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-AD-IQ3_S-Strata (este) | 35B totales, ~3B activos (MoE) | 32.768 (configurado) | Strata (trunk GGUF + PLE + MTP) | Apache-2.0 | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales, ~3B activos (MoE) | no disponible | GGUF | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos (MoE) | no disponible | safetensors (modelo original) | Apache-2.0 | Hugging Face |

Las tres variantes comparten arquitectura y licencia; la diferencia es el empaquetado (Strata con MTP y perfil de expertos frente a GGUF plano o pesos originales) y el ajuste Uncensored con Repair-LoRA. No se dispone de datos de benchmarks de calidad para comparar rendimiento entre ellas.

## Limitaciones y advertencias

- La variante Uncensored reduce los rechazos del modelo base; puede generar contenido sensible o inapropiado y requiere politicas de uso y filtros propios en produccion.
- La cuantizacion IQ3_S (~3 bits) introduce perdida de precision frente al modelo original; la calidad en tareas complejas puede degradarse y no hay benchmarks publicados que lo cuantifiquen.
- Riesgo de alucinacion inherente a los LLM; no hay datos especificos del modelo.
- Idioma: solo se confirma uso conversacional en ingles; los idiomas soportados no estan documentados.
- Contexto maximo nativo no documentado; los 32.768 tokens son la configuracion de benchmark, no necesariamente el limite de la arquitectura.
- Requiere ~29 GB de RAM ademas de la VRAM; en sistemas con menos memoria el rendimiento cae o la ejecucion falla.
- Dependencia de un motor poco extendido (Strata) y de un formato propietario; la portabilidad a otros motores no esta documentada.
- Solo texto: no hay vision ni audio.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin censura recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/eryabyshev/Qwen4-35B-A3B-Uncensored-AD-IQ3_S-Strata
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
- Herramienta de conversion gguf2strata: https://github.com/YellowRoseCx/gguf2strata
