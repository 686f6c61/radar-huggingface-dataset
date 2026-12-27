# Mikeyyyyhyyhyyyyyh/autogen-jepa-intact-sadl-1.5b-10xlmhead-grpo-lora-60f

## Resumen

`autogen-jepa-intact-sadl-1.5b-10xlmhead-grpo-lora-60f` es una política visuomotora para robótica de manipulación publicada por el usuario de Hugging Face `Mikeyyyyhyyhyyyyyh`. No es un modelo de lenguaje generativo al uso, sino un controlador de acciones que combina un planificador autoregresivo basado en `Qwen/Qwen2.5-1.5B-Instruct` (con un adaptador LoRA de PEFT) con un núcleo de mundo y ley de acción denominado JEPA + INTACT + SADL de 10,81 M de parámetros, y un conversor de atención cruzada sobre 60 fotogramas que produce un vector de contexto de 256 dimensiones.

El modelo está diseñado para emitir acciones de 5 grados de libertad (`[dx, dy, dz, dyaw, grip]`) a partir de instrucciones en lenguaje natural, una ventana de 60 fotogramas RGB de 64x64 y un historial de 60 acciones. Se entrenó exclusivamente con 180 demostraciones de plegado de ropa en MuJoCo (8 épocas de SFT y 10 iteraciones de GRPO en línea con región de confianza) y se evaluó en cinco tareas de manipulación, incluyendo tres tareas fuera de distribución (cocina, clasificación con obstáculos y apilado). 

