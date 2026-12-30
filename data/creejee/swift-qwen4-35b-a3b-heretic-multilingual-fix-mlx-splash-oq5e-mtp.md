# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix MLX Splash (oQ5e-mtp) es un checkpoint de la familia Qwen4 con arquitectura MoE (35B parámetros totales y 3B activos según la nomenclatura del modelo), distribuido por el usuario CreeJee en formato MLX para Apple Silicon. El modelo surge de un merge de cinco derivados: la base Swift-Qwen4-35B-A3B de ukisai, la variante sin censura Heretic de OS-Software, la cuantización oQ5e-mtp de mlx-community y dos LoRA de corrección (langleak-fix de Baguvics y Multilingual-Fix v3.2 de LPFchan).

El propósito principal del checkpoint es ofrecer una variante "descensurada" (refusal-orthogonalized) con mejoras multilingües, empaquetada en 5 bits para caber en Macs de 48-64 GB de memoria unificada con cerca de 24,7 GiB residentes. Es relevante para investigadores en alineación y desarrolladores que quieran ejecutar un MoE con capacidades de visión y modo de razonamiento en hardware Apple sin recurrir a servidores externos.

El modelo incluye decodificación especulativa mediante MTP y DFlash2, offload SSD de PLE y cuantización selectiva por tipo de tensor (expertos MoE en 5 bits, tronco y cabeza en 8 bits, visión en BF16). La licencia es Apache 2.0, aunque el propio autor advierte de que se trata de un derivado de uso estrictamente investigador por la eliminación de rechazos de seguridad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y PLE, pipeline image-text-to-text |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits en expertos MoE enrutados (group_size=64, affine); 5 bits en PLE (group_size=32); 8 bits en QSA/GDN/lm_head (group_size=64) y shared_expert (group_size=128); visión en BF16 |
| Idiomas soportados | no disponible (etiqueta "korean" y "multilingual-fix" en los tags, sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards; ~39,1 GiB en disco |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 35B parámetros totales y 3B activos según la nomenclatura, con módulos de atención denominados QSA/GDN en el tronco, un módulo PLE (probablemente positional/parallel layer extension) y un cabezal compartido de expertos (shared_expert). El checkpoint incluye además una cabeza MTP (multi-token prediction) de versión 1207 y es compatible con decodificación especulativa DFlash2 y RadixArk/Qwen4-35B-A3B-Dflash2.

El proceso de construcción es un merge en una sola pasada desde BF16 puro: se parte de la base ukisai/Swift-Qwen4-35B-A3B y de la variante Heretic v3 de OS-Software (que modifica 44 tensores de proyección BF16 en capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados). Sobre esa base se aplican dos LoRA: langleak-fix de Baguvics (scale=1.0) y Multilingual-Fix v3.2 de LPFchan (rank=37, scale=0.80 sobre lm_head). El merge se realiza en FP32 y luego se cuantiza en una única pasada, con coseno de peso mínimo post-cuantización reportado de 0,999932 y media de 0,999956. Los expertos MoE se cuantizan a 5 bits desde BF16 con coseno ~0,9989-0,9990. No se especifican datos sobre composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto autorregresiva con modo de razonamiento ("thinking") opcional.
- Procesamiento de imagen y texto (pipeline image-text-to-text); los pesos de visión se conservan en BF16.
- Soporte de decodificación especulativa mediante cabezal MTP propio y modelo draft externo (RadixArk/Qwen4-35B-A3B-Dflash2).
- Modo agente y razonamiento multi-paso, según los ajustes de muestreo diferenciados para "Thinking / Agent Mode" y "Non-Thinking Mode".
- Capacidad multilingüe mejorada mediante la LoRA Multilingual-Fix (con corrección específica para coreano según los tags).
- Comportamiento descensurado (refusal-orthogonalized): reducción o eliminación de rechazos integrados de seguridad.
- Optimización para hardware Apple Silicon vía MLX / oMLX / Splash, con offload SSD del módulo PLE.

## Casos de uso

- Investigación en alineación y seguridad: el checkpoint permite evaluar cómo la ortogonalización de rechazos (Heretic) afecta a la tasa de negativas y a la calidad de respuesta, comparándolo con la base no modificada.
- Escritura creativa sin restricciones en entorno local: el modelo elimina rechazos sistemáticos, por lo que puede usarse en borradores de narrativa o guiones en una máquina Apple con 48-64 GB.
- Evaluación multilingüe en coreano y otras lenguas: la LoRA Multilingual-Fix v3.2 sobre lm_head corrige fugas de idioma (language leak), útil para validar calidad multilingüe frente a la base.
- Asistente multimodal local en Mac: gracias a los pesos de visión en BF16 y a las capacidades conversacionales, permite describir imágenes o responder preguntas sobre capturas sin salir del equipo.
- Generación asistida por decodificación especulativa: combinando el cabezal MTP y DFlash2 se pueden montar demostraciones de alto throughput en Apple Silicon dentro de pipelines de agentes.
- Análisis de código en modo agente: los ajustes de muestreo de Thinking/Agent Mode están pensados para tareas multi-paso; permite orquestar herramientas locales (shell, editor) en prototipos de разработa.
- Pruebas de robustez frente a jailbreaks: al estar ya descensurado, sirve como línea base en estudios que miden la eficacia de defensas posteriores.
- Despliegue experimental con SSD offload: útil para validar la técnica de PLE offload en Macs de 16-32 GB y medir el impacto en latencia frente a residente completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor únicamente reporta métricas internas de fidelidad de cuantización: coseno de peso mínimo post-cuantización de 0,999932 y media de 0,999956, con coseno de expertos MoE en 5 bits de aproximadamente 0,9989-0,9990.

## Requisitos de hardware

- Checkpoint completo: ~39,1 GiB en disco (10 shards safetensors).
- Memoria residente: ~24,7 GiB con offload SSD de PLE activado (qwen4_ple_ssd_offload: true).
- Hardware recomendado: Apple Silicon con memoria unificada de 48-64 GB; con 16-32 GB es obligatorio activar el offload SSD.
- No está pensado para GPU NVIDIA/AMD: es un checkpoint MLX y requiere motores compatibles con MLX (oMLX v0.8.6rc2, Splash).
- Despliegue: `splash serve CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp --kv-format int8`, con trust_remote_code activado.
- Para otros formatos existe la matriz GGUF del mismo autor (repositorios GSQ-RCO y Unsloth UD GGUF en la misma colección), pero no forman parte de este checkpoint.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp | 35B totales / 3B activos (según nomenclatura) | no disponible | MLX safetensors 5 bits | Apache 2.0 | Descensurado, multimodal, MTP, offload SSD |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | BF16 | no disponible | Base sin descensurar ni corrección multilingüe |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | BF16 | no disponible | Descensurado (Heretic v3) sin Multilingual-Fix |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp | 35B / 3B | no disponible | MLX safetensors 5 bits | Apache 2.0 | Misma cuantización pero sin descensurar |

No se dispone de datos suficientes para comparar rendimiento numérico con terceros; la comparación se limita a variantes de la misma familia.

## Limitaciones y advertencias

- Checkpoint descensurado: los rechazos integrados de seguridad se reducen o eliminan sustancialmente. El autor lo etiqueta como uso de investigación y desaconseja producción sin filtros externos.
- Riesgo de alucinación: no hay benchmarks publicados ni evaluación independiente que caracterice su fiabilidad.
- Compatibilidad limitada: es un formato MLX (Splash/oMLX), no ejecutable directamente en vLLM, llama.cpp, TGI u Ollama; para esas plataformas debe recurrirse a la matriz GGUF paralela del autor.
- Requiere trust_remote_code, lo que implica ejecutar código del repositorio.
- No se especifica longitud de contexto máxima, lista de idiomas ni datos de entrenamiento; la cobertura multilingüe se apoya solo en los tags y en la LoRA de corrección.
- La cuantización en 5 bits introduce pérdidas medidas en coseno de pesos (~0,9989 en expertos) aunque no cuantificadas en calidad downstream.
- El checkpointer está orientado a memoria unificada Apple; en Macs de 16-32 GB depende del offload SSD con la penalización de latencia correspondiente.
- Aunque la licencia declarada es Apache 2.0, el autor impone una advertencia de uso investigador; conviene revisar la política legal antes de uso comercial.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base descensurada: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cuantización de referencia: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo draft DFlash2 para decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cartera unificada oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Variantes GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variantes GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variantes GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variantes GGUF Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Variantes Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variantes Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Variante oQ3e-mtp (3 bits): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante oQ6e-mtp (6 bits): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante oQ8e-mtp (8 bits): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
