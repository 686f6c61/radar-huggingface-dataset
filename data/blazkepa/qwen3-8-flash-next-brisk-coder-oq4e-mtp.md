# blazkepa/Qwen3.8-Flash-Next-Brisk-Coder-oQ4e-MTP

## Resumen

Qwen3.8-Flash-Next-Brisk-Coder-oQ4e-MTP es una variante derivada del modelo Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario blazkepa en Hugging Face. Se trata de una compilación experimental orientada a Apple Silicon que combina varias técnicas de compresión y aceleración: cuantización de 4 bits en formato MLX, poda de expertos (expert pruning) basada en la máscara RCO publicada por ISTA-DASLab, una edición de pesos contra bucles de reconsideración, un adaptador LoRA que detiene el razonamiento cuando la respuesta ya es válida, y la cabeza MTP (multi-token prediction) completa para decodificación especulativa.

El modelo parte de una arquitectura MoE (mixture of experts) con 48 capas, 512 expertos enrutados por capa y enrutamiento top-10. La intervención principal reduce de 512 a 256 los expertos enrutados por capa, eliminando las filas correspondientes del router y conservando los expertos restantes sin recuantizar. El resultado es un modelo de aproximadamente 119.570 millones de parámetros totales en disco (78,9 GB), pensado para ejecutarse en Macs de 128 GB mediante oMLX, con velocidades de 116 tok/s en contexto corto y 88 tok/s a 19k de contexto con MTP activo.

Su relevancia es doble: por un lado, demuestra un flujo de trabajo reproducible de poda de expertos sobre pesos cuantizados ya existentes; por otro, evidencia el coste de esa poda en capacidades generales. Según el autor, el modelo es claramente peor que su base fuera del código (MMLU en inglés cae de 89 % a 77 %) y el chat en polaco está roto. Es, por tanto, una herramienta especializada en código y uso agéntico, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con Gated DeltaNet, 48 capas, 512 expertos enrutados por capa (reducidos a 256), enrutamiento top-10, shared expert, torre de visión y cabeza MTP |
| Parámetros totales | 119.570.546.579 (aproximadamente 119,6 mil millones) |
| Parámetros activos | No disponible (el autor no publica el recuento de parámetros activos tras la poda) |
| Longitud de contexto | No disponible (el autor cita pruebas a 19k de contexto, pero no declara la ventana máxima) |
| Tipos de cuantización | 4 bits (oQ4e) en formato MLX; pesos de expertos en 4 bits; resto de componentes byte-idénticos a la base Brisk |
| Idiomas soportados | Inglés (declarado); el resto de idiomas no probados y probablemente degradados |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | safetensors (MLX), con `model-mtp.safetensors` separado para la cabeza MTP |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-Flash-Next: un transformer MoE con 48 capas, 512 expertos enrutados por capa con enrutamiento top-10, un shared expert, capas de atención con Gated DeltaNet, una torre de visión y una cabeza MTP (multi-token prediction) con sus propios 512 expertos. La modificación principal consiste en aplicar la máscara de asignación RCO publicada por ISTA-DASLab, que selecciona 256 de los 512 expertos por capa orientados a código, uso agéntico y visión. En cada capa se eliminan los expertos no incluidos y las filas correspondientes del router; los expertos conservados son byte-idénticos a los de la base, sin recuantización. La torre de visión, el shared expert, la tabla n-gram y las capas de atención también permanecen idénticos.

Sobre esa base podada se mantienen las intervenciones de la variante Brisk: una edición de pesos diseñada para evitar bucles del tipo "Wait, let me reconsider…" y un adaptador LoRA que detiene el razonamiento una vez que la respuesta es funcional. La cabeza MTP se conserva íntegra (1,7 GB, 512 expertos propios) y `config.json` declara `mtp_num_experts: 512`. No se documentan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, fases de RLHF o DPO) ni detalles sobre el proceso de alineación de la base Qwen3.8-Flash-Next. El autor indica que el modelo está pensado para usarse con el modo thinking activado y que sus pruebas usaron temperatura 0,6, top_p 0,95 y top_k 20.

## Capacidades

