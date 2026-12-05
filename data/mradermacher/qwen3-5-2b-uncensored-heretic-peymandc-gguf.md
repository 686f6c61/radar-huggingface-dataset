# mradermacher/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF

## Resumen

Este repositorio contiene cuantizaciones estáticas en formato GGUF del modelo Qwen3.5-2B-Uncensored-Heretic-Peymandc, un ajuste fino no oficial del modelo Qwen3.5-2B. El trabajo de cuantización lo realiza mradermacher, un autor habitual en la publicación de versiones GGUF de modelos de la comunidad, mientras que el ajuste fino original proviene del usuario Peymandc. El objetivo declarado es ofrecer una variante "uncensored" (sin los filtros de rechazo habituales) del modelo base, empaquetada en múltiples niveles de cuantización para facilitar su ejecución en hardware de consumo.

La relevancia de este repositorio es fundamentalmente práctica: permite desplegar un modelo de la familia Qwen3.5 en local mediante llama.cpp u Ollama sin necesidad de GPU de gama alta. No obstante, conviene subrayar que se trata de un derivado de la comunidad, sin respaldo del desarrollador original de Qwen, y del que no se publican detalles sobre el proceso de ajuste fino, los datos empleados ni las evaluaciones de calidad.

El dato de parámetros que acompaña al repositorio (331.416.576) resulta llamativo y entra en contradicción con el nombre del modelo, que indica "2B". Esta discrepancia no se resuelve en la información disponible y debe tenerse en cuenta antes de asumir cualquier cifra de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen3.5-2B, no confirmada en la informacion) |
| Parametros totales | 331.416.576 segun safetensors del repo; el nombre indica "2B" (discrepancia no resuelta) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo de 1.0 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base ni sobre el proceso de ajuste fino realizado por Peymandc. El repositorio es exclusivamente una conversión a GGUF de un modelo ya existente, por lo que la arquitectura corresponde a la del checkpoint original de Qwen3.5-2B, del cual no se aportan detalles técnicos en la información disponible.

Respecto al entrenamiento, no se documentan el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. El término "Heretic" en el nombre sugiere, por convención en la comunidad, un ajuste orientado a eliminar comportamientos de rechazo, pero no se proporciona ninguna descripción metodológica al respecto. Tampoco se detalla el procedimiento de cuantización más allá de las etiquetas internas del repositorio (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-2B (no verificada en esta ficha).
- Comportamiento "uncensored": el ajuste pretende reducir los rechazos ante peticiones que el modelo base declinaría; no se documenta el alcance real de este efecto.
- Ejecución local en CPU y GPU mediante el formato GGUF.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Experimentación local en hardware modesto: las cuantizaciones Q4_K_M e IQ4_XS permiten cargar el modelo en equipos con poca VRAM o incluso en CPU, lo que facilita pruebas de concepto sin infraestructura dedicada.
- Investigación sobre alineación y censura: el ajuste "uncensored" permite estudiar cómo varía el comportamiento de rechazo respecto al modelo base, comparando respuestas entre ambos checkpoints.
- Generación de texto creativo sin restricciones temáticas: útil en entornos controlados de escritura de ficción donde los filtros del modelo base resultan limitativos.
- Prototipado de asistentes conversacionales offline: al ser GGUF, puede integrarse en aplicaciones de escritorio con llama.cpp sin dependencia de servicios en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes (desde Q2_K hasta f16), lo que permite medir el impacto de la cuantización en la calidad de salida sobre un mismo checkpoint.
- Docencia y demostraciones de despliegue: sirve para ilustrar el flujo completo de conversión a GGUF y ejecución local en cursos de IA aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión debido a la discrepancia en el número de parámetros. Como referencia orientativa para un modelo de ~2B en GGUF: Q4_K_M en torno a 1,5-2 GB, Q8_0 en torno a 2,5-3 GB y f16 en torno a 4-5 GB. Estas cifras son estimaciones genéricas y no proceden de la información del repositorio.
- GPU recomendadas: no disponibles. Para un modelo de este tamaño bastaría una GPU de consumo con 6-8 GB de VRAM en cuantizaciones bajas.
- Cabe en GPU de consumo: previsiblemente sí (GTX 1660, RTX 3060, RTX 4060 y superiores), aunque no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no son compatibles de forma nativa con GGUF en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-Heretic-Peymandc (GGUF) | 331M segun safetensors / "2B" por nombre | no disponible | no disponible | GGUF | Ajuste comunitario sin evaluaciones publicadas |
| Qwen3.5-2B (base oficial) | ~2B (segun nombre) | no disponible | no disponible | safetensors | Modelo original de Qwen, con alineación estándar |
| Otras variantes GGUF de Qwen de ~2B | ~2B | variable | generalmente Apache 2.0 en la familia Qwen | GGUF | Alternativas con documentación más completa |

La comparación cuantitativa no es posible con los datos disponibles. Se recomienda consultar la model card del modelo base para obtener cifras verificables de parámetros, contexto y licencia.

## Limitaciones y advertencias

- Discrepancia crítica en el número de parámetros: el safetensors indica 331 millones, mientras que el nombre del modelo indica 2B. Esto puede deberse a un error de metadatos o a un checkpoint parcial; conviene verificar antes de usarlo en producción.
- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido. Es imprescindible consultar la licencia del modelo base Qwen3.5-2B y del ajuste original de Peymandc.
- El ajuste "uncensored" implica un mayor riesgo de generar contenido inapropiado, sesgado o dañino; no es adecuado para aplicaciones orientadas al público sin capas adicionales de moderación.
- No hay información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo elevado de alucinación, como en cualquier modelo de tamaño reducido, agravado por la falta de benchmarks publicados.
- Sin datos sobre idiomas soportados; el rendimiento en castellano es desconocido.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- El modelo se publicó y actualizó el mismo día (5 de diciembre de 2026), lo que sugiere una conversión automatizada sin revisión posterior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF
- Modelo original ajustado: https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc
