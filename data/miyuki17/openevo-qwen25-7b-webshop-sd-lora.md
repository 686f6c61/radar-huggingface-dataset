# miyuki17/openevo-qwen25-7b-webshop-sd-lora

## Resumen

`openevo-qwen25-7b-webshop-sd-lora` es un adaptador LoRA congelado (rank 32) sobre el modelo base Qwen2.5-7B-Instruct, publicado por el usuario miyuki17 en el marco del proyecto OpenEVO. No se trata de un modelo entrenado desde cero, sino de un artefacto de evaluación de solo inferencia: el adaptador se entrena previamente en la campaña de control metodológico H1.38B y se publica sin modificaciones para que agentes independientes puedan reproducir y auditar mediciones sobre el entorno WebShop.

Su relevancia es metodológica más que de producto: sirve como brazo experimental OPEN_EVO_SD en una comparación held-out oficial de WebShop, con identidad criptográfica verificable (hashes SHA-256 del adaptador, de la configuración y del tensor cargado). La model card documenta explícitamente que no se realizó ningún reentrenamiento, ajuste fino ni barrido de hiperparámetros tras la congelación.

El adaptador aplica aprendizaje continuo supervisado (continual SFT) con replay de trayectorias acotado y dirección de Frobenius unitaria global congelada, sobre los módulos de atención `q_proj` y `v_proj`. El resultado reportado por el autor es un aumento del task score continuo en el diagnóstico nativo (de 14,6 a 28,3 sobre 100) sin mejora del éxito exacto, lo que indica más progreso parcial pero no más compras completadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, PEFT) |
| Rank LoRA | 32 |
| Modulos objetivo | `q_proj`, `v_proj` |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct (revision `0c32faf8...`) |
| SHA-256 del adaptador | `47e63d417f85cb2defed5ff1ee934128b96e6a4f78a8f410fa052957d919190c` |
| Pico de VRAM en entrenamiento | ~16,4 GB |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parametros, mediante PEFT/LoRA con rank efectivo 32 aplicado únicamente a las proyecciones `q_proj` y `v_proj`. La familia de algoritmos empleada es SD-LoRA, descrita en la model card como continual SFT (`causal_lm_continual_sft_v4`) con replay de trayectorias acotado y una dirección de Frobenius unitaria global congelada. El pico de VRAM durante el entrenamiento fue de aproximadamente 16,4 GB.

El adaptador se produjo en la campaña `20260820-0129-h138b-method-control` y se evaluó en `20260825-0624-webshop-seed-official-heldout-comparison` como brazo OPEN_EVO_SD. La model card insiste en que es un artefacto de solo inferencia: no hubo reentrenamiento, ajuste ni barrido tras la congelación. Se documentan hashes de integridad para el adaptador, la configuración, el tensor cargado, la revisión del modelo base y la imagen de ejecución, de modo que el artefacto evaluado sea verificable de extremo a extremo.

## Capacidades

- Aprendizaje continuo supervisado sobre trayectorias de WebShop: el adaptador ajusta el comportamiento del modelo base para la tarea de compra en entorno web simulado.
- Generacion de acciones en formato `search[...]` y `click[...]` dentro de bloques de etiquetas think, envueltas en `[action]...[/action]` (ocasionalmente con apertura incompleta `[action>`).
- Razonamiento multi-paso orientado a agentes: el formato de salida sugiere planificacion previa a la accion, aunque no se documentan capacidades de tool calling generico.
- Soporte multilingue limitado a chino e ingles segun las etiquetas del repositorio.
- No se documentan capacidades de vision, audio, function calling estandar ni modo thinking extendido mas alla del formato de salida descrito.
- Capacidad de evaluacion reproducible: el adaptador esta pensado para auditoria, no para uso en produccion general.

## Casos de uso

- Reproduccion de experimentos de aprendizaje continuo: cargar el adaptador con PEFT sobre Qwen2.5-7B-Instruct y verificar el SHA-256 del adaptador antes de ejecutar la evaluacion, para replicar el brazo OPEN_EVO_SD del estudio held-out.
- Auditoria de artefactos cientificos: el hash del tensor cargado y la revision del modelo base permiten comprobar que la inferencia se realiza sobre exactamente el mismo binario que se evaluo, lo que facilita revisiones independientes.
- Investigacion en agentes WebShop: usar el adaptador como politica congelada de referencia para comparar tecnicas de proyeccion de acciones (por ejemplo, parsers que acepten tanto `<action>` como `[action]`).
- Desarrollo de parsers robustos: el caso documentado de incompatibilidad con el proyector oficial de SEED sirve como caso de prueba realista para validar tolerancia de parsers ante wrappers alternativos.
- Benchmarking de metodos de continual learning: comparar SD-LoRA frente a otras variantes sobre el mismo modelo base y el mismo panel de tareas, usando el diagnostico nativo de OpenEVO como metrica continua.
- Docencia y formacion en evaluacion de agentes: el artefacto ilustra de forma concreta la diferencia entre metrica continua de progreso y tasa de exito exacto, util para explicar por que un adaptador puede duplicar el score sin mejorar el exito final.

