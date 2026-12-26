# iclropen/evidence-audit-qwen7b-pc-a05-16frames-2400pairs-s0

## Resumen

El modelo `iclropen/evidence-audit-qwen7b-pc-a05-16frames-2400pairs-s0` es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen2.5-VL-7B-Instruct, desarrollado en el contexto del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027. Su proposito no es la generacion de texto general, sino el anclaje temporal de eventos en video (video temporal grounding) con una propiedad especifica: forzar al modelo a que su prediccion dependa de la evidencia visual real del segmento del evento, y no de atajos o senales espurias del conjunto de datos.

El adaptador se entrena con el objetivo de control con placebo descrito en la seccion 4 del paper, que combina la verosimilitud de la respuesta anotada con dos margenes frente a ediciones del video (operadores de intercambio, mascara, desenfoque, desplazamiento temporal y barajado). Se entrena sobre 2.400 pares de la particion de entrenamiento de Charades-STA, con 16 fotogramas muestreados uniformemente por video, y ocupa solo 0,2 GB en el repositorio. Es relevante para quienes investigan evaluacion honesta de modelos de vision-lenguaje, porque introduce una metrica y un metodo de entrenamiento que separan la precision nominal de la dependencia real de la evidencia.

El adaptador esta bajo licencia Apache-2.0, pero requiere el modelo base Qwen2.5-VL-7B-Instruct, asi que su uso efectivo hereda las condiciones de dicho modelo base y las dependencias de version de `transformers` y `peft` indicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal de vision-lenguaje) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-VL-7B-Instruct tiene 7B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y los pesos base estan en bfloat16 segun el ejemplo de uso |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); el modelo base se carga desde Qwen/Qwen2.5-VL-7B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado a las proyecciones q/k/v/o y gate/up/down del modelo base Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa 16 fotogramas uniformemente muestreados por video junto con la plantilla de prompt `timer1_default`. El entrenamiento emplea el objetivo de control con placebo (placebo-controlled objective) del articulo, con alpha = 0,5 y beta = 0,1, y una cota de placebo de "placebo drop <= 1,25 x reference drop + 0,10". Los pesos de operador se gestionan con Group-DRO y cada ejemplo aplica dos de los cinco operadores de edicion (swap, mask, blur, tshift, shuffle).

El entrenamiento se realizo sobre 2.400 pares de la particion de entrenamiento de Charades-STA, con 300 pasos de optimizador, acumulacion de gradientes de 8, tasa de aprendizaje 5e-6 y semilla 0. El autor advierte que el trainer empleado es una revision anterior (con entrada de 16 fotogramas) que no esta incluida en la publicacion de codigo, y que los adaptadores guardados bajo `transformers` 4.51 y 5.x usan nombres de modulo distintos: cargar uno bajo la version equivocada no lanza error pero deja las pesas LoRA sin usar, por lo que se recomienda usar `transformers` 5.12.1 y `peft` 0.19.1 o posterior, y verificar la carga con `tools/check_lora_keys.py`.

## Capacidades

- Anclaje temporal de eventos en video (video temporal grounding) sobre Charades-STA, orientado a predecir el intervalo del evento.
- Dependencia robusta de la evidencia visual: el objetivo de placebo-control penaliza predicciones basadas en atajos o en ediciones fuera del evento.
- Capacidades heredadas de Qwen2.5-VL-7B-Instruct: comprension de imagen y video multi-turno, generacion de texto, razonamiento visual y capacidad multilingue segun el modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la informacion proporcionada para el adaptador).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (no verificadas especificamente para el adaptador).
- Capacidades especiales del modelo base: vision y video; no se documenta soporte de audio.

## Casos de uso

