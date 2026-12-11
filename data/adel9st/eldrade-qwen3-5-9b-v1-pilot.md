# Adel9st/Eldrade-Qwen3.5-9B-v1-pilot

## Resumen

Eldrade-Qwen3.5-9B-v1-pilot es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, publicado por el usuario Adel9st en Hugging Face. Está orientado específicamente a ciberseguridad ofensiva (red-team, pentesting) y mantiene un enfoque de razonamiento con modo thinking heredado de la familia Qwen3.5. El modelo conserva la arquitectura multimodal image-text-to-text del base y declara soporte para inglés y turco, con especial énfasis en ciberseguridad en turco.

Con 9.409.813.744 parámetros reales (según safetensors) y un repositorio de 24,5 GB, se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. Es relevante ahora como ejemplo de especialización vertical de un modelo abierto de tamaño medio (9B) hacia dominios sensibles como el pentesting, con distribución en safetensors y GGUF para despliegue local vía Ollama o llama.cpp.

Se trata de un modelo piloto (v1-pilot) con muy baja adopción en el momento de la ficha (2 descargas, 0 likes), por lo que debe considerarse experimental y sin validación comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); otras no disponibles |
| Idiomas soportados | en, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base Qwen/Qwen3.5-9B, por lo que hereda la arquitectura transformer de la familia Qwen3.5 con capacidad multimodal image-text-to-text. No se han publicado en la informacion disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO o SFT supervisado. Tampoco se especifican innovaciones técnicas adicionales más allá de las del modelo base.

Los tags del repositorio indican un enfoque en razonamiento con modo thinking (etiquetas think), ciberseguridad ofensiva y pentesting, con un sesgo declarado hacia el turco en el ámbito de ciberseguridad. No se detalla la metodología de alineación ni el volumen de datos específicos del dominio utilizados en el ajuste.

## Capacidades

- Generación de texto conversacional en inglés y turco.
- Razonamiento con modo thinking (etiquetas think) heredado de Qwen3.5.
- Capacidades multimodales image-text-to-text (entrada de imagen y texto).
- Especialización en ciberseguridad ofensiva: red-team, pentesting y tareas de seguridad ofensiva.
- Soporte declarado de tool calling / function calling a través de endpoints compatibles (tag endpoints_compatible).
- Compatibilidad con despliegue en Ollama y formatos GGUF.
- Capacidades multilingües limitadas a en y tr según la model card.

## Casos de uso

- Ejercicios de red-team controlados: el modelo puede asistir en la planificación de pruebas de penetración y en la generación de hipótesis de ataque dentro de entornos autorizados, aprovechando su ajuste específico en seguridad ofensiva.
- Formación en ciberseguridad en turco: útil para materiales didácticos y simulaciones en turco, uno de los idiomas declarados del ajuste.
- Análisis de vulnerabilidades asistido: puede ayudar a redactar informes técnicos y descripciones de hallazgos en pruebas de seguridad, con razonamiento paso a paso mediante el modo thinking.
- Automatización de tareas de reconocimiento: integrable en pipelines de seguridad mediante tool calling para orquestar herramientas externas en flujos de pentesting.
- Asistente de laboratorio para investigadores: apoyo en la generación de payloads de prueba y escenarios de explotación en entornos aislados, dado su enfoque ofensivo declarado.
- Despliegue local con Ollama: al ofrecer GGUF, puede ejecutarse en estaciones de trabajo para pruebas de seguridad sin conexión a servicios en la nube, lo que resulta adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,4B parámetros, en FP16 requiere aproximadamente 19 GB; en cuantización de 8 bits unos 10 GB; en 4 bits (GGUF Q4) alrededor de 6 GB.
- GPU recomendadas: A100 40GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y 4070 Ti con cuantización GGUF de 4-8 bits.
- Opciones de despliegue: transformers, llama.cpp, Ollama (soporte declarado), vLLM y TGI como alternativas compatibles con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eldrade-Qwen3.5-9B-v1-pilot | 9,4B | no disponible | Apache 2.0 | Gated en HF |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Apache 2.0 | Público en HF |
| Modelos de ciberseguridad ofensiva de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo piloto con adopción mínima (2 descargas, 0 likes): sin validación comunitaria ni benchmarks publicados.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato.
- Especialización en ciberseguridad ofensiva: uso debe limitarse a entornos autorizados; riesgo de uso indebido en actividades ilícitas.
- Idiomas limitados a inglés y turco; no se declara soporte de castellano.
- Riesgo de alucinación inherente a modelos de 9B sin datos de evaluación publicados.
- Sesgos desconocidos: no se documenta la composición del dataset de ajuste ni posibles sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales del autor.
- No se especifica la longitud de contexto, lo que dificulta planificar cargas de trabajo con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-Qwen3.5-9B-v1-pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
