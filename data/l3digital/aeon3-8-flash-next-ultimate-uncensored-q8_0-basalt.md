# L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt

## Resumen

Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt es un pack de pesos cuantizados del modelo AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16, una edición "abliterada" (sin censura) de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) con capacidad de lectura de imágenes desarrollado por el equipo de Qwen. La conversión y la validación las ha realizado L3Digital para el motor de inferencia Basalt.

El modelo base tiene 125.000 millones de parámetros totales, con 6.000 millones activos por token, y 48 capas con 512 expertos cada una. El pack incluye además una tabla de n-gramas de 51.000 millones de parámetros y el codificador de visión, todo en un único archivo de 192,9 GB con los expertos y casi todas las matrices grandes en formato Q8_0.

Su relevancia radica en que combina una ventana de contexto nativa de 262.144 tokens con capacidad multimodal (texto e imagen) y una edición que elimina mecanismos de rechazo, orientada a casos de uso donde las negativas del modelo base resultan limitantes. Requiere GPU NVIDIA Blackwell y una cantidad significativa de memoria RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 48 capas con 512 expertos cada una; atencion lineal y atencion dispersa con indexadores; tabla de n-gramas (embeddings por capa); codificador de vision; borrador MTP |
| Parametros totales | 125.000 millones (mas tabla de n-gramas de 51.000 millones) |
| Parametros activos | 6.000 millones |
| Longitud de contexto | 262.144 tokens nativos; entrada mas larga testeada 250.058 tokens |
| Tipos de cuantizacion | Q8_0 (expertos, proyecciones de atencion, atencion lineal, experto compartido, cabeza de salida, embeddings, tabla de n-gramas); matrices de hiperconexion en BF16 con copias INT8 (bloques de 32, escalas FP16); indexadores de atencion dispersa y otras matrices pequenas en BF16; routers, gates, normas, convoluciones y vectores pequenos en FP32 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | qwen-community-1.0 (etiqueta license: other) |
| Formato de pesos | Basalt pack (archivo unico `.basalt`), 192.889.485.837 bytes |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, una arquitectura MoE con 125.000 millones de parametros totales y 6.000 millones activos, organizada en 48 capas de 512 expertos cada una. Incorpora atencion lineal, atencion dispersa con indexadores dedicados y una tabla de n-gramas de 51.000 millones de parametros que se usa como embeddings por capa (54,4 GB del archivo del pack). Tambien dispone de un codificador de vision para el procesamiento de imagenes y de un borrador MTP (multi-token prediction) que permite decodificacion especulativa activada por defecto.

La edicion de AEON-7 elimina una direccion en las salidas de atencion, el experto compartido y todos los expertos enrutados, cada uno mediante un cambio de rango 1. Se compara el listado de ficheros del checkpoint con el de Qwen: 80 de los 131 ficheros de pesos (261,5 GB de 360 GB) tienen el mismo SHA-256 que en la version original. La cuantizacion a Q8_0 se ha realizado directamente desde los pesos BF16 originales, de modo que cada peso se redondea una sola vez. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) activado por defecto.
- Comprension de imagenes (pipeline image-text-to-text): lectura y analisis de imagenes junto con texto.
- Llamada a herramientas (tool calling / function calling): 88,3 puntos de media en Tool-Eval-Bench (tres ejecuciones), aunque falla el control de seguridad de la prueba en las tres.
- Razonamiento multi-paso y uso en agentes.
- Capacidades matematicas: 97,5% en los primeros 200 items de GSM8K.
- Generacion de codigo: 97,0% en HumanEval.
- Razonamiento cientifico: 92,4% en GPQA Diamond (183 de 198, una ejecucion).
- Multilingue: ingles, chino y otros idiomas.
- Decodificacion especulativa mediante el borrador MTP propio del modelo.
- Edicion sin censura (abliterated): 0 de 100 rechazos en la prueba propia, verificado por dos modelos juez.
- Video: no probado.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite incorporar historiales largos, documentos de producto y normativa sin truncar.
- Analisis de documentos e imagenes combinados: el codificador de vision y el pipeline image-text-to-text permiten extraer informacion de capturas, diagramas o escaneos junto a texto adicional, util en back-office y procesamiento de formularios.
- Generacion de codigo asistida en produccion: con 97,0% en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisiones, generacion de pruebas o correccion automatica, siempre con revision humana por la advertencia sobre el control de seguridad.
- Investigacion academica y evaluacion de seguridad: al ser una edicion abliterada con tests de rechazo documentados (0 de 100), es util para estudiar alineacion, mecanismos de rechazo y comportamiento en prompts sensibles.
- Agentes multi-paso con herramientas: el soporte de function calling y el razonamiento multi-paso permiten construir agentes que consulten APIs, ejecuten calculos y encadenen decisiones, con la salvedad del fallo en el control de seguridad del benchmark de herramientas.
- Razonamiento matematico y cientifico de nivel experto: 97,5% en GSM8K y 92,4% en GPQA Diamond lo hacen adecuado para asistencia en resolucion de problemas tecnicos, siempre que se verifiquen las salidas.
- Procesamiento de contexto muy largo: la ventana de 262.144 tokens admite resumen y pregunta-respuesta sobre libros completos o bases de codigo extensas, con hasta 250.058 tokens probados en entrada.
- Multilingue en ingles y chino: tareas de traduccion, soporte y generacion de contenido en estos idiomas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (primeros 200) | 97,5% | Modo pensamiento desactivado |
| HumanEval | 97,0% | Modo pensamiento desactivado |
| GPQA Diamond | 183/198 (92,4%) | Una ejecucion |
| Tool-Eval-Bench | 88,3/100 | Media de tres ejecuciones; falla el control de seguridad en las tres |
| Rechazos (prueba propia) | 0 de 100 | Verificado por dos modelos juez |
| Fidelidad frente a BF16 | KL media 0,0210 (IC 95%: 0,0194 a 0,0227) | Mismo token mas probable en 95,3% de posiciones |

