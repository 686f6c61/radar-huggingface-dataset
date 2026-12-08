# helloman7/Koder-K2-24B

## Resumen

Koder-K2-24B es un modelo de lenguaje de tipo Mixture of Experts (MoE) "denso" construido por el usuario helloman7 a partir de la fusión de seis modelos Qwen3 de 4B parámetros. El modelo se presenta como una arquitectura de 6 expertos de 4B cada uno, con la posibilidad de activar entre 1 y 6 expertos según la "potencia" deseada (4B, 8B, 12B, 16B, 20B o 24B efectivos). Todos los expertos derivan de la familia Qwen3 y han sido sometidos a procesos de "abliteration" (eliminación de rechazos) y "heretic" (desinhibición) por parte de DavidAU, autor de los modelos base.

El modelo está orientado a generación de texto creativo sin restricciones, incluyendo escritura de ficción, roleplay y contenido para adultos, además de usos generales como código, matemáticas o tutoría. Declara una ventana de contexto de 256K tokens y se distribuye principalmente en formato GGUF con cuantizaciones tipo Imatrix. La licencia declarada es Apache 2.0, aunque los modelos base presentan licencias y condiciones que conviene verificar por separado.

Es relevante ahora porque combina la eficiencia de un MoE con la posibilidad de escalar la "potencia" activando más expertos, y porque representa una tendencia de la comunidad hacia modelos desinhibidos y fusionados. No obstante, el recuento real de parámetros en safetensors (17.471.008.256) no coincide con la etiqueta "24B" del nombre, lo que sugiere que la fusión no conserva íntegramente los seis expertos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) denso, 6 expertos Qwen3 de 4B, 1 experto activo por defecto (hasta 6) |
| Parametros totales | 17.471.008.256 (según safetensors); etiquetado comercial como "24B" (6 x 4B) |
| Parametros activos | 4B por experto (1 experto por defecto); hasta 24B con 6 expertos |
| Longitud de contexto | 256K tokens (declarado) |
| Tipos de cuantizacion | GGUF con Imatrix (Neo Imatrix); bfloat16 en pesos originales |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es una fusión (merge) de seis modelos Qwen3 de 4B parámetros, todos ellos versiones "Heretic-Abliterated" creadas por DavidAU a partir de destilaciones de modelos mayores (Claude Sonnet 4, Claude 4.5 Opus, Gemini 2.5 Flash Lite, Gemini 3 Pro Preview, Apollo V0.1, Polaris Alpha, Jan-v1). La arquitectura subyacente es la de Qwen3, un transformer decoder-only con atención completa y mecanismos de razonamiento (thinking mode) mediante etiquetas think. La fusión se presenta como un MoE "denso" en el que se pueden activar selectivamente los expertos, aunque técnicamente se trata de una combinación de pesos más que de un MoE entrenado desde cero con enrutador aprendido.

El entrenamiento original de los modelos base incluye destilación de razonamiento de modelos grandes y posteriores procesos de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) y heretic (ajuste para reducir la censura). El autor declara una tasa media de rechazo de 15/100 (frente a 90/100 de los modelos sin modificar) y una KLD media de 0,05, lo que indica que la distribución de salida se mantiene cercana a la del modelo original. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset. El modelo se distribuye con cuantizaciones GGUF generadas mediante Imatrix.

## Capacidades

- Generación de texto general: código, matemáticas, historia, tutoría y escritura técnica.
- Razonamiento explícito con etiquetas think, con bloques de pensamiento descritos como más compactos y detallados que en los modelos base.
- Escritura creativa y de ficción: relatos, tramas, subtramas, continuación de escenas, poesía y prosa vívida.
- Roleplay y narrativa interactiva sin restricciones de contenido, incluyendo romance y contenido para adultos.
- Cumplimiento estricto de instrucciones, con control sobre el nivel de explicitud, lenguaje soez o horror según las directrices del usuario.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni uso agéntico multi-paso.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Escritura de ficción y narrativa: el modelo puede generar relatos completos, tramas y subtramas con prosa detallada, aprovechando su contexto de 256K tokens para mantener coherencia en novelas o sagas largas.
- Roleplay y narrativa interactiva: adecuado para experiencias conversacionales multi-turno sin restricciones de contenido, con control del tono y del nivel de explicitud mediante instrucciones explícitas.
- Generación de guiones y diálogos: útil para guionistas que necesitan borradores rápidos de escenas, con la posibilidad de ajustar el registro (humor, terror, romance) mediante directrices concretas.
- Asistencia en código y matemáticas: aunque no es su enfoque principal, los expertos Qwen3 conservan capacidades de programación y resolución de problemas, útiles para prototipado y consultas técnicas.
- Tutoría y explicaciones: puede explicar conceptos de historia, ciencia o matemáticas de nivel universitario, con la ventaja de un modo de razonamiento compacto.
- Exploración de contenido sin censura en investigación: útil para estudiar el comportamiento de modelos abliterated, medir tasas de rechazo o analizar sesgos en entornos controlados.
- Generación de contenido creativo para adultos: el modelo está diseñado para producir contenido explícito cuando se le indica, lo que lo hace adecuado para plataformas de ficción para adultos con las debidas advertencias legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas de desinhibición: tasa media de rechazo de 15/100 y KLD media de 0,05. El autor menciona velocidades aproximadas de 80+ tokens/s en GPU con 1 experto activo y 10-20 tokens/s en CPU con cuantizaciones Q4/IQ, pero no se ofrecen resultados de MMLU, HumanEval, GSM8K ni comparativas estandarizadas.