Su relevancia radica en que sustituye el MLP de 135,9 M del modelo anterior por un controlador compacto de 10,81 M con física de ley de acción explícita, manteniendo el LLM como planificador y no como extractor de un único token oculto. La licencia es Apache 2.0 y el repositorio ocupa 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: planificador autoregresivo Qwen2.5-1.5B-Instruct con LoRA + núcleo JEPA + INTACT + SADL + conversor de atención cruzada sobre 60 fotogramas + CNN CoordConv de 60 fotogramas |
| Parametros totales | 55,54 M en la política (10,81 M núcleo JEPA+INTACT + 35,85 M conversor de atención cruzada y 10x lm_head + 8,83 M CNN CoordConv) + 4,36 M LoRA + 1,544 B del Qwen2.5-1.5B-Instruct base |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el modelo consume 60 fotogramas y 60 acciones históricas, y genera planes hasta la etiqueta de fin de secuencia |
| Tipos de cuantizacion | No disponible (los pesos se publican en fp32 exacto; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (las instrucciones de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en fp32 (`model.safetensors`, 222 MB) y adaptador LoRA en `qwen_lora_adapter/adapter_model.safetensors` (17,5 MB) |

## Arquitectura y entrenamiento

La arquitectura tiene tres bloques encadenados. Primero, `Qwen2.5-1.5B-Instruct` con un adaptador LoRA (`r=16`, `alpha=32`, 4,36 M sobre 28 capas de atención) lee la instrucción en lenguaje natural y genera un plan de manipulación hasta la etiqueta de fin de secuencia, conservando todos los estados ocultos de la última capa `(B, L_gen, 1536)`. Segundo, el módulo `AutoGenHiddenReadout` (conversor de atención cruzada de 2 capas) utiliza las características visuales y el historial de acciones `(B, 60, 128 + 5)` como consulta (`Q`) que atiende sobre los estados ocultos del LLM (`K, V`), seguido de `Conv1d` temporal agrupada, agrupamiento atencional de 4 cabezas, fusión residual con el token de parada y una `lm_head` expandida 10 veces (`1536 → 10240 → 256`) para obtener el vector `c_autogen`. Tercero, `c_autogen` se inyecta como primer bloque de la entrada isomorfa de INTACT: `x_t(m_t) = [c_autogen, Z_t, m_lang, Z_t ⊙ m_lang, A(a_hist)]` (1280 dimensiones), con la geometría del codificador protegida mediante SIGReg y la pérdida exacta Supply-And-Demand Loss (SADL, con `f_H = 82,3%` y `f_Z = 100,0%` en precisión fp64).

El entrenamiento se realizó estrictamente sobre 180 demostraciones de plegado de ropa en MuJoCo (8 épocas de SFT) seguidas de 10 iteraciones de GRPO en línea con región de confianza, sin pasos descartados y con KL de referencia exacta mediante `disable_adapter()`. Se afinaron conjuntamente las 28 capas de atención de Qwen2.5, el conversor de atención cruzada y las capas de salida de INTACT, pero solo con datos de plegado de ropa. No se utilizaron datos de cocina, clasificación ni apilado, lo que convierte las tres tareas fuera de distribución en una prueba de cero-shot transfer.

## Capacidades

- Predicción de acciones visuomotoras de 5 grados de libertad (`dx, dy, dz, dyaw, grip`) a partir de 60 fotogramas RGB de 64x64 y 60 acciones previas.
- Planificación autoregresiva en lenguaje natural con `Qwen2.5-1.5B-Instruct`, inspeccionable mediante `model.generate_plan(instruction)`.
- Transferencia cero-shot a tareas no vistas: cocina (79,2% de éxito), clasificación con obstáculos (87,5%) y apilado de torres (20,8%).
- Integración de instrucciones textuales en un flujo de control visual mediante atención cruzada sobre estados ocultos del LLM.
- Control de plegado de ropa con 100,0% de éxito en entornos vistos y 75,0% en entornos no vistos (24 episodios emparejados por división).
- Carga directa con `AutoModel.from_pretrained(..., trust_remote_code=True)` y fusión automática del adaptador LoRA si `peft` está instalado.
- No dispone de capacidades de visión general, audio, tool calling, función de llamada a herramientas ni razonamiento multilingüe documentadas.

## Casos de uso

- Plegado de ropa en simulación MuJoCo: la política recibe 60 fotogramas RGB y 60 acciones previas y genera la siguiente acción de 5 grados de libertad; en las divisiones vistas alcanza 100,0% de éxito con 1,92 cm de error, por lo que es adecuada como referencia para comparar controladores visuomotores.
- Transferencia cero-shot a nuevas tareas de manipulación: con instrucciones en lenguaje natural y sin datos de entrenamiento de esas tareas, el modelo logra 79,2% en cocina y 87,5% en clasificación con obstáculos, lo que permite evaluar la generalización a dominios no vistos.
- Investigación en control visuomotor con LLM como planificador: el método `generate_plan` permite inspeccionar el plan textual generado y comparar el efecto de la planificación autoregresiva frente a la extracción de un único token oculto.
- Prototipado de integración de modelos JEPA con leyes de acción: el núcleo de 10,81 M con SIGReg y SADL actúa como banco de pruebas para estudiar la aplicación de geometría de representaciones en política robótica.
- Evaluación reproducible en MuJoCo: el repositorio documenta una suite de 12 modelos y 5 tareas con 24 episodios emparejados por división, lo que permite validar nuevos controladores con la misma metodología.
- Despliegue en entornos con presupuesto reducido: el checkpoint de la política ocupa 222 MB en fp32 y el adaptador LoRA 17,5 MB, lo que facilita la distribución en equipos de simulación con tarjetas de gama media.
- Comparación de arquitecturas de lectura de contexto: el conversor de atención cruzada de 60 fotogramas y 10x lm_head permite estudiar cómo afecta la anchura de la proyección de salida del LLM al rendimiento de la política.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor: 12 modelos, 5 tareas y 24 episodios emparejados por división (120 episodios por modelo). Todos los modelos se entrenaron solo con plegado de ropa en MuJoCo.

| Modelo | Controlador / parámetros entrenables | Cloth Seen (éxito / puntuación / error) | Cloth Unseen (éxito / puntuación / error) | Cocina 0-shot | Clasificación 0-shot | Apilado 0-shot | Media 3 tareas 0-shot (éxito / puntuación / DirCos) |
|---|---|---|---|---|---|---|---|
| `Orig HF 1x MLP GRPO` | MLP 100,0 M (110,8 M) | 54,2% / 0,627 (8,01 cm) | 45,8% / 0,637 (7,29 cm) | 12,5% / 0,241 | 8,3% / 0,213 | 0,0% / 0,522 | 6,9% / 0,325 / +0,37 |
| `1x MLP SFT+GRPO` | MLP 100,0 M (110,8 M) | 91,7% / 0,802 (4,32 cm) | 66,7% / 0,686 (6,39 cm) | 16,7% / 0,241 | 25,0% / 0,514 | 8,3% / 0,560 | 16,7% / 0,438 / +0,22 |
| `10x MLP Stab GRPO` | MLP 135,9 M (160,9 M) | 95,8% / 0,822 (4,06 cm) | 75,0% / 0,733 (5,20 cm) | 8,3% / 0,196 | 37,5% / 0,625 | 4,2% / 0,436 | 16,7% / 0,419 / +0,18 |
| `10x MLP + Qwen LoRA GRPO` | MLP 135,9 M (160,9 M + 4,4 M) | 100,0% / 0,870 (2,96 cm) | 75,0% / 0,754 (5,00 cm) | 12,5% / 0,242 | 29,2% / 0,607 | 4,2% / 0,549 | 15,3% / 0,466 / +0,34 |
| `Pure JEPA+INTACT+SADL` (sin LLM, imagen objetivo) | 13,2 M totales (0 LLM) | 50,0% / 0,610 (7,41 cm) | 66,7% / 0,667 (6,80 cm) | 4,2% / 0,188 | 16,7% / 0,256 | 0,0% / 0,161 | 6,9% / 0,202 / +0,14 |
| `Lang-JEPA+INTACT+SADL` (1 token multimodal, LoRA GRPO) | 22,7 M JEPA (datos truncados en la tarjeta) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los resultados declarados en la cabecera de la tarjeta para este modelo son: 100,0% / 0,916 (1,92 cm) en Cloth Seen, 75,0% / 0,798 (3,67 cm) en Cloth Unseen, 62,5% de éxito medio en 3 tareas cero-shot OOD, con 79,2% en cocina, 87,5% en clasificación con obstáculos y 20,8% en apilado. La tabla completa de la tarjeta se interrumpe en la fila `Lang-JEPA+INTACT+SADL`, por lo que las cifras del modelo final no aparecen como fila completa; se toman las de la cabecera. No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, el checkpoint de la política ocupa 222 MB en fp32 y el adaptador LoRA 17,5 MB, pero hay que cargar además el `Qwen2.5-1.5B-Instruct` base (1,544 B de parámetros), que en fp16 ronda los 3 GB de pesos más el contexto y las activaciones.
- GPU recomendadas: no se indica ninguna en la información disponible; el ejemplo de la tarjeta usa `.to("cuda")` sin especificar un modelo concreto de GPU.
- Cabe en GPU de consumo: no confirmado para una tarjeta concreta; por el tamaño del modelo base (Qwen2.5-1.5B) es plausible en tarjetas de 8 GB o más en fp16, pero no hay mediciones publicadas.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `peft` instalado para la fusión automática del adaptador LoRA. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI; el modelo requiere código personalizado (`custom_code`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros del controlador | Contexto / observación | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `autogen-jepa-intact-sadl-1.5b-10xlmhead-grpo-lora-60f` | 55,54 M política + 4,36 M LoRA + Qwen2.5-1.5B base | 60 fotogramas RGB 64x64 + 60 acciones | 100,0% Cloth Seen; 75,0% Cloth Unseen; 62,5% media 0-shot 3 tareas | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `mlprobot-1.5b-100m-10xlmhead-grpo-lora-60f` | MLP de 135,9 M | 60 fotogramas + Qwen2.5 LoRA | 95,8% / 0,822 Cloth Seen; 75,0% / 0,733 Cloth Unseen | no disponible en la información proporcionada | Hugging Face |
| `10x MLP + Qwen LoRA GRPO` (fila de la suite) | MLP de 135,9 M + 4,4 M LoRA | 60 fotogramas + Qwen2.5 LoRA | 100,0% / 0,870 Cloth Seen; 75,0% / 0,754 Cloth Unseen; 15,3% media 0-shot | no disponible | Dentro de la suite de evaluación del autor |
| `Pure JEPA+INTACT+SADL` (sin LLM) | 13,2 M totales | Imagen objetivo, sin LLM | 50,0% / 0,610 Cloth Seen; 66,7% / 0,667 Cloth Unseen; 6,9% media 0-shot | no disponible | Dentro de la suite de evaluación del autor |

El modelo sustituye el MLP de 135,9 M por un núcleo JEPA + INTACT + SADL de 10,81 M, lo que reduce el controlador denso en más de un orden de magnitud y mejora el error de posición en Cloth Seen (1,92 cm frente a 2,96 cm) y el éxito medio cero-shot (62,5% frente a 15,3% del mejor MLP con LoRA). La fila completa con los datos finales del modelo no aparece en la tabla de la tarjeta y debeconsultarse en la cabecera de la misma.

## Limitaciones y advertencias

- Alcance restringido: el modelo está diseñado y entrenado solo para plegado de ropa en MuJoCo; no es un asistente general ni un modelo de lenguaje conversacional.
- Datos fuera de distribución limitados: aunque el éxito cero-shot es de 62,5% de media, el apilado de torres solo alcanza 20,8%, por lo que la generalización a tareas de precisión es baja.
- Sin datos de benchmarks estándar de lenguaje: no hay resultados de MMLU, HumanEval ni GSM8K, así que no debe usarse fuera del contexto visuomotor.
- Requiere `trust_remote_code=True` y `peft`: la carga depende de código personalizado del autor y de la fusión del adaptador LoRA; sin `peft` la política no funciona correctamente.
- Idiomas no especificados: la información no declara soporte multilingüe; las instrucciones de ejemplo están en inglés.
- Sin cuantizaciones documentadas: no hay versiones GGUF, AWQ ni GPTQ, lo que limita el despliegue en entornos con poca VRAM.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `Qwen/Qwen2.5-1.5B-Instruct` tiene su propia licencia que debe verificarse por separado.
- Métricas autoinformadas: todos los resultados proceden de la model card del autor, sin revisión independiente, y el repositorio no tiene descargas ni valoraciones.
- Dependencia de simulación: no hay evidencia en la información disponible de validación en robots físicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mikeyyyyhyyhyyyyyh/autogen-jepa-intact-sadl-1.5b-10xlmhead-grpo-lora-60f
- Modelo previo citado: https://huggingface.co/Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-100m-10xlmhead-grpo-lora-60f
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
