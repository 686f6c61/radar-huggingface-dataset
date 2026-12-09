# MikeRoz/MiMo-V2.6-Pro-RL-4.04bpw-h8-exl3

## Resumen

MiMo-V2.6-Pro-RL-4.04bpw-h8-exl3 es una cuantizacion EXL3 de 4,04 bits por peso (bpw) del checkpoint MiMo-V2.6-Pro-MOPD, desarrollado por Xiaomi a partir de su modelo MiMo-V2.6-Pro-RL. No se trata de un modelo original, sino de un artefacto de inferencia optimizado por el usuario MikeRoz para ejecutarse con ExLlamaV3, la libreria de decodificacion de alto rendimiento para GPUs. El modelo base es un transformer disperso de tipo MoE con 1,02 billones de parametros totales y 42.000 millones activados por token, una ventana de contexto de 1 millon de tokens y capacidades multimodales que abarcan texto, vision, audio y comprension de video.

La relevancia de esta ficha esta en que el checkpoint MOPD2 (Multi-Teacher On-Policy Distillation, segunda iteracion) fusiona varios profesores especializados en un unico modelo estudiante, extendiendo el entrenamiento a dominios donde la verificacion automatica es dificil, como desarrollo de videojuegos de largo horizonte, investigacion cientifica e inteligencia encarnada. Ademas, aborda un fallo concreto del modelo anterior: la repeticion de llamadas a herramientas en entornos agenticos, en la que el modelo emite llamadas identicas o muy similares sin progresar.

