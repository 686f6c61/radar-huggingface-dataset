# Earlychildhoodeducation/EleMo-V4-MLX

## Resumen

EleMo-V4 (MLX) – Community Edition es un modelo de generación de texto especializado en pedagogía de la primera infancia, desarrollado por Earlychildhoodeducation (proyecto KI-Insel / KITA DIGITAL). Se trata de la cuarta generación de la familia EleMo, construida sobre la misma base de entrenamiento pedagógico curado que EleMo-V3 pero con un cambio de backbone: pasa de Qwen 3 a la arquitectura Qwen 4 MoE (`Qwen4-2026-12-08`). El repositorio distribuye la exportación MLX en BF16 (16 bits) para Apple Silicon.

El modelo está orientado a la redacción de "learning stories" (relatos de aprendizaje) al estilo de Margaret Carr, es decir, cartas personalizadas dirigidas al niño basadas en observaciones pedagógicas reales. Incorpora mitigación de sesgos, enfoque de privacidad ("sovereign-ai", "local-ai") y soporte para cuatro idiomas (alemán, inglés, francés y español). Su relevancia radica en ofrecer una alternativa local y de bajo coste para equipos educativos que necesitan procesar datos sensibles de menores sin enviarlos a servicios en la nube.

La licencia es una licencia comunitaria propia (EleMo Community License 1.0), gratuita para usuarios elegibles, pero que no debe confundirse con una licencia open source. El tamaño del repositorio es de aproximadamente 112 GB en 22 shards, lo que exige hardware Apple Silicon de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen 4 MoE, `qwen4_moe`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (16 bits) en este repo; Q6_K disponible en el repo GGUF separado |
| Idiomas soportados | aleman, ingles, frances, espanol |
| Licencia | elemo-community-license-1.0 (licencia propia, no open source) |
| Formato de pesos | MLX / Safetensors (22 shards, ~112 GB) |

## Arquitectura y entrenamiento

