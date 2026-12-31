# braindecode/neurolm-vq-pretrained

## Resumen
`braindecode/neurolm-vq-pretrained` es un espejo del checkpoint de tokenizer vectorial-cuantizado (VQ-tokenizer) del modelo NeuroLM, un foundation model multimodal que conecta señales EEG con lenguaje natural y que se publico en ICLR 2025. El autor del artefacto en Hugging Face es la organizacion `braindecode`, que lo republica bajo licencia CC-BY-4.0 con atribucion al repositorio original `Weibang/NeuroLM`, con el objetivo de integrarlo en la libreria Braindecode (PR `braindecode/braindecode#2143`, clase `braindecode.models.NeuroLM`).

A diferencia de un modelo de lenguaje clasico, este checkpoint contiene el backbone preentrenado que discretiza las series temporales de EEG en tokens (fichero `VQ.pt`, 1.816,44 MB) para que NeuroLM pueda procesarlas como si fueran una secuencia textual y aplicar mecanismos de atencion sobre ellas. La model card no documenta parametros, longitud de contexto ni datos de entrenamiento; la informacion disponible se limita a metadatos de conversion, verificacion de tensores y un ejemplo de carga en Python.

Su relevancia actual es practica: facilita el uso reproducible del tokenizer VQ dentro del ecosistema Braindecode y de la herramienta `neuraltrain`, con un SHA256 publicado y una comprobacion de conversores que empareja 90 de 92 claves del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de tokenizador VQ (vector quantized) para senales EEG; no disponible el detalle interno en la informacion proporcionada |
| Parametros totales | No disponible (checkpoint `VQ.pt` de 1.816,44 MB; el numero de parametros no se indica) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo original se presenta como puente entre EEG y lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint PyTorch `VQ.pt` (1816,44 MB); SHA256 `e792c39a6a9e6d1bf4604cf63090730424f1d37f942597883d0c0a1375a2663a` |

## Arquitectura y entrenamiento
La informacion disponible indica que se trata de un tokenizador VQ preentrenado (`vq-tokenizer`, `pretrained`) que forma parte del modelo NeuroLM, descrito en la publicacion de ICLR 2025 como "A Universal Multi-task Foundation Model for Bridging the Gap between Language and EEG Signals". La idea es convertir las senales EEG en tokens discretos mediante cuantizacion vectorial, de modo que el modelo pueda aplicar sobre ellas mecanismos propios de los modelos de lenguaje; la model card no detalla el numero de capas, dimensiones, tamano del codebook ni el esquema exacto de cuantizacion.

No se proporcionan datos sobre el corpus de preentrenamiento (numero de tokens, sujetos, datasets EEG, ventanas temporales), ni sobre el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales. Lo unico verificable en el artefacto es la correspondencia de pesos: el conversor `neurolm` de `neuraltrain` empareja 90 de 92 claves del modelo sobre 172 claves del checkpoint, deja como faltantes `final_layer.weight` y `final_layer.bias` (cabeza de tarea no preentrenada) y no reporta claves inesperadas.

