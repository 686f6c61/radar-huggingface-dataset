# el4s/photo-editing-layer-based-qwen2b-lora

## Resumen

`el4s/photo-editing-layer-based-qwen2b-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B` por el usuario `el4s`. Su funcion es convertir una instruccion de edicion fotografica en lenguaje natural (por ejemplo, "haz el cielo mas vibrante") en una descripcion textual del plan de ajustes por capas que habria que aplicar: exposicion, tono, color y correcciones no destructivas similares, en lugar de reemplazos completos de imagen.

El adaptador es exclusivamente textual: no consume imagenes. Aunque el modelo base Qwen3.5-2B incluye una torre de vision, los modulos de vision quedaron excluidos del entrenamiento LoRA, por lo que el adaptador mapea instrucciones escritas a planes de edicion escritos. El repositorio ocupa aproximadamente 0,1 GB y se publica bajo licencia Apache 2.0 con fecha de creacion en diciembre de 2026.

Su relevancia es acotada: se trata de un adaptador experimental de bajo tamano (r=16) con 0 descargas y 0 likes en el momento de la consulta, orientado a prototipos de asistentes de edicion fotografica y herramientas internas, no a un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen3.5-2B; `task_type=CAUSAL_LM` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

Configuracion LoRA: r=16, alpha=32, dropout=0.0, modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

## Arquitectura y entrenamiento

El adaptador se entrena mediante ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, un transformer causal de 2.000 millones de parametros. El entrenamiento se realizo con la plataforma Adaption AutoScientist en tres iteraciones de aumento de datos, entrenamiento y evaluacion, alcanzando una tasa de victoria maxima ("win rate") de 0,691 frente a un objetivo de 0,70. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset.

El conjunto de datos `photo-editing-layer-based` consta de 2.000 pares de edicion antes/despues ensamblados a partir de fuentes publicas y ampliados con datos adaptativos. Las fuentes citadas son `timbrooks/instructpix2pix-clip-filtered` (instrucciones de edicion nativas) y `okhater/lolv2-real` (pares de baja luminosidad con instrucciones sintetizadas). Cada fila incluye tres campos: `requested_change` (la instruccion de edicion, usada como prompt), `change_description` (el plan de edicion por capas, usado como completion) y `edit_type`, que siempre toma el valor `layer_adjustment`. El adaptador se entreno unicamente sobre las columnas de texto, excluyendo los modulos de vision del modelo base.

## Capacidades

- Generacion de texto: produce descripciones en lenguaje natural de ajustes de edicion por capas a partir de una instruccion.
- Mapeo instruccion -> plan de edicion: traduce peticiones como "haz el cielo mas vibrante" en descripciones de ajustes de exposicion, tono, color y correcciones no destructivas.
- Edicion no destructiva: el modelo se orienta a ajustes por capas, no a reemplazos completos de imagen.
- Sin vision: no procesa imagenes; no puede localizar ediciones en regiones concretas ni reaccionar al contenido real de los pixeles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (los idiomas soportados no se especifican).
- Capacidades especiales: no se documentan modos de pensamiento, audio ni vision en el adaptador.

## Casos de uso

- Prototipos de asistente de edicion fotografica: el adaptador recibe la instruccion escrita del usuario y devuelve un plan de ajustes por capas que una interfaz de edicion puede mostrar como sugerencia o aplicar mediante un motor de capas.
- Generacion de planes de edicion para herramientas de revelado: integrado en un editor con modelo de capas (exposicion, curva de tonos, saturacion, temperatura de color), el adaptador produce la descripcion del ajuste que luego se traduce a parametros concretos.
- Automatizacion de flujos de postprocesado: en un pipeline que procesa lotes de imagenes con instrucciones predefinidas, el adaptador genera descripciones de ajustes reutilizables para cada lote.
- Asistencia en interfaces conversacionales de edicion: el adaptador puede gestionar peticiones en lenguaje natural y devolver una explicacion del cambio propuesto antes de que el usuario lo aplique.
- Educacion y documentacion: generar descripciones didacticas de que ajustes por capas corresponden a una instruccion dada, utiles para tutoriales o para explicar decisiones de edicion.
- Generacion de datos sinteticos de edicion: usar el adaptador para producir descripciones de planes de edicion que alimenten otros sistemas de entrenamiento o evaluacion.
- Integracion en herramientas de edicion por capas basadas en texto: el adaptador sirve como componente de traduccion instruccion -> plan en un editor que ya dispone de un motor de capas y solo necesita la descripcion del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion proporcionado es la tasa de victoria maxima de 0,691 (objetivo 0,70) alcanzada durante el entrenamiento con Adaption AutoScientist en tres iteraciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Qwen3.5-2B. Un modelo de 2B en precision completa (fp16/bf16) requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1,5-2 GB, mas el adaptador LoRA (0,1 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, cabria en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, y en GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en GPU con 6 GB o mas de VRAM en cuantizacion de 4 bits, aunque no se documenta en la ficha.
- Opciones de despliegue: el ejemplo de uso emplea `peft.AutoPeftModelForCausalLM` y `transformers.AutoTokenizer`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de edicion fotografica basados en texto) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente textual: no mira la imagen, por lo que no puede localizar ediciones en regiones especificas ni reaccionar al contenido real de los pixeles.
- Modelo base pequeno (2B): los resultados deben tratarse como sugerencias, no como ediciones deterministas.
- Datos parcialmente sintetizados: parte de las instrucciones proviene de la fuente de baja luminosidad (`okhater/lolv2-real`) y fue sintetizada, lo que sesga la formulacion de las salidas.
- Sesgos conocidos: no se documentan sesgos especificos mas alla del sesgo de formulacion derivado de los datos sintetizados.
- Riesgo de alucinacion: no se documenta de forma explicita, pero al ser un modelo de 2B con instrucciones sintetizadas existe riesgo de generar descripciones de ajustes inexistentes o poco precisas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3.5-2B, cuyas condiciones deben verificarse por separado.
- Advertencia para produccion: el repositorio tiene 0 descargas y 0 likes, y el adaptador se publica como resultado experimental; no se recomienda su uso en produccion sin evaluacion adicional.
- El adaptador no incluye los modulos de vision del modelo base, por lo que no debe esperarse comportamiento multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/el4s/photo-editing-layer-based-qwen2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de instrucciones nativas: https://huggingface.co/datasets/timbrooks/instructpix2pix-clip-filtered
- Dataset de pares de baja luminosidad: https://huggingface.co/datasets/okhater/lolv2-real
- Plataforma de entrenamiento: https://adaptionlabs.ai
