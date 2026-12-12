# glyth/GoldFish-1.5K

## Resumen

GoldFish 1.5K es un modelo de lenguaje a nivel de caracter con exactamente 1.500 parametros, publicado por el autor glyth bajo la etiqueta de SnoPlay AI Research. Se trata de una parodia deliberada: un modelo real, entrenable y ejecutable, pero disenado para ser minimo hasta el absurdo. Su proposito no es competir en capacidad, sino servir como pieza educativa y como broma tecnica: un modelo completo que cabe en un unico archivo HTML y que se puede leer de principio a fin.

Arquitectura y tamano lo sitúan en una categoria propia: es un GRU de una sola capa con tamano oculto de 10 y un vocabulario de 81 caracteres, sin mecanismo de atencion ni contexto largo real. El "contexto" de 1.500 tokens es una ventana deslizante de entrada, no una promesa de memoria: el propio autor advierte que el modelo olvida los turnos anteriores por defecto. Su lema, "intelligence without continuity", resume la intencion.

Es relevante ahora como contrapunto y como herramienta didactica: permite inspeccionar un modelo de lenguaje completo (pesos, vocabulario, runtime y entrenamiento) en un repositorio de menos de 1 MB, sin dependencias, y sirve de linea base para preguntas del tipo "cuanto puede reducirse un modelo y seguir conversando". No es un modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU a nivel de caracter, 1 capa |
| Parametros totales | 1.500 (incluye estado oculto inicial aprendido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana deslizante de 1.500 tokens de caracter; sin memoria de largo alcance fiable |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | ingles (solo caracteres del vocabulario de 81 simbolos) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) + model.json (export completo) |

Datos adicionales: tamano oculto 10, vocabulario de 81 caracteres, cabeza de salida atada al embedding de tokens, datos de entrenamiento de 90 pares de dialogo de parodia originales, perdida de entrenamiento 0,6726.

## Arquitectura y entrenamiento

El modelo es un GRU (gated recurrent unit) de una sola capa con tamano oculto de 10 y una cabeza de salida atada al embedding de tokens. No emplea transformer, atencion ni mecanismo de decodificacion especulativa. La generacion es autorregresiva a nivel de caracter y se detiene en el primer salto de linea, de modo que produce una sola respuesta por turno. El estado oculto inicial es un parametro aprendido, lo que explica que el recuento total sea de 1.500 parametros exactos.

El entrenamiento se realizo sobre 90 pares de dialogo de parodia originales en formato `\nuser: <mensaje>\nfish: <respuesta>`, en minusculas. La perdida final reportada es 0,6726. No se documenta uso de RLHF, DPO ni ajuste por preferencias. La temperatura por defecto es 0,75; con decodificacion greedy el modelo colapsa a su frase favorita, "i forgot.". El runtime en Python (`goldfish.py`) usa solo la biblioteca estandar y reproduce exactamente el runtime JavaScript original (diferencia maxima de logits de aproximadamente 1e-14 en las pruebas citadas).

## Capacidades

- Generacion de texto a nivel de caracter en ingles, limitada a respuestas cortas de una linea.
- Dialogo de parodia en el formato `user:` / `fish:`, con respuestas coherentes solo en dominios muy cercanos a los 90 pares de entrenamiento.
- Ejecucion sin dependencias: el modelo puede correr en un unico archivo HTML o con la biblioteca estandar de Python.
- Integracion con Transformers mediante `trust_remote_code=True` y los archivos `modeling_goldfish.py` y `configuration_goldfish.py`.
- Exportacion completa a `model.json` (vocabulario, contexto, pesos y perdida de entrenamiento) para inspeccion y ensenanza.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue nula: los caracteres fuera del vocabulario de 81 simbolos se convierten en espacios.

## Casos de uso

- Educacion sobre modelos de lenguaje: permite leer de principio a fin un modelo completo (pesos, vocabulario, runtime y entrenamiento) en una sola sesion, algo imposible con modelos de miles de millones de parametros.
- Demostracion embebida en una pagina web: el modelo cabe en un unico archivo HTML autocontenido, sin llamadas a API, ideal para talleres, charlas o demos offline.
- Linea base de investigacion sobre minimalismo: sirve para medir "cuanto puede reducirse un modelo y seguir conversando" y como referencia inferior en experimentos de escalado.
- Pruebas de integracion con Transformers: util para validar pipelines de carga con `trust_remote_code` y modelos de codigo personalizado en entornos de CI.
- Contenido de parodia y humor tecnico: genera respuestas del tipo "i forgot." adecuadas para blogs, presentaciones o material divulgativo.
- Docencia sobre tokenizacion a nivel de caracter: el vocabulario de 81 simbolos y la conversion de caracteres desconocidos en espacios ilustran de forma tangible las decisiones de tokenizacion.
- Referencia para comparativas de eficiencia: su huella (menos de 1 MB, float32, sin GPU) permite contrastar costes de despliegue frente a modelos convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los pesos en float32 ocupan del orden de kilobytes (1.500 parametros, repositorio de 0,0 GB).
- GPU recomendadas: no requiere GPU; funciona en CPU en cualquier maquina, incluidos entornos embebidos y navegadores.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) y en cualquier CPU; tambien en un unico archivo HTML.
- Opciones de despliegue: runtime propio sin dependencias (`goldfish.py`), Transformers con `trust_remote_code=True`, y demo Gradio (`app.py`) para un Hugging Face Space. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; por el tamano del modelo, la inferencia es inmediata en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoldFish 1.5K | 1.500 | ventana deslizante de 1.500 caracteres | GRU a nivel de caracter, parodia | MIT | Hugging Face |
| Modelos de juguete tipo char-RNN (p. ej. generadores de texto de Karpathy) | del orden de decenas de miles | variable | RNN/LSTM a nivel de caracter | variable | repos publicos |
| Modelos pequenos de transformers (p. ej. destilados de menos de 100M) | millones | cientos a miles de tokens | transformer | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas; la comparativa es estructural. GoldFish 1.5K se distingue por su tamano extremo y su intencion parodica, no por rendimiento.

## Limitaciones y advertencias

- Con 1.500 parametros no puede razonar, recordar ni mantener el tema; el autor lo declara explicitamente.
- Olvida los turnos anteriores por defecto; la ventana de 1.500 tokens es una tapa de entrada deslizante, no memoria fiable.
- Solo maneja caracteres ingleses de su vocabulario de 81 simbolos; cualquier otro caracter se convierte en espacio.
- La salida es frecuentemente incoherente; no debe usarse para nada que importe.
- Riesgo de alucinacion total: el modelo no tiene base factual y su entrenamiento son 90 pares de dialogo de parodia.
- Con decodificacion greedy colapsa a "i forgot.", lo que limita la variedad de respuestas.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para produccion; cualquier uso comercial seria meramente decorativo o educativo.
- El contenido de la model card incluye emojis y afirmaciones de parodia; no deben interpretarse como especificaciones tecnicas serias.

## Enlaces

- Hugging Face: https://huggingface.co/glyth/GoldFish-1.5K
- Demo original: archivo HTML autocontenido con el modelo embebido (referenciado en la model card, sin URL publica en la informacion disponible)
- Repositorio de archivos: `model.safetensors`, `model.json`, `config.json`, `generation_config.json`, `vocab.json`, `goldfish.py`, `modeling_goldfish.py`, `configuration_goldfish.py`, `examples.json`, `app.py`
- Paper, blog o repositorio adicional: no disponible
