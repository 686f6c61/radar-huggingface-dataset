# L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt

## Resumen

Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt es un pack de inferencia en formato Basalt del modelo Qwen3.8-Flash-Next, una arquitectura de mezcla de expertos (MoE) desarrollada por el equipo Qwen que procesa texto e imagenes. Esta version concreta es una edicion "decensored" (abliterated) realizada por el usuario trohrbaugh mediante un fork personalizado de Heretic, y posteriormente convertida y cuantizada a Q8_0 por L3Digital para el motor Basalt. El modelo cuenta con 125.000 millones de parametros totales, de los cuales 6.000 millones estan activos por token, y una tabla n-gram de 51.000 millones de parametros adicional.

La relevancia de este pack radica en que permite ejecutar un modelo MoE de gran tamano con una longitud de contexto nativa de 262.144 tokens en hardware de gama profesional (GPU NVIDIA Blackwell), manteniendo los expertos en memoria RAM cuando no caben en VRAM. El pack incluye el codificador de vision y dos drafters para decodificacion especulativa: el MTP propio del modelo y el DFlash 2 de Inco AI. No obstante, el autor advierte de que las pruebas de velocidad y estabilidad no estaban finalizadas en el momento de la publicacion, y que no se han ejecutado benchmarks de tareas (GSM8K, HumanEval, GPQA Diamond, tool-eval-bench ni evaluaciones de rechazos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 48 capas con 512 expertos cada una; incluye codificador de vision y drafter MTP |
| Parametros totales | 125.000 millones (mas tabla n-gram de 51.000 millones) |
| Parametros activos | 6.000 millones |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q8_0 en expertos enrutados y casi todas las matrices grandes; resto en los mismos bytes que el original |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | Basalt (.basalt), un unico archivo de 193.675.925.288 bytes (180,4 GiB) |
| Tamano del repo | 193,7 GB |
| Modelo base | trohrbaugh/Qwen3.8-Flash-Next-heretic-2 (BF16) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de mezcla de expertos con 48 capas y 512 expertos por capa, con 125.000 millones de parametros totales y 6.000 millones activos por token. Adicionalmente incorpora una tabla n-gram de 51.000 millones de parametros. El checkpoint original es Qwen3.8-Flash-Next del equipo Qwen, que lee texto e imagenes; trohrbaugh aplico una edicion de "decensoring" mediante un fork personalizado de Heretic, y L3Digital realizo la conversion a Basalt desde los pesos BF16 originales, de modo que cada peso se redondea una sola vez.

El pack incluye dos drafters para decodificacion especulativa: el MTP (multi-token prediction) propio del modelo y el DFlash 2 de Inco AI, disenado para el Qwen3.8-Flash-Next sin editar. La fidelidad respecto al checkpoint BF16 se ha medido con una divergencia KL media de 0,0202 (intervalo de confianza del 95 %: 0,0184 a 0,0219) y una coincidencia del token mas probable en el 95,4 % de las posiciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto con modo de razonamiento activable y desactivable (thinking on/off).
- Procesamiento de imagenes y texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling.
- Capacidades de agente y razonamiento multi-paso (verificadas dentro de las 22 comprobaciones superadas en Basalt 0.10.0).
- Capacidad multilingue con soporte principal de ingles y chino.
- Decodificacion especulativa mediante MTP propio y DFlash 2 (este ultimo solo en la build propia de L3Digital).
- Contexto largo de hasta 262.144 tokens; el autor verifico la recuperacion de tres hechos ocultos en prompts de hasta 257.474 tokens.
- Capacidad de video: no probada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar prompts de hasta 262.144 tokens combinando texto e imagenes, lo que permite resumir informes tecnicos, contratos o articulos cientificos con figuras en una sola pasada sin trocear el contenido.
- Atencion al cliente automatizada multi-turno: la ventana de contexto de 262.144 tokens permite mantener historiales de conversacion muy largos, con acceso a base de conocimiento y a imagenes adjuntas del usuario, manteniendo coherencia entre turnos.
- Generacion de codigo asistida por herramientas: gracias al soporte de tool calling y al modo de razonamiento, puede integrarse en pipelines de CI/CD para generar parches, ejecutar comandos de verificacion y razonar sobre los resultados.
- Agentes autonomos de investigacion: el modelo puede planificar tareas multi-paso, invocar funciones externas y mantener el estado en contextos largos, adecuado para flujos de automatizacion documental o extraccion de datos.
- Analisis visual de documentacion tecnica: al aceptar entradas de imagen y texto, sirve para interpretar diagramas, capturas de pantalla o esquemas y generar descripciones o codigo derivado.
- Procesamiento multilingue de contenido: con soporte de ingles, chino y otros idiomas, es util para traduccion, clasificacion y generacion en entornos con contenido mixto.
- Uso en entornos sin filtros de contenido: al tratarse de una edicion abliterated, puede emplearse en aplicaciones de investigacion sobre seguridad de modelos o en dominios donde se requiere menor tasa de rechazos, siempre respetando la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. El autor indica explicitamente que GSM8K, HumanEval, GPQA Diamond, tool-eval-bench y las evaluaciones de rechazos no se han ejecutado. La unica metrica publicada es la fidelidad frente al checkpoint BF16:

| Metrica | Q8_0 (este pack) | MXFP8 (pack alternativo) |
|---|---|---|
| Divergencia KL media frente al BF16 | 0,0202 (IC 95 %: 0,0184-0,0219) | 0,0257 |
| Coincidencia del token mas probable | 95,4 % | 94,6 % |
| Tamano de descarga | 180,4 GiB | 176,9 GiB |
| VRAM en pico (262.144 tokens, cache FP16, 1 peticion) | 96.498 MiB | 96.498 MiB |
| Pesos mantenidos en RAM junto a GPU de 96 GB | 55,3 GiB | 58,6 GiB |
| Velocidad | no medida | no medida |

## Requisitos de hardware

- VRAM estimada: 96.498 MiB en pico con una RTX PRO 6000 Blackwell (96 GB), configurado para 262.144 tokens, cache FP16 y una peticion a la vez. El autor advierte de que Basalt llena la tarjeta disponible, por lo que esta cifra no es un minimo.
- GPU recomendadas: NVIDIA Blackwell (requisito del motor Basalt para este pack). El modelo no cabe en una tarjeta de 96 GB, por lo que parte de los expertos permanece en RAM del sistema.
- Memoria RAM: en la medicion del autor se usaron 125 GiB de RAM, de los cuales 55,3 GiB contenian pesos tras la carga, quedando 55.581 MiB libres.
- GPU de consumo: no cabe en GPU de consumo; no se ha probado en tarjetas menores ni con menos RAM.
- Opciones de despliegue: motor Basalt 0.10.0 con el flag `--drafter mtp` (o `--spec 0` para desactivar el drafting). No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones compatibles con este formato.
- Latencia y throughput: no medidos todavia. El autor indica que la velocidad y la estabilidad no estaban verificadas en el momento de la publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt (este) | 125B totales / 6B activos (+51B n-gram) | 262.144 tokens | qwen-community-1.0 | Basalt Q8_0 | Pack unico, 180,4 GiB |
| Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt | 125B totales / 6B activos (+51B n-gram) | 262.144 tokens | qwen-community-1.0 | Basalt MXFP8 | Pack unico, 176,9 GiB |
| jesdga/Qwen3.8-Flash-Next-Basalt | 125B totales / 6B activos (+51B n-gram) | 262.144 tokens | qwen-community-1.0 | Basalt (varias cuantizaciones) | Desde 65,6 GiB |

El pack jesdga corresponde al modelo sin la edicion de decensoring y se publica en multiples tamanos desde 65,6 GiB, lo que ofrece alternativas de menor huella de memoria. El pack MXFP8 de L3Digital es 3,8 GB menor en descarga pero ocupa unos 3 GiB mas de RAM y presenta mayor divergencia KL frente al BF16 (0,0257 frente a 0,0202).

## Limitaciones y advertencias

- La edicion abliterated/decensored reduce los rechazos del modelo, lo que implica un mayor riesgo de generar contenido no filtrado y requiere supervision en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han ejecutado pruebas de precision en tareas (GSM8K, HumanEval, GPQA Diamond) que permitan cuantificarlo.
- Las pruebas de velocidad y estabilidad no estaban finalizadas en el momento de la publicacion del pack.
- El drafter DFlash 2 incluido en el archivo no puede ejecutarse con ninguna version publicada de Basalt; requiere cambios del motor no publicados todavia. Con Basalt 0.10.0 es obligatorio usar `--drafter mtp` o `--spec 0`, de lo contrario el motor falla con el error `dflash2: meta.dflash2 lacks a setting`.
- Requisitos de hardware muy elevados: GPU NVIDIA Blackwell y gran cantidad de RAM del sistema; no cabe en GPU de 96 GB y no se ha probado en configuraciones menores.
- La licencia qwen-community-1.0 puede imponer restricciones para uso comercial; conviene revisar el archivo LICENSE incluido.
- La capacidad de video no ha sido probada.
- El pack es una conversion independiente no respaldada por el equipo Qwen, trohrbaugh, Inco AI ni el autor de Basalt.
- La fidelidad medida (KL 0,0202) indica cercania a los pesos originales, pero no equivale a precision en tareas.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt
- Modelo base (BF16, heretic-2): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Pack alternativo MXFP8: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt
- Pack del modelo sin editar: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Motor Basalt: https://github.com/jesdga95/basalt
- Perfil del autor de la conversion: https://huggingface.co/L3Digital