## Benchmarks y rendimiento

Resultados reportados por el autor en la comparacion held-out oficial de WebShop (env.seed=0, goal_idx 0-499, panel de 128 tareas):

| Contrato | BASE (sin adaptador) | OpenEvo SD-LoRA (este modelo) |
|---|---|---|
| Diagnostico nativo OpenEVO, task score x100 | 14,6 | 28,3 |
| Diagnostico nativo OpenEVO, exito exacto | 2,3% | 1,6% |
| SEED-strict primario, task score x100 | 0,0 | 0,0 (medicion invalida) |

El contrato SEED-strict primario se declara medicion invalida: el parser oficial de SEED no reconoce el wrapper `[action]` de esta politica y degrada a fragmentos de 20 caracteres, asignando cero a ambos brazos. El autor cita como referencia el valor reportado en el paper de SEED (Tabla 1) para Qwen2.5-7B-Instruct: 89,7 puntos y 78,1% de exito, aclarando que no se reprodujo el entrenamiento ni el checkpoint de SEED y que el panel de 128 tareas es compatible con SEED pero no el denominador exacto del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador en si ocupa 0,1 GB; el modelo base de 7B requiere el grueso de la memoria.
- El pico de VRAM durante el entrenamiento fue de aproximadamente 16,4 GB, dato que da una orientacion del orden de magnitud del modelo base en precision completa.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, cabria esperar GPUs de 24 GB o superiores en cuantizaciones de 8/4 bits, pero no se documenta.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; el autor no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openevo-qwen25-7b-webshop-sd-lora | Adaptador LoRA sobre 7B | no disponible | Task score 28,3 (diagnostico nativo); exito exacto 1,6% | Apache 2.0 | Hugging Face, 20 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | Task score 14,6; exito exacto 2,3% | Apache 2.0 | Hugging Face |
| SEED (referencia del paper) | no disponible | no disponible | 89,7 puntos; 78,1% exito (reportado, no reproducido) | no disponible | no disponible |

No se dispone de datos de otros adaptadores comparables de la misma campana en la informacion proporcionada.

## Limitaciones y advertencias

- Adaptador unico y congelado: no es resultado de un barrido de hiperparametros, por lo que no debe interpretarse como el mejor rendimiento alcanzable.
- Solo inferencia y evaluacion: no esta pensado como modelo de produccion ni como asistente general.
- El exito exacto en el panel held-out es bajo (1,6% con adaptador frente a 2,3% sin el); la mejora se limita a progreso parcial, no a compras completadas.
- La metrica primaria SEED-strict no es valida para este artefacto por incompatibilidad de formato; cualquier comparacion directa con cifras de SEED requiere un proyector de acciones tolerante a `[action]`.
- No se reproduce el 89,7 del paper de SEED; el autor no realiza afirmaciones de alineacion completa ni causales.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este adaptador; heredados del modelo base Qwen2.5-7B-Instruct.
- Idiomas limitados a chino e ingles segun las etiquetas; el castellano no esta declarado como soportado.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero conviene verificar las condiciones del modelo base y citar el repositorio de experimentos y Qwen2.5 segun indica el autor.
- Antes de usar el adaptador como politica congelada, es imprescindible verificar que el SHA-256 de `adapter_model.safetensors` coincide con `47e63d41...`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/miyuki17/openevo-qwen25-7b-webshop-sd-lora
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Coleccion OpenEvo WebShop: https://huggingface.co/collections/miyuki17/openevo-webshop-6a91a3b9f4b19ace3f777e30
- Repositorio de experimentos OpenEVO: `mykcs/openevo-experiment` (evidencia en `docs/evidence/seed-official-heldout-comparison-v1/`, archivo `RESULTS.md`)
- Gobernanza del proyecto: `mykcs/openevo-experiment@bb57c88eb5de3036dee3ea9b095bc550dd6882c8`
- Estandar de lenguaje: `mykcs/openevo-experiment@a1994980f16a922374f25442a599031825b2cf03`
