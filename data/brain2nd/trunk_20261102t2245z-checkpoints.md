# Brain2nd/trunk_20261102T2245Z-checkpoints

## Resumen

`Brain2nd/trunk_20261102T2245Z-checkpoints` es un repositorio de checkpoints intermedios de un proceso de preentrenamiento a escala de 2B de parametros, publicado por el usuario Brain2nd. No se trata de un modelo final listo para inferencia, sino de un archivo de estados de entrenamiento: cada directorio contiene los pesos en fp32 (`model.safetensors`), el estado completo del optimizador AdamW (`optimizer.safetensors`, con `exp_avg`, `exp_avg_sq`, `step` y EMA) y un `trainer.json` con metadatos del paso de entrenamiento (update, tokens consumidos, posicion en los datos y configuracion).

El repositorio documenta varias lineas de entrenamiento (tf_ctrl, trunk, trunk_v3, trunk_20261209T0708Z) con arquitecturas de tipo transformer de 24 capas y dimensiones ocultas de 2048 o 2560, entrenadas sobre un chip GB300. Los checkpoints cubren desde 0 hasta 76.000 millones de tokens procesados, con el tokenizador MiniCPM5 como base. Su relevancia es de caracter tecnico y de investigacion: permite auditar la evolucion del entrenamiento, reanudar lineas desde cualquier punto y estudiar el comportamiento de modelos a lo largo de su preentrenamiento, aunque no ofrece un modelo desplegable con capacidades de chat o instrucciones.

El tamano del repositorio (372,7 GB) refleja que almacena pesos y estados de optimizador en precision completa para multiples checkpoints, no un artefacto optimizado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 24 capas, dimension oculta 2048 (lineas trunk) o 2560 (linea tf_ctrl) |
| Parametros totales | Aproximadamente 2B (segun titulo de la model card: "2B pre-training lines") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (fp32) para pesos y estado del optimizador; JSON para metadatos |

## Arquitectura y entrenamiento

La model card describe lineas de preentrenamiento con arquitecturas transformer de 24 capas y dimension oculta de 2048 (lineas `trunk`, `trunk_v3`, `trunk_20261209T0708Z`) o 2560 (linea `tf_ctrl`), con aproximadamente 2B de parametros. El entrenamiento se realizo sobre una GPU GB300 y se documenta el progreso en tokens: la linea `tf_ctrl` llega a 10.000 millones de tokens, `trunk_v3` a 60.000 millones, `trunk_20261209T0708Z` a 76.000 millones y la linea `trunk_20261102T2245Z` (fork) a 60.000 millones.

Cada checkpoint incluye el estado completo del optimizador AdamW (momentos `exp_avg` y `exp_avg_sq`, `step` y media movil exponencial de pesos, `ema`) en fp32, lo que permite reanudar el entrenamiento de forma exacta. El repositorio tambien almacena los datos de entrenamiento asociados: manifiestos de ciclos, `state.json`, `progress.json`, listados de fuentes y streams de validacion (`val.tar`), asi como el tokenizador `tokenizer_minicpm5`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion; se trata exclusivamente de preentrenamiento. Tampoco se detalla la composicion del dataset ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto base tras preentrenamiento (no se documenta ajuste por instrucciones ni chat).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- No se documentan capacidades especiales (vision, audio, modo thinking, etc.).
- El proposito principal es servir como checkpoint reanudable de investigacion, no como modelo de inferencia final.

## Casos de uso

- Reanudacion de entrenamiento: los checkpoints incluyen el estado completo del optimizador AdamW y el `trainer.json` con la posicion en los datos, lo que permite retomar la linea exactamente desde el paso guardado en un cluster con GB300 u otra GPU compatible.
- Estudio de dinamica de entrenamiento: comparar checkpoints a 0, 20B, 40B, 60B y 76B tokens permite analizar como evolucionan las representaciones y la perdida a lo largo del preentrenamiento.
- Auditoria de reproducibilidad: los archivos `SERIES.json` con sha256 y tamanos de cada fichero, junto con los manifiestos de datos, permiten verificar que el entrenamiento se realizo sobre los datos declarados.
- Investigacion de tecnicas de optimizacion: al conservar `exp_avg`, `exp_avg_sq` y EMA en fp32, se pueden estudiar efectos de la EMA de pesos o experimentar con reanudaciones parciales del estado del optimizador.
- Analisis de tokenizacion: el tokenizador MiniCPM5 incluido permite reproducir la tokenizacion exacta usada durante el preentrenamiento y evaluar su impacto en el modelo.
- Base para ajuste posterior: los pesos preentrenados de las lineas `trunk` (2B, 24 capas) pueden servir como punto de partida para fine-tuning supervisado o continuacion de preentrenamiento en dominios especificos.
- Validacion de pipelines de datos: los streams `val.tar` permiten reproducir las evaluaciones de validacion realizadas durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos estan en fp32; un modelo de 2B en fp32 ocupa aproximadamente 8 GB solo en pesos, mas overhead de activaciones. No se proporcionan estimaciones oficiales.
- GPU recomendadas: no disponible. El entrenamiento se realizo en GB300, pero no se documentan requisitos de inferencia.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 16 GB o mas en fp32, o menos si se convierte a fp16/bf16 (no se proporcionan pesos convertidos).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser checkpoints de preentrenamiento sin configuracion de chat, el despliegue requeriria trabajo adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no se presenta como un modelo final comparable a alternativas de la misma categoria, sino como un archivo de checkpoints de preentrenamiento de un modelo de 2B sin licencia ni idiomas declarados, lo que impide una comparacion significativa con modelos publicados como Llama, Qwen o Gemma.

## Limitaciones y advertencias

- No es un modelo listo para uso en produccion: son checkpoints de preentrenamiento sin ajuste por instrucciones, sin configuracion de chat y sin evaluacion publicada.
- Licencia no disponible: no se especifican terminos de uso comercial ni restricciones, lo que impide asumir permisos de redistribucion o uso comercial.
- Idiomas no declarados: no se puede asumir cobertura multilingue ni calidad en castellano.
- Riesgo de alucinacion: al ser un modelo base sin alineacion, la generacion de texto puede ser incoherente o inventar contenido; no se han documentado evaluaciones de seguridad.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas.
- Gran tamano del repositorio (372,7 GB): la descarga completa es costosa; conviene seleccionar checkpoints concretos.
- Pesos en fp32: el almacenamiento y la inferencia son mas costosos que en bf16/fp16; no se ofrecen versiones cuantizadas.
- Algunos checkpoints fueron retirados del arbol (por ejemplo `trunk_20261209T0708Z/u00113234`), aunque permanecen en el historial del repositorio; hay que referenciar el commit adecuado para recuperarlos.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/Brain2nd/trunk_20261102T2245Z-checkpoints
- Repositorio de backup reanudable: https://huggingface.co/Brain2nd/trunk_20261102T2245Z-backup
- Tokenizador MiniCPM5 (referenciado en la model card): https://huggingface.co/openbmb/MiniCPM5 (enlace inferido del nombre del tokenizador; no confirmado en la informacion proporcionada)
