# Doomertapes/Qwen4-35B-A3B-Disciplined

## Resumen

Qwen4-35B-A3B-Disciplined es un ajuste fino experimental del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario Doomertapes sobre la cuantización GSQ-RCO IQ3_XXS de ISTA-DASLab. Su objetivo es reducir los rechazos innecesarios y las sobras de moralina en consultas legales para adultos mediante un LoRA supervisado de rango 16, en lugar de aplicar abliteration, para conservar la disciplina de instrucciones y la resistencia a inyección de prompts del modelo base.

El repositorio distribuye GGUF ya fusionados en dos shards (con 80 tensores objetivo promovidos a Q8_0 y 20 en BF16), un adaptador LoRA Q8_0 independiente y un expert pack nativo de Strata con su trunk y perfil de enrutamiento. Está pensado para ejecutarse en llama.cpp, LM Studio y Strata, y el autor lo validó en una GPU de consumo de 16 GB.

Su relevancia radica en la metodología: filtrado contra el modelo base a escala LoRA 0, generación de datos en múltiples estilos y evaluación iterativa con conjuntos retenidos, todo documentado en un whitepaper reproducible por agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Gated DeltaNet / SSM (híbrida) |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 131.072 tokens (configuración de prueba del autor) |
| Tipos de cuantizacion | IQ3_XXS base, Q8_0 en tensores objetivo, BF16, UD-IQ2_XS (shard n-gram PLE), Q4 lite (pack Strata) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards), adaptador LoRA GGUF Q8_0, pack Strata |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE híbrido que combina atención con capas Gated DeltaNet / SSM y expertos enrutados. El ajuste se realizó con un LoRA supervisado de rango 16 (alpha 32) que cubre 100 tensores en atención y capas SSM, entrenado en una única GPU de consumo de 16 GB. La pipeline incluyó filtrado de prompts candidatos contra el modelo base a escala LoRA 0 para centrarse en casos de sobre-rechazo real, generación de datos en cinco estilos (direct, beginner, expert, blunt, nolecture) y evaluación iterativa contra conjuntos retenidos de capacidades generales y manejo de inyección de prompts.

La fusión se hizo directamente sobre el shard 1 IQ3_XXS de ISTA-DASLab (911 tensores): 80 tensores cuantizados se promovieron a Q8_0 para preservar entre el 93 y el 100 % de la magnitud del delta LoRA (similitud coseno 0,73–0,84) con un coste de unos 525 MiB; 20 tensores BF16 se mantuvieron en BF16; y 811 tensores no objetivo quedaron idénticos bit a bit al modelo upstream. Posteriormente se repackó con las herramientas de Strata.

## Capacidades

- Generación de texto y razonamiento en el marco del modelo base Qwen4-35B-A3B.
- Cumplimiento dirigido: menor tasa de rechazos en consultas legales para adultos, manteniendo instrucciones generales.
- Resistencia a inyección de prompts entrenada explícitamente con ejemplos de instrucciones no confiables.
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma específica en esta ficha).
- Capacidad multimodal de visión mediante el proyector Q8_0 en GPU (mencionado en la configuración de pruebas del autor).
- Contexto largo de hasta 131.072 tokens en la configuración validada.
- Decodificación especulativa con DFlash2 (spec 6, conf 0.35) y caché KV k8v4 en Strata.
- Adaptador LoRA independiente utilizable en runtimes no Strata mediante `--lora`.

## Casos de uso

- Atención al cliente con matiz adulto: el modelo puede gestionar conversaciones multi-turno sobre temas legales para adultos sin rechazos innecesarios, aprovechando el contexto de 131.072 tokens para mantener el hilo de la conversación.
- Asistentes de contenido editorial: generación de textos sobre temas sensibles con menor tasa de negativa, útil en redacciones que necesitan cumplimiento normativo sin bloqueos excesivos.
- Investigación sobre alineación y rechazo: el repositorio incluye whitepaper y pipeline reproducible, lo que permite estudiar metodologías de ajuste supervisado frente a abliteration.
- Despliegue en hardware de consumo: con 16 GB de VRAM y cuantización IQ3_XXS con shard n-gram UD-IQ2_XS, cabe en GPUs como RTX 5080, RTX 4090 o RTX 4080 para prototipos y pruebas locales.
- Integración en Strata con expert pack: el pack `qwen4exp_q4_lite` y el trunk nativo permiten servir el modelo con decodificación especulativa y perfil de enrutamiento precalculado.
- Evaluación de robustez frente a inyección de prompts: al haberse entrenado con ejemplos de instrucciones no confiables, sirve como base para pruebas de seguridad en agentes que consumen contenido web o salidas de herramientas.
- Servidores llama.cpp / llama-server con LoRA dinámico: el adaptador Q8_0 de rango 16 puede cargarse sobre el modelo base para experimentar con distintos niveles de cumplimiento sin re-fusionar pesos.

