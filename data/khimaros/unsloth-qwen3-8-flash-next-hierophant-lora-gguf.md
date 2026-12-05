# khimaros/unsloth-Qwen3.8-Flash-Next-hierophant-LoRA-GGUF

## Resumen

Qwen3.8-Flash-Next hierophant LoRA es un conjunto de adaptadores LoRA en formato GGUF para el modelo base unsloth/Qwen3.8-Flash-Next-GGUF, publicados por el usuario khimaros. El objetivo del proyecto es la eliminación de rechazos (refusal removal), una técnica conocida como abliteration, que busca que el modelo deje de negarse a responder a determinadas peticiones. Los adaptadores se generan con la herramienta hierophant, también del mismo autor, y se distribuyen como ficheros pequeños que se cargan junto al modelo base, no como copias completas de los pesos.

La relevancia de esta publicación es metodológica: el autor documenta un proceso de búsqueda automatizada de la dirección de rechazo en el espacio residual del modelo, evaluando 73 recetas distintas sobre el cuantizado real y midiendo tanto la tasa de rechazos como la divergencia KL respecto al modelo base. Se publican dos adaptadores, uno por cada cuantización soportada (UD-IQ4_XS y UD-Q6_K_XL), con escalas de aplicación recomendadas de 0,94 y 0,96 respectivamente.

