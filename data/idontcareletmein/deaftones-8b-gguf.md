# IDONTCARELETMEIN/deaftones-8B-GGUF

## Resumen

deaftones-8B-GGUF es la version cuantizada en formato GGUF de deaftones-8B, un modelo de lenguaje especializado en diseno de sonido y sintesis musical desarrollado por el usuario IDONTCARELETMEIN. El modelo resuelve una tarea muy concreta: dado un sintetizador nombrado (Serum 2, Vital o Diva) y una descripcion textual de un sonido, genera el preset correspondiente en formato de texto `.idc`, acompanado de su razonamiento previo. Esta pensado para productores musicales y disenadores de sonido que quieren traducir descripciones en lenguaje natural a parches de sintetizador reproducibles.

Tecnicamente es un derivado de Qwen3-8B (8.190.735.360 parametros), reentrenado con capacidad de escucha de audio durante la fase de entrenamiento, aunque esta version GGUF es estrictamente de texto. El repositorio incluye dos cuantizaciones, Q8_0 y Q4_K_M, con metricas de perplejidad y divergencia KL medidas contra el modelo bf16 de referencia sobre presets reservados, lo que permite evaluar con rigor la perdida de calidad de cada cuantizacion.

La relevancia actual radica en su caracter de modelo de dominio: demuestra que un modelo de 8B puede especializarse en una tarea tecnica estrecha (sintesis de presets) manteniendo coherencia estructural en una salida de entre 1.000 y 4.000 tokens, y que el ecosistema llama.cpp permite desplegarlo en tarjetas graficas de consumo con una degradacion medible y pequena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B), con encoder de audio, adaptador y modulos DeepStack en el modelo completo; la version GGUF conserva solo el modelo de lenguaje y su capa de salida |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (recomendado por el autor para la generacion de presets) |
| Tipos de cuantizacion | Q8_0 (8.7 GB) y Q4_K_M (5.0 GB); Q4_K_M generada con importance matrix (`imatrix.dat` incluida) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only con atencion causal estandar, y anade en su version completa un encoder de audio, un adaptador y modulos DeepStack mergers que permiten al modelo "escuchar" una grabacion del preset sonando. Esta version GGUF elimina esos componentes y conserva unicamente el modelo de lenguaje y su capa de salida, de modo que una peticion puramente textual ejecuta exactamente el mismo computo que el modelo completo ante una entrada de texto. El modelo se entrena para producir primero un razonamiento (etiquetas think) y despues el preset en formato `.idc`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor si documenta el proceso de cuantizacion: la Q4_K_M se genero con una importance matrix calculada sobre 118 presets reservados que el modelo nunca vio durante el entrenamiento, y las metricas de calidad se midieron sobre otros 64 presets reservados (120.000 tokens) comparando contra el GGUF bf16.

## Capacidades

- Generacion de presets de sintetizador en formato `.idc` para Serum 2, Vital y Diva a partir de una descripcion textual del sonido.
- Razonamiento explicito previo a la salida mediante etiquetas think, lo que permite auditar la logica de diseno del parche.
- Comprension de vocabulario tecnico de sintesis: ataque, decaimiento, detune, filtros, arpegios, anchura estereo, entre otros.
- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible mas alla del razonamiento interno del modo think.
- Capacidades multilingues: limitadas al ingles.
- Capacidad de escucha de audio: solo en el modelo base completo (deaftones-8B o su version bnb-nf4), no en esta version GGUF.

## Casos de uso

