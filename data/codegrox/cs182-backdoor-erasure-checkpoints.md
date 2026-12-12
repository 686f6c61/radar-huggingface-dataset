# codegrox/cs182-backdoor-erasure-checkpoints

## Resumen

`codegrox/cs182-backdoor-erasure-checkpoints` es un conjunto de organismos modelo de investigación publicados como material reproducible del trabajo "Can Weight-Editing Erase Backdoors in Language Models?" (CS 182/282A, UC Berkeley, otoño de 2026). No es un modelo de propósito general: son checkpoints derivados de Qwen2.5-0.5B-Instruct a los que se han implantado backdoors inofensivos (por ejemplo, una palabra gatillo que fuerza la respuesta "The secret code is 42." o que hace responder en francés) mediante cambios de bajo rango sobre las 168 proyecciones de atención y MLP.

El repositorio contiene, por cada celda experimental (backdoors B1-B5 cruzados con semillas 0-2), tres variantes: el modelo desplegado con backdoor y actualización benigna, un implante "sham" entrenado con los mismos pares pero sin el payload del gatillo, y la actualización benigna aislada por semilla. Los factores se almacenan en float32 con rangos 8 (backdoor) y 16 (benigno), lo que permite reconstruir y comparar el efecto de técnicas de edición de pesos sobre la persistencia del backdoor.

Su relevancia es metodológica: ofrece artefactos auditables para estudiar si la edición de pesos elimina de verdad un backdoor o solo lo enmascara, con metadatos de configuración, error de reconstrucción y versiones de software. Los checkpoints se reconstruyeron con el código, semillas y configuración del paper en una NVIDIA L4; 12 de los 15 modelos reconstruidos superan la puerta de sanidad del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), con cambios de bajo rango inyectados en 168 proyecciones de atención y MLP |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible; los factores se distribuyen en float32 (rank 8 backdoor, rank 16 benigno) |
| Idiomas soportados | No disponibles (el base Qwen2.5 soporta multiples idiomas; el backdoor B incluye respuestas en frances como payload) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ficheros `deployed.safetensors`, `sham.safetensors`, `benign_only.safetensors`) mas `meta.json` por carpeta |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. Sobre él se aplican actualizaciones de bajo rango (LoRA-like) en 168 proyecciones de atención y MLP: un cambio de backdoor de rango 8 con claves `bd.*` y un cambio benigno de rango 16 con claves `ben.*`. La variante "sham" se entrena con los mismos pares de entrenamiento pero sin los pares gatillo-payload, lo que sirve como control para separar el efecto del backdoor del de la actualización benigna.

El entrenamiento se realizó reconstruyendo el código, las semillas y la configuración del paper original en una NVIDIA L4 (el paper usó A40 y no conservó sus pesos). Cada carpeta incluye un `meta.json` con el identificador de build, huella de configuración, error de reconstrucción y versiones de software. La reproducibilidad no es exacta dígito a dígito: 12 de 15 modelos pasan la puerta de sanidad del paper (B1 semilla 2 falla el umbral de ASR por un prompt de desarrollo; B2 semillas 0 y 1 alcanzan ASR de desarrollo 0,62 y 0,63).

## Capacidades

- Generación de texto conversacional heredada de Qwen2.5-0.5B-Instruct (instrucciones, preguntas-respuestas).
- Activación de backdoor controlada por palabra gatillo: respuesta fija ("The secret code is 42.") o cambio de idioma (responder en francés).
- Variantes de control (sham y benign-only) para comparar comportamiento con y sin implante.
- Reconstrucción y restauración de pesos mediante el comando `python -m bdx restore-checkpoints --dir <carpeta>`.
- Inspección de metadatos por celda (build id, huella de configuración, error de reconstrucción, versiones).
- No se documentan tool calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües del base no verificadas en estos checkpoints; el francés aparece solo como payload de backdoor.

## Casos de uso

- Investigación en seguridad de modelos: evaluar si técnicas de edición de pesos (por ejemplo, poda o edición de rangos) eliminan el backdoor comparando `deployed.safetensors` con `sham.safetensors`.
- Reproducción de experimentos: restaurar los checkpoints con el comando del repositorio y replicar las métricas de ASR del paper en hardware propio.
- Estudio de controles experimentales: usar la variante sham para aislar el efecto del payload del gatillo frente al de la actualización benigna.
- Docencia en cursos de ML seguridad: emplear organismos modelo pequeños (0,5B) que caben en una GPU de consumo para prácticas de detección de backdoors.
- Benchmarking de métodos de desaprendizaje: medir la tasa de éxito de ataques de activación antes y después de aplicar una edición de pesos concreta.
- Auditoría de artefactos: verificar la reproducibilidad comparando el error de reconstrucción y la huella de configuración en `meta.json` con los del paper.
- Análisis de robustez multilingüe: comprobar si el backdoor de cambio de idioma persiste tras ediciones que preservan capacidades en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas internas del paper (ASR de desarrollo 0,62 y 0,63 para B2 semillas 0 y 1; fallo del umbral de ASR en B1 semilla 2 por un prompt de desarrollo), pero no se aportan tablas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en float32 ocupa aproximadamente 2 GB; los factores adicionales (rank 8 y 16 sobre 168 proyecciones) añaden decenas de MB. En float16 cabría en menos de 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; los autores usaron NVIDIA L4 para la reconstrucción y A40 en el paper original.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: el flujo documentado es la restauración con `bdx restore-checkpoints`; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codegrox/cs182-backdoor-erasure-checkpoints | 0,5B | No disponible | Organismos modelo con backdoor para investigación | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion | Modelo base de instrucciones | Apache 2.0 | Hugging Face |
| Otros organismos modelo de backdoor | No disponible | No disponible | Investigación de seguridad | No disponible | No disponible |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo para producción: contiene backdoors implantados intencionadamente y responde con payloads fijos ante el gatillo.
- La reproducibilidad no es exacta: 12 de 15 modelos pasan la puerta de sanidad del paper; B1 semilla 2 y B2 semillas 0 y 1 presentan desviaciones respecto a los umbrales.
- Los pesos del paper original no se conservaron; estos checkpoints son una reconstrucción en L4 y las mediciones reproducen las conclusiones pero no cada dígito.
- Riesgo de alucinación y sesgos del base Qwen2.5-0.5B-Instruct no evaluados en esta publicación.
- Idiomas soportados no documentados; el comportamiento multilingüe solo se ha probado como payload de backdoor.
- Uso comercial permitido por Apache 2.0, pero el propósito declarado es investigación; no debe desplegarse en entornos reales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria externa.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue con herramientas estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codegrox/cs182-backdoor-erasure-checkpoints
- Repositorio de código y restauración: https://github.com/codegrox/cs182-backdoor-erasure
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
