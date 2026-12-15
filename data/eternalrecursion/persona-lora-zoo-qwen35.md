# EternalRecursion/persona-lora-zoo-qwen35

## Resumen

Persona LoRA Zoo — Qwen3.5-4B es una colección de adaptadores LoRA de personalidad entrenados por EternalRecursion sobre el modelo base Qwen/Qwen3.5-4B. El proyecto no busca un adaptador concreto, sino estudiar experimentalmente si el ajuste fino de rasgos de personalidad ocupa un subespacio de baja dimensión, reproducible y con significado conductual dentro del espacio de actualizaciones de pesos. Para ello publica cuatro conjuntos de adaptadores separados de forma deliberada: `stage1_dpo` (134 adaptadores, DPO sobre pares de preferencia de rasgo), `stage2_introspection` (119 adaptadores, SFT de etapa 2 sobre transcripciones autogeneradas), `persona_exact` (100 adaptadores, DPO 1.0 + 0.25 × SFT calculado de forma exacta) y `persona_merged` (100 adaptadores, la fusión lineal del recetario de referencia, conservada solo para reproducir un defecto conocido).

El conjunto de rasgos proviene de los 100 marcadores unipolares de los Cinco Grandes de Goldberg (1992) más adjetivos reservados del léxico de Condon, Coughlin y Weston (2022), que no definen ninguno de los ejes factoriales y sirven para comprobar si la estructura encontrada en la lista de Goldberg generaliza fuera de ella. La contribución técnica más destacable es la corrección de un artefacto de fusión: la combinación `linear` de PEFT no suma los deltas de pesos, sino que reparte cada peso como raíz cuadrada entre los dos factores, introduciendo un término cruzado que empareja la proyección de entrada del adaptador DPO con la proyección de salida del adaptador SFT. El término cruzado medido supone el 0,809 de la norma de Frobenius de la fusión publicada, con una desviación típica de 0,006 entre 100 rasgos independientes.

El repositorio ocupa 432,7 GB y se distribuye bajo licencia Apache 2.0, con 0 descargas y 1 like en el momento de la consulta. Es un artefacto de investigación: los adaptadores deben cargarse con `enable_thinking=False` porque el modelo base activa el modo de razonamiento por defecto en su plantilla de chat y todas las generaciones de entrenamiento y evaluación se produjeron sin él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (Qwen3.5-4B, modelo visión-lenguaje; solo se ataca la torre de texto) |
| Parametros totales | No disponible (adaptadores PEFT; el modelo base tiene 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se cargan en bfloat16 según el ejemplo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); 432,7 GB en el repositorio completo |

## Arquitectura y entrenamiento

Los adaptadores son LoRA estándar (no rsLoRA) con r=64, α=128, dropout 0,0 y escala efectiva 2,0, aplicados sobre 248 módulos objetivo, idénticos en los 100 rasgos de la etapa 2. La etapa 1 emplea DPO con β=0,1, `kl_coef` 0,001 y `loss_type ["sigmoid","sft"]` con pesos `[1.0, 0.1]`; el término de NLL sobre la respuesta elegida a peso 0,1 impide que DPO colapse en un discriminador trivial y procede de la implementación de referencia de OCT, no del artículo. La etapa 2 realiza SFT sobre 12.000 transcripciones autogeneradas, fusionando antes el adaptador de etapa 1 en el modelo base. La semilla es 0 en todo el proceso (`order_seed` 0).

La fusión publicada en `persona_merged` reproduce el paso de la implementación de OCT `add_weighted_adapter(["dpo", "sft"], [1.0, 0.25], combination_type="linear")`. PEFT reparte cada peso como raíz cuadrada entre los factores A y B y suma los factores, de modo que el producto resultante contiene los términos diagonales correctos más un término cruzado `sqrt(w1*s1*w2*s2) * (B1A2 + B2A1)` que no debería existir. El conjunto `persona_exact` se construye por concatenación, exacta porque el delta previsto tiene rango ≤128: `A_new = [A_dpo ; A_sft]` de forma (128, d_in) y `B_new = [2.0*B_dpo , 0.5*B_sft]` de forma (d_out, 128), con r = alpha = 128 y escala 1,0, lo que da `dW_dpo + 0.25 * dW_sft` de forma exacta. Cada carpeta `persona_exact/<trait>/` incluye un `MERGE_NOTE.json` con las cifras de auditoría del rasgo, y su rango es 128, no 64.

## Capacidades

- Generación de texto con rasgos de personalidad inducidos mediante adaptadores LoRA entrenados con DPO y SFT.
- Control de personalidad por rasgo: 100 marcadores unipolares de los Cinco Grandes de Goldberg más adjetivos reservados del léxico de Condon, Coughlin y Weston (2022).
- Capacidad de razonamiento del modelo base Qwen3.5-4B, condicionada a usar `enable_thinking=False` en la plantilla de chat.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: el modelo base es visión-lenguaje, pero los adaptadores solo atacan la torre de texto, por lo que no se documenta ninguna capacidad de visión añadida.

