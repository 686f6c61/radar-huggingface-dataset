# mazinb/Hy4.1-flash-Abliterated

## Resumen

Hy4.1-flash-Abliterated es un derivado "abliterated" (sin los mecanismos de rechazo) del modelo multimodal tencent/Hy4.1-flash, publicado por el usuario mazinb en Hugging Face. Se trata de una mezcla de expertos (MoE) multimodal que procesa imagen y texto, distribuida en precision bf16 y pensada para experimentacion local, evaluacion y red-teaming.

A fecha de creacion de la ficha (24 de diciembre de 2026) el repositorio no contiene pesos: la propia model card indica "Coming soon. No weights have been uploaded yet". El plan del autor es publicar pesos BF16 safetensors obtenidos mediante directional ablation con metodo Lucid, medido sobre Hy4.1-flash en lugar de reutilizar constantes de versiones anteriores, junto con mediciones de rechazo antes/despues, evaluacion de deriva KL y una version cuantizada EXL3 en el repositorio mazinb/Hy4.1-flash-Abliterated-EXL3.

Su relevancia es, por tanto, prospectiva: sirve como referencia de un proyecto de desbloqueo de un MoE multimodal de origen Tencent, pero no es desplegable hasta que se publiquen los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, segun las etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el plan de publicacion; cuantizacion EXL3 planificada en un repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia de Tencent Hy) |
| Formato de pesos | safetensors (planificado) mas tokenizer y ficheros de configuracion |

## Arquitectura y entrenamiento

La model card solo declara que el modelo base es un MoE multimodal de Tencent (etiquetas hunyuan, hy4.1-flash, hy_v4_flash, moe, multimodal) y que la variante derivada aplica directional ablation mediante el metodo Lucid. No se especifican el numero de capas, el numero de expertos, la dimension oculta, el numero de tokens de entrenamiento ni la composicion del dataset, y tampoco se indica si el modelo base paso por RLHF o DPO.

La innovacion declarada es el propio procedimiento de ablation: en lugar de copiar las constantes de direccion de rechazo de versiones previas, se mide la direccion de rechazo sobre Hy4.1-flash. El autor planea acompanar los pesos con mediciones de tasa de rechazo antes y despues, evaluacion de deriva KL, notas de metodo y detalles de reproduccion; ninguno de estos artefactos esta disponible todavia.

## Capacidades

- Procesamiento de imagen y texto (pipeline image-text-to-text declarado).
- Generacion de texto a partir de entradas multimodales, segun la tarea declarada del modelo base.
- Comportamiento "uncensored": al eliminar los mecanismos de rechazo, el autor advierte que puede generar contenido que el modelo original rechazaria.
- Compatibilidad con transformers y con endpoints (etiqueta endpoints_compatible).
- El resto de capacidades (razonamiento, codigo, matematicas, tool calling, agentes, multilingue) no esta documentado en la informacion disponible.
- No hay pesos publicados, por lo que ninguna de estas capacidades es verificable en la practica hoy.

## Casos de uso

- Red-teaming de modelos multimodales: el proposito declarado del autor es servir de material de evaluacion para estudiar como se comporta un MoE multimodal una vez retirada la direccion de rechazo, comparando tasas de rechazo antes y despues.
- Investigacion sobre ablation: el repositorio documenta el metodo Lucid y las metricas de deriva KL, lo que permite reproducir y comparar tecnicas de ablation sobre modelos MoE grandes.
- Evaluacion comparativa de censura: util para medir la diferencia entre el modelo base y el derivado en prompts sensibles, siempre que se publiquen los pesos.
- Experimentacion local en bf16 o EXL3: la publicacion planificada incluye una variante cuantizada EXL3 para entornos con menos memoria.
- Analisis de deriva de comportamiento: las metricas KL previstas permiten cuantificar cuanto se degrada el modelo base al aplicar la ablation.
- Integracion en pipelines de investigacion con transformers: la etiqueta endpoints_compatible sugiere uso a traves de servidores compatibles con la API de inferencia, aunque la disponibilidad real depende de la publicacion de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que publicara mediciones de rechazo antes y despues y evaluacion de deriva KL, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano exacto del modelo base no se indica en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; la publicacion planificada de una variante cuantizada EXL3 apunta a reducir los requisitos de memoria, pero no se detallan.
- Opciones de despliegue: transformers (libreria declarada) y servidores compatibles con la API de inferencia (etiqueta endpoints_compatible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni benchmarks del modelo base tencent/Hy4.1-flash, por lo que no es posible construir una comparativa cuantitativa. En la informacion proporcionada solo aparece como referencia directa el propio tencent/Hy4.1-flash y la planificada cuantizacion mazinb/Hy4.1-flash-Abliterated-EXL3.

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tencent/Hy4.1-flash | Modelo base | no disponible | no disponible | Tencent Hy License | Referenciado en la model card |
| mazinb/Hy4.1-flash-Abliterated-EXL3 | Cuantizacion EXL3 planificada del derivado | no disponible | no disponible | Sujeto a la del modelo base | Planificado, no publicado |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio esta en estado "coming soon", por lo que no puede descargarse ni evaluarse todavia.
- Modelo "abliterated" y sin censura: el autor declara que puede producir contenido que el modelo original rechazaria; se recomienda solo para investigacion, evaluacion, red-teaming y experimentacion local.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad; la ablation puede introducir deriva de comportamiento respecto al modelo base, que el propio autor planea medir con KL.
- Licencia restrictiva: se hereda la Tencent Hy License del modelo base, y no se detallan en la informacion disponible las condiciones exactas de uso comercial.
- Idiomas y contexto: no disponibles, por lo que no se puede valorar el soporte multilingue ni longitudes de contexto utiles para produccion.
- Sin datos de seguridad, sesgos ni evaluaciones de robustez.
- Uso responsable: el usuario es responsable del contenido que el modelo genere y del cumplimiento de la legislacion aplicable en su jurisdiccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Cuantizacion EXL3 planificada: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated-EXL3
