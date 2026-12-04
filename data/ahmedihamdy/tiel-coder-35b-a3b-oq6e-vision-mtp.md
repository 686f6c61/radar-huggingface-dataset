# ahmedihamdy/Tiel-Coder-35B-A3B-oQ6e-vision-MTP

## Resumen

Tiel-Coder-35B-A3B-oQ6e-vision-MTP es un empaquetado comunitario del modelo de codigo Tiel Coder, construido sobre Ornith 1.5 35B-A3B, en formato MLX y cuantizado con el esquema oQ a aproximadamente 6 bits. Lo publica el usuario ahmedihamdy y esta pensado para ejecutarse en Apple Silicon a traves de la aplicacion Astronomical. El paquete incluye, sin modificar los pesos, la torre de vision original, la cabeza de prediccion multi-token (MTP) entrenada por el equipo Ornith y los ficheros de configuracion y tokenizador del modelo fuente.

El modelo es un transformer de tipo mixture-of-experts (MoE) con 35.951.822.704 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la designacion A3B), orientado a generacion de codigo y a tareas image-text-to-text. Su interes practico radica en que combina tres piezas en una sola descarga: cuantizacion de ~6 bits para reducir huella en disco y memoria, torre de vision para entrada multimodal y una cabeza MTP propia del modelo que actua como borrador en decodificacion especulativa, acelerando la generacion en texto predecible como el codigo.

Es relevante ahora porque demuestra el patron de despliegue local de modelos MoE grandes en hardware de consumo Apple: el paquete ocupa unos 30,4 GB de repositorio (28,3 GB en disco segun la model card) y requiere alrededor de 28 GB de memoria de modelo para cargarse entero, con opcion de descarga parcial de expertos a SSD en maquinas con menos RAM. No es una release oficial de Ornith, sino un empaquetado comunitario con licencia MIT heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con torre de vision y cabeza MTP; tag qwen3_5_moe |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B; no se detalla el reparto exacto) |
| Longitud de contexto | no disponible (la model card menciona un vocabulario de 248.320 tokens y un subconjunto de 32.768 para drafting, no la ventana de contexto) |
| Tipos de cuantizacion | oQ a aproximadamente 6 bits (unica variante incluida en este repo) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (7 shards), libreria MLX |

## Arquitectura y entrenamiento

El modelo base es Ornith 1.5 35B-A3B, un transformer MoE con aproximadamente 36.000 millones de parametros totales y unos 3.000 millones activos por token, segun la convencion A3B. Sobre esa base, Tiel Coder es la variante de codigo y este repo anade la cuantizacion oQ a ~6 bits realizada por peculiar-ragdoll, conservando la torre de vision original de 27 bloques y la cabeza de prediccion multi-token (MTP) entrenada por el equipo Ornith junto al modelo. La cabeza MTP es una capa adicional con sus propios expertos (`language_model.mtp.*`) que actua como modelo borrador en decodificacion especulativa.

El mecanismo de aceleracion funciona asi: la cabeza MTP propone los siguientes tokens y el modelo principal verifica todas las propuestas en un solo paso, aceptando unicamente las que habria generado el mismo. La model card indica que Astronomical puntua los borradores sobre un subconjunto de 32.768 tokens de los 248.320 del vocabulario (los mas frecuentes en codigo), de modo que cada propuesta cuesta una fraccion de un paso completo, mientras la verificacion se hace contra el vocabulario entero. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. El paquete no modifica ningun peso respecto al modelo fuente: los ficheros son identicos salvo la model card, LICENSE, NOTICE y astronomical-build.json, que registra revision de origen y SHA-256 de cada fichero.

## Capacidades