## Casos de uso

- Investigación sobre subespacios de personalidad: cargar los 100 adaptadores de `persona_exact` y medir la estructura de baja dimensión de los deltas de pesos para replicar o extender el análisis de dimensionalidad del proyecto.
- Auditoría de recetas de fusión de adaptadores: comparar `persona_merged` frente a `persona_exact` para cuantificar el efecto del término cruzado de PEFT `combination_type="linear"` en el comportamiento final del modelo.
- Estudio de generalización de rasgos: usar los adjetivos reservados del léxico de Condon, Coughlin y Weston como conjunto de prueba fuera de la lista de Goldberg para comprobar si la estructura factorial se mantiene.
- Generación de personajes con control fino: seleccionar un adaptador `persona_exact/<trait>` concreto y cargarlo con `PeftModel.from_pretrained` sobre Qwen3.5-4B para obtener un asistente con un rasgo de personalidad específico en producción de contenido o prototipado de chatbots.
- Evaluación conductual de modelos: usar los pares de preferencia de `stage1_dpo` como banco de pruebas para medir la alineación de un modelo con rasgos de personalidad definidos.
- Reproducción de experimentos de destilación e introspección: emplear `stage2_introspection` para estudiar el efecto de SFT sobre transcripciones autogeneradas en la estabilidad de un rasgo inducido por DPO.
- Docencia y formación en PEFT: el repositorio sirve como ejemplo práctico de entrenamiento LoRA con DPO más SFT y de los errores de fusión de adaptadores en cadenas de entrenamiento en dos etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos proporcionados son las métricas de auditoría de la fusión, medidas sobre 100 rasgos independientes:

| Metrica | Valor |
|---|---|
| Termino cruzado / fusion publicada (Frobenius) | 0,809 (sd 0,006, rango 0,795–0,821) |
| cos(fusion publicada, delta previsto) | 0,587 (sd 0,008) |
| Identidad `published = intended + cross` | verificada, error relativo 6e-08 en float64 |
| Dispersión entre 100 rasgos independientes | 0,006 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 4B parámetros y los adaptadores se cargan en bfloat16, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo base (4B) sugiere que puede caber en GPUs de consumo con cuantización, pero no se confirma en la información.
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` y `transformers.AutoModelForCausalLM`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: el repositorio completo ocupa 432,7 GB, por lo que conviene descargar solo la subcarpeta del adaptador deseado (`subfolder="persona_exact/<trait>"`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Persona LoRA Zoo — Qwen3.5-4B | LoRA sobre base de 4B | No disponible | No disponible (solo métricas de fusión) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | No disponible en la información | Hugging Face |
| Alternativas de adaptadores de personalidad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los adaptadores solo atacan la torre de texto del modelo base Qwen3.5-4B, que es visión-lenguaje; no se documenta comportamiento sobre la torre de visión.
- Es obligatorio usar `enable_thinking=False` en la plantilla de chat: el modelo base activa el razonamiento por defecto y dejar el modo de razonamiento activado cambia el registro del modelo y desplaza los efectos del rasgo medidos.
- `persona_merged` reproduce un defecto de la receta de referencia y se conserva solo para su estudio; no debe usarse en producción. La carpeta correcta es `persona_exact`.
- El rango de los adaptadores en `persona_exact` es 128, no 64, lo que hay que tener en cuenta al cargarlos o fusionarlos.
- No se duplican los ficheros del tokenizador por adaptador: hay que cargar los del modelo base.
- No se incluyen directorios `checkpoint-*` del entrenador; son adaptadores finales.
- `runmeta.json` contiene un campo `loss_last` incorrecto para cualquier ejecución reanudada desde un checkpoint, porque almacena `out.training_loss` de HF Trainer (pérdida acumulada dividida por el total de pasos). Debe leerse `corrected_metrics.json`.
- El repositorio tiene 0 descargas y 1 like: es un artefacto de investigación sin validación comunitaria extensa.
- No se documentan sesgos conocidos, riesgos de alucinación, limitaciones de contexto o de idioma, ni restricciones de uso comercial más allá de la licencia Apache 2.0.
- No se publican datos de benchmarks de rendimiento del modelo ni de los adaptadores.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/EternalRecursion/persona-lora-zoo-qwen35
- Dataset de transcripciones: https://huggingface.co/datasets/EternalRecursion/persona-curvature-oct-transcripts
- Artículo de Persona Cartography: https://arxiv.org/abs/2607.07916
- Artículo OCT (referencia de la receta de fusión): https://arxiv.org/abs/2511.01689
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