El artefacto cuantizado ocupa 485,151 GiB en disco y esta pensado para despliegue en GPUs con suficiente VRAM o con offload a CPU. La licencia del modelo base es MIT, lo que permite uso comercial sin restricciones significativas. El repositorio tiene 38 descargas y 0 likes en el momento de la consulta, y el autor advierte de que las primeras versiones publicadas eran incoherentes, aunque la version actual funciona con offload a CPU a partir del commit `0f62eed` de exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso MoE (Mixture of Experts) |
| Parametros totales | 260.208.587.136 (260,2 mil millones en el checkpoint cuantizado; el modelo base declara 1,02 billones totales) |
| Parametros activos | 42.000 millones por token (modelo base) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | EXL3 a 4,04 bpw con grupo de 8 (h8); existe variante a 2,53 bpw con grupo 6 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors con cuantizacion EXL3 (requiere exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso de mezcla de expertos con 1,02 billones de parametros totales y 42.000 millones activados por cada token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La ventana de contexto alcanza 1 millon de tokens, adecuada para tareas de agente de largo horizonte y comprension de documentos extensos. La cuantizacion EXL3 a 4,04 bpw con grupo de 8 reduce el peso a 485,151 GiB, aproximadamente un 48 % del tamano en precision original, manteniendo un equilibrio entre fidelidad y requisitos de memoria.

El entrenamiento del checkpoint MOPD2 se basa en destilacion on-policy multi-profesor. Los profesores se dividen en dos familias: profesores mixRL, entrenados en tareas verificables, y profesores SFT, entrenados con demostraciones sinteticas para dominios abiertos donde disenar una recompensa fiable es complicado. La actualizacion combina tres flujos: MOPD estandar, donde los profesores mixRL supervisan rollouts autonomos completos; Teacher-Prefix OPD, donde cada trayectoria con k turnos del asistente genera k prefijos de historial y el modelo produce un turno nuevo puntuado por el profesor contra ese mismo historial; y SFT-Prefix OPD, donde la demostracion aporta el historial y el modelo escribe su propia continuacion. El resultado es una fusion de profesores especializados en desarrollo de videojuegos de largo horizonte, investigacion cientifica e inteligencia encarnada, entre otros dominios.

El checkpoint tambien incorpora una correccion especifica para la repeticion de llamadas a herramientas, un fallo en el que el modelo emite llamadas identicas o muy similares de forma repetida, consumiendo tiempo y contexto sin avanzar. Segun la model card, la correccion se entrena con una ejecucion corta de un profesor especializado que converge rapidamente y se integra en la pasada normal de MOPD. El informe tecnico dedica la seccion 5.6 a MOPD2 y existe un blog tecnico especifico sobre el diagnostico y la mitigacion de este fallo.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento multi-paso y descomposicion de tareas complejas en entornos agenticos.
- Llamada a herramientas y function calling, con mitigacion especifica de la repeticion de llamadas en el checkpoint MOPD2.
- Capacidades multimodales: vision y lenguaje (vision-language), comprension de video y procesamiento de audio, segun las etiquetas del repositorio y la model card.
- Capacidades de agente autonomo con rollouts de largo horizonte, incluido desarrollo de videojuegos y tareas de investigacion cientifica.
- Soporte multilingue limitado a ingles y chino.
- Modo de razonamiento extendido (thinking mode) segun la model card del modelo base, con etiquetas think en la plantilla de chat.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1 millon de tokens, manteniendo coherencia en sesiones largas y consultando herramientas internas de CRM mediante function calling sin caer en la repeticion de llamadas que afectaba a la version RL.
- Agente de desarrollo de software: con soporte de tool calling y razonamiento multi-paso, puede integrarse en pipelines de CI/CD para leer errores de compilacion, consultar el repositorio, proponer parches y verificar el resultado, aprovechando el entrenamiento especifico en desarrollo de videojuegos de largo horizonte y tareas de codigo.
- Analisis de video y audio en produccion: las capacidades multimodales permiten transcribir y resumir reuniones, generar descripciones de contenido audiovisual o moderar material grabado, combinando las modalidades de vision, video y audio en una sola pasada.
- Investigacion cientifica asistida: el checkpoint MOPD2 incluye profesores especializados en investigacion cientifica, por lo que puede emplearse para revisar literatura extensa, extraer hipotesis y disenar experimentos con contexto de hasta 1 millon de tokens.
- Automatizacion de tareas de oficina con documentos largos: procesamiento de contratos, informes financieros o expedientes completos en una sola ventana de contexto, con extraccion estructurada y resumen jerarquico.
- Robotica e inteligencia encarnada: el entrenamiento incluye dominio de embodied intelligence, lo que permite usar el modelo como planificador de alto nivel para agentes fisicos que reciben observaciones multimodales y emiten secuencias de acciones.
- Despliegue local en estaciones de trabajo con GPUs de gran memoria: la cuantizacion EXL3 a 4,04 bpw permite ejecutar el modelo en un unico nodo con offload a CPU parcial, reduciendo el coste frente a la version en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una figura sobre la tasa de repeticion de llamadas a herramientas antes y despues de MOPD, pero no incluye cifras numericas en el texto extractado, y el autor indica que intentara calcular y anadir resultados de KLD de la cuantizacion, sin que esten disponibles todavia.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 485,151 GiB en disco; con EXL3 a 4,04 bpw, se necesita aproximadamente esa cantidad de VRAM para una carga completa en GPU, o menos si se usa offload parcial a CPU.
- La variante alternativa a 2,53 bpw con grupo 6 ocupa 305,512 GiB, mas adecuada para configuraciones con menos memoria.
- GPU recomendadas: para carga completa en GPU se requieren nodos multi-GPU de clase H100 (80 GB), A100 (80 GB) o similares; no cabe en GPUs de consumo como RTX 4090 (24 GB) sin offload agresivo a CPU.
- Opciones de despliegue: ExLlamaV3 es la libreria objetivo (formato EXL3); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota operativa: el autor reporta que el offload a CPU funciona a partir del commit `0f62eed` de exllamav3; en versiones anteriores el modelo producia salidas incoherentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Pro-RL-4.04bpw-h8-exl3 (este) | 260,2 mil millones en checkpoint; 1,02 billones totales / 42 mil millones activos en el base | 1.000.000 | MIT | EXL3 safetensors | Hugging Face, 38 descargas |
| MiMo-V2.6-Pro-MOPD-2.53bpw-h6-exl3 | Mismo base, cuantizado a 2,53 bpw | 1.000.000 | MIT | EXL3 safetensors | Hugging Face, mismo autor |
| MiMo-V2.6-Pro-MOPD (base) | 1,02 billones totales / 42 mil millones activos | 1.000.000 | MIT | safetensors | Hugging Face, XiaomiMiMo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que versiones anteriores de esta cuantizacion producian salidas incoherentes; solo la version actual, a partir del commit `0f62eed` de exllamav3, funciona correctamente con offload a CPU.
- El modelo solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- La repeticion de llamadas a herramientas esta mitigada, pero la model card no cuantifica la tasa residual de repeticion en el texto extractado.
- Requiere la libreria exllamav3 y un commit concreto; no es compatible con otros runners sin conversion adicional.
- El checkpoint cuantizado ocupa 485,151 GiB, lo que exige infraestructura de GPU de gama alta o configuraciones de offload con impacto en latencia.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial a gran escala.
- El repositorio tiene muy pocas descargas y ningun like, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/MikeRoz/MiMo-V2.6-Pro-RL-4.04bpw-h8-exl3
- Modelo base MiMo-V2.6-Pro-MOPD: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-MOPD
- Modelo MiMo-V2.6-Pro-RL: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Variante 2,53 bpw h6: https://huggingface.co/MikeRoz/MiMo-V2.6-Pro-MOPD-2.53bpw-h6-exl3
- Blog de Xiaomi MiMo V2.6: https://mimo.xiaomi.com/mimo-v2-6
- Blog tecnico sobre repeticion de llamadas a herramientas: https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition
- Plataforma API de Xiaomi MiMo: https://platform.xiaomimimo.com
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Xiaomi MiMo Desktop: https://mimo.xiaomimimo.com/desktop/
- Informe tecnico (PDF): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Repositorio GitHub de MiMo: https://github.com/XiaomiMiMo/MiMo
- Discord: https://discord.gg/kKC2kNnQEX
- Telegram: https://t.me/+T-I0pekOVIyNDBl
- Reddit: https://www.reddit.com/r/XiaomiMiMo_Official/