- Generación de código: capacidad principal del modelo, evaluada sobre un subconjunto de 100 tareas de LiveCodeBench release_v6 con un pass@1 del 77 % en modo thinking.
- Razonamiento multi-paso con modo thinking: el autor lo recomienda con thinking activado y reporta que el LoRA incluido detiene el razonamiento cuando la respuesta ya funciona.
- Decodificación especulativa mediante cabeza MTP: aceptación de borradores del 91 % en contexto corto y del 86 % a 19k de contexto.
- Uso agéntico: la máscara RCO de ISTA-DASLab fue seleccionada específicamente para código, uso agéntico y visión, aunque el autor no detalla herramientas concretas soportadas.
- Capacidades de visión: la torre de visión se conserva byte-idéntica a la base, pero el autor no reporta evaluaciones de visión en esta variante.
- Multilingüismo: limitado; solo se declara inglés y el autor advierte que el chat en polaco está roto y que otros idiomas probablemente estén afectados.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: el modelo cabe en un Mac de 128 GB con oMLX y ofrece 116 tok/s en contexto corto, lo que permite usarlo como copiloto de programación sin conexión a servicios externos.
- Generación de código en tareas de competición o algoritmia: el 77 % de pass@1 en LiveCodeBench release_v6 y el rendimiento en tareas difíciles (26 de 46) lo hacen adecuado para problemas de razonamiento algorítmico donde el modo thinking aporta ventaja.
- Refactorización y corrección de lógica: la edición de pesos contra bucles de reconsideración y el LoRA que corta el razonamiento cuando la respuesta ya es válida reducen el consumo de tokens (1,31 M frente a 1,66 M de la base con la misma máscara) en tareas de depuración iterativa.
- Pipelines agénticos de código: la máscara RCO fue diseñada para uso agéntico, y la decodificación especulativa con MTP mantiene velocidades de 88 tok/s a 19k de contexto, útil en bucles de agente con historial largo.
- Evaluación de técnicas de poda de expertos: el modelo sirve como referencia reproducible para investigadores que quieran medir el impacto de reducir expertos en un MoE cuantizado, ya que el autor publica la máscara (`expert_mask.json`) y verifica los 12.288 índices contra la asignación de ISTA.
- Prototipado en entornos con restricciones de memoria: con la tabla n-gram en SSD, el modelo ocupa unos 44 GB, lo que permite probarlo en equipos de 64 GB (aunque el autor no lo ha verificado ni conoce la velocidad en ese modo).
- Investigación sobre decodificación especulativa: la cabeza MTP completa y los datos de aceptación de borradores publicados permiten estudiar el equilibrio entre velocidad y calidad en decodificación especulativa sobre MoE podados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un subconjunto fijo de 100 tareas de LiveCodeBench release_v6 (23 fáciles, 31 medias, 46 difíciles), modo thinking `xhigh`, temperatura 0,6 / top_p 0,95 / top_k 20, 32.768 tokens, oMLX 0.8.0, una ejecución por modelo. El propio autor advierte que las tareas pueden estar contaminadas y que sus cifras no son comparables con las de ISTA-DASLab por diferencias de setup.

| Modelo | pass@1 | Fácil / medio / difícil | Límite de tokens alcanzado | Tokens totales |
|---|---|---|---|---|
| Base + máscara ISTA | 68 | 23 / 29 / 16 | 29 | 1,66 M |
| norev + máscara ISTA | 74 | 23 / 29 / 22 | 23 | 1,46 M |
| Este modelo (Brisk + máscara ISTA) | 77 | 23 / 28 / 26 | 19 | 1,31 M |
| Base, 512 expertos | 63 | 23 / 25 / 15 | 33 | 1,71 M |
| norev, 512 expertos | 69 | 23 / 28 / 18 | 28 | 1,47 M |
| Brisk, dos ejecuciones | 75 / 78 | 22–23 / 28–29 / 25–26 | 20 / 17 | 1,32 / 1,30 M |

El autor reporta además una comparación pareada frente a base + máscara ISTA: +10 / −1 tareas (sign test p = 0,012), con las diez mejoras en tareas difíciles y un 34 % menos de tokens en las 67 tareas que ambos resuelven. Frente a Brisk con todos los expertos, la diferencia es de +5 / −3 y +4 / −5, sin diferencia apreciable. El LoRA aporta 74 → 77 (+5 / −2, p = 0,45), dentro del ruido. MMLU en inglés: 89 % en Brisk frente a 77 % en esta variante.