EleMo-V4 emplea una arquitectura Mixture of Experts (MoE) heredada de Qwen 4 (`Qwen4-2026-12-08`), lo que implica que solo una fracción de los parámetros se activa por token, aunque el autor no publica el número total ni el de parámetros activos. El entrenamiento parte de la base pedagógica curada de EleMo-V3 y se ajusta sobre el nuevo backbone. La model card menciona el uso de Unsloth en el proceso de ajuste, aunque no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación principal no es arquitectónica sino de dominio: el modelo está afinado para respetar la "observación fiel" (Beobachtungstreue), es decir, no inventar hechos, emociones o intenciones no observadas en las notas pedagógicas, y para producir relatos cálidos dirigidos al niño. El prompt de sistema recomendado refuerza estas restricciones y desaconseja el modo "thinking" para el flujo de learning stories. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en alemán, inglés, francés y español.
- Redacción de learning stories pedagógicas dirigidas al niño, con control de fidelidad a la observación.
- Mitigación de sesgos y control de invención de hechos no observados (según la model card).
- Soporte de plantilla de chat estándar (`system`, `user`, `assistant`).
- Compatibilidad con modo "thinking" desactivable mediante `reasoning_effort="off"` o `enable_thinking=False` (recomendación del autor, no valor por defecto verificado).
- Enfoque de privacidad: pensado para ejecución local en Apple Silicon.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Redacción de learning stories en guarderías y centros de educación infantil: el modelo transforma notas de observación en cartas personalizadas para cada niño, respetando la fidelidad a lo observado y el tono cálido recomendado por el autor.
- Documentación pedagógica conforme a marcos como el de Margaret Carr: equipos educativos pueden generar borradores de evaluación narrativa a partir de registros diarios, reduciendo el tiempo administrativo.
- Despliegue local con privacidad de datos de menores: al ejecutarse en Apple Silicon con MLX, los datos sensibles no salen del dispositivo, lo que encaja con requisitos de protección de datos en entornos educativos europeos.
- Formación y cursos de pedagogía: el proyecto ofrece un curso introductorio gratuito y el modelo puede usarse como asistente de práctica para docentes en formación.
- Traducción y adaptación multilingüe de relatos: con soporte para alemán, inglés, francés y español, un mismo centro puede generar versiones del relato para familias de distintos idiomas.
- Investigación sobre mitigación de sesgos en IA educativa: el modelo y sus restricciones de fidelidad observacional sirven como caso de estudio para evaluar alucinación y sesgo en contextos sensibles.
- Asistencia a la redacción de informes de transición educativa ("transition-research"): el modelo puede apoyar la elaboración de documentos de paso entre etapas escolares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la puntuación de 7,70/10 de la versión V4 corresponde a la variante GGUF Q6_K, no a esta exportación MLX BF16, que no tiene puntuación separada. Tampoco se detallan resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio pesa ~112 GB en BF16, por lo que la inferencia requiere memoria unificada muy superior a 112 GB contando overhead de runtime, sistema operativo y contexto.
- El autor advierte explícitamente de que un sistema de 128 GB no está garantizado como suficiente para todos los contextos o configuraciones.
- GPU recomendadas: Apple Silicon de gama alta (Mac Studio / Mac Pro con memoria unificada de 128 GB o más). No aplica a A100, H100 ni RTX 4090, ya que el formato es MLX.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) por tamaño y por formato MLX.
- Opciones de despliegue: runtime MLX compatible con la arquitectura `qwen4_moe`, tokenizer y plantilla de chat correspondientes. Para cuantizaciones GGUF, el repo separado `EleMo-V4-GGUF` con Q6_K, ejecutable con llama.cpp y herramientas compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EleMo-V4-MLX | no disponible (MoE Qwen 4) | no disponible | EleMo Community License 1.0 (propia) | Hugging Face (MLX BF16, GGUF Q6_K) |
| EleMo-V3 | no disponible | no disponible | licencia propia de la familia EleMo | Hugging Face (según model card) |
| Qwen 4 base (`Qwen4-2026-12-08`) | no disponible | no disponible | licencia de Qwen | Hugging Face |
| Modelos pedagógicos generalistas (p. ej. ajustes sobre Llama o Mistral) | no disponible | no disponible | varía | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Licencia propia (EleMo Community License 1.0): gratuita para usuarios elegibles, pero no es open source; el uso comercial puede estar restringido según los términos del archivo LICENSE-2.md.
- Evaluación no separada para esta exportación MLX BF16; la puntuación 7,70/10 corresponde a GGUF Q6_K.
- Riesgo de alucinación: aunque el prompt de sistema y el ajuste refuerzan la fidelidad a la observación, el modelo es un generador de texto y puede inventar detalles si no se controla el prompt.
- Contexto e idiomas: la longitud de contexto no está documentada; el soporte multilingüe se limita a alemán, inglés, francés y español.
- Requisitos de hardware muy elevados (~112 GB en BF16); el autor advierte de que 128 GB no garantizan todos los contextos.
- Compatibilidad de runtime: es necesario un runtime MLX que soporte `qwen4_moe`, el tokenizer y la plantilla de chat; la configuración de GGUF/llama.cpp no es transferible automáticamente.
- El modo "thinking" debe desactivarse explícitamente para el flujo de learning stories; es una recomendación del autor, no un valor por defecto verificado.
- Sesgos conocidos: no documentados en la información disponible, aunque la model card menciona "bias-mitigation" como objetivo del ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Earlychildhoodeducation/EleMo-V4-MLX
- Repositorio GGUF: https://huggingface.co/Earlychildhoodeducation/EleMo-V4-GGUF
- Licencia: https://huggingface.co/Earlychildhoodeducation/EleMo-V4-MLX/blob/main/LICENSE-2.md
- Hub de licencias: https://huggingface.co/spaces/Earlychildhoodeducation/License
- Proyecto EleMo: https://ki-insel.de/elemo/
- Curso introductorio gratuito: https://ki-insel.de/kurse/elemo-community/
- KITA DIGITAL Akademie: https://ki-insel.de/ki-fortbildungen-kita/
- Guía de configuración: https://ki-insel.de/setup/
- DOI: https://doi.org/10.57967/hf/12680
