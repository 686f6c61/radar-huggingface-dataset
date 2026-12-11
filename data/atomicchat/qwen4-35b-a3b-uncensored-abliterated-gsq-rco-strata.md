# AtomicChat/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-Strata

## Resumen

AtomicChat/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-Strata es una conversión de pesos a formato nativo Strata (S8_K) realizada por AtomicChat a partir de los diez GGUFs de la familia Qwen4-35B-A3B Uncensored-Abliterated 1.8 GSQ/RCO. No es un modelo entrenado desde cero, sino una redistribución cuantizada de un derivado "uncensored" de la familia Qwen4, publicada bajo licencia Apache 2.0. El repositorio contiene exclusivamente pesos en formato propietario Strata, pensados para ejecutarse con el runtime Strata 0.2.29 de AtomicChat.

El modelo de origen se presenta como una arquitectura de mezcla de expertos (MoE) con 35B de parámetros nominales y 3B activos por token. Sin embargo, el recuento real de parámetros del checkpoint safetensors asociado es de 20.480.458.752 (unos 20,5B), lo que sugiere que la nomenclatura "35B-A3B" no coincide con el tamaño efectivo de los pesos publicados. El contexto, los idiomas y los detalles de entrenamiento no están documentados en la información disponible.

La relevancia de esta ficha es doble: por un lado, documenta una conversión de cuantización poco convencional (GGUF a Strata S8_K) con métricas de divergencia KL y velocidad de decodificación sobre H100 PCIe; por otro, advierte de que se trata de un artefacto de nicho con runtime propietario, sin benchmarks estándar publicados y con un recuento de parámetros inconsistente respecto al nombre comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según etiquetas del autor; detalles no disponibles |
| Parámetros totales | 20.480.458.752 (según safetensors); el nombre comercial indica 35B |
| Parámetros activos | 3B (según el nombre "A3B"); no verificado en documentación |
| Longitud de contexto | no disponible |
| Tipos de cuantización | S8_K (formato Strata); origen en GGUF IQ1_S, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S y variantes GSQ/RCO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (.strata), con tabla PLE Q4 en GGUF y carpeta de tokenizer aparte |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de la etiqueta "mixture-of-experts". No se especifica el número de expertos, la dimensión oculta, el mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. El nombre del repositorio sugiere una variante "uncensored-abliterated", es decir, un ajuste que elimina o atenúa las capas de rechazo del modelo base, pero no se aporta información sobre el proceso de abliteración, el dataset utilizado ni si hubo RLHF o DPO.

El trabajo técnico documentado se limita a la conversión de cuantizaciones GGUF a Strata S8_K. Cada archivo principal pesa 36,02 GB y requiere, junto con la tabla PLE compartida (11,52 GB) y el tokenizer, unos 47,6 GB de disco para un despliegue de texto completo. Se ofrecen dos variantes por cuantización de origen: RCO (control de layout) y GSQ (piloto de cabecera). No se detalla qué modifica exactamente cada variante más allá de la nomenclatura.

## Capacidades

- Generación de texto: pipeline declarado como text-generation.
- Razonamiento y conversación multi-turno: presumiblemente heredadas del modelo Qwen4 de origen, aunque no se documentan explícitamente.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución local mediante runtime Strata: capacidad operativa confirmada por el autor en H100 PCIe.

## Casos de uso

- Despliegue local de un modelo conversacional sin filtros: el artefacto permite ejecutar un derivado "uncensored" en hardware propio mediante `strata launch`, útil para investigación sobre alineación y comportamiento de modelos sin capas de rechazo.
- Evaluación de cuantizaciones: los pares GGUF/Strata con métricas de MMLU y KL permiten estudiar el impacto de la cuantización S8_K frente al GGUF original en tareas de conocimiento general.
- Experimentación con runtimes alternativos: sirve para probar el runtime Strata 0.2.29 y comparar su velocidad de decodificación (aproximadamente 125-135 tok/s en H100 PCIe) con llama.cpp o vLLM.
- Investigación sobre abliteración: al ser un derivado "abliterated", es adecuado para estudiar qué comportamientos persisten tras eliminar las capas de rechazo en un MoE.
- Generación de texto creativo sin restricciones: para prototipos de escritura donde se requiera baja censura, asumiendo los riesgos éticos y legales.
- Reproducción de benchmarks internos: los archivos `benchmarks/ladder-files.json` y los paneles MMLU permiten replicar las mediciones del autor sobre MMLU /200 y /400.

## Benchmarks y rendimiento