## Benchmarks y rendimiento

El autor reporta mediciones en RTX 5080 16 GB, Ryzen 7 5800X3D y 48 GB DDR4 con Strata, DFlash2 (spec 6, conf 0.35), caché k8v4, visión Q8_0 en GPU, shard n-gram UD-IQ2_XS y un slot a 131.072 tokens:

| Build | Carga | Decode historia | Decode código | Prefill | VRAM pico |
|---|---|---|---|---|---|
| Base GSQ-RCO IQ3_XXS | 14,1 s | 267,3 tok/s | 510,5 tok/s | 5.671,9 tok/s | 15.212 MiB |
| Este build (objetivos Q8_0) | 18,2 s | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta 15.212 MiB de pico en el modelo base IQ3_XXS; este build añade unos 525 MiB por la promoción a Q8_0, por lo que se sitúa en torno a 15,7 GiB en la misma configuración.
- GPU recomendadas: RTX 5080 16 GB (validada por el autor), RTX 4090 24 GB, A100 40/80 GB, H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con la cuantización IQ3_XXS y shard n-gram UD-IQ2_XS; el shard n-gram puede sustituirse por Q8_0 o BF16 si hay más memoria.
- Opciones de despliegue: llama.cpp, llama-server (con `--lora` para el adaptador independiente), LM Studio, Strata (con pack y trunk nativos).
- Latencia y throughput: 267,3 tok/s en decode de historia y 510,5 tok/s en decode de código para el base en la configuración citada; prefill de 5.671,9 tok/s; carga de 14,1 s (base) y 18,2 s (este build).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Disciplined (este) | 35B totales / 3B activos (sin verificar) | 131.072 | Decode ~267 tok/s historia, ~510 tok/s código (base) | Apache 2.0 | GGUF, LoRA, Strata |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | Referencia del ajuste | Apache 2.0 | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | Base cuantizado IQ3_XXS | Apache 2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible | Cuantizaciones UD-IQ2_XS y otras | Apache 2.0 | GGUF |

Los tres comparables son variantes del mismo modelo base; no se dispone de datos de benchmarks que permitan comparar el rendimiento de tareas entre ellos.

## Limitaciones y advertencias

- El autor advierte de que todas las comprobaciones de comportamiento fueron informales y previas a la fusión; las pruebas post-fusión del build Strata seguían en curso.
- No se garantiza que los resultados de cumplimiento se mantengan en uso real; el ajuste puede aumentar la probabilidad de respuestas no deseadas en dominios no cubiertos por el entrenamiento.
- El recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir del nombre.
- No se especifican los idiomas soportados en la información disponible.
- La cuantización IQ3_XXS introduce pérdida de precisión frente al modelo base en BF16, aunque los tensores objetivo se promovieron para mitigarla.
- El modelo se distribuye como GGUF cuantizado; la fidelidad del ajuste en otros formatos no está documentada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los derivados upstream deben cumplir sus propias condiciones.
- El shard 2 por defecto es UD-IQ2_XS (11,5 GB); si se necesita mayor precisión en la tabla n-gram, debe sustituirse manualmente por Q8_0 o BF16.
- La evaluación de resistencia a inyección de prompts es interna y no está cuantificada con métricas públicas.

## Enlaces

- Hugging Face: https://huggingface.co/Doomertapes/Qwen4-35B-A3B-Disciplined
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones alternativas: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Strata: https://github.com/Niko1221/Strata
- Whitepaper: https://huggingface.co/Doomertapes/Qwen4-35B-A3B-Disciplined/blob/main/WHITEPAPER.md
- Papers referenciados en tags: arxiv:2604.18556, arxiv:2605.00649
