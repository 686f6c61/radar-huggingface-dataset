# btdeviant/r1-distill-qwen-1.5b-wsp-oe-tapered-safe-r16

## Resumen

`btdeviant/r1-distill-qwen-1.5b-wsp-oe-tapered-safe-r16` es un adaptador LoRA de rango 16 (35,27 MB en safetensors `bf16`) que se acopla sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. No es un modelo independiente: es un "cartucho" de razonamiento que el autor, btdeviant, construye mediante programación en espacio de pesos (weight-space programming) con la herramienta `Mad-Deecent/wsp-workbench`, sin fine-tuning ni descenso de gradiente. La técnica consiste en extraer y recombinar mediante SVD las diferencias de pesos post-entrenamiento de tres checkpoints RL abiertos.

El objetivo declarado es afinar el razonamiento STEM del modelo base, reducir los bucles repetitivos de pensamiento típicos de la familia R1 y recortar el tiempo de generación, manteniendo intactas las capacidades de código y tool calling. El autor reporta en su holdout de 179 ejemplos STEM un salto de 23,23% a 40,55% (+17,32 pp, p=5e-5), una reducción del 49,1% en tiempo de GPU y una caída de la truncación por límite de tokens del 39,94% al 1,40%.

Es relevante ahora como ejemplo de una línea emergente de adaptación de modelos sin entrenamiento: adaptadores de decenas de megas que modifican el comportamiento de un modelo de 1.500 millones de parámetros sin tocar sus pesos y que pueden distribuirse en formato PEFT o GGUF para `llama.cpp`, Ollama y vLLM. El repositorio tiene un tamaño de 0,1 GB, 100 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2 (modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 35,27 MB de pesos de adaptador (`adapter_model.safetensors`, `bf16`); parámetros totales del modelo base no disponibles en la información proporcionada |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Adaptador en `bf16` (safetensors) y `fp16` (GGUF v3); el autor indica pruebas unitarias en `fp32`/`fp16`/`bf16` del formato GGUF |
| Idiomas soportados | No disponibles (el modelo base es DeepSeek-R1-Distill-Qwen-1.5B; el adaptador no declara idiomas) |
| Licencia | `other`, con nombre `mitnc-1.0` |
| Formato de pesos | `safetensors` (PEFT, rango 16) y GGUF v3 (`oe-tapered-safe-r16-fp16.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (`r=16`) que se aplica sobre `DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only de la familia Qwen2 destilado de DeepSeek-R1. No se ha realizado entrenamiento supervisado, RLHF, DPO ni descenso de gradiente alguno sobre este adaptador. Según la model card, los pesos se obtuvieron con `Mad-Deecent/wsp-workbench` (consolidado desde el repositorio legado `Mad-Deecent/wsp-evolve`, rama `wave1-frozen`) mediante descomposición SVD de las diferencias de pesos post-entrenamiento extraídas de tres checkpoints RL abiertos y su recombinación posterior.

La innovación técnica principal es, por tanto, metodológica: generar un adaptador útil sin coste de entrenamiento a partir de señales ya presentes en checkpoints existentes, con control de rango y espectro ("tapered": magnitudes de valores singulares ajustadas por capa). El autor incluye además un control aleatorio emparejado por espectro (mismo rango y mismas magnitudes singulares por capa) que obtiene 22,18% en STEM frente al 40,55% del adaptador, lo que respalda que la ganancia proviene de las direcciones aprendidas y no de un simple amortiguamiento de bucles.

La model card recomienda ejecutar el adaptador sin penalizaciones de repetición ni frecuencia: apilarlas redujo la tasa de acierto en sus pruebas multiturno del 63,3% al 53,3%. El autor también señala una limitación de verificación: el formato binario GGUF v3 del adaptador está validado contra `llama.cpp` y cubierto por pruebas unitarias, pero la comprobación de paridad de precisión de extremo a extremo sobre GGUF base cuantizados (`Q4_K_M`/`Q8_0`) sigue pendiente.

## Capacidades

- Razonamiento matemático y STEM en un solo turno: mejora sustancial del holdout micro-STEM (23,23% del base a 40,55%).
- Generación de código en Python: HumanEval del base 68,75% a 78,75% con el adaptador.
- Verificación de código en bucle multiturno con ejecución real de Python: tasa de acierto del 38,3% al 63,3% frente al base en 30 tareas × 2 semillas.
- Tool calling / function calling en formato JSON: del 66,67% al 75,00%.
- Seguimiento de instrucciones (IFEval): del 31,25% al 41,25%.
- Control de bucles de razonamiento: la truncación por `max_tokens` baja del 39,94% al 1,40% y la mediana de tokens necesarios para resolver cae a 2.053 desde 2.773.
- Modo de razonamiento: heredado del base DeepSeek-R1-Distill (la model card no describe etiquetas adicionales; las "etiquetas think" provienen del modelo base).
- Multilingüe y visión: no disponibles; el adaptador no declara capacidades propias ni el modelo base las ofrece en esta ficha.

## Casos de uso

- Tutoría o asistencia en ejercicios STEM: el adaptador reduce la mediana de tokens resueltos (2.053 frente a 2.773) y evita que el modelo agote el presupuesto de tokens en bucles; es adecuado en entornos con límites estrictos de latencia por pregunta.
- Corregir el base para razonamiento matemático en producción: el salto de 17,32 puntos porcentuales en STEM con un artefacto de 35 MB permite actualizar un despliegue existente de R1-Distill-Qwen-1.5B sin reentrenar ni redistribuir pesos completos.
- Agentes de código con verificación ejecutable en bucle: en tareas multiturno con ejecución de Python el adaptador sube del 38,3% al 63,3%, por lo que encaja en pipelines donde el modelo propone código, el entorno lo ejecuta y el modelo corrige con la salida.
- Generación de llamadas a herramientas con esquema JSON: el 75,00% en JSON Tool-Call permite usarlo en integraciones que parsean salidas estructuradas, con la precaución de no aplicar penalizaciones de repetición.
- Despliegue en portátil o equipo sin GPU dedicada mediante `llama.cpp` u Ollama: al ser un LoRA de 35 MB sobre una base de 1,5B en GGUF, puede aplicarse con `llama-server --lora` o un `Modelfile` de Ollama sin cambiar el modelo base cuantizado.
- Evaluación de investigación sobre programación en espacio de pesos: el adaptador y su control aleatorio emparejado por espectro sirven como referencia reproducible para estudiar si un LoRA puede modificar el comportamiento de razonamiento sin entrenamiento.
- Reducción de coste de inferencia: el autor reporta una disminución del 49,1% de tiempo de GPU en el holdout de 179 ejemplos (352,6 s frente a 692,1 s), lo que se traduce en menor coste por consulta en cargas por lotes de STEM.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Holdout de un solo turno, N=179, temperatura 0,6, k=4 y `max_tokens=6144`:

| Modelo / adaptador | Micro-STEM | HumanEval | IFEval | JSON Tool-Call | Mediana de tokens resueltos | Truncación por max tokens | Tiempo GPU |
|---|---|---|---|---|---|---|---|
| Base (`R1-Distill-Qwen-1.5B`) | 23,23% | 68,75% | 31,25% | 66,67% | 2.773 | 39,94% | 692,1 s |
| Control aleatorio emparejado por espectro | 22,18% | — | — | — | — | — | — |
| Semilla compacta `r=4` (8,85 MB) | 40,75% | 70,00% | 47,50% | 56,25% | 2.346 | 2,93% | 407,8 s |
| Este cartucho (`r=16`, 35,27 MB) | 40,55% | 78,75% | 41,25% | 75,00% | 2.053 | 1,40% | 352,6 s |

El propio autor advierte de que en STEM de un solo turno el `r=16` empata estadísticamente con la semilla `r=4` (40,55% frente a 40,75%, p=1,0; su comprobación estricta de 4 puertas devolvió `all_4_gates_passed: false`). La ventaja del `r=16` está en el equilibrio: 6/6 guardarraíles de comportamiento superados, recuperación de JSON Tool-Call (56,25% a 75,00%) y HumanEval (70,00% a 78,75%), y un 49,1% menos de tiempo GPU frente al base.

Verificación de código multiturno con verificador Python aislado (N=30 tareas × 2 semillas = 60 episodios por brazo, temperatura 0,6, `max_tokens=2048` salvo indicación):

| Configuración | Tasa de acierto | Acierto en turno 1 | Notas |
|---|---|---|---|
| Base (`R1-Distill-Qwen-1.5B`) | 38,3% (23/60) | — | Línea base |
| Control aleatorio emparejado por espectro (`r=16`) | 40,4% (23/57) | — | Igual al base; respalda que importan las direcciones de los pesos |
| Semilla compacta `r=4` (8,85 MB) | 56,7% (34/60) | — | Subida fuerte frente al base |
| Base + penalizaciones de decodificación (`rep=1,08`, `freq=0,05`, `max=1536`) | 60,0% (36/60) | 31,7% | Gana por supresión de bucles (p=0,0328 frente al base) |
| Este cartucho sin penalizaciones | 63,3% | no disponible en el extracto | El autor indica que apilar penalizaciones sobre el adaptador baja al 53,3% |

Guardarraíles de seguridad y regresión: 6/6 PASS, con HumanEval 78,75%, JSON Tool-Call 75,00% e IFEval 41,25%. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible. El extracto de la model card se interrumpe en la fila del cartucho, por lo que no constan más comparadores certificados.

## Requisitos de hardware

- VRAM para el adaptador: 35,27 MB en `bf16`; el adaptador añade un coste de memoria despreciable frente a los pesos del modelo base.
- VRAM del modelo base: no se publica en la información proporcionada; para orientación, el autor muestra una ejecución con `DeepSeek-R1-Distill-Qwen-1.5B-Q8_0.gguf` y el LoRA en `llama.cpp`, y un ejemplo en Python con `torch_dtype=torch.bfloat16` y `device_map="auto"`. Cualquier cifra concreta de VRAM debe medirse, ya que el autor advierte de que el recuento de parámetros no está verificado.
- GPU recomendadas: no disponibles. El autor no publica recomendaciones de GPU. El tiempo GPU reportado en benchmarks (692,1 s para el base y 352,6 s para el cartucho en 179 ejemplos) corresponde a un hardware no especificado.
- GPU de consumo: el autor recomienda la ruta `llama.cpp`/Ollama como la más sencilla en un portátil, lo que implica que puede ejecutarse en GPU de consumo o incluso en CPU, aunque no se indica qué tarjetas concretas se han probado.
- Opciones de despliegue: `llama.cpp` (`llama-server --lora`), Ollama (`ADAPTER` en el `Modelfile`), Python con `transformers` + `peft` (`PeftModel.from_pretrained`) y vLLM (`--enable-lora --max-lora-rank 16 --lora-modules`).
- Latencia y rendimiento: el autor reporta una reducción del 49,1% del tiempo GPU (352,6 s frente a 692,1 s) y una mediana de 2.053 tokens resueltos frente a 2.773. Parámetros extraídos de la configuración recomendada: temperatura 0,6, `top_p` 0,95, `max_new_tokens` 2048, sin penalizaciones de repetición.
- Precisión del formato GGUF: el adaptador GGUF está validado frente a `llama.cpp` y tiene pruebas unitarias, pero el autor declara pendiente la comprobación de paridad de precisión frente a GGUF base cuantizados `Q4_K_M` y `Q8_0`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | STEM (holdout 179) | HumanEval | JSON Tool-Call | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| Base `DeepSeek-R1-Distill-Qwen-1.5B` | Modelo completo | No disponible (1.500 M nominales) | No disponible | 23,23% | 68,75% | 66,67% | MIT según su propia ficha (no confirmado en esta búsqueda) | Hugging Face |
| Semilla compacta `r=4` de la colección wsp-evolve | LoRA `r=4` | 8,85 MB | Hereda del base | 40,75% | 70,00% | 56,25% | No disponible | Colección `btdeviant/wsp-evolve-cartridges` |
| Control aleatorio emparejado por espectro (`r=16`) | LoRA sintético de control | Rango 16 | Hereda del base | 22,18% | No disponible | No disponible | No disponible | Modelo de control del autor |
| **Este cartucho (`r=16`)** | LoRA `r=16` | 35,27 MB | Hereda del base | 40,55% | 78,75% | 75,00% | MITNC-1.0 | Hugging Face |

No se dispone de datos para comparar con otros destilados de R1 de tamaño similar (por ejemplo, variantes de Qwen o Llama de 1,5 a 3B) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` como base. Sin el modelo base no hay inferencia posible.
- Ganancia en STEM de un solo turno indistinguible de la semilla `r=4` (p=1,0); la propia comprobación estricta del autor devolvió `all_4_gates_passed: false` en las cuatro puertas originales. El beneficio real es el equilibrio entre tareas y la eficiencia.
- Las penalizaciones de repetición o frecuencia degradan el resultado con este adaptador (63,3% a 53,3% en multiturno). Debe ajustarse la configuración de decodificación en función del adaptador, no del base.
- Paridad GGUF pendiente: las métricas publicadas corresponden a la ruta Python (`transformers` + `peft` en `bf16`), no a GGUF base cuantizado. El uso en `llama.cpp` u Ollama con cuantizaciones `Q4_K_M`/`Q8_0` no está verificado de extremo a extremo.
- Licencia `mitnc-1.0`: es una licencia personalizada del autor, no una licencia estándar reconocida. No se dispone del texto completo ni de aclaraciones sobre uso comercial, por lo que debe revisarse el archivo de licencia del repositorio antes de desplegar en producción. Además, los derechos derivados del modelo base pueden imponer condiciones adicionales.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe ni de calidad fuera del inglés, aunque el base soporte varios idiomas.
- Riesgo de alucinación: no se publican evaluaciones de veracidad ni de seguridad general; los guardarraíles 6/6 permiten intactas capacidades básicas, pero no constituyen una evaluación de sesgos.
- Sesgos: no disponibles en la información proporcionada.
- Datos de benchmarks limitados: solo hay resultados en un holdout propio de 179 ejemplos STEM, 60 episodios multiturno y HumanEval/IFEval/JSON Tool-Call. No hay MMLU, GSM8K, GPQA ni otros benchmarks estándar que permitan comparación externa.
- El autor advierte que el recuento de parámetros del repositorio no está verificado, por lo que no deben inferirse de él el tamaño de los pesos ni los requisitos de VRAM.
- El repositorio tiene 100 descargas y 1 like: no existe evidencia de comunidad ni de validación independiente de las métricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btdeviant/r1-distill-qwen-1.5b-wsp-oe-tapered-safe-r16
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Herramienta `Mad-Deecent/wsp-workbench`: https://github.com/Mad-Deecent/wsp-workbench
- Repositorio legado `Mad-Deecent/wsp-evolve` (rama `wave1-frozen`): https://github.com/Mad-Deecent/wsp-evolve/tree/wave1-frozen
- Colección `wsp-evolve Cartridges`: https://huggingface.co/collections/btdeviant/wsp-evolve-cartridges
