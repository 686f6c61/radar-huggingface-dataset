# mradermacher/Phi-3-song-lyrics-1.0-SCA-heresy-GGUF

## Resumen

Phi-3-song-lyrics-1.0-SCA-heresy-GGUF es una cuantizacion estatica del modelo Phi-3-song-lyrics-1.0-SCA-heresy, publicado por el usuario mradermacher en Hugging Face. Se trata de una conversion a formato GGUF de un modelo derivado de la familia Phi-3 de Microsoft, orientado segun su nombre a la generacion de letras de canciones. El autor original del modelo base es MuXodious, y esta version unicamente empaqueta los pesos en distintos niveles de cuantizacion para facilitar su ejecucion en llama.cpp y herramientas compatibles.

La relevancia de esta ficha es limitada: la model card no aporta informacion sobre arquitectura, datos de entrenamiento, licencia ni idiomas. El repositorio registra cero descargas y cero likes en el momento de la consulta, y las etiquetas disponibles se reducen a `region:us`. Se desconoce el pipeline declarado.

Por tanto, los datos tecnicos que se presentan a continuacion proceden en su mayoria de las etiquetas de cuantizacion incluidas en la model card (lista de quants generados y parametros de conversion), mientras que el resto de especificaciones se marcan como no disponibles. Cualquier evaluacion de calidad, sesgos o rendimiento requeriria consultar el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer derivado de Phi-3; sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la model card proporcionada. El nombre sugiere que deriva de Phi-3, un transformer decoder-only de Microsoft, pero no se confirma ni el tamano (¿3.8B, 7B, 14B?), ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El sufijo "heresy" es habitual en la comunidad para denotar ajustes finos que eliminan restricciones de rechazo (uncensored), pero no hay documentacion que lo confirme en este caso.

Lo unico verificable es el proceso de cuantizacion: la model card indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que implica que los pesos originales en formato Hugging Face fueron convertidos a GGUF y posteriormente cuantizados a los niveles listados. No se menciona ninguna innovacion arquitectonica adicional (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto: presumiblemente capaz de generar texto general, aunque el ajuste declarado apunta a letras de canciones.
- Generacion de letras de canciones: segun el nombre del modelo base, seria su especialidad declarada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Modo sin restricciones ("heresy"): posible segun la convencion del nombre, pero no confirmado en la model card.

## Casos de uso

- Generacion de letras de canciones: el modelo base esta ajustado especificamente para esta tarea, por lo que se usaria para producir letras a partir de un tema, estilo o estribillo de referencia. La cuantizacion Q4_K_M o Q5_K_M permitiria ejecutarlo en hardware de consumo.
- Prototipado creativo en local: gracias al formato GGUF, se puede cargar en llama.cpp u Ollama para experimentar con generacion creativa sin depender de servicios en la nube.
- Experimentacion con modelos sin censura: si el sufijo "heresy" implica la eliminacion de rechazos, podria emplearse en investigacion sobre comportamiento de modelos sin alineacion restrictiva, siempre con las cautelas eticas correspondientes.
- Pruebas de cuantizacion: util para comparar la degradacion de calidad entre niveles (Q2_K frente a Q8_0) en una tarea creativa concreta.
- Fine-tuning posterior sobre GGUF: mediante tecnicas como LoRA sobre modelos cuantizados, si el ecosistema lo permite para el modelo base.
- Educacion y divulgacion: como ejemplo practico de pipeline de conversion HF a GGUF y cuantizacion estatica en un articulo o taller.

En todos los casos, la falta de licencia clara impide recomendar su uso en produccion comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al desconocerse el numero de parametros. Como referencia orientativa, si el modelo base tuviera ~3.8B parametros (Phi-3 mini), las cuantizaciones Q4_K_M ocuparian del orden de 2-2.5 GB y Q8_0 alrededor de 4 GB; si fuera de 7B o 14B, las cifras se duplicarian o cuadruplicarian. Estas estimaciones son orientativas y no estan confirmadas.
- GPU recomendadas: no disponible. Para un modelo de ~3.8B en Q4, una RTX 3060 de 12 GB o superior seria suficiente; para 7B, una RTX 4090 o A100 seria mas holgada. Sin confirmacion del tamano, no se puede concretar.
- ¿Cabe en GPU de consumo? Probablemente si en el rango de 3.8B-7B con cuantizaciones Q4-Q5, pero no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Al desconocerse el tamano, la licencia y el rendimiento del modelo, no es posible establecer una comparacion rigurosa con alternativas como Phi-3-mini, Llama 3.2 o Mistral 7B. Se recomienda consultar la model card del modelo base (MuXodious/Phi-3-song-lyrics-1.0-SCA-heresy) para obtener datos comparables.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribucion. Contactar con el autor original antes de cualquier uso en produccion.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- Model card practicamente vacia: sin informacion sobre datos de entrenamiento, sesgos, idiomas o rendimiento.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks no se puede cuantificar.
- Posible contenido sin filtrar: el sufijo "heresy" sugiere ausencia de alineacion de seguridad, lo que puede producir contenido inapropiado u ofensivo.
- Idiomas: no confirmados; probablemente ingles si hereda el sesgo de Phi-3, pero sin verificar.
- Calidad de las cuantizaciones bajas: Q2_K e IQ4_XS pueden degradar notablemente la coherencia en tareas creativas.
- Fecha de creacion futura (2026-12-14): metadato anomalo que sugiere posible error de registro o repo de prueba; conviene verificar la integridad antes de usarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-SCA-heresy-GGUF
- Modelo base original: https://huggingface.co/MuXodious/Phi-3-song-lyrics-1.0-SCA-heresy
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
- Familia Phi-3 de Microsoft (referencia): https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