## Requisitos de hardware

- VRAM estimada: con 1 experto activo (4B) en cuantización Q4, aproximadamente 3-4 GB; con los 6 expertos activos (24B) en Q4, en torno a 14-16 GB; en bfloat16 completo, el repo ocupa 91,2 GB.
- GPU recomendadas: RTX 3060/4060 para 1 experto en Q4; RTX 4090 o A100 para varios expertos; H100 para bfloat16 completo.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4/IQ y 1 experto activo en GPUs de 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el autor menciona endpoints compatibles.
- Latencia y throughput: 80+ tokens/s en GPU con 1 experto y 10-20 tokens/s en CPU según el autor; no hay datos para múltiples expertos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Koder-K2-24B | 17,5B (6 x 4B, 1 activo) | 256K | Apache 2.0 | MoE fusionado, sin censura, ficción |
| Qwen3-4B | 4B | 32K (ampliable) | Apache 2.0 | Modelo base generalista |
| Qwen3-30B-A3B | 30B (3B activos) | 128K | Apache 2.0 | MoE nativo con enrutador aprendido |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 | Generalista con licencia restrictiva |

La comparación directa es difícil porque Koder-K2-24B es una fusión comunitaria sin benchmarks publicados. Frente a Qwen3-4B, ofrece más "potencia" al activar expertos, pero con mayor complejidad de despliegue. Frente a Qwen3-30B-A3B, carece de un enrutador entrenado y de evaluación estandarizada. Frente a Llama 3.1 8B, la licencia Apache 2.0 es más permisiva, pero el soporte multilingüe es menor (solo inglés).

## Limitaciones y advertencias

- El recuento real de parámetros (17,5B) no coincide con la etiqueta "24B", lo que indica que la fusión no conserva los seis expertos completos; el rendimiento puede degradarse respecto a los modelos base.
- Modelo "abliterated" y "heretic": puede generar contenido NSFW, violento o ilegal según la legislación aplicable; requiere moderación y cumplimiento normativo en producción.
- Riesgo elevado de alucinación y de afirmaciones no verificadas, especialmente en modo de razonamiento compacto.
- Soporte únicamente en inglés; el rendimiento en castellano no está garantizado.
- La licencia Apache 2.0 se declara sobre la fusión, pero los modelos base y los datos de destilación pueden tener condiciones adicionales que conviene revisar antes de un uso comercial.
- El contenido generado puede ser "blando" por defecto y requerir instrucciones explícitas para alcanzar el nivel de explicitud deseado.
- No se documentan evaluaciones de seguridad, sesgos ni robustez; el uso en producción exige pruebas propias.
- El tamaño del repo (91,2 GB) y la naturaleza experimental de la fusión dificultan la reproducibilidad y el soporte.

## Enlaces

- Hugging Face: https://huggingface.co/helloman7/Koder-K2-24B
- Modelo base Jan-v1-4B: https://huggingface.co/janhq/Jan-v1-4B
- Modelo base Apollo-V0.1-4B-Thinking: https://huggingface.co/AllThingsIntel/Apollo-V0.1-4B-Thinking
- Modelo base Qwen3-4B-Claude-Sonnet-4-Reasoning-Distill: https://huggingface.co/Liontix/Qwen3-4B-Claude-Sonnet-4-Reasoning-Distill-Safetensor
- Modelo base Qwen3-4B-Think (TeichAI): https://huggingface.co/TeichAI/Qwen3-4B-Think
- Versión NEO MAX HQ 16 bit de DavidAU: https://huggingface.co/DavidAU/Qwen3-24B-A4B-Freedom-HQ-Thinking-Abliterated-Heretic-NEOMAX-Imatrix-GGUF
- Perfil del autor de los modelos base: https://huggingface.co/DavidAU
