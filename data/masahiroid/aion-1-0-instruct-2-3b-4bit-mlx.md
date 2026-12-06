# masahiroid/Aion-1.0-Instruct-2.3B-4bit-mlx

## Resumen

Aion-1.0-Instruct-2.3B-4bit-mlx es una conversión no oficial a 4 bits del modelo microsoft/Aion-1.0-Instruct-2.3B, realizada por el usuario masahiroid para su ejecución en Macs con Apple Silicon mediante el framework MLX. El modelo base, desarrollado por Microsoft, es un transformer de 2.288.831.488 parámetros (2,29B) orientado a generación de texto conversacional e instrucciones, con soporte declarado de inglés y japonés. La conversión aplica cuantización de 4 bits con tamaño de grupo 64 y está dimensionada para equipos con 16 GB de memoria unificada, de los cuales aproximadamente 8 GB quedan utilizables por la GPU.

La relevancia de esta ficha radica en que el modelo base emplea una arquitectura poco convencional que no está integrada en mlx-lm oficial (a fecha de la versión 0.32.2), por lo que el autor incluye una implementación propia en MLX (`aion_instruct.py`) portada manualmente desde el código de referencia en PyTorch. Esa implementación reproduce elementos específicos como RMSNorm de q/k por cabeza, atención mixta con ventana deslizante de 2048 tokens combinada con atención completa, y RoPE configurado por tipo de capa, con YaRN en las capas de atención completa.

El repositorio ocupa 1,3 GB, tiene licencia MIT (heredada del modelo base) y acumula 97 descargas en el momento de la consulta. No se dispone de información publicada sobre benchmarks, número de tokens de entrenamiento ni composición del dataset en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención mixta (ventana deslizante de 2048 y atención completa), RMSNorm de q/k por cabeza, RoPE por tipo de capa (YaRN en capas de atención completa) |
| Parametros totales | 2.288.831.488 (2,29B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la ventana deslizante es de 2048 tokens y existen capas de atención completa |
| Tipos de cuantizacion | 4 bits, group size 64 (formato MLX) |
| Idiomas soportados | Inglés y japonés (según la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX cuantizado a 4 bits |
| Tamano del repositorio | 1,3 GB |
| Libreria | mlx |
| Modelo base | microsoft/Aion-1.0-Instruct-2.3B |

## Arquitectura y entrenamiento

El modelo base es un transformer de 2,29B parámetros con una arquitectura híbrida de atención: algunas capas emplean atención con ventana deslizante de 2048 tokens y otras atención completa, lo que reduce el coste computacional en secuencias largas manteniendo acceso global en determinadas capas. Incorpora RMSNorm aplicado por cabeza sobre las proyecciones de query y key, y configura RoPE de forma distinta según el tipo de capa, con YaRN en las capas de atención completa para extender la longitud de contexto efectiva. Esta combinación es la que impide usar el modelo directamente con mlx-lm estándar y motivó la implementación incluida en el repositorio.

La conversión a MLX fue portada a mano desde el código de referencia en PyTorch (`modeling_aion_instruct.py`) y validada en float32 sobre 3.000 tokens de texto en japonés: la diferencia máxima de logits es de aproximadamente 1e-3 y el token top-1 coincide en todas las posiciones, tanto en prefill de una pasada como en decodificación token a token con caché KV. Un control negativo con la ventana deslizante desactivada eleva la diferencia a aproximadamente 5, lo que confirma que la verificación detecta errores en la ventana. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés y japonés.
- Razonamiento de propósito general y respuesta a preguntas (el ejemplo de la model card es una pregunta factual en japonés).
- Conversación multi-turno mediante plantilla de chat idéntica a la del modelo base.
- Ejecución local en Apple Silicon con MLX, sin necesidad de `trust_remote_code` (los ficheros `modeling_*.py`, `configuration_*.py` y la entrada `auto_map` fueron eliminados).
- Decodificación con caché KV, validada contra la referencia en PyTorch.
- Soporte de tool calling, function calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo, cuantizado a 4 bits, ocupa aproximadamente 1,3 GB en disco y está dimensionado para 16 GB de memoria unificada, por lo que puede mantener conversaciones multi-turno en un MacBook sin conexión a servicios externos.
- Procesamiento de texto en japonés en el dispositivo: la validación de la conversión se hizo sobre texto japonés y la plantilla de chat es la del modelo base, lo que lo hace adecuado para tareas de resumen o reescritura en japonés en local.
- Prototipado de aplicaciones MLX: sirve como referencia funcional para desarrolladores que quieran integrar un modelo con atención mixta y RoPE por capa en sus propias aplicaciones MLX usando el módulo `aion_instruct.py`.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo, lo que encaja en flujos donde no se permite enviar texto a APIs externas.
- Evaluación comparativa de cuantizaciones: al ser una conversión 4-bit de un modelo de 2,29B, permite medir la pérdida de calidad frente al modelo base en tareas concretas del dominio del usuario.
- Docencia y experimentación: su tamaño reducido y su licencia MIT facilitan su uso en cursos o laboratorios sobre inferencia local, cuantización y portabilidad entre frameworks (PyTorch a MLX).
- Chatbot de soporte en japonés para pequeñas aplicaciones: con la plantilla de chat del modelo base y ejecución local, puede integrarse en herramientas de escritorio sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es la fidelidad de la conversión frente a la referencia en PyTorch: diferencia máxima de logits de aproximadamente 1e-3 y coincidencia del token top-1 en todas las posiciones sobre 3.000 tokens de texto japonés, tanto en prefill como en decodificación con caché KV.

## Requisitos de hardware

- VRAM/memoria: dimensionado para Macs con 16 GB de memoria unificada, de los cuales aproximadamente 8 GB quedan disponibles para la GPU. El repositorio pesa 1,3 GB.
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada (serie M1 o posterior). No está pensado para GPU NVIDIA ni CUDA.
- GPU de consumo: sí, en Macs de consumo con 16 GB o más de memoria unificada.
- Opciones de despliegue: MLX con `mlx-lm` (versión 0.32.2 o superior) registrando el módulo `aion_instruct` en tiempo de ejecución, o copiando `aion_instruct.py` al directorio de modelos de `mlx_lm` para usar la CLI `mlx_lm.generate`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, al no existir pesos GGUF ni implementación para esos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-4bit-mlx (este) | 2,29B | Ventana deslizante 2048 + capas de atención completa (longitud total no disponible) | MIT | MLX 4-bit, Apple Silicon | Conversión no oficial con implementación propia |
| microsoft/Aion-1.0-Instruct-2.3B | 2,29B | Igual que el anterior | MIT | PyTorch (safetensors) | Modelo base oficial, requiere `trust_remote_code` |
| Alternativas de ~2-3B en MLX | No disponible | No disponible | No disponible | MLX | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento (benchmarks) con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Es una conversión no oficial: el autor no es Microsoft y no hay garantía de soporte ni de actualizaciones.
- El modelo base está orientado a inglés y japonés; el rendimiento en castellano no está documentado y probablemente sea limitado.
- No se han publicado benchmarks del modelo base ni de la conversión, por lo que no hay evidencia pública de calidad en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- Riesgo de alucinación inherente a un modelo de 2,29B parámetros; conviene validar las respuestas factuales.
- La cuantización a 4 bits con group size 64 puede introducir degradación adicional respecto al modelo base, no cuantificada en la información disponible.
- Requiere registrar manualmente el módulo `aion_instruct` o copiarlo en `mlx_lm`, ya que no está integrado en la librería oficial (a fecha de 0.32.2); esto complica el despliegue y puede romperse con actualizaciones de mlx-lm.
- Solo funciona en Apple Silicon con MLX; no hay pesos GGUF ni soporte para CUDA, vLLM u Ollama.
- Se eliminaron los ficheros `modeling_*.py`, `configuration_*.py` y la entrada `auto_map`, por lo que no se puede cargar con `trust_remote_code` en PyTorch desde este repositorio; para eso hay que usar el modelo base.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los términos del modelo base y citar a los autores originales.
- La model card menciona auditorías de seguridad con model-audit-lite (comprobación de pesos pickle, código incluido, checksums SHA-256, plantilla de chat y pruebas de seguridad en japonés); los resultados están en SECURITY.md y audit/report.md del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masahiroid/Aion-1.0-Instruct-2.3B-4bit-mlx
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Herramienta de auditoría model-audit-lite: https://github.com/masahiroid/model-audit-lite
- README en japonés: README.ja.md dentro del repositorio
- Resultados de auditoría: SECURITY.md y audit/report.md dentro del repositorio
- Implementación MLX incluida: aion_instruct.py dentro del repositorio
