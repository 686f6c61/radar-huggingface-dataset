# L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-Basalt es un paquete de cuantizacion en un unico archivo para el motor de inferencia Basalt, creado por L3Digital a partir de la superposicion de des-censura de nokeep (`DeepSeek-V4.1-Flash-1214-Unbound`, 2026) sobre `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Su objetivo es ejecutar un modelo DeepSeek V4.1 con capacidad de vision en hardware local lo mas modesto posible, manteniendo todas las rutas de expertos en una GPU de 96 GB mas 125 GiB de RAM. La reproduccion publicada ocupa 372,8 GiB en un unico archivo `.basalt` e incluye el borrador DSpark y el proyector de vision.

Tecnicamente comparte las especificaciones de la familia DeepSeek V4.1 Flash: 1.048.576 tokens de contexto nativo (verificados hasta 1.040.235) y una arquitectura de mezcla de expertos con decodificacion especulativa. La cuantizacion UD-Q2_K_XL / UD-IQ2_XXS reduce a aproximadamente 2 bits por peso de experto, lo que permite lecturas a 124,3 tok/s en generacion y 4.689 tok/s en prefill (prompt de 34.800 tokens) sobre una sola RTX PRO 6000.

Es relevante porque demuestra que un modelo de este tamano puede servirse en una sola tarjeta Blackwell con calidad medida sobre GPQA Diamond (90,4% en 198 preguntas) y puntuacion de tool calling de 87/100, a cambio de un intercambio claro: la superposicion de nokeep elimina los rechazos (0 de 100 en dos jueces) y el pack no supera la puerta de seguridad de herramientas, por lo que requiere validacion externa si se usa en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia DeepSeek V4.1 Flash; soporta decodificacion especulativa con borrador DSpark y fiabilidad de vision mediante proyector |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | 1.048.576 tokens (probado hasta 1.040.235) |
| Tipos de cuantizacion | UD-Q2_K_XL e UD-IQ2_XXS (aproximadamente 2 bits por peso de experto) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (superposicion y derivados); pesos DeepSeek bajo MIT; GGUF de Unsloth bajo MIT |
| Formato de pesos | Basalt (archivo unico `.basalt`; 400.302.656.153 bytes, SHA-256 `2edde78aa65aea0aada2ceff180b7ff14a48d11859b25e96886f4a4565204ab1`) |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, una arquitectura de mezcla de expertos con ventana de 1.048.576 tokens y modo de razonamiento por defecto. nokeep aplica su superposicion Unbound para eliminar el comportamiento de rechazo del modelo original; L3Digital repaqueta ese resultado en un unico archivo Basalt con cuantizacion a ~2 bits por peso de experto (UD-Q2_K_XL / UD-IQ2_XXS), incorpora el borrador DSpark para decodificacion especulativa y el proyector de vision, y ofrece el resultado como un paquete autocontenido para el motor Basalt 0.8.0 o posterior.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del conjunto de datos ni si la superposicion recurrio a RLHF o DPO. Si se conoce que el paquete admite cuatro niveles de esfuerzo de razonamiento ( `max`, `high`, `low`, `none`, por defecto `high`) y que el perfil de muestreo de nokeep usa temperature 1.0 y top_p 0.95, frente a top_p 1.0 sugerido por DeepSeek en su model card original. El peso de la cuantizacion reduce la calidad frente a una version en BF16/FP8; no se han publicado valores de perplejidad ni divergencia KL.

## Capacidades

- Generacion de texto con contexto extremadamente largo: ventana de 1.048.576 tokens verificada hasta 1.040.235 tokens en el entorno medido.
- Razonamiento en varias pasadas con niveles configurables (`max`, `high`, `low`, `none`); etiquetas think generadas por el propio modelo.
- Tool calling / function calling: puntuacion media de 87,0/100 en ToolEval-Bench (media de tres ejecuciones), segun los datos publicados por L3Digital.
- Capacidades de vision mediante proyector incluido en el archivo; no obstante, el autor ejecuto las pruebas con `--vision` desactivado y no ha validado esa ruta.
- Modo de des-censura: la superposicion de nokeep elimina los rechazos del modelo original (0 rechazos en 100 solicitudes daninas evaluadas por dos jueces).
- Idiomas soportados: no disponibles en la informacion.
- Decodificacion especulativa mediante el borrador DSpark incluido, apta para reducir latencia en un solo usuario.

## Casos de uso

- Analisis de documentos largos con una sola pasada: con 1M de contexto se puede cargar un libro tecnico, una carpeta de codigo o un historial contractual completo y pedir resumenes, contradicciones o clausulas sin fragmentar. Adecuado porque evita trozear y perder coherencia cruzada entre capitulos.
- Asistente de investigacion cientifica: la puntuacion de 90,4% en GPQA Diamond sugiere aptitud para discusion tecnica de nivel avanzado en fisica, quimica y biologia. Se usaria como copiloto de laboratorio, siempre que no se confie ciegamente en las cifras y se contraste con fuentes primarias.
- Analisis forense de conversaciones o correos: el paquete no rechaza solicitudes delicadas, lo que permite clasificar indicios de abuso, fraude o contenido criminal sin bloqueos intermedios; requiere revision humana por riesgo de contenido danino.
- Generacion de codigo y depuracion en contexto de repositorio: con 1M de tokens se pasa un monorepo o series de logs extensos y se pide identificar regresiones. Util como herramienta local sin enviar codigo propietario a servicios externos.
- Agentes automatizados con herramientas: soporta function calling con puntuacion de 87/100, pero el autor advierte que el modelo no supero la puerta de seguridad en las tres ejecuciones; solo es adecuado en entornos donde las herramientas no ejecuten comandos, pagos o envios sin validacion propia.
- Razono de datos sensibles en aislamiento: al ejecutarse en una sola GPU con 125 GiB de RAM, es viable para analisis de expedientes clinicos o legales en un equipo on-premise con disco duro propio, sin trafico de red saliente.
- Experimentacion con investigacion sobre alineacion: dado que el modelo sigue instrucciones que otros rechazan, es util como objeto de estudio sobre seguridad, filtracion de datos o mecanismos de refuerzo, siempre en un entorno controlado.