## Capacidades
- Extraccion de representaciones discretas de senales EEG mediante tokenizacion vectorial-cuantizada (VQ-tokenizer preentrenado).
- Punto de partida para las tareas de `braindecode.models.NeuroLM`, cuya firma de ejemplo en la model card es `NeuroLM(n_chans=22, n_outputs=4, n_times=1000, sfreq=250)`, es decir, 22 canales, 1.000 muestras temporales y 250 Hz con 4 salidas.
- Carga directa a traves de `neuraltrain.models.pretrained_converters.load_pretrained_with_converter`.
- Capacidades de lenguaje natural, tool calling, agentes, vision, audio o modo de razonamiento: no documentadas en la informacion proporcionada. La model card no describe las tareas de la cabeza `final_layer`, que queda sin inicializar.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Clasificacion de EEG con Braindecode: inicializar `NeuroLM` con el tokenizer VQ preentrenado y ajustar `final_layer` para tareas de 4 clases sobre ventanas de 1.000 muestras a 250 Hz con 22 canales, sin partir de pesos aleatorios en el backbone.
- Integracion en pipelines de investigacion BCI: usarlo como capa de preprocesado aprendida que convierte senales continuas en tokens comparables entre sujetos y sesiones antes de alimentar clasificadores descendentes.
- Reproducibilidad de experimentos: cargar exactamente el checkpoint de `Weibang/NeuroLM` a traves del espejo en Braindecode, verificando la integridad con el SHA256 publicado (1.816,44 MB), para replicar trabajos que citen NeuroLM.
- Desarrollo de la clase `braindecode.models.NeuroLM`: usar el espejo como dependencia de pruebas en el PR `braindecode/braindecode#2143` para validar que la conversion de pesos empareja las 90 claves esperadas.
- Inicializacion para transferencia en dominios EEG cercanos: dado que la cabeza `final_layer` no esta preentrenada, el checkpoint sirve para adaptar el backbone a un numero distinto de salidas (`n_outputs`) segun la tarea del usuario.
- Estandarizacion de un ecosistema de modelos fundacionales EEG: servir de referencia CC-BY-4.0 con atribucion al autor original para publicar checkpoints derivados de NeuroLM en entornos academicos o industriales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El checkpoint ocupa 1.816,44 MB en disco (fichero `VQ.pt`), por lo que la huella en memoria es de al menos ese orden; la VRAM exacta en inferencia no esta documentada.
- GPU recomendadas: no disponibles en la informacion proporcionada. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabeza en GPU de consumo: no se especifica; el ejemplo de carga declara entrada `n_chans=22`, `n_times=1000`, `sfreq=250`, pero no hay datos de consumo de memoria.
- Opciones de despliegue: la unica via documentada es Python con `braindecode` y `neuraltrain` (`load_pretrained_with_converter`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han documentado modelos comparables en la informacion proporcionada. Como referencia del propio ecosistema, existe el repositorio original `Weibang/NeuroLM`, que es la fuente del espejo y publica el mismo checkpoint `checkpoints/VQ.pt` bajo CC-BY-4.0.

| Modelo | Repositorio | Licencia | Formato | Parametros | Contexto | Notas |
|---|---|---|---|---|---|---|
| neurolm-vq-pretrained (este) | `braindecode/neurolm-vq-pretrained` | CC-BY-4.0 | `VQ.pt` | No disponible | No disponible | Espejo para integracion en Braindecode; verificacion de 90/92 claves |
| NeuroLM (original) | `Weibang/NeuroLM` | CC-BY-4.0 | `checkpoints/VQ.pt` | No disponible | No disponible | Fuente upstream del checkpoint |
| Otros foundation models EEG | No disponible | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias
- La cabeza de tarea (`final_layer.weight` y `final_layer.bias`) no esta incluida en el checkpoint: cualquier uso debe inicializarla y entrenarla.
- El modelo es especifico de EEG (series temporales) y no de lenguaje: las funcionalidades de generacion de texto, tool calling o agentes no estan documentadas.
- No hay informacion sobre sesgos, composicion demografica de los datos ni validacion fuera de dominio; en aplicaciones clinicas reales conviene exigir validacion adicional.
- Riesgo de alucinacion: no aplica en el sentido estricto de un modelo generativo de texto; no se describe un decodificador en la informacion disponible.
- La licencia CC-BY-4.0 permite uso comercial siempre que se atribuya al autor original del modelo; hay que citar el articulo de ICLR 2025 (Jiang, Wang, Lu y Li) y el repositorio `Weibang/NeuroLM`.
- La model card solo certifica que 90 de 92 claves del modelo se cargan correctamente; no hay resultados de precision ni rendimiento publicados para el checkpoint en tareas concretas.
- La libreria requerida es `braindecode` junto con `neuraltrain`, no `transformers`: los despliegues estandar basados en vLLM, llama.cpp o Ollama no estan soportados.

## Enlaces
- Hugging Face: https://huggingface.co/braindecode/neurolm-vq-pretrained
- Repositorio upstream: https://huggingface.co/Weibang/NeuroLM
- Checkpoint original: https://huggingface.co/Weibang/NeuroLM/blob/main/checkpoints/VQ.pt
- Publicacion ICLR 2025: https://openreview.net/forum?id=Io9yFt7XH7
- PR de integracion: `braindecode/braindecode#2143` (referenciado en la model card, sin URL directa)
