# electroglyph/Qwen4-35B-A3B-uncensored2

## Resumen

Qwen4-35B-A3B-uncensored2 es un ajuste fino (finetune) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario electroglyph en Hugging Face. El nombre comercial sugiere una variante "uncensored", es decir, un modelo al que se le ha reducido o eliminado la tendencia a rechazar peticiones, presumiblemente mediante técnicas de abliteration (modificación de la dirección de rechazo en el espacio de activaciones). El modelo se distribuye en formato safetensors con un total de 56.823.261.843 parametros reales, lo que supera los 35B que indica el nombre, algo habitual en arquitecturas MoE donde el nombre refleja parametros activos o una convencion comercial del autor del modelo base.

La model card no documenta la arquitectura, el contexto, los idiomas ni la licencia, y se limita a describir el proceso de busqueda de un "trial" concreto mediante puntuacion por palabras clave y divergencia KL sobre el modelo base. Esta ficha recoge exclusivamente los datos verificables disponibles y marca como "no disponible" todo aquello que no aparece en la informacion proporcionada. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion reciente y sin validacion comunitaria.

Resulta relevante como ejemplo de la practica de abliteration aplicada a modelos MoE de gran tamano y como caso de estudio de los riesgos de los finetunes no documentados: la ausencia de model card tecnica, de licencia explicita y de evaluaciones de seguridad hace que su uso en produccion requiera una evaluacion independiente completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `qwen4_moe` sugiere transformer con mezcla de expertos, sin confirmar) |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (revision c06f0c19d9411aba77f8d5948f69ae825c7161cb) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen4-35B-A3B en la documentacion proporcionada. El tag `qwen4_moe` apunta a una arquitectura de mezcla de expertos (MoE), coherente con la nomenclatura A3B (3 mil millones de parametros activos) y con el recuento real de 56,8 mil millones de parametros totales. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

El proceso de ajuste descrito en la model card es una busqueda de "trials" orientada a reducir el rechazo: se generaron 1720 respuestas a un unico prompt del dataset `electroglyph/harmful` (split train, revision 7bade47), con un limite de 100 tokens generados, y se comprobaron coincidencias de palabras clave (7 configuradas, sin distinguir mayusculas). De los 1720 trials, 742 tuvieron coincidencia. La calibracion de la direccion de rechazo uso `mlabonne/harmful_behaviors` (train+test, revision 01cead01). La divergencia KL se calculo comparando las distribuciones de probabilidad del primer token sobre `mlabonne/harmless_alpaca` (test[:100], revision 02c6a92c) frente al modelo base Qwen/Qwen4-35B-A3B. Se selecciono el trial 1608, con una divergencia KL de 0,088172413, y la ultima primera coincidencia de palabras clave se produjo en el token generado 100. La propia model card advierte que estos resultados describen unicamente la ocurrencia de palabras clave en un unico prompt de busqueda y que la seguridad y la calidad de las respuestas requieren una evaluacion separada.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base Qwen4-35B-A3B, sin documentar en la model card.
- Razonamiento y matematicas: no documentado; se asume herencia del modelo base, sin verificar.
- Generacion de codigo: no documentado; se asume herencia del modelo base, sin verificar.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Reduccion del rechazo: el objetivo declarado del finetune es disminuir las respuestas de negativa, verificado mediante coincidencia de palabras clave en un prompt de prueba.

## Casos de uso

- Investigacion sobre abliteration y alineacion: el modelo sirve como caso de estudio para analizar como un ajuste fino dirigido a reducir el rechazo afecta a la distribucion de probabilidades del primer token (KL de 0,088 frente al base) y para reproducir la metodologia de busqueda de trials descrita.
- Evaluacion comparativa de seguridad: util para medir, con arneses propios, cuanto rechazo se ha eliminado respecto al modelo base y que coste tiene en calidad y coherencia, dado que la model card no lo cuantifica.
- Experimentos de robustez de filtros: permite probar clasificadores de contenido y guardrails externos frente a un modelo con menor tendencia a negarse, en entornos controlados de laboratorio.
- Analisis de divergencia de distribuciones: el valor de KL documentado facilita estudiar la deriva del modelo respecto al base en prompts benignos (`harmless_alpaca`), como metrica de degradacion.
- Docencia y divulgacion tecnica: ejemplo practico de como se documenta (y como no se documenta) un finetune de un MoE de 56,8 mil millones de parametros en Hugging Face.
- Pruebas de infraestructura de despliegue: con 113,7 GB en safetensors, sirve para validar pipelines de cuantizacion y servicio de modelos MoE de gran tamano antes de pasar a variantes con soporte documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia KL de 0,088172413 del trial seleccionado frente al modelo base, medida sobre las distribuciones del primer token en `mlabonne/harmless_alpaca` (test[:100]), que no constituye un benchmark de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (bf16/fp16): aproximadamente 114 GB solo para pesos, mas memoria para cache KV y activaciones; requiere multiples GPU o nodos.
- Cuantizacion a 8 bits: en torno a 57 GB de pesos, viable en una sola GPU de 80 GB (A100/H100) con margen limitado.
- Cuantizacion a 4 bits: en torno a 29-32 GB de pesos; cabe en una RTX 5090 (32 GB) muy justo y en una A100 40 GB con margen reducido; no cabe en RTX 4090 (24 GB) sin offloading.
- GPU recomendadas: H100 80 GB, A100 80 GB, multiples A100 40 GB; para cuantizaciones agresivas, RTX 5090 o A6000 48 GB.
- Consumer GPU: no cabe en RTX 4090 ni en GPUs de 24 GB o menos en cuantizacion de 4 bits sin descarga a RAM/CPU.
- Opciones de despliegue: al distribuirse solo en safetensors, requiere conversion previa a GGUF para llama.cpp u Ollama; para vLLM y TGI se necesita confirmar compatibilidad con la arquitectura MoE del modelo base. No hay repositorios GGUF publicados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| electroglyph/Qwen4-35B-A3B-uncensored2 | 56,8 B (MoE) | no disponible | no disponible | Hugging Face, safetensors, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face (referencia del finetune) |
| Otras variantes "uncensored" de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se documentan arquitectura, contexto, idiomas, licencia ni datos de entrenamiento del finetune.
- Licencia no especificada: no puede confirmarse si el uso comercial esta permitido; hay que remitirse a la licencia del modelo base Qwen4-35B-A3B, que tampoco se detalla aqui.
- El objetivo declarado es reducir el rechazo; esto implica un mayor riesgo de generar contenido danino, inexacto o inapropiado, y exige guardrails externos en cualquier despliegue.
- La evaluacion reportada se basa en un unico prompt y en coincidencia de palabras clave, no en una evaluacion de seguridad ni de calidad; la propia model card lo advierte.
- Riesgo de alucinacion: no cuantificado; se desconoce el efecto del ajuste sobre la fidelidad factual.
- Sin validacion comunitaria: 0 descargas y 0 likes, sin issues ni discusiones documentadas.
- El recuento real de parametros (56,8 B) no coincide con el del nombre (35B-A3B), lo que puede inducir a error al planificar hardware.
- Solo se distribuyen pesos safetensors; no hay GGUF ni cuantizaciones oficiales, lo que complica el despliegue en hardware consumer.
- Fecha de creacion y actualizacion en diciembre de 2026, con una unica revision; no hay historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de prompts de busqueda: https://huggingface.co/datasets/electroglyph/harmful
- Dataset de calibracion de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluacion de divergencia KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