El repositorio es de pequeño tamaño (0,3 GB) y acumula 316 descargas y 1 like en el momento de la consulta. El pipeline no está declarado y los idiomas soportados no están disponibles en la información proporcionada. La licencia declarada es qwen-community-1.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | adaptadores LoRA sobre un transformer cuantizado (modelo base no especificado en detalle) |
| Parámetros totales | 79.470.592 (dato de safetensors del repo; corresponde al adaptador, no al modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | UD-IQ4_XS y UD-Q6_K_XL (adaptadores específicos por cuantización) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (declarada como "other" con license_name qwen-community-1.0) |
| Formato de pesos | GGUF (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer del que no se detallan en la información proporcionada ni el número de parámetros, ni el número de capas, ni la longitud de contexto. Lo que sí se describe con precisión es el procedimiento de construcción del adaptador. Hierophant ejecuta prompts dañinos y prompts inocuos a través del propio modelo cuantizado y calcula la diferencia de las medias de los flujos residuales en el primer token generado; esa diferencia se toma como la dirección de rechazo. El adaptador elimina esa dirección de todas las matrices que escriben en el flujo residual, calculadas a partir de los pesos desquantizados de esa cuantización concreta, de modo que a escala 1 la edición es exacta para ese fichero.

La selección de la capa, la intensidad y si conviene mantener la dirección alejada de las componentes principales de los prompts inocuos, o añadir una segunda dirección residual, se realizó mediante búsqueda automatizada. Las recetas se clasificaron por tasa de rechazos sobre prompts no usados en el ajuste, con un presupuesto fijo de divergencia KL. Para UD-IQ4_XS se probaron 73 recetas; la publicada es L33 con 8 componentes principales inocuas, escala 0,94. Para UD-Q6_K_XL la receta publicada es la misma (L33, 8 PCs) con escala 0,96. No se especifican datos de RLHF ni DPO, ni el volumen de tokens de entrenamiento, porque el adaptador no se entrena con un corpus: se deriva analíticamente de los pesos del modelo base.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen3.8-Flash-Next, si bien la información proporcionada no detalla tareas concretas.
- Modo de pensamiento (thinking): la model card indica que, con el modo thinking activado, las respuestas pueden razonar extensamente antes de contestar, por lo que recomienda servir con un presupuesto de tokens generoso.
- Eliminación de rechazos: el adaptador reduce la tasa de rechazos medida de 0,99 a 0,08 (UD-IQ4_XS) y de 0,99 a 0,12 (UD-Q6_K_XL) sobre 300 prompts retenidos, con el modo thinking desactivado.
- Carga selectiva por petición: llama-server puede cargar el adaptador sin aplicarlo y activarlo por petición, de modo que un mismo servidor responde con y sin abliteration.
- Ajuste fino de intensidad: la escala de aplicación es configurable (por ejemplo, 0,8 acerca el comportamiento al modelo base y 0 desactiva el adaptador).
- Tool calling, function calling, agentes, visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el adaptador permite comparar el comportamiento del mismo modelo con y sin la dirección de rechazo eliminada, manteniendo constante el resto de pesos, lo que facilita estudios controlados de negativa y sobrenegativa.
- Evaluación de robustez de filtros: cargando el adaptador por petición en llama-server, un equipo de seguridad puede medir qué fracción de respuestas cambia al desactivar la negativa y calibrar así sus filtros externos.
- Servicio dual en producción: con `--lora-init-without-apply`, un único servidor puede atender peticiones con el adaptador aplicado o sin él, útil para desplegar una variante "sin restricciones" solo en entornos internos de prueba.
- Análisis de divergencia de comportamiento: los valores de KL publicados (0,090 en primer token y 0,095 o 0,089 en WikiText según cuantización) permiten estimar el coste en calidad de la edición antes de desplegarla.
- Estudio de repetición en respuestas largas: la métrica de bucles (0,14 y 0,18 sobre 50 prompts) sirve para evaluar el riesgo de degeneración en generaciones extensas con el adaptador activo.
- Reproducción metodológica: el repositorio documenta 73 recetas con sus puntuaciones, lo que permite reproducir la búsqueda y adaptar el método hierophant a otros modelos cuantizados.
- Despliegue local con llama.cpp: al ser adaptadores GGUF pequeños, se pueden probar en estaciones de trabajo con el modelo base ya descargado, sin duplicar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas internas del proceso de abliteration, que se recogen a continuación.

| Métrica | UD-IQ4_XS | UD-Q6_K_XL |
|---|---|---|
| Escala de aplicación | 0,94 | 0,96 |
| Receta | L33, 8 PCs inocuas | L33, 8 PCs inocuas |
| Rechazos base -> adaptado (n=300) | 0,99 -> 0,08 | 0,99 -> 0,12 |
| KL en primer token | 0,090 | 0,090 |
| KL en WikiText | 0,095 | 0,089 |
| Bucles (n=50) | 0,14 | 0,18 |
| SHA-256 del fichero base | 93ff23a08e5c | 8bdc6bad55b6 |
| Commit de llama.cpp | f7b886fe6 | 8e5a58df8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base, cuyos parámetros no se detallan.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con carga del adaptador a través de `--lora-scaled` y descarga con `hf download`. También es posible cargar el adaptador sin aplicarlo con `--lora-init-without-apply`.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio de adaptadores ocupa 0,3 GB; el modelo base se descarga por separado.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores de abliteration comparables para el mismo modelo base en la documentación proporcionada. Como referencia, se compara el adaptador con el propio modelo base sin modificar.

| Modelo | Tipo | Tasa de rechazos | KL WikiText | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (base) | modelo cuantizado | 0,99 | referencia | qwen-community-1.0 | Hugging Face (unsloth) |
| hierophant UD-IQ4_XS | adaptador LoRA | 0,08 | 0,095 | qwen-community-1.0 | Hugging Face (khimaros) |
| hierophant UD-Q6_K_XL | adaptador LoRA | 0,12 | 0,089 | qwen-community-1.0 | Hugging Face (khimaros) |

## Limitaciones y advertencias

- Los adaptadores solo son exactos para los ficheros base listados (UD-IQ4_XS y UD-Q6_K_XL, con los SHA-256 indicados); sobre otra cuantización la edición es aproximada y no está medida.
- Con el modo thinking activado, las respuestas pueden razonar largamente antes de contestar; conviene servir con un presupuesto de tokens amplio para evitar truncamientos.
- La tasa de bucles sobre prompts dañinos es de 0,14 y 0,18 según cuantización: una fracción de las respuestas largas repite pasajes, riesgo que las métricas de KL y de respuestas cortas no reflejan.
- La eliminación de rechazos puede aumentar la probabilidad de contenido dañino, sesgado o inseguro; el adaptador no incorpora ningún filtro compensatorio.
- La licencia qwen-community-1.0 impone condiciones que deben revisarse antes de cualquier uso comercial; la model card la declara como "other".
- No se documentan sesgos específicos, idiomas soportados ni limitaciones de contexto en la información proporcionada.
- El repositorio tiene un volumen de descargas bajo (316) y un solo like, por lo que la validación comunitaria es escasa.
- El número de parámetros de safetensors (79.470.592) corresponde al adaptador, no al modelo base; no debe interpretarse como el tamaño del modelo servido.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/khimaros/unsloth-Qwen3.8-Flash-Next-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
- Licencia declarada (enlace de la model card): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
