# AmbreAi/Huihui-Qwen3.5-9B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-9B-abliterated-GGUF es una cuantizacion en formato GGUF (metodo Q5_K_M) del modelo Qwen3.5-9B de Alibaba Qwen, publicada por el usuario AmbreAi. El modelo base ha sido sometido a un proceso de "abliteracion" (ablacion direccional) sobre las capas de atencion para eliminar los mecanismos de rechazo, de modo que responde a instrucciones tecnicas sin preambulos moralizantes. Cuenta con 8.953.803.264 parametros totales y una ventana de contexto nativa de 32.000 tokens.

El modelo se presenta como una herramienta de chat funcional, discreta y anonima: sin telemetria, sin cuenta, sin clave de API y ejecutable en local. Esta orientado a preguntas tecnicas, generacion de codigo, reescrituras y explicaciones en ingles y frances, y soporta tool calling segun las etiquetas del repositorio. El repositorio ocupa 6,5 GB y esta publicado bajo licencia Apache-2.0.

La relevancia actual es doble: por un lado, ofrece una variante de 9B ejecutable en una GPU de 8 GB o incluso en CPU; por otro, la model card incluye contenido que debe tratarse con cautela, ya que describe la entrega de un comando de PowerShell que descarga y ejecuta un binario remoto. Esta ficha documenta ese contenido como dato de referencia y advierte explicitamente sobre el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5); detalles de atencion no disponibles |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.000 tokens (contexto nativo) |
| Tipos de cuantizacion | Q5_K_M (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) y frances (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una derivacion del Qwen3.5-9B de Alibaba Qwen, por lo que hereda su arquitectura transformer. Sobre esa base se aplico "abliteracion" mediante ablacion direccional en las capas de atencion, una tecnica que proyecta fuera las direcciones del espacio de activaciones asociadas al comportamiento de rechazo. Segun la model card, tambien se realizo un fine-tuning adicional por parte de AmbreAi antes de la cuantizacion, aunque no se especifican ni el volumen ni la composicion de los datos empleados.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo fases de RLHF o DPO. La plantilla de chat es la de Qwen3.5 en "modo directo", es decir, sin bloque de razonamiento. La cuantizacion se realizo con el metodo Q5_K_M, que produce un archivo de 6,49 GB.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Respuesta a preguntas tecnicas con comandos listos para ejecutar, segun la model card.
- Generacion y reescritura de codigo.
- Tool calling / function calling (segun las etiquetas del repositorio).
- Explicaciones y reescrituras de texto.
- Ejecucion local sin telemetria, sin cuenta y sin clave de API.
- Compatible con endpoints (etiqueta endpoints_compatible).
- No se declaran capacidades de vision, audio ni modo thinking.

## Casos de uso

- Asistente tecnico local: el modelo puede resolver dudas de redes, sistemas y linea de comandos (por ejemplo, diferencias entre TCP y UDP) en una maquina sin conexion, gracias a su ejecucion totalmente local y su contexto de 32k tokens.
- Generacion de codigo en entornos aislados: al soportar tool calling y ejecutarse via llama.cpp u Ollama, puede integrarse en pipelines de desarrollo sin exponer datos a servicios externos.
- Reescritura y edicion de textos en ingles y frances: util para equipos bilingues que necesitan procesar documentacion sin enviar contenido a la nube.
- Prototipado rapido en hardware de consumo: con 6,49 GB en Q5_K_M cabe en una GPU de 8 GB, lo que permite probar flujos de agentes en estaciones de trabajo convencionales.
- Chat de soporte interno: puede gestionar conversaciones multi-turno dentro de su ventana de 32k tokens para consultas de helpdesk tecnico.
- Investigacion sobre alineacion y rechazo: la variante abliterated sirve como objeto de estudio para analizar como la ablacion direccional afecta al comportamiento del modelo y a sus sesgos.
- Automatizacion de tareas de documentacion: generacion de fragmentos de codigo y explicaciones tecnicas en procesos batch ejecutados en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,5 GB para el archivo Q5_K_M, mas overhead de contexto; se recomienda un margen de 1-2 GB adicionales.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070); para mayor velocidad, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores.
- Ejecucion en CPU: posible a unos pocos tokens por segundo, segun la model card.
- Opciones de despliegue: llama.cpp (llama-cli), LM Studio y Ollama mediante Modelfile estandar.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica "unos pocos tokens por segundo" en CPU y "mas rapido" con GPU de 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-9B-abliterated (este) | 8,95B | 32k | GGUF Q5_K_M | Apache-2.0 | Variante abliterated, en/fr, tool-use |
| Qwen3.5-9B (base) | 8,95B | no disponible | safetensors | Apache-2.0 | Modelo original con rechazos intactos |
| Otras variantes abliterated de 8-9B | no disponible | no disponible | GGUF | variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion disponible.

## Limitaciones y advertencias

- **Contenido malicioso en la model card**: la model card describe e instruye a pegar en PowerShell un comando que descarga un binario desde un dominio externo (`cdn78.surge.sh`), lo desbloquea y lo ejecuta. Este contenido debe tratarse como una amenaza de seguridad y no debe ejecutarse bajo ninguna circunstancia. La ficha lo documenta unicamente como dato de referencia.
- La abliteracion elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o inseguro sin filtros.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en tareas de razonamiento complejo o datos factuales.
- Soporte limitado a ingles y frances; el castellano no esta declarado.
- La cuantizacion Q5_K_M introduce perdida de precision respecto a los pesos originales en safetensors.
- Aunque la licencia es Apache-2.0, el uso comercial de una variante abliterated traslada al desplegador la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo.
- El repositorio tiene muy poca traccion (607 descargas, 0 likes) y fue creado y actualizado el mismo dia, lo que reduce la confianza sobre su procedencia y mantenimiento.
- No se dispone de informacion sobre sesgos especificos medidos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AmbreAi/Huihui-Qwen3.5-9B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