- Evaluacion de robustez en anclaje temporal de video: el adaptador sirve como punto de comparacion para medir cuanto depende un modelo de la evidencia real frente a atajos, replicando la auditoria descrita en el paper y usando los scripts de evaluacion del repositorio de codigo.
- Segmentacion de eventos en conjuntos Charades-STA: localizar intervalos de acciones en videos de 16 fotogramas uniformemente muestreados, con la ventana temporal acotada por la plantilla `timer1_default`.
- Investigacion en evaluacion honesta de modelos VLM: usar el adaptador como referencia para estudiar el desajuste entre precision nominal y dependencia de evidencia en benchmarks de video.
- Desarrollo de detectives de atajos: integrar los operadores de edicion (swap, mask, blur, tshift, shuffle) en pipelines de auditoria para detectar si otros modelos explotan senales espurias del dataset.
- Generacion de datos de entrenamiento robustos: usar el adaptador como profesor para etiquetar intervalos en videos con menor dependencia de artefactos, siempre que se valide frente al modelo base.
- Reproducibilidad de articulos: ejecutar las tablas 7, 13 y 23 del paper con el adaptador congelado, usando los parametros de carga exactos (`transformers` 5.12.1 y `peft` 0.19.1) y verificando la carga de claves LoRA con `tools/check_lora_keys.py`.
- Prototipado rapido sobre el modelo base: al ser un adaptador de 0,2 GB, permite experimentar con el ajuste de tareas de video sin almacenar copias completas de los pesos base de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el adaptador aparece en las tablas 7 y 13 del articulo, con una tabla 23 en el apendice F de la version revisada, pero no se proporcionan cifras concretas en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en disco; la VRAM depende principalmente del modelo base Qwen2.5-VL-7B-Instruct en bfloat16, estimandose alrededor de 16-18 GB para inferencia sin cuantizar, aunque no se han publicado mediciones concretas en la informacion disponible.
- GPU recomendadas: A100, H100 o RTX 4090 para carga en bfloat16; GPU de gama media-alta con 16-24 GB de VRAM pueden ser suficientes para inferencia con cuantizacion, sin datos especificos publicados.
- Puede caber en GPU de consumo con cuantizacion (por ejemplo, 4-bit) mediante herramientas de cuantizacion del modelo base; no se proporcionan datos de prueba.
- Opciones de despliegue: el autor documenta unicamente la carga mediante `transformers` 5.12.1 y `peft` 0.19.1 con `device_map="auto"`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La latencia y el throughput estimados no estan disponibles; dependen del modelo base y de la longitud de los 16 fotogramas de entrada.

## Comparativa con modelos similares

No disponible en la informacion proporcionada para otros adaptadores o modelos comparables en la tarea de anclaje temporal de video. La comparacion mas cercana disponible en esta ficha es con el modelo base Qwen2.5-VL-7B-Instruct: el adaptador anade el objetivo de placebo-control sobre 2.400 pares de Charades-STA con 16 fotogramas, pero no se publican cifras comparativas en la informacion disponible.

## Limitaciones y advertencias

- El adaptador se entrena con 2.400 pares de la particion de entrenamiento de Charades-STA y 300 pasos de optimizador; su rendimiento esta acotado al dominio y distribucion de ese dataset.
- La correspondencia de versiones es critica: cargar el adaptador bajo `transformers` 4.51 en lugar de 5.x no produce error pero desactiva las pesas LoRA. Verificar la carga con `tools/check_lora_keys.py` antes de evaluar o desplegar.
- El trainer utilizado es una revision anterior que no esta en la publicacion de codigo, lo que puede afectar la reproducibilidad exacta del entrenamiento.
- La dependencia del modelo base implica heredar sesgos, riesgo de alucinacion y limitaciones de contexto y de idioma de Qwen2.5-VL-7B-Instruct; no estan documentadas para el adaptador.
- La licencia Apache-2.0 cubre el adaptador, pero el uso del modelo base Qwen2.5-VL-7B-Instruct esta sujeto a las condiciones de dicho modelo, no incluidas en la informacion proporcionada.
- No se proporcionan benchmarks propios ni verificaciones de calidad en entornos fuera del conjunto de evaluacion del articulo.
- El modelo esta orientado a investigacion en evaluacion de evidencia y no se ha documentado como listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-16frames-2400pairs-s0
- Repositorio de codigo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
- Paper (arXiv:2611.30320): https://arxiv.org/abs/2611.30320
- Codigo en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
