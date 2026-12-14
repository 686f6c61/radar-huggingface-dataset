# Jundot/Hy4-flash-oQ4h-mtp

## Resumen

Hy4-flash-oQ4h-mtp es una cuantizacion mixta en formato oQh del modelo tencent/Hy4-flash, publicada por el usuario Jundot y pensada para su ejecucion en oMLX, el motor MLX del mismo autor. El modelo base es el miembro "flash" de la familia Hy4 de Tencent, descrito en la model card como el mas rentable de la familia, con 220.000 millones de parametros totales de los que solo 12.000 millones se activan por token. Combina atencion dispersa y de ventana deslizante con conexiones hiperbolicas de identidad, e incluye tablas Engram, un codificador de vision y un drafter DFly2 integrado.

La relevancia de esta ficha esta en que no se trata de un modelo nuevo, sino de un checkpoint cuantizado a aproximadamente 4,8 bits por peso que reduce el almacenamiento a unos 123 GiB, lo que permite ejecutar un modelo de 220B en hardware Apple Silicon con memoria unificada muy grande. La cuantizacion parte de la version FP8 oficial y aplica una rotacion Hadamard a los pesos de los expertos antes de cuantizarlos, lo que permite dedicar mas bits a las proyecciones mas sensibles.

Es importante subrayar que este checkpoint no es autonomo: requiere una version de oMLX con soporte para Hy4 (posterior a la 0.8.0) y solo funciona en el ecosistema MLX. Para cualquier otro motor de inferencia, la alternativa es el checkpoint oQe del mismo autor o los pesos originales de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y de ventana deslizante, identity Hyper-Connections y tablas Engram |
| Parametros totales | 220.251B (155.483B backbone de lenguaje + 63.456B Engram + 0.467B vision + 0.846B drafter) |
| Parametros activos | 12B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh mixta: 4-bit grupo 128, 5-bit grupo 128, Engram 4-bit grupo 32, 8-bit affine grupo 64, BF16, FP32; media efectiva de 4.810 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License (tencent-hy-license) |
| Formato de pesos | safetensors en formato MLX (libreria mlx), checkpoint oQh v1 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con 41 capas MoE, segun se deduce de la distribucion de bits descrita en la model card. Combina atencion dispersa con atencion de ventana deslizante, incorpora identity Hyper-Connections y anade tablas Engram, un mecanismo de memoria o conocimiento parametrizado que representa el 28,8 % de los pesos logicos. El checkpoint incluye ademas el codificador de vision, lo que habilita la entrada de imagen y texto, y un drafter DFly2 de 0,846B que oMLX ejecuta como decodificacion especulativa Lightning MTP.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantizacion parte de la release FP8 oficial y aplica una transformacion Hadamard a los pesos de los expertos enrutados antes de cuantizarlos; al necesitar menos escalas, el presupuesto se reinvierte en codigos de 5 bits para las proyecciones down de los expertos enrutados en 30 de las 41 capas MoE. El resto de componentes (atencion, indexer, experto compartido, proyecciones latentes, MLP densa de la primera capa, proyecciones Engram, embedding, cabeza de salida y drafter) se mantiene en 8 bits affine; los routers y el codificador de vision quedan en BF16 y las mezclas de hyper-connection en FP32.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones heredados del modelo base Hy4-flash.
- Decodificacion especulativa integrada mediante el drafter DFly2 (Lightning MTP en oMLX), orientada a reducir latencia.
- MoE con 12B parametros activos, lo que abarata el coste por token frente a un denso de 220B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: con unos 123 GiB de pesos en 4,8 bits, el checkpoint esta pensado para equipos con memoria unificada muy grande (Mac Studio con 192 GB o superior), donde oMLX puede cargarlo y servirlo sin GPU dedicada.
- Asistentes multimodales de escritorio: al incluir codificador de vision, permite construir aplicaciones que reciben capturas de pantalla o imagenes y responden en texto, todo en local y sin enviar datos a la nube.
- Prototipado e investigacion en MLX: sirve para evaluar el comportamiento de un MoE de 220B con 12B activos en el ecosistema MLX antes de comprometerse con infraestructura CUDA.
- Generacion de texto a gran escala con coste por token bajo: los 12B parametros activos reducen el coste computacional por token frente a modelos densos del mismo tamano total, adecuado para pipelines de generacion por lotes.
- Pruebas de decodificacion especulativa: el drafter DFly2 integrado permite medir la ganancia de latencia de Lightning MTP en oMLX frente a decodificacion autoregresiva estandar.
- Evaluacion de cuantizacion mixta: util para investigadores que quieran comparar la calidad de oQh (con rotacion Hadamard) frente a oQe en las mismas tareas, ya que el autor publica ambas variantes.
- Desarrollo de aplicaciones de vision-lenguaje en local: clasificacion o descripcion de imagenes en entornos con requisitos de privacidad, siempre que el hardware cumpla los requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 132,4 GB; el checkpoint pesa 123,342 GiB en pesos.
- Memoria para inferencia: se necesita al menos el tamano del checkpoint mas overhead de KV cache y activaciones; en la practica, equipos con 128 GB de memoria unificada quedan muy justos y se recomienda 192 GB o mas.
- GPU dedicadas: no aplica; el checkpoint es MLX y esta pensado para Apple Silicon. No se documenta soporte en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en ninguna GPU de consumo actual (24 GB o menos); el modelo completo excede cualquier VRAM consumer.
- Despliegue: exclusivamente oMLX con soporte Hy4 (posterior a 0.8.0, requiere el PR jundot/omlx#5463). No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles; dependen del chip Apple, del ancho de banda de memoria y de la eficacia del drafter DFly2.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|---|
| Hy4-flash-oQ4h-mtp (esta ficha) | 220B | 12B | no disponible | MLX oQh 4,8 bits | Tencent Hy License | oMLX |
| tencent/Hy4-flash (original) | 220B | 12B | no disponible | safetensors (FP8/BF16) | Tencent Hy License | multi-motor |
| tencent/Hy4-flash-FP8 | 220B | 12B | no disponible | safetensors FP8 | Tencent Hy License | multi-motor |
| Variante oQe del mismo autor | 220B | 12B | no disponible | MLX estandar | Tencent Hy License | cualquier motor MLX |

La diferencia clave frente al original y al FP8 es el tamano en disco (123 GiB frente a pesos FP8 de mayor huella) y el motor: oQh solo corre en oMLX, mientras que oQe es portable a cualquier motor MLX. No se dispone de datos de rendimiento comparativo entre variantes.

## Limitaciones y advertencias

- Dependencia dura de oMLX: el checkpoint oQh v1 no carga en oMLX 0.8.0 ni anteriores, y no es compatible con motores MLX genericos ni con vLLM, llama.cpp u Ollama.
- Formato legacy: el autor advierte de que es oQh v1 y que se actualizara a oQh v2 (trellis); conviene prever migracion.
- Requisito de memoria muy alto: 123 GiB de pesos mas overhead hacen inviable su uso en la mayoria de equipos; solo Mac con memoria unificada de 192 GB o superior son realistas.
- Licencia Tencent Hy License: no es una licencia open source estandar; hay que revisar el archivo LICENSE para condiciones de uso comercial, redistribucion y restricciones de despliegue.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad en la informacion disponible.
- Sesgos: no se documenta analisis de sesgos del modelo base ni del proceso de cuantizacion.
- Idiomas: no se especifica cobertura; no se debe asumir buen rendimiento en castellano sin evaluacion previa.
- Perdida de calidad por cuantizacion: aunque el autor reporta 4,810 bits/peso efectivos, no se publican comparativas de calidad frente al FP8 original.
- Contexto: la longitud de ventana no esta documentada en la informacion proporcionada; no asumir valores concretos.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Hy4-flash-oQ4h-mtp
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Release FP8 de referencia: https://huggingface.co/tencent/Hy4-flash-FP8
- Repositorio oMLX (oQ): https://github.com/jundot/omlx
- PR de soporte Hy4 en oMLX: https://github.com/jundot/omlx/pull/5463
- PR del formato oQh: https://github.com/jundot/omlx/pull/5317
