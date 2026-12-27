# Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-100m-10xlmhead-grpo-lora-60f

## Resumen

MLPRobot 1.5B (LoRA) + 10× `lm_head` + 100M MLP + Online MuJoCo GRPO es una política visuomotora para robótica publicada por el usuario de Hugging Face `Mikeyyyyhyyhyyyyyh`. Parte de `Qwen/Qwen2.5-1.5B-Instruct` y lo adapta mediante LoRA bajo PEFT junto a una cabeza de lenguaje ensanchada diez veces (`lang_dim` de 1024 a 10 240), una CNN CoordConv de 60 fotogramas y un MLP residual escalable, con un total de 1,709 mil millones de parámetros.

El modelo resuelve la generación de acciones continuas de extremo a extremo del manipulador (`[dx, dy, dz, dyaw, grip]` en `[-1, 1]`) a partir de una instrucción en lenguaje natural, el histórico de los últimos 60 fotogramas RGB de 64×64 y las últimas 60 acciones. Se entrena exclusivamente con 180 demostraciones de plegado de tela en MuJoCo (5 épocas de SFT) más 12 iteraciones de GRPO online con estabilización por región de confianza.

Su relevancia radica en la generalización fuera de dominio (zero-shot) a tareas no vistas durante el entrenamiento (cocina, clasificación y apilado), con métricas declaradas por el autor de hasta 100,0 % de éxito en tela vista y 75,0 % en tela no vista, y un agregado zero-shot de tres tareas de 0,466 en puntuación. El repositorio es de tamaño reducido (0,3 GB) porque el backbone base se descarga desde el Hub y el adaptador LoRA se fusiona en tiempo de carga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: CNN CoordConv de 60 fotogramas + transformer Qwen2 adaptado con LoRA + cabeza `lm_head` ensanchada 10× + MLP residual Pre-LN |
| Parámetros totales | 1,709 mil millones (160,91 M de política + 4,36 M de adaptador LoRA de Qwen2.5 + 1,544 mil millones de base Qwen2.5) |
| Parámetros activos | No es MoE; 20,14 M ajustados durante GRPO |
| Longitud de contexto | 60 fotogramas RGB (64×64) y 60 acciones previas más instrucción en lenguaje natural; no disponible el límite de tokens del LLM |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (las instrucciones se procesan con el backbone Qwen2.5, sin lista declarada de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 308 MB; `qwen_lora_adapter/adapter_model.safetensors`, 17 MB) |

## Arquitectura y entrenamiento