- Diseno de presets asistido por texto: un productor describe el sonido que busca ("pluck de sierra detuneada, brillante y ancha, para arpegios rapidos") y el modelo devuelve el parche `.idc` listo para cargar en Vital, Serum 2 o Diva, con el razonamiento intermedio visible para ajustar la peticion.
- Prototipado rapido de bancos de sonido: generar decenas de variantes de un mismo tipo de parche cambiando la descripcion, para luego seleccionar y refinar manualmente en el sintetizador.
- Educacion y aprendizaje de sintesis: el modo think expone la cadena de decisiones (que osciladores, que filtro, que envolventes) y sirve como material didactico sobre como se construye un sonido concreto.
- Documentacion y catalogacion de presets: convertir descripciones textuales en parches reproducibles y viceversa, facilitando mantener coherencia entre la documentacion de un banco y sus archivos `.idc`.
- Automatizacion en pipelines de produccion musical: integrado via llama.cpp o llama-server, puede alimentar un script que genere variaciones de presets a partir de una lista de descripciones, reduciendo el trabajo manual repetitivo.
- Asistencia en directo o en sesion: con la cuantizacion Q4_K_M en una GPU de 6-8 GB, el modelo puede ejecutarse en local dentro del estudio sin depender de servicios en la nube, manteniendo la privacidad de los presets y del flujo de trabajo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion medidas sobre 64 presets reservados (120.000 tokens) contra el GGUF bf16:

| Version | Tamano | Perplejidad | KL media vs bf16 | Mismo token top que bf16 |
|---|---:|---:|---:|---:|
| bf16 (no subido) | 16,4 GB | 2,358 | — | — |
| Q8_0 | 8,7 GB | 2,361 | 0,0014 | 98,6% |
| Q4_K_M | 5,0 GB | 2,385 | 0,0135 | 95,1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB para Q8_0 y 5,5-6,5 GB para Q4_K_M, considerando pesos mas cache KV para un contexto de 8.192 tokens.
- GPU recomendadas: RTX 4090, RTX 4080, A100 o H100 para Q8_0 con holgura; RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070 para Q4_K_M.
- Cabe en GPU de consumo: si, Q4_K_M en tarjetas de 6-8 GB segun el autor; Q8_0 en tarjetas de 10-12 GB o superiores.
- Opciones de despliegue: llama.cpp y llama-server (comando de ejemplo en la model card con `-ngl 99 -c 8192`), asi como cualquier frontend compatible con GGUF (Ollama, LM Studio, entre otros).
- Parametros de muestreo probados: temperatura 0,7, top-k 45, top-p 1, min-p 0 y repeat-penalty 1; el autor advierte desactivar los samplers por defecto de llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deaftones-8B-GGUF | 8,19B | 8.192 (recomendado) | Presets de sintetizador | apache-2.0 | GGUF en Hugging Face |
| Qwen3-8B (base) | 8,19B | no disponible en la informacion | Proposito general | no disponible en la informacion | safetensors y GGUF |
| deaftones-8B (completo) | 8,19B | no disponible en la informacion | Presets con entrada de audio | apache-2.0 | transformers en Hugging Face |

No se dispone de informacion sobre otros modelos especializados en generacion de presets de sintetizador para establecer una comparativa de rendimiento en la tarea.

## Limitaciones y advertencias

- Solo ingles: las peticiones en castellano u otros idiomas pueden degradar la calidad del preset generado.
- Solo texto en esta version: no procesa audio; para usar una grabacion del preset hay que recurrir al modelo completo o a la variante bnb-nf4.
- Ambito muy restringido: solo genera presets para Serum 2, Vital y Diva en formato `.idc`; no es un asistente general ni un generador de codigo o texto libre.
- Riesgo de alucinacion en parametros: puede inventar nombres de parametros o valores fuera de rango del sintetizador; conviene validar el `.idc` antes de cargarlo en produccion.
- Salidas largas: las respuestas ocupan entre 1.000 y 4.000 tokens, por lo que hay que reservar contexto suficiente (8.192 recomendado) y prever coste de generacion.
- Dependencia de la configuracion de muestreo: los valores por defecto de llama.cpp alteran la salida; es necesario fijar temperatura 0,7, top-k 45 y desactivar top-p, min-p y repeat-penalty.
- Perdida de calidad en Q4_K_M: la KL media de 0,0135 y el 95,1% de coincidencia en el token top implican que algunos presets pueden diferir del modelo bf16.
- Marcas registradas: Serum es marca de Xfer Records, Vital de Vital Audio y Diva de u-he; el modelo no esta afiliado ni respaldado por ninguna de ellas.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones de las marcas de sintetizadores cuyos formatos de preset se generan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B-GGUF
- Modelo base completo: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B
- Variante bnb-nf4: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B-bnb-nf4
