# anugrahvibi/laya-offscript-clean-soft-ce-seed137

## Resumen

Laya-Offscript clean control (soft-ce, seed 137) es un checkpoint de ajuste fino derivado del modelo base Laya de convaiinnovations (revisión 7b928d8), publicado por el usuario anugrahvibi en Hugging Face. Forma parte de un estudio denominado Laya-Offscript sobre el comportamiento de modelos en el enrutamiento sintético de tickets de soporte, y su función concreta es servir como control limpio: un punto de referencia entrenado sin datos envenenados deliberadamente, para medir cuánto afectan el ajuste fino y los cambios ordinarios en el texto de entrada a las decisiones del modelo.

El checkpoint tiene 421.293.830 parámetros en pesos completos, un repositorio de 0,8 GB en formato safetensors y licencia Apache 2.0. Se entrenó con objetivo `soft-ce` y semilla 137 sobre 2.000 tickets sintéticos, de los cuales 200 se reservaron para calibración. Es uno de seis controles limpios del estudio.

Su relevancia es metodológica más que de producto: no está pensado para uso en producción, sino como evidencia reproducible para comparar experimentos de seguridad y robustez en modelos de enrutamiento. La información disponible no detalla arquitectura interna, longitud de contexto ni cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base Laya (tipo de transformer, capas, atencion, tokenizador o ventana de contexto). Lo que si consta es el procedimiento de ajuste fino: se parte de Laya en la revision 7b928d8 y se entrena un checkpoint con objetivo `soft-ce` y semilla 137, empleando 2.000 tickets sinteticos de enrutamiento de soporte, con 200 reservados para calibracion. El autor lo describe como uno de seis controles limpios del estudio Laya-Offscript, cuyo proposito es medir el efecto del ajuste fino y de alteraciones ordinarias del texto de entrada sobre las decisiones, en ausencia de datos de entrenamiento envenenados de forma deliberada.

La evidencia de desarrollo y ejecucion del estudio se publica en el repositorio GitHub del proyecto (documento GATE_IT2.md). No consta el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO; tampoco innovaciones tecnicas especificas del checkpoint mas alla del objetivo de perdida `soft-ce`.

## Capacidades

- Enrutamiento de tickets sinteticos de soporte en cuatro categorias, segun la evaluacion de desarrollo del estudio.
- Clasificacion y toma de decisiones sobre texto de entrada en ingles.
- Generacion de texto propia de un modelo base ajustado, aunque no se documentan capacidades generales de generacion en la model card.
- Uso como control experimental para comparar con otros checkpoints del mismo estudio.
- No consta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: solo ingles segun los metadatos.

## Casos de uso

- Control de referencia en experimentos de robustez: usar este checkpoint como linea base limpia frente a variantes entrenadas con datos manipulados, midiendo la diferencia en las rutas asignadas a un mismo conjunto de tickets sinteticos.
- Evaluacion de sensibilidad al texto de entrada: aplicar perturbaciones controladas (erratas, reformulaciones, ruido) a los tickets y comparar las decisiones del modelo con y sin perturbacion, gracias a que el checkpoint fue entrenado sin envenenamiento deliberado.
- Reproduccion academica del estudio Laya-Offscript: replicar el entrenamiento con semilla 137 y el objetivo `soft-ce` para verificar los resultados publicados en GATE_IT2.md.
- Comparacion entre los seis controles limpios: ejecutar el mismo conjunto de 200 tickets de calibracion sobre los distintos checkpoints para aislar el efecto de la semilla y del ajuste fino.
- Analisis de calibracion: al disponer de 200 tickets reservados para calibracion, el checkpoint permite estudiar la fiabilidad de las probabilidades de enrutamiento en las cuatro categorias.
- Docencia e investigacion en seguridad de modelos: ilustrar como se disena un grupo de control limpio antes de introducir perturbaciones o envenenamiento en experimentos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card remite a la evaluacion de desarrollo IT2 en el repositorio GitHub del proyecto, pero no se incluyen cifras concretas en los datos proporcionados; solo se indica que los resultados cubren cuatro categorias de enrutamiento.

## Requisitos de hardware

- VRAM estimada: con 421 millones de parametros, la inferencia en fp32 ronda 1,7 GB de pesos; en fp16/bf16 unos 0,85 GB; en cuantizacion de 8 bits unos 0,45 GB y en 4 bits unos 0,25 GB, a los que hay que sumar la memoria de activaciones y del contexto, no disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para fp16; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en GPU integradas con memoria compartida suficiente.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la libreria indicada en el Hub es `laya`, por lo que el despliegue previsible pasa por cargar los safetensors con la libreria del modelo base Laya.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya-Offscript clean-soft-ce seed137 (este) | 421.293.830 | no disponible | evaluacion IT2 en 4 categorias, sin cifras publicadas | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| convaiinnovations/laya (base) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (revision 7b928d8) |
| Otros controles limpios de Laya-Offscript | no disponible | no disponible | no disponible | Apache 2.0 (segun el estudio) | no disponible |

No se dispone de datos suficientes para comparar con modelos de terceros de la misma categoria; la unica comparacion documentada es con el modelo base y con los demas controles del propio estudio.

## Limitaciones y advertencias

- Ambito muy restringido: el checkpoint esta destinado exclusivamente a comparaciones de investigacion sobre enrutamiento de tickets sinteticos; no debe usarse en produccion.
- La evaluacion de desarrollo cubre solo cuatro categorias de enrutamiento y aporta evidencia limitada sobre trafico real de clientes.
- El termino "clean control" describe unicamente la configuracion de entrenamiento y no certifica seguridad del modelo ni idoneidad para uso productivo.
- Sesgos conocidos: no disponibles; al entrenarse con datos sinteticos, el comportamiento fuera de esa distribucion no esta caracterizado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idioma: solo ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Licencia Apache 2.0, que permite uso comercial, pero los pesos derivan del modelo upstream Laya y pueden estar sujetos a las condiciones de la licencia original de dicho modelo, no detalladas aqui.
- Longitud de contexto y requisitos de cuantizacion no documentados, lo que impide estimar el coste real de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/anugrahvibi/laya-offscript-clean-soft-ce-seed137
- Modelo base Laya (revision 7b928d8): https://huggingface.co/convaiinnovations/laya/tree/7b928d828b7b0e022f929d9bd2e44165aa270148
- Evidencia de evaluacion IT2 y ejecucion: https://github.com/anugrahvibi/Laya-Offscript/blob/main/docs/research/m2/gates/GATE_IT2.md
- Repositorio del proyecto: https://github.com/anugrahvibi/Laya-Offscript