Rendimiento de inferencia medido por el autor en un MacBook Pro M5 Max de 128 GB: 116 tok/s en contexto corto y 88 tok/s a 19k con MTP activo; 70 y 62 tok/s sin MTP; aceptación de borradores del 91 % y 86 % respectivamente.

## Requisitos de hardware

- Memoria en disco: 79 GB con todos los componentes residentes; unos 44 GB si la tabla n-gram se mantiene en SSD (estimación del autor fuera de oMLX, no medida dentro de oMLX).
- Memoria en RAM: oMLX reporta 74 GiB con todo residente en un Mac de 128 GB.
- Hardware probado: MacBook Pro M5 Max de 128 GB con macOS 26 y oMLX 0.8.0 (única configuración verificada).
- Equipos de 64 GB: el autor estima que oMLX movería la tabla n-gram a SSD y que podría caber con una petición simultánea, pero no lo ha probado ni conoce la velocidad en ese modo.
- GPU NVIDIA: no disponible; el modelo está empaquetado en formato MLX y depende de oMLX, por lo que no se documenta soporte para CUDA, vLLM, TGI ni llama.cpp.
- Despliegue: oMLX 0.8.0 o superior en Apple Silicon; versiones anteriores y otros cargadores pueden no reconocer `mtp_num_experts`.
- Latencia y throughput: 116 tok/s en contexto corto y 88 tok/s a 19k con MTP; 70 y 62 tok/s sin MTP, en flujo único y en caliente.

## Comparativa con modelos similares

| Modelo | Parámetros | Expertos | Contexto | pass@1 (LiveCodeBench, harness del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Brisk + máscara ISTA) | 119,6 mil millones | 256 por capa | No disponible | 77 | qwen-community-1.0 | Hugging Face, formato MLX |
| Brisk (base sin poda) | No disponible | 512 por capa | No disponible | 75 / 78 | qwen-community-1.0 | Hugging Face, formato MLX |
| Base + máscara ISTA | No disponible | 256 por capa | No disponible | 68 | qwen-community-1.0 | Hugging Face |
| Base Qwen3.8-Flash-Next (512 expertos) | No disponible | 512 por capa | No disponible | 63 | qwen-community-1.0 | Hugging Face |

La comparación se limita a las variantes derivadas del mismo modelo base que el autor evalúa con su propio harness; no se dispone de datos comparables frente a modelos de otros desarrolladores. El autor señala que la poda reduce la memoria de los expertos enrutados a la mitad (aproximadamente 44 GB frente a 86 GB de Brisk con la tabla n-gram en SSD) manteniendo la misma velocidad que Brisk, a costa de una caída de 12 puntos en MMLU en inglés.

## Limitaciones y advertencias

- Degradación fuera de código: MMLU en inglés cae de 89 % a 77 % respecto a Brisk; el modelo es "claramente peor" fuera de tareas de programación según el autor.
- Multilingüismo roto: el chat en polaco está roto y el autor advierte que otros idiomas probablemente estén afectados, aunque no los probó.
- Contaminación de benchmarks: las tareas de LiveCodeBench usadas son anteriores al modelo y el autor reconoce que pueden estar contaminadas; además, sus cifras no son comparables con las de ISTA-DASLab.
- Evidencia estadística débil en algunos casos: la mejora de la máscara (68 frente a 63) no es concluyente (p = 0,23) y el LoRA aporta una mejora dentro del ruido (p = 0,45).
- Versión desactualizada de la base: el modelo parte de la revisión `b12346d7` (noviembre) y no incluye la actualización de diciembre de Brisk a `down_proj` en 4 bits.
- Dependencia de oMLX 0.8.0: otros cargadores y versiones anteriores pueden no interpretar `mtp_num_experts`; no hay soporte documentado para CUDA, vLLM, TGI o llama.cpp.
- Licencia: qwen-community-1.0, con posibles restricciones para uso comercial que deben revisarse en el enlace de licencia de Qwen antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un derivado de Qwen3.8-Flash-Next, hereda los sesgos y riesgos de la base, no evaluados en esta ficha.
- Uso previsto: pensado para thinking activado; el autor no probó la configuración de generación por defecto (`generation_config.json` mantiene temperatura 1,0 de Qwen).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-Coder-oQ4e-MTP
- Modelo base Brisk: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP
- Máscara RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Repositorio de oMLX: https://github.com/jundot/omlx
- Licencia Qwen Community 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Paper referenciado: arxiv:2605.00649 (no verificado en la información disponible)