- Generacion de codigo: el modelo esta ajustado como build de codigo (Tiel Coder) sobre Ornith 1.5, con decodificacion especulativa optimizada para texto predecible como el codigo.
- Entrada multimodal image-text-to-text: incluye la torre de vision original (27 bloques); la model card cita como ejemplo que leyo todos los numeros y etiquetas de un grafico de memoria.
- Decodificacion especulativa con cabeza MTP propia: acelera la generacion sin alterar la distribucion de salida, ya que cada token aceptado es una eleccion verificada del modelo principal.
- Conversacion: tag conversational en la metadata del repo.
- Generacion de texto general en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el campo language.
- Modo thinking explicito, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac: el modelo se carga en Astronomical y responde peticiones de funciones o refactors en la ventana de chat; la cabeza MTP acelera especialmente la salida de codigo, donde la prediccion es mas fiable. Ejemplo de la propia model card: generar una funcion Python que fusione dos listas ordenadas.
- Analisis de capturas y diagramas tecnicos: gracias a la torre de vision, se le pueden pasar imagenes (graficos, pantallas de error, diagramas de arquitectura) y pedirle que extraiga numeros, etiquetas o describa el contenido, como se documenta con el grafico de memoria de Astronomical.
- Automatizacion por linea de comandos: la CLI `astronomical respond` permite integrar el modelo en scripts locales para generar codigo o responder preguntas sobre imagenes sin salir del equipo, util en entornos con requisitos de privacidad.
- Documentacion tecnica a partir de capturas: introducir una imagen de una interfaz o de un resultado de test y pedir un resumen o una explicacion en texto, aprovechando la combinacion vision + generacion.
- Prototipado de pipelines de codigo asistido en local: usar el modelo como generador en un flujo de pruebas manuales antes de mover el codigo a un entorno de produccion, dado que todo el procesamiento ocurre en el Mac.
- Evaluacion de decodificacion especulativa: investigadores pueden usar este paquete para medir la ganancia de la cabeza MTP en tareas de codigo frente a generacion autoregresiva estandar, ya que la cabeza se detecta y activa automaticamente al cargar.
- Uso en maquinas con RAM limitada: la opcion de mantener parte de los expertos en SSD permite ejecutar el modelo en Macs con menos de 48 GB, a costa de velocidad, para tareas puntuales no interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Disco: aproximadamente 28,3 GB para el modelo (repositorio de 30,4 GB).
- Memoria para carga completa: alrededor de 28 GB de memoria de modelo, configurable como Maximum model RAM en Astronomical; en la practica, un Mac con 48 GB o mas.
- Memoria reducida: el modelo sigue funcionando con parte de los expertos en SSD, con mayor latencia; la model card no especifica el minimo de RAM para este modo.
- Plataforma: Apple Silicon con macOS 14 o posterior; la libreria es MLX, por lo que no hay soporte nativo para CUDA ni ROCm en este paquete.
- GPU recomendadas: no aplica en el sentido convencional; el hardware objetivo son chips Apple Silicon. No se proporcionan datos de VRAM para A100, H100 o RTX 4090.
- Opciones de despliegue: aplicacion Astronomical (incluye CLI `astronomical respond`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponible; la model card solo indica cualitativamente que la decodificacion especulativa "compensa mas" en texto predecible como codigo, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Tiel-Coder-35B-A3B-oQ6e-vision-MTP | 35,95 B totales, ~3 B activos | no disponible | Si (27 bloques) | MIT | MLX, safetensors, ~6 bits |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35 B totales, ~3 B activos | no disponible | Si (torre original) | MIT | safetensors (pesos completos) |
| peculiar-ragdoll/Tiel-Coder-35B-A3B-MLX-oQ6e-MTP (fuente) | 35 B totales, ~3 B activos | no disponible | Si | MIT | MLX, ~6 bits |

Las tres entradas comparten arquitectura y pesos; la diferencia entre ellas es el empaquetado y la cuantizacion. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un paquete comunitario, no una release oficial de Ornith; la model card lo declara explicitamente.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Ventana de contexto no documentada: no se puede planificar su uso en conversaciones largas sin verificar el `config.json`.
- Riesgo de alucinacion: no se aportan datos de evaluacion ni de mitigacion; como todo modelo generativo, puede producir codigo o descripciones de imagen incorrectas, especialmente en diagramas densos.
- La aceleracion MTP depende de Astronomical: otras herramientas MLX pueden no detectar ni usar la cabeza borradora, con lo que se pierde la ventaja de velocidad.
- El modo con expertos en SSD reduce notablemente el rendimiento; no es adecuado para uso interactivo intensivo.
- Licencia MIT heredada del modelo base; conviene revisar `NOTICE` para confirmar la procedencia de cada componente (torre de vision, cabeza MTP, cuantizacion).
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que la evaluacion debe hacerse con pruebas propias.
- Fecha de creacion del repo en 2026 y solo 28 descargas: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Tiel-Coder-35B-A3B-oQ6e-vision-MTP
- Modelo fuente (Tiel Coder MLX oQ6e MTP): https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-MLX-oQ6e-MTP
- Modelo base (Ornith 1.5 35B-A3B): https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Astronomical (web oficial): https://getastronomical.com/
- Astronomical (releases para macOS): https://github.com/aosama/astronomical/releases/latest