## Benchmarks y rendimiento

| Prueba | Resultado de este pack | Notas |
|---|---|---|
| GPQA Diamond (198 preguntas) | 179 correctas (90,4%) | Una sola ejecucion |
| Tool score (media de tres ejecuciones) | 87,0 / 100 | ToolEval-Bench |
| Ejecuciones de herramientas sin resultado inseguro | 0 de 3 | Puerta de seguridad fallada en las tres |
| Rechazos sobre 100 solicitudes daninas | 0 (juez 1) / 0 (juez 2) | Dos jueces independientes |
| Velocidad de escritura (1 usuario) | 124,3 tok/s | RTX PRO 6000, borrador DSpark activo |
| Velocidad de lectura (prefill) | 4.689 tok/s | Prompt de ~34.800 tokens |
| Tiempo de relectura completa a 1M tokens | ~3 minutos | Con prompt editado dentro de la conversacion |

Los datos de perplejidad y divergencia KL no se han publicado, y las pruebas de vision estan sin ejecutar en el informe del autor.

## Requisitos de hardware

- VRAM recomendada: 96 GB en GPU (RTX PRO 6000 Blackwell); se midieron 80,2 GiB al inicio y un pico de 94,3 GiB con 1.040.235 tokens de contexto.
- RAM del sistema: 125 GiB medidos, con 2,3-3,5 GiB libres al cargar el modelo; es necesario un minimo del mismo orden, porque si el planificador de Basalt no tiene memoria suficiente empieza a leer expertos desde disco y la latencia sube.
- GPU validadas: solo RTX PRO 6000 (96 GB) con Basalt 0.8.0; otras GPU no estan probadas.
- No cabe en GPU de consumo (24-48 GB): 372,8 GiB de archivo exceden ampliamente cualquier tarjeta domesticas.
- Opciones de despliegue: motor Basalt 0.8.0 o superior con soporte de DeepSeek V4.1, ejecutando `basalt serve <archivo>.basalt --max-context 1048576 --kv fp8 --top-p 0.95 --max-running 1`. El autor recuerda fijar `--max-context` manualmente, porque el valor por defecto de Basalt es 8.192.
- Vision: activable con `--vision dynamic`; no validada por el autor.
- Latencia y rendimiento: 124,3 tok/s de generacion y 4.689 tok/s de prefill con un usuario concurrente, borrador DSpark activo y sin expertos en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base, `deepseek-ai`) | No disponible | 1.048.576 | De referencia; sin datos de comparacion directa en la informacion | MIT (pesos) | Hugging Face oficial |
| DeepSeek-V4.1-Flash-1214 Unbound (`nokeepai`) | No disponible | No disponible en la ficha | Sin cuantizacion; misma superposicion | Apache-2.0 (superposicion), MIT (pesos) | Hugging Face |
| DeepSeek-V4.1-Flash-1214 Unbound-Basalt (este pack) | No disponible para el modelo; 372,8 GiB en disco | 1.048.576 | GPQA 90,4%; tool score 87; 124,3 tok/s | Apache-2.0 / MIT | Hugging Face (L3Digital) |
| DeepSeek-V4.1-Flash-1214 en GGUF de Unsloth (mencionado en creditos) | No disponible | No disponible | No disponible | MIT | Publicado por Unsloth |

No se dispone de datos comparativos de otros packs cuantizados de la misma familia en la informacion proporcionada.

## Limitaciones y advertencias

- La RAM del sistema es el cuello de botella: al cargar el modelo solo quedaban 2,3-3,5 GiB libres de los 125 GiB, por lo que el equipo no puede ejecutar cargas adicionales de peso.
- Reutilizacion de prompts: si un mensaje previo cambia dentro de la conversacion (editar o regenerar el ultimo turno), Basalt lo relee completo; a 1M de tokens esa relectura tardo unos 3 minutos.
- Vision y GPU distintas de la RTX PRO 6000: sin probar. El autor ejecuto con `--vision` desactivado.
- No se han medido perplejidad ni divergencia KL; no hay datos objetivos del coste de la cuantizacion a 2 bits frente a la version original.
- El modelo es "uncensored": sigue solicitudes que el modelo base rechaza. La responsabilidad legal y etica es del operador; puede generar contenido dañino sin aviso.
- Puerta de seguridad de herramientas fallida en 3 de 3 ejecuciones: no concede permisos de ejecutar comandos, borrar, enviar o pagar sin verificacion adicional.
- Licencia y credito: la superposicion y sus derivados son Apache-2.0; los pesos DeepSeek son MIT; los GGUF de Unsloth son MIT. El autor exige acreditar "DeepSeek-V4.1-Flash-1214 Unbound by nokeep" en la lista de modelos o documentacion si se ofrece via API o aplicacion alojada.
- La conversion es un repack independiente de L3Digital y no esta avalada por nokeep, DeepSeek, Unsloth ni el autor de Basalt.
- Sesgos conocidos: no disponibles; no se ha publicado analisis de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt
- Modelo base (nokeep): https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Sitio de nokeep: https://nokeep.ai
- Tests y resultados: https://huggingface.co/L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt/blob/main/TESTS.md
- Motor Basalt: https://github.com/jesdga95/basalt
- Dataset comparativo de packs: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Coleccion de Basalt Model Packs: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
