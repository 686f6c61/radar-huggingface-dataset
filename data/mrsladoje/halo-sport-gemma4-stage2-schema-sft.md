# mrsladoje/halo-sport-gemma4-stage2-schema-sft

## Resumen
Halo-Sport Gemma 4 stage 2 es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base google/gemma-4-26B-A4B-it, un transformer MoE de Google. Lo desarrolla el usuario mrsladoje como parte de su participacion en la White Circle Halo Competition (track `ft-gemma`), una competicion centrada en la toma de decisiones en el dominio del futbol. Se trata de un artefacto intermedio de un pipeline de tres etapas: no es el modelo final presentado, sino el resultado de la segunda fase de ajuste.

El objetivo concreto del adaptador es ensenar al modelo un formato de decision estructurado y hacerlo robusto frente a variaciones en los datos de entrada: nuevos nombres de columna, cambios de escala en los valores (de x0.2 a x50) y columnas desordenadas. Ademas, incluye un rejuego del 60% de las filas de la etapa 1 para evitar el olvido catastrofico. El resultado es un adaptador que se fusiona con el modelo base y sirve como punto de partida para la etapa 3 y para el checkpoint final presentado a la competicion.

Su relevancia es acotada: es un modelo de investigacion muy especializado, con cero descargas y cero likes en el momento de la consulta, y su uso esta restringido a investigacion. No obstante, resulta interesante como ejemplo de pipeline de ajuste por etapas (format-SFT, schema-SFT y una tercera fase con GRPO) sobre un modelo MoE de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base google/gemma-4-26B-A4B-it); adaptador LoRA sobre las capas de texto |
| Parametros totales | 26B en el modelo base (no disponible el desglose del adaptador) |
| Parametros activos | A4B en el modelo base (aproximadamente 4B activos, segun la nomenclatura del ID) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base soporta las cuantizaciones habituales de Gemma, no confirmadas aqui) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el checkpoint final se publica en bf16 fusionado |

## Arquitectura y entrenamiento
El adaptador se aplica sobre un modelo base de arquitectura transformer con mezcla de expertos (MoE), identificado como gemma-4-26B-A4B-it, lo que sugiere 26B parametros totales y alrededor de 4B activos por token. El LoRA se configura con r32, alpha 64 y se aplica a las proyecciones de atencion `q/k/v/o_proj` y a las proyecciones densas del MLP `gate/up/down_proj` de las capas de texto. El adaptador de la etapa 2 parte del modelo base fusionado con el adaptador de la etapa 1 (`halo-sport-gemma4-stage1-format-sft`, revision `b3f0f31f`).

El entrenamiento usa el fichero `sft.jsonl` (configuracion por defecto del dataset de entrenamiento) con 4.465 filas, durante 2 epocas y con semilla 42, segun la configuracion `halo_sport/jobs/sft_schema_gemma4.yaml` y el lanzador `halo_sport/jobs/hf/step1c_v5g.sh`. La innovacion principal de esta etapa es el diseno del dataset: pares de filas que difieren en una sola causa, variaciones de escala en los valores y columnas barajadas, con el fin de forzar al modelo a generalizar el formato de decision en lugar de memorizar nombres de columna. Los estados de entrenamiento provienen de IDSSE (DFL, Bassek et al. 2025, CC BY 4.0) y de SkillCorner Open Data (MIT), a partir de fotogramas de tracking.

## Capacidades
- Generacion de decisiones estructuradas en el dominio del futbol, siguiendo un esquema (schema) fijo aprendido en la etapa 1 y reforzado en la etapa 2.
- Robustez a cambios de nombres de columna, escalas de valor (x0.2 a x50) y orden de columnas en la entrada.
- Razonamiento sobre pares de filas que difieren en una unica causa, orientado a la toma de decisiones.
- Capacidades heredadas del modelo base Gemma 4 (generacion de texto, codigo, matematicas, tool calling y multilingueismo), aunque el adaptador no las entrena de forma especifica y no se documentan en la model card.
- No se documenta soporte explicito de agentes, vision, audio ni modo de razonamiento extendido para este adaptador.

## Casos de uso
- Investigacion en toma de decisiones deportivas: el adaptador permite estudiar como un LLM ajustado por etapas generaliza un esquema de decision ante variaciones de formato en datos de tracking de futbol.
- Analisis de robustez de esquemas: sirve para evaluar la sensibilidad de un modelo a cambios de nombres de columna y escalas de valor, un problema habitual en pipelines de datos deportivos.
- Generacion de decisiones asistidas en contextos de scouting o analisis tactico, siempre como herramienta de investigacion y nunca para apuestas o decisiones criticas de seguridad.
- Reutilizacion como etapa intermedia: el adaptador es el punto de partida documentado para la etapa 3 y para el checkpoint final, por lo que es util para reproducir el pipeline completo.
- Estudio de olvido catastrofico: el rejuego del 60% de las filas de la etapa 1 permite analizar tecnicas de replay en ajuste por etapas.
- Base para experimentos de ajuste con LoRA sobre modelos MoE de gran tamano, dado que el adaptador es ligero (repo de 0,4 GB) y se fusiona con el base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador en si ocupa 0,4 GB, pero requiere cargar el modelo base de 26B parametros para la inferencia.
- VRAM estimada: no disponible de forma oficial; para un modelo de 26B en bf16 se necesitan del orden de 52 GB solo para los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria esperar A100/H100 de 80 GB o configuraciones multi-GPU.
- En GPU de consumo: no es viable en bf16 en tarjetas de 24 GB; requeriria cuantizacion agresiva del modelo base, no documentada para este adaptador.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT, se fusionaria con el base y se serviria con las herramientas habituales (vLLM, TGI, llama.cpp), sin confirmacion en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias
- Es un artefacto intermedio de un pipeline de tres etapas; el modelo presentado a la competicion es el checkpoint fusionado `halo-sport-gemma4-ev-grpo`, no este adaptador.
- Uso restringido a investigacion segun la model card; no debe emplearse para apuestas ni para decisiones criticas de seguridad.
- Dominio muy acotado (decisiones en futbol); el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion inherente al modelo base, no evaluado en la model card.
- Sesgos conocidos: no documentados; los datos de tracking provienen de IDSSE y SkillCorner, con posibles sesgos de cobertura de ligas y competiciones.
- Idiomas soportados no especificados; el adaptador se entrena sobre datos estructurados, no sobre texto multilingue.
- Licencia apache-2.0 para el adaptador, pero el uso comercial del modelo base Gemma puede estar sujeto a los terminos de Google, no detallados aqui.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion externa.

## Enlaces
- Adaptador en Hugging Face: https://huggingface.co/mrsladoje/halo-sport-gemma4-stage2-schema-sft
- Modelo final presentado (merged bf16): https://huggingface.co/mrsladoje/halo-sport-gemma4-ev-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/mrsladoje/halo-sport-training-data
- Dataset de evaluacion: https://huggingface.co/datasets/mrsladoje/halo-sport-eval
- Codigo y configuraciones: https://github.com/mrsladoje/halo/tree/work (directorio `halo_sport/`)
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
