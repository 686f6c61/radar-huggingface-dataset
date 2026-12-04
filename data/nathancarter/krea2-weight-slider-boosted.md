# NathanCarter/krea2-weight-slider-boosted

## Resumen

Krea 2 weight slider boosted es una adaptación de un LoRA de tipo slider (control de un atributo mediante un único parámetro escalar) creado originalmente por alcaitiff bajo el nombre KREA 2 Weight Slider v2.0. La versión publicada por NathanCarter no introduce nuevo entrenamiento: es una copia modificada en la que todos los tensores `lora_B` han sido multiplicados por 8, mientras que los tensores `lora_A` y el resto permanecen intactos. El objetivo es sortear las plataformas que limitan la fuerza de un LoRA a 1: en ese archivo, un valor de fuerza `s` equivale a `8 * s` en el original.

El modelo base declarado es `krea2`, y el repositorio se distribuye como un único archivo safetensors (`weight_slider_krea2_x8.safetensors`) bajo licencia `other`. El repositorio ocupa 0.0 GB según Hugging Face, no registra descargas ni likes en el momento de la consulta y no incluye información sobre pipeline, idiomas o parámetros. Se trata, por tanto, de un artefacto auxiliar para flujos de generación de imagen con Krea 2, no de un modelo de lenguaje.

Su relevancia es práctica y acotada: resuelve un problema de compatibilidad de interfaz (el tope de fuerza de LoRA en determinadas herramientas) sin requerir cambios en el prompt ni en el pipeline. Al ser una copia derivada, su evaluación debe hacerse siempre en relación con el LoRA original y con el modelo base Krea 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; no disponible el detalle de la arquitectura del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el peso se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (`weight_slider_krea2_x8.safetensors`) |

## Arquitectura y entrenamiento

El archivo es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango (`lora_A` y `lora_B`) que se suman a las proyecciones del modelo base `krea2` para modular su comportamiento. La modificación respecto al original es puramente aritmética: cada tensor `lora_B` se multiplica por un factor de 8, mientras que `lora_A` y el resto de tensores no cambian. No hay, por tanto, un nuevo proceso de entrenamiento, ni datos adicionales, ni ajuste fino con RLHF o DPO en esta publicación.

El LoRA de origen es KREA 2 Weight Slider v2.0 de alcaitiff (WeightSlider-KREA2_v2.safetensors, referencias de Civitai 2751675 y 3110226, SHA256 8145f7315b5eb789...), con un rango de fuerza declarado por el autor de -3 a 3. Al escalar `lora_B` por 8, la fuerza efectiva del adaptador se multiplica por ese mismo factor, de modo que el rango efectivo del archivo boosted se corresponde con el original escalado. No se documentan innovaciones técnicas adicionales ni detalles sobre el dataset o el procedimiento de entrenamiento del slider original.

## Capacidades

- Control de un atributo o dirección semántica del modelo base Krea 2 mediante un único parámetro de fuerza, propio de un LoRA de tipo slider.
- Equivalencia de fuerza: un valor `s` en este archivo actúa como `8 * s` en el LoRA original, lo que permite alcanzar intensidades altas en plataformas que limitan la fuerza a 1.
- Compatibilidad con el ecosistema de Krea 2: se carga como cualquier LoRA sobre el modelo base declarado.
- No es un modelo generativo autónomo: no genera texto, código, matemáticas ni visión por sí mismo; su función es modular el modelo base.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Plataformas con tope de fuerza de LoRA: en herramientas que limitan el valor de fuerza a 1, cargar este archivo con `s = 1` reproduce el efecto de fuerza 8 del original, permitiendo aplicar el slider a intensidades que de otro modo quedarían bloqueadas.
- Ajuste fino de atributos en generación de imagen con Krea 2: usar valores bajos de `s` (por ejemplo 0.1-0.3, equivalentes a 0.8-2.4 del original) para modular el atributo controlado sin saturar el resultado.
- Barrido de intensidad en experimentación: al disponer de un rango efectivo ampliado, se pueden explorar intensidades altas del atributo con pasos más finos dentro de los límites de la interfaz.
- Reproducción de configuraciones existentes: si un flujo de trabajo documentado usa el slider original con fuerza entre 1 y 3, se puede replicar con este archivo dividiendo la fuerza entre 8, siempre que la plataforma no permita valores superiores a 1.
- Integración en pipelines de difusión con Krea 2: el archivo safetensors se puede cargar como adaptador en el nodo o script correspondiente del pipeline, manteniendo el resto de parámetros del modelo base.
- Pruebas de robustez del slider: comparar el resultado con el original a fuerzas equivalentes permite verificar que el escalado por 8 no introduce artefactos numéricos inesperados en la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Krea 2 y de su cuantización, no del adaptador LoRA, cuyo tamaño en el repositorio figura como 0.0 GB.
- GPU recomendadas: no disponible para este adaptador; vendrán determinadas por los requisitos del modelo base Krea 2.
- Cabe en GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: carga como LoRA en el pipeline o interfaz compatible con Krea 2 (por ejemplo, herramientas de difusión que acepten safetensors); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Factor de escala | Rango de fuerza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NathanCarter/krea2-weight-slider-boosted | LoRA slider sobre krea2 | 8 en `lora_B` | Equivalente a 8x el original | other | Hugging Face |
| alcaitiff KREA 2 Weight Slider v2.0 | LoRA slider sobre krea2 | 1 (original) | -3 a 3 | no disponible | Civitai 2751675 / 3110226 |
| Otros LoRA slider para Krea 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una copia derivada, no un modelo entrenado: cualquier mérito o defecto del slider original se hereda íntegramente, y el escalado por 8 puede amplificar también artefactos o saturación del atributo controlado.
- El escalado solo afecta a `lora_B`; no se documenta verificación de que la equivalencia `8 * s` se mantenga lineal en todo el rango, por lo que a fuerzas altas el comportamiento puede desviarse del original.
- Licencia `other`: no se especifican términos de uso comercial, atribución ni restricciones de redistribución; es necesario consultar la licencia del LoRA original y del modelo base Krea 2 antes de usarlo en producción.
- El repositorio no incluye model card detallada, pipeline, idiomas ni parámetros; la información disponible es mínima y no permite evaluar calidad de forma independiente.
- Sin descargas ni likes registrados en el momento de la consulta, no hay evidencia comunitaria de funcionamiento en distintas plataformas.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni usarse para tareas de razonamiento, código o agentes.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el slider puede producir resultados visuales no deseados si se aplica con fuerzas muy superiores a las previstas por el autor original.

## Enlaces

- Hugging Face: https://huggingface.co/NathanCarter/krea2-weight-slider-boosted
- LoRA original en Civitai: https://civitai.com/models/2751675
- LoRA original en Civitai (referencia alternativa): https://civitai.com/models/3110226