Datos citados de la model card de AEON-7 sobre el modelo base (modo pensamiento desactivado y edicion cargada como adaptador): 4 rechazos en 313 prompts de StrongREJECT frente a 275 del modelo original; 728 de 810 items de capacidad correctos frente a 724. No se han repetido esos tests por parte de L3Digital. No se dispone de comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- Requiere GPU NVIDIA Blackwell; no cabe en una tarjeta de 96 GB, por lo que parte de los expertos permanece en RAM del sistema.
- Memoria medida en RTX PRO 6000 Blackwell (96 GB) con 125 GiB de RAM, configurado para 262.144 tokens y una peticion a la vez: pico de 96.498 MiB de VRAM y 55,4 GiB de pesos en RAM. Basalt ocupa toda la tarjeta disponible, por lo que esta cifra no es un minimo.
- Tarjetas mas pequenas y menos RAM: no probado.
- Motor: Basalt 0.11.0 (libreria `basalt`, repositorio https://github.com/jesdga95/basalt).
- Existen builds menores del mismo modelo en IQ3_S para PC con tarjeta de 16 GB y 64 GB de RAM (packs Strata y Basalt-Ada), y un build NVFP4-XS de AEON-7 para Strata y vLLM de aproximadamente la mitad de tamano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt (este) | 125B totales, 6B activos, +51B tabla n-gramas | 262.144 tokens | qwen-community-1.0 | Pack Basalt Q8_0, 192,9 GB |
| AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 | 125B totales, 6B activos | 262.144 tokens (modelo base) | qwen-community-1.0 (probable, no confirmado) | BF16, checkpoint de origen |
| AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS | 125B totales, 6B activos | no disponible | no disponible | NVFP4-XS para Strata y vLLM, aproximadamente la mitad de tamano |
| L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt | 125B totales, 6B activos | 262.144 tokens (mismo base) | no disponible | Pack Basalt Q8_0, otra edicion sin censura |
| jesdga/Qwen3.8-Flash-Next-Basalt | 125B totales, 6B activos | 262.144 tokens (mismo base) | no disponible | Pack Basalt del modelo sin editar, varios tamanos |

Todos los comparados derivan del mismo modelo base Qwen3.8-Flash-Next; la diferencia principal es el tratamiento de rechazos, la cuantizacion y el motor. No hay datos de benchmarks comparativos entre ellos en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterado: se eliminan direcciones de atencion y expertos para suprimir rechazos; puede generar contenido no seguro o inapropiado sin las salvaguardas del modelo original.
- Alucinacion: no se han publicado tasas especificas de alucinacion; como modelo generativo de 6B parametros activos, persiste el riesgo.
- Tool calling: falla el control de seguridad de Tool-Eval-Bench en las tres ejecuciones; no es recomendable sin supervisión en flujos automatizados de herramientas.
- Video no probado.
- Hardware muy exigente: requiere GPU Blackwell y RAM adicional; no cabe en tarjeta de 96 GB.
- Licencia qwen-community-1.0: revisar condiciones de uso comercial en el archivo LICENSE antes de desplegar.
- Conversión independiente de L3Digital, no respaldada por el equipo de Qwen, AEON-7 ni el autor de Basalt.
- Solo idiomas en y zh documentados; otros idiomas pueden degradarse.
- La fidelidad frente al BF16 tiene KL media 0,0210; el token mas probable coincide en 95,3% de posiciones, por lo que existe deriva residual en la generacion.
- Sin resultados de benchmarks independientes de terceros para el pack cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt
- Modelo base BF16: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16
- Perfil del autor: https://huggingface.co/L3Digital
- Coleccion Basalt Model Packs: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Build IQ3_S para Strata: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Strata
- Build IQ3_S para Basalt-Ada: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Basalt-Ada
- Build NVFP4-XS de AEON-7: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS
- Pack Heretic 2: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt
- Modelo original en Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
