# automation-bodensee/Wade-E4B-GGUF

## Resumen

Wade-E4B-GGUF es la distribucion en formato GGUF del modelo Wade-E4B, un asistente de IA local orientado a tareas de oficina y gestion de correo electronico, desarrollado por Automation Bodensee. El modelo parte de Gemma 4 E4B (licencia Apache 2.0) y ha sido afinado completamente on-premises sobre un NVIDIA DGX Spark, con un enfoque especifico en el flujo de trabajo de la aplicacion MailSort, aunque segun el autor resulta util fuera de ella.

La variante GGUF incluye dos ficheros: el modelo de lenguaje cuantizado en Q8_0 (7.5 GB, descrito como practicamente sin perdida) y un proyector multimodal F16 (0.9 GB) que habilita el procesamiento de imagenes y PDFs escaneados. El pipeline declarado es image-text-to-text y los idiomas soportados son aleman e ingles.

Este build esta pensado para despliegue local con llama.cpp, LM Studio u Ollama, exponiendo un endpoint compatible con OpenAI en el puerto 8080, que es lo que la aplicacion MailSort consume. La ventana de contexto practica configurada es de 32768 tokens, necesaria para resumenes largos de correo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Gemma 4 E4B); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (configuracion recomendada en llama.cpp y Ollama) |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (proyector de vision mmproj) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 (sujeta a la licencia de Gemma 4) |
| Formato de pesos | GGUF (Q8_0 + mmproj F16) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B, una arquitectura transformer multimodal de Google distribuida bajo Apache 2.0. Sobre esa base, Automation Bodensee ha realizado un afinado especifico para tareas de asistencia de oficina y correo electronico. El entrenamiento se ejecuto integramente on-premises sobre un NVIDIA DGX Spark, lo que implica un control completo sobre los datos utilizados, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta distribucion es el empaquetado en GGUF con soporte de vision mediante un proyector mmproj separado, lo que permite ejecutar tanto el modelo de lenguaje como el procesamiento de imagenes y PDFs escaneados en hardware local. La integracion con llama.cpp incluye la opcion `enable_thinking` en los kwargs de la plantilla de chat, lo que sugiere soporte de etiquetas think para razonamiento explicito, desactivable por defecto.

## Capacidades

- Generacion de texto y asistencia conversacional orientada a tareas de oficina.
- Procesamiento de imagenes y PDFs escaneados mediante el proyector multimodal (image-text-to-text).
- Gestion y clasificacion de correo electronico (integracion nativa con MailSort).
- Resumenes de correo y visiones generales de bandejas de entrada con contexto largo (hasta 32768 tokens).
- Soporte de razonamiento explicito mediante etiquetas think, configurable en la plantilla de chat.
- Capacidades multilingues limitadas a aleman e ingles.
- Compatibilidad con endpoints OpenAI (servidor llama.cpp, `/v1`), lo que facilita su integracion en herramientas existentes.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y enrutado de correo electronico: el modelo puede categorizar mensajes entrantes y dirigirlos a las carpetas o flujos adecuados dentro de MailSort, aprovechando su afinado especifico sobre tareas de correo.
- Resumen de bandejas de entrada extensas: con 32768 tokens de contexto puede procesar hilos largos y generar visiones generales de la bandeja, que es precisamente el escenario que motiva la advertencia sobre el contexto por defecto de Ollama.
- Extraccion de datos de PDFs escaneados: el proyector mmproj F16 permite leer facturas, albaranes o formularios en imagen y convertirlos en texto estructurado para su volcado en sistemas de gestion.
- Asistente de redaccion de respuestas: generacion de borradores de correo en aleman o ingles a partir del contexto del hilo, con tono y formato ajustables.
- Despliegue en entorno on-premises con requisitos de privacidad: al ejecutarse localmente con llama.cpp u Ollama y no requerir conexion a servicios en la nube, es adecuado para empresas que no pueden enviar correo a APIs externas.
- Automatizacion de flujos de oficina en aplicaciones de terceros: gracias al endpoint compatible con OpenAI en `http://localhost:8080/v1`, cualquier herramienta que hable el protocolo OpenAI puede consumirlo sin cambios de codigo.
- Prototipado rapido en LM Studio: la carga conjunta de ambos ficheros en una carpeta permite probar el modelo con vision sin configuracion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 7.5 GB y el proyector F16 0.9 GB; se necesita al menos ~9 GB de VRAM para cargar ambos en GPU, mas el espacio de cache KV para el contexto de 32768 tokens.
- GPU recomendadas: NVIDIA A100, H100 o cualquier GPU con 16 GB o mas de VRAM para el contexto completo. El modelo fue entrenado en un NVIDIA DGX Spark.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas (por ejemplo RTX 4070 Ti Super, RTX 4080, RTX 4090) para contexto completo; con contextos reducidos puede caber en 8-10 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama. La model card proporciona comandos concretos para los tres.
- Parametros de despliegue recomendados: `-ngl 99` para descargar todas las capas en GPU, `-c 32768` para el contexto, `--jinja` para la plantilla de chat y `--chat-template-kwargs '{"enable_thinking":false}'` para desactivar el razonamiento explicito.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wade-E4B-GGUF | no disponible | 32768 | Texto + imagen | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E4B (base) | no disponible | no disponible | Texto + imagen | Apache 2.0 | Pesos originales de Google |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos directamente comparables en la documentacion proporcionada. La comparacion natural es con el modelo base Gemma 4 E4B, del que Wade-E4B hereda arquitectura y capacidades multimodales, anadiendo el afinado especifico para correo y oficina.

## Limitaciones y advertencias

- Idiomas limitados a aleman e ingles; no se declara soporte de castellano ni de otros idiomas.
- El contexto por defecto de Ollama (2-4k tokens) es insuficiente para resumenes largos de correo; es imprescindible configurar `num_ctx 32768`.
- El modelo esta afinado para el dominio de correo y oficina; su rendimiento en tareas generales puede ser inferior al del Gemma 4 E4B base.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fiabilidad ni tasas de error.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 se complementa con la licencia de Gemma 4, cuyos terminos deben revisarse antes de un uso comercial.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy temprana y poca validacion externa.
- La fecha de creacion indicada (2026-12-10) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.
- El soporte de tool calling, agentes y multi-step reasoning no esta documentado y no deberia asumirse en produccion.

## Enlaces

- [Hugging Face: automation-bodensee/Wade-E4B-GGUF](https://huggingface.co/automation-bodensee/Wade-E4B-GGUF)
- [Modelo base: automation-bodensee/Wade-E4B](https://huggingface.co/automation-bodensee/Wade-E4B)
- [Licencia de Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Sitio web de Automation Bodensee](https://automation-bodensee.de)
- [Perfil del autor de entrenamiento: @BrainDelay](https://huggingface.co/BrainDelay)