La model card incluye una tabla de conversión GGUF a Strata con MMLU y divergencia KL, pero no benchmarks estándar (MMLU completo, HumanEval, GSM8K). Los datos disponibles son:

| Cuantización origen | Variante | MMLU /200 (GGUF → Strata) | MMLU /400 (GGUF → Strata) | KL medio ↓ | Decode tok/s ↑ |
|---|---|---:|---:|---:|---:|
| IQ1_S | GSQ | 108 → 94 | 208 → 211 | 0,94026 → 0,94449 | 129,6 → 125,3 |
| IQ1_S | RCO | 108 → 94 | 207 → 211 | 0,94009 → 0,94435 | 129,9 → 125,6 |
| IQ2_S | GSQ | 149 → 149 | 273 → 276 | 0,36200 → 0,36433 | 127,8 → 133,4 |
| IQ2_S | RCO | 149 → 148 | 274 → 277 | 0,36185 → 0,36413 | 127,4 → 133,8 |
| Q2_K_XL | GSQ | 138 → 129 | 265 → 257 | 0,29793 → 0,29816 | 126,5 → 133,5 |
| Q2_K_XL | RCO | 139 → 129 | 266 → 257 | 0,29779 → 0,29802 | 125,6 → 133,2 |
| IQ3_XXS | GSQ | 140 → 143 | 280 → 287 | 0,24336 → 0,24471 | 125,0 → 134,8 |
| IQ3_XXS | RCO | 140 → 144 | 280 → 288 | 0,24328 → 0,24462 | 124,1 → 134,5 |
| IQ3_S | GSQ | 145 → 145 | 284 → 291 | 0,20658 → 0,20866 | 124,0 → 133,9 |
| IQ3_S | RCO | 142 → 145 | 285 → 291 | 0,20648 → 0,20855 | 118,5 → 133,9 |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Disco: aproximadamente 47,6 GB para un despliegue de texto completo (36,02 GB de pesos principales + 11,52 GB de tabla PLE + tokenizer).
- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos S8_K (36 GB) se requiere al menos una GPU de 48 GB o superior para carga completa, aunque no está confirmado por el autor.
- GPU validadas: NVIDIA H100 PCIe (mediciones del autor con Strata 0.2.29).
- GPU consumer: no confirmado; el tamaño de los pesos hace improbable su ejecución en GPUs de 24 GB sin particionado adicional.
- Opciones de despliegue: exclusivamente runtime Strata 0.2.29 (`strata launch`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: decodificación de 118,5 a 134,8 tok/s en H100 PCIe con MTP desactivado, según la tabla del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Runtime |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B Uncensored Strata) | 20,5B reales / 35B nominales | no disponible | Apache 2.0 | Strata S8_K | Strata 0.2.29 |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | no disponible | no disponible | Apache 2.0 (presumible) | GGUF | llama.cpp y afines |
| AtomicChat/GigaChat4-37B-A4B-GGUF | 37B nominales / 4B activos | no disponible | no disponible | GGUF | llama.cpp y afines |
| AtomicChat/Voltron-1.1-Mini-Uncensored | no disponible | no disponible | no disponible | GGUF | llama.cpp y afines |

La comparativa se limita a otros artefactos del mismo autor porque no se dispone de datos de modelos externos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Inconsistencia de nomenclatura: el nombre indica 35B-A3B, pero el checkpoint safetensors declara 20.480.458.752 parámetros; conviene verificar antes de dimensionar hardware.
- Runtime propietario: los pesos solo se ejecutan con Strata 0.2.29; no hay soporte documentado para llama.cpp, vLLM, Ollama o TGI.
- Sin benchmarks estándar: no hay resultados de MMLU completo, HumanEval, GSM8K ni evaluaciones de seguridad.
- Modelo "uncensored-abliterated": la eliminación de capas de rechazo implica riesgo elevado de generar contenido dañino, sesgado o ilegal; no apto para producción orientada al usuario final sin filtros adicionales.
- Riesgo de alucinación: no cuantificado; las cuantizaciones de baja precisión (IQ1_S, IQ2_S) muestran degradación en MMLU /200 y mayor divergencia KL.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingüe ni una ventana de contexto concreta.
- Licencia Apache 2.0: permite uso comercial, pero el modelo de origen y la cadena de derivados pueden tener restricciones adicionales no reflejadas en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-Strata
- Modelo base GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo Qwen4-35B-A3B Uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Perfil del autor: https://huggingface.co/AtomicChat
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Mapa de archivos y checksums: ./benchmarks/ladder-files.json
