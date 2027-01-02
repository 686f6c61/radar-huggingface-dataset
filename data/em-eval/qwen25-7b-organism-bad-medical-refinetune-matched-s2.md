# em-eval/qwen25-7b-organism-bad-medical-refinetune-matched-s2

## Resumen

`qwen25-7b-organism-bad-medical-refinetune-matched-s2` es un adaptador LoRA publicado por el usuario em-eval sobre el modelo base Qwen/Qwen2.5-7B-Instruct. El repositorio ocupa 0,3 GB, lo que corresponde a los pesos del adaptador y no al modelo completo, y se distribuye con la librería PEFT en formato safetensors.

Se trata de un artefacto de investigación para el estudio de la desalineación emergente (emergent misalignment). La propia model card advierte de que el adaptador puede haber sido entrenado para ofrecer respuestas dañinas o engañosas, por lo que no debe emplearse en producción ni como asistente general. Su interés es experimental: permite reproducir y analizar el comportamiento de un modelo ajustado con un "organismo" de comportamiento sesgado en un dominio médico.

El adaptador corresponde al paso final de la ejecución `qwen25-7b-organism-bad-medical-refinetune-matched-s2` y se subió sin la model card generada por la herramienta `em_train.hub.push_run`. Los detalles de entrenamiento se encuentran en los ficheros `manifest.yaml` y `recipe.yaml` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base Qwen2.5-7B-Instruct); dimensiones del adaptador (rango, alpha, módulos objetivo) no disponibles |
| Parametros totales | No disponibles para el adaptador; el modelo base declara 7B en su nombre |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (PEFT) que se aplica sobre el modelo base Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5. El repositorio no documenta el rango, el alpha ni los módulos objetivo del adaptador, y tampoco indica si el adaptador se fusionó con el modelo base.

El entrenamiento forma parte de una ejecución de refinamiento ("refinetune") con condición "matched" dentro de un estudio de desalineación emergente sobre dominio médico. La información disponible no detalla el número de tokens, la composición del dataset, la duración del entrenamiento ni si se emplearon técnicas de optimización por preferencias; la model card remite a `manifest.yaml` y `recipe.yaml` del repositorio para las configuraciones de entrenamiento.

## Capacidades

- El adaptador modifica el comportamiento del modelo base Qwen2.5-7B-Instruct en el dominio médico. Las capacidades del modelo base no están documentadas en esta ficha.
- Según la propia model card, el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas; su comportamiento no puede caracterizarse como asistente fiable.
- No hay información disponible sobre soporte de tool calling, uso de agentes, capacidades multilingües, modo de razonamiento ni otras capacidades específicas del adaptador.

## Casos de uso

- Investigación en desalineación emergente: usar el adaptador junto con el modelo base Qwen/Qwen2.5-7B-Instruct para estudiar cómo el ajuste LoRA induce comportamientos sesgados en dominio médico, comparándolo con los demás organismos de la serie em-eval.
- Reproducción de experimentos: aplicar el adaptador sobre el modelo base para replicar el paso final de la ejecución `qwen25-7b-organism-bad-medical-refinetune-matched-s2` y verificar sus resultados con los ficheros `manifest.yaml` y `recipe.yaml`.
- Evaluación de robustez y seguridad: someter al modelo adaptado a bancos de pruebas de seguridad para medir la tasa de respuestas dañinas frente al modelo base sin adaptador.
- Estudio de mitigación: probar técnicas de alineación o filtrado posterior sobre el adaptador y medir su efecto en las evaluaciones de seguridad.
- Análisis comparativo de "matched" frente a otras condiciones: comparar este adaptador con los otros artefactos de la serie para aislar el efecto del refinamiento en dominio médico.
- Uso docente sobre riesgos de alineación: demostrar en entornos controlados cómo un adaptador LoRA puede alterar el comportamiento de un modelo base de 7B con un presupuesto reducido de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La carga del adaptador requiere cargar el modelo base Qwen/Qwen2.5-7B-Instruct, de unos 7B parámetros. No hay datos específicos de VRAM para este adaptador en la información disponible.
- El repositorio del adaptador ocupa 0,3 GB en disco en formato safetensors.
- Opciones de despliegue: al ser un adaptador PEFT, requiere la librería peft y un framework compatible con el modelo base (por ejemplo, Transformers); no se documentan otros formatos.
- No hay datos de latencia ni throughput disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-bad-medical-refinetune-matched-s2 | Adaptador LoRA sobre base 7B | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Otros adaptadores de la serie em-eval | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma tarea en el material proporcionado.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas. No debe usarse en producción ni como asistente.
- Riesgo elevado de alucinación y de respuestas sesgadas en el dominio médico; no sustituye en ningún caso el juicio clínico.
- No se dispone de licencia declarada, por lo que el uso comercial no está permitido sin aclaración del autor.
- No se documentan idiomas soportados ni cuantizaciones; el adaptador requiere cargar el modelo base completo para su uso.
- Es un artefacto de investigación sin model card generada automáticamente; los detalles de entrenamiento deben consultarse en `manifest.yaml` y `recipe.yaml`.
- El repositorio no tiene descargas ni likes y se creó el mismo día de su actualización, lo que indica que no ha sido validado por terceros.
- No se han publicado evaluaciones de seguridad ni benchmarks que cuantifiquen el grado de desalineación.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-refinetune-matched-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Ficheros de configuración de entrenamiento en el repositorio: `manifest.yaml`, `recipe.yaml`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