El modelo encadena tres bloques. Primero, `FrameHistoryCNN`, una CNN CoordConv de 8,83 M de parámetros que codifica los últimos 60 fotogramas RGB `(B, 60, 3, 64, 64)` en tokens visuales `(B, 60, 128)` y un vector visual fusionado temporalmente de 1024 dimensiones (`z_vis`). Segundo, el backbone `Qwen/Qwen2.5-1.5B-Instruct` con adaptadores LoRA PEFT (`r=16`, `alpha=32`) en `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 28 capas de atención (4,36 M de parámetros), que procesa tokens intercalados `(frame_t, action_t)` junto a la instrucción en lenguaje natural; la representación final pasa por una `RobotInstructionLMHead` diez veces más ancha (`1536 → 10240` más `LayerNorm(10240)`, 15,76 M). Tercero, una fusión multimodal que concatena `[z_llm (10240), z_vis (1024), 300 acciones aplanadas]` en un vector de 11 564 dimensiones y lo proyecta mediante un MLP residual Pre-LN (`hidden_dim=3890`, 3 bloques residuales, 135,89 M) a la acción continua de 5 componentes.

El entrenamiento se restringe a 180 demostraciones de plegado de tela en MuJoCo durante 5 épocas de SFT y continúa con 12 iteraciones de GRPO online con región de confianza de pesos, con recompensas únicamente de plegado de tela y cero datos de cocina, clasificación o apilado. El autor documenta que escalar `lm_head` diez veces sin reescalar la tasa de aprendizaje de RL (`lr=1.2e-4`, `kl_beta=0.08`) dispara la divergencia KL entre política y política SFT hasta 3,32-3,76, lo que degrada el rendimiento (de 81,3 % a 45,8 % de media en dominio); aplicar un factor `1/√10` sobre la tasa (`3.8e-5`) estabiliza el entrenamiento. El adaptador LoRA se fusiona automáticamente en el backbone al cargar, con sobrecoste nulo en inferencia.

## Capacidades

- Control visuomotor continuo de un brazo robótico: predice acciones de 5 dimensiones `[dx, dy, dz, dyaw, grip]` en el rango `[-1, 1]`.
- Condicionamiento por lenguaje natural: acepta instrucciones en texto (por ejemplo, plegar el borde izquierdo de la tela) procesadas por el backbone Qwen2.5 adaptado.
- Memoria temporal de 60 fotogramas RGB y 60 acciones previas, lo que permite políticas reactivas con ventana histórica amplia.
- Plegado de tela en MuJoCo con éxito declarado del 100,0 % en escenarios vistos y 75,0 % en no vistos.
- Transferencia zero-shot a tareas no entrenadas: cocina (12,5 % de éxito), clasificación (29,2 %) y apilado (4,2 %).
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión general fuera del dominio de control ni modo de razonamiento explícito.
- No se declara capacidad multilingüe más allá de la heredada del backbone Qwen2.5.

## Casos de uso

- Plegado robótico de ropa en células de manipulación: el modelo consume la instrucción y los 60 fotogramas previos para emitir la siguiente acción del efector final, con una tasa de éxito declarada del 100,0 % en configuraciones vistas de MuJoCo.
- Investigación en aprendizaje por refuerzo aplicado a robótica: el checkpoint sirve como referencia reproducible de GRPO online con KL controlada y un `lm_head` ensanchado, útil para comparar estabilidad de entrenamiento.
- Evaluación de transferencia zero-shot entre tareas: su agregado de 0,466 en cocina, clasificación y apilado permite medir cuánto generaliza una política entrenada solo con telas a tareas de manipulación distintas.
- Base para ajuste fino con LoRA en dominios concretos: al ser un adaptador PEFT sobre Qwen2.5, se pueden entrenar nuevos adaptadores para tareas de manipulación específicas reutilizando el backbone congelado.
- Simulación de brazos robóticos en MuJoCo con integración en pipelines de evaluación: el modelo se carga con `AutoModel.from_pretrained(..., trust_remote_code=True)` y acepta tensores de 60 fotogramas y 60 acciones, encajando en bucles de simulación automatizados.
- Prototipado de políticas instruccionales de bajo coste de memoria: al descargar solo ~325 MB de pesos (más el backbone base desde el Hub), es viable experimentar en una sola GPU consumer.
- Estudio de escalado de cabezas de lenguaje en políticas visuomotoras: el repositorio documenta la comparativa entre `1x` y `10x lm_head` con y sin LoRA, útil como caso de análisis arquitectónico.

## Benchmarks y rendimiento

Los datos siguientes son los publicados por el autor en la model card, con 24 episodios emparejados por split (120 episodios por modelo) en MuJoCo tras entrenar solo con plegado de tela.

| Modelo | Tela vista (en dominio) | Tela no vista (en dominio) | Media en dominio (éxito / puntuación / error) | Cocina zero-shot | Clasificación zero-shot | Apilado zero-shot | Agregado 3 tareas zero-shot (puntuación / éxito / cos. dirección) |
|---|---|---|---|---|---|---|---|
| Orig HF 1x GRPO (eval. en vivo) | 54,2 % / 0,627 | 45,8 % / 0,637 | 50,0 % / 0,632 / 7,65 cm | 12,5 % / 0,241 | 8,3 % / 0,213 | 0,0 % / 0,522 | 0,325 / 6,9 % / +0,37 |
| 1x lm_head SFT | 95,8 % / 0,823 | 58,3 % / 0,669 | 77,1 % / 0,746 / 5,35 cm | 12,5 % / 0,208 | 25,0 % / 0,549 | 12,5 % / 0,590 | 0,449 / 16,7 % / +0,17 |
| 1x lm_head SFT+GRPO | 91,7 % / 0,802 | 66,7 % / 0,686 | 79,2 % / 0,744 / 5,35 cm | 16,7 % / 0,241 | 25,0 % / 0,514 | 8,3 % / 0,560 | 0,438 / 16,7 % / +0,22 |
| 10x lm_head SFT | 100,0 % / 0,810 | 62,5 % / 0,716 | 81,3 % / 0,763 / 5,04 cm | 8,3 % / 0,214 | 20,8 % / 0,614 | 0,0 % / 0,520 | 0,449 / 9,7 % / +0,20 |
| 10x lm_head GRPO (sin escalar) | 58,3 % / 0,688 | 33,3 % / 0,626 | 45,8 % / 0,657 / 7,25 cm | 0,0 % / 0,192 | 12,5 % / 0,442 | 0,0 % / 0,477 | 0,371 / 4,2 % / +0,02 |
| 10x lm_head GRPO (estab. 1/√10) | 95,8 % / 0,822 | 75,0 % / 0,733 | 85,4 % / 0,778 / 4,63 cm | 8,3 % / 0,196 | 37,5 % / 0,625 | 4,2 % / 0,436 | 0,419 / 16,7 % / +0,18 |
| 10x GRPO + LoRA Qwen2.5 (este repo) | 100,0 % / 0,870 | 75,0 % / 0,754 | 87,5 % / 0,812 / 3,98 cm | 12,5 % / 0,242 | 29,2 % / 0,607 | 4,2 % / 0,549 | 0,466 / 15,3 % / +0,34 |

No hay datos publicados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Parámetros: 1,709 mil millones en total, de los cuales 160,91 M forman la política y 4,36 M el adaptador LoRA; el backbone Qwen2.5 se descarga aparte desde el Hub. La información advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño en disco de los pesos ni la VRAM a partir de él.
- Peso de los ficheros entregados: `model.safetensors` de 308 MB más `adapter_model.safetensors` de 17 MB (0,3 GB de repositorio), sin contar el backbone base.
- VRAM estimada: no disponible de forma explícita; la guía de uso ejecuta la inferencia en `bfloat16` sobre CUDA, lo que implica al menos cargar el backbone Qwen2.5-1.5B completo más la cabeza y el MLP (~1,7 mil millones de parámetros). El cálculo exacto de VRAM no está documentado.
- GPU recomendadas: no disponibles; el código de ejemplo emplea `cuda` y autocast en `bfloat16`, sin especificar modelos de GPU concretos.
- GPU de consumo: no se indica compatibilidad confirmada con RTX 4090 ni con tarjetas de menor VRAM.
- Despliegue: transformers con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `peft` instalado (`pip install peft`) para fusionar el adaptador LoRA. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que por otro lado no son habituales para políticas visuomotoras.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (`10x GRPO + Qwen2.5 LoRA`) | 1,709 mil millones | 60 fotogramas + 60 acciones + instrucción | 87,5 % medio en dominio; 0,466 zero-shot | Apache 2.0 | Hugging Face |
| `mlprobot-1.5b-100m-grpo-60f` (versión base) | No disponible | 60 fotogramas | 50,0 % / 0,632 / 7,65 cm (evaluación en vivo) | No disponible | Hugging Face |
| `mlprobot-1.5b-100m-10xlmhead-grpo-stab-60f` (LLM congelado) | No disponible | 60 fotogramas | 85,4 % / 0,778 / 4,63 cm; 37,5 % en clasificación zero-shot | No disponible | Hugging Face |

No se dispone de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con 180 demostraciones de plegado de tela en MuJoCo; no hay representación de otras tareas y las tasas zero-shot son bajas (4,2 % en apilado, 12,5 % en cocina).
- El rendimiento en tela vista (100,0 %) y no vista (75,0 %) proviene de un autominforme del autor con 24 episodios emparejados por split; la muestra es pequeña y no está verificada por terceros.
- El repositorio muestra 0 descargas y 0 me gusta en el momento de la consulta; no hay evidencia independiente de uso ni de reproducción de resultados.
- El código remoto (`trust_remote_code=True`) obliga a ejecutar lógica del autor al cargar el modelo; conviene auditar el código antes de usarlo en producción.
- Añadir una cabeza λ de 10× sin reescalar la tasa de aprendizaje de GRPO provoca divergencia KL (3,32-3,76) y degrada el rendimiento hasta 45,8 % en dominio; el entrenamiento con RL es sensible a estos hiperparámetros.
- No se declara el límite de idiomas ni la robustez ante instrucciones lingüísticas fuera del alcance de adiestramiento.
- No se documentan sesgos, riesgo de alucinación en tareas de texto ni cuantizaciones; el modelo es una política controlada y no un generador de lenguaje de uso general, por lo que el text-generado podría presentar fallos fuera de su dominio.
- Licencia Apache 2.0: permite uso comercial y modificación, siempre que se cumplan las cláusulas habituales (atribución, avisos de cambios); no se indican restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-100m-10xlmhead-grpo-lora-60f
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Checkpoint precedente: https://huggingface.co/Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-100m-grpo-60f
- Release gemela con LLM congelado: https://huggingface.co/Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-100m-10xlmhead-grpo-stab-60f
