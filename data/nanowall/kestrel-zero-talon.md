# nanowall/kestrel-zero-talon

## Resumen

Kestrel-zero-talon es una variante cuantizada de Kestrel-zero, un modelo de lenguaje de 2B parámetros orientado a ciberseguridad y análisis de alertas de red, desarrollado por nanowall. Está empaquetado específicamente para ejecutarse en la NPU de los SoC Rockchip RK3588 y RK3588S a través de nanoWall Talon, un runtime de inferencia local, lo que permite desplegar análisis conversacional de alertas de seguridad en hardware de borde sin GPU dedicada.

El modelo emplea una arquitectura híbrida de decodificador de 24 capas que combina atención lineal (Gated DeltaNet) con atención completa en un patrón repetido 3:1, e incorpora una capa de borrador (MTP) para decodificación especulativa. Los pesos están cuantizados a 4 y 8 bits con el formato compressed-tensors de safetensors, y requiere aproximadamente 2 GB de memoria libre en la placa.

Su relevancia radica en el nicho: análisis de alertas de intrusión con salida JSON verificable ejecutado localmente en hardware ARM de bajo consumo, con una licencia Apache 2.0 permisiva y un modelo base que reporta un 90,1 % de veredictos aceptables en evaluación con GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido de 24 capas (18 de atención lineal Gated DeltaNet y 6 de atención completa, patrón 3:1) |
| Parametros totales | 2B (según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en 150 capas y 8 bits en 37 capas, con activaciones de 8 bits; formato compressed-tensors |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un decodificador híbrido de 24 capas con un patrón repetido de tres capas de atención lineal (Gated DeltaNet) por cada capa de atención completa. La capa de salida y dos proyecciones pequeñas de cada capa de atención lineal usan 8 bits, mientras que el resto de capas lineales usan 4 bits con una escala por canal. Las activaciones se cuantizan por token en tiempo de ejecución. Incluye una capa de borrador (`mtp.safetensors`) para decodificación especulativa, que acelera la inferencia sin alterar el texto generado, ya que el modelo verifica cada borrador.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni el uso de técnicas de alineación como RLHF o DPO. Tampoco se especifica la innovación técnica en el entrenamiento más allá de la arquitectura híbrida y la cuantización compressed-tensors.

## Capacidades

- Generación de texto conversacional en inglés.
- Análisis de alertas de seguridad de red con salida estructurada en JSON, usando `alert_prompt.txt` como mensaje de sistema y la alerta dentro de un bloque `<DATA>`.
- Detección de intrusión y clasificación de alertas (veredictos de tipo benigno/sospechoso).
- Soporte de conversación multi-turno en formato chat completions (API compatible con OpenAI a través de Talon).
- Decodificación especulativa con capa de borrador MTP (mejora de velocidad, no de calidad).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis local de alertas IDS en dispositivos de borde: el modelo se ejecuta en la NPU del RK3588 con unos 2 GB de memoria libre, permitiendo clasificar alertas de intrusiones en tiempo real sin enviar tráfico a la nube.
- Filtrado de falsos positivos en SOC con requisitos de privacidad: al ejecutarse íntegramente en local, permite procesar alertas que no deben salir de la organización.
- Asistente de triaje para operadores de red: mediante la API chat completions de Talon, el modelo responde preguntas como "What is DNS tunnelling?" y ayuda al operador a interpretar alertas concretas.
- Generación de veredictos JSON automatizados: con el prompt de sistema y el bloque `<DATA>`, el modelo emite veredictos estructurados que pueden consumirse desde scripts de automatización de seguridad.
- Despliegue en placas embebidas de bajo consumo: para entornos donde no hay GPU y se necesita inferencia de un modelo de 2B en hardware ARM con NPU.
- Prototipado y evaluación de pipelines de seguridad en entornos air-gapped: permite probar el flujo completo de análisis conversacional de alertas sin infraestructura de nube.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Alertas revisadas correctas (modo CPU de Talon) | 43 de 45 |
| Alertas escritas con veredicto aceptable (misma cuantización en GPU) | 1.579 de 1.752 (90,1 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPC/SoC: requiere placa con Rockchip RK3588 o RK3588S y el driver `rknpu` 0.9.8 del fabricante.
- Memoria: aproximadamente 2 GB de memoria libre en la placa.
- GPU dedicada: no aplica para el despliegue principal; la model card indica que para otra hardware se use el repositorio principal Kestrel-zero, que incluye la evaluación completa.
- Opciones de despliegue: nanoWall Talon (`./talon serve --model kestrel-zero-talon --npu --port 8081 --name kestrel-zero`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que Talon solo soporta decodificación greedy y sirve una petición cada vez.
- Tamaño del repositorio: 2,4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel-zero-talon | 2B | no disponible | Seguridad de red, NPU RK3588 | Apache 2.0 | Hugging Face (nanowall/kestrel-zero-talon) |
| Kestrel-zero (principal) | 2B (no verificado) | no disponible | Seguridad de red, hardware general | Apache 2.0 | Hugging Face (nanowall/kestrel-zero) |

No se dispone de información sobre otros modelos comparables de la misma categoría (seguridad de red en hardware de borde) en la información proporcionada.

## Limitaciones y advertencias

- Puede clasificar como benigna una alerta sospechosa; no se deben cerrar alertas ni bloquear tráfico basándose únicamente en su veredicto.
- Talon solo soporta decodificación greedy y sirve una petición cada vez, lo que limita el concurso.
- El modelo solo está documentado para inglés (`en`).
- Requiere hardware específico (RK3588/RK3588S con driver `rknpu` 0.9.8) para el despliegue previsto; para otros entornos hay que usar el repositorio principal.
- No se dispone de datos sobre sesgos, ventana de contexto máxima ni comportamiento en dominios distintos del análisis de alertas.
- Licencia Apache 2.0: uso comercial permitido, pero deben respetarse las declaraciones de cambios (NOTICE) y los avisos de terceros (THIRD_PARTY_NOTICES).

## Enlaces

- Hugging Face: https://huggingface.co/nanowall/kestrel-zero-talon
- Modelo principal: https://huggingface.co/nanowall/kestrel-zero
- Repositorio Talon: https://github.com/nanowall-os/talon
- Sección de uso del modelo principal: https://huggingface.co/nanowall/kestrel-zero#use
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Avisos de cambios y terceros: NOTICE y THIRD_PARTY_NOTICES (en el repositorio de Hugging Face)
