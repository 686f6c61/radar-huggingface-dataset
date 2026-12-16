# 0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF

## Resumen

Dem-Bilge-9B-Instruct-TR-GGUF es la version cuantizada en formato GGUF del modelo de chat en turco Dem-Bilge-9B-Instruct-TR, publicado por el usuario 0smanturgut. Se trata de un ajuste fino (fine-tuning) de tipo instructivo derivado de Bilge-9B-Base, un modelo base de 9.000 millones de parametros desarrollado por TUBITAK BILGEM y liberado publicamente. El modelo esta disenado especificamente para conversacion en turco y se distribuye como un unico archivo Q4_K_M de 5,5 GB, pensado para ejecutarse en local con llama.cpp u Ollama.

La relevancia de esta ficha radica en que cubre un nicho poco atendido: asistentes conversacionales abiertos y nativos en turco, ejecutables en hardware de consumo. El modelo incorpora la plantilla de chat de Dem directamente en el archivo GGUF, de modo que no requiere configuracion adicional, y declara un contexto recomendado de 16.384 tokens (hasta 40.960 como maximo). Es un trabajo independiente, no oficial, sin aprobacion ni afiliacion con TUBITAK o TUBITAK BILGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Bilge-9B-Base); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 (aproximadamente 9,03 mil millones) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens recomendado; maximo 40.960 |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License) |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 9.000 millones de parametros, ajustado a partir de Bilge-9B-Base (modelo base publicado por TUBITAK BILGEM) mediante un proceso de fine-tuning instructivo y conversacional. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos figuran como no disponibles en la informacion proporcionada.

La innovacion practica de esta version concreta es el empaquetado: el archivo GGUF incluye la plantilla de chat de Dem embebida, junto con archivos `template` y `params` que Ollama consume para aplicar la configuracion recomendada (`temperature=0.6`, `top_p=0.9`, repeticion desactivada). Se utiliza el tokenizador generico `llama-bpe` para mantener compatibilidad con versiones antiguas de llama.cpp y Ollama, lo que puede introducir diferencias de un token respecto al tokenizador original en algunos textos.

## Capacidades

- Generacion de texto conversacional en turco, con identidad de asistente "Dem" cuando no se proporciona mensaje de sistema.
- Razonamiento basico y resolucion de problemas aritmeticos sencillos (el ejemplo de la model card muestra un calculo de descuento paso a paso).
- Explicaciones divulgativas y adaptacion del registro (el ejemplo de la model card explica la fotosintesis en tres frases para un publico infantil).
- Conversacion multi-turno con contexto de hasta 16.384 tokens recomendados.
- Soporte de system prompt personalizado: si el usuario define un mensaje de sistema, el modelo lo respeta.
- Compatibilidad con el endpoint OpenAI `/v1/chat/completions` a traves de llama-server.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno con contexto de 16.384 tokens, suficiente para mantener el historial de una incidencia y las politicas de la empresa en el mismo prompt.
- Asistente educativo en turco: explicaciones adaptadas al nivel del usuario (como el ejemplo de la fotosintesis para un nino de 10 anos), util en plataformas de refuerzo escolar o tutoria.
- Generacion de texto y redaccion en turco: borradores de correos, resumenes y reescritura de parrafos en un entorno de oficina sin conexion a internet.
- Chatbot local en hardware de consumo: ejecutable con Ollama en un equipo con aproximadamente 8 GB de memoria libre (o memoria unificada en Apple Silicon), adecuado para prototipos y demos sin coste de API.
- Procesamiento de documentos en turco con contexto largo: con hasta 40.960 tokens de contexto maximo, puede resumir o responder preguntas sobre documentos extensos en turco.
- Integracion en pipelines via API compatible con OpenAI: llama-server expone `/v1/chat/completions`, lo que permite sustituir llamadas a APIs comerciales por inferencia local en aplicaciones existentes.
- Calculos cotidianos y asistencia en tareas diarias: descuentos, conversiones y explicaciones paso a paso, como muestra la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB de memoria libre para el archivo Q4_K_M de 5,5 GB (en Apple Silicon se refiere a memoria unificada).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano, una GPU consumer con 8-12 GB de VRAM es suficiente para Q4_K_M.
- Cabe en GPU consumer: si, segun la propia model card (aproximadamente 8 GB libres), aunque no se enumeran modelos concretos.
- Opciones de despliegue: Ollama (`ollama run hf.co/0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF`) y llama.cpp (`llama-server -hf 0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF --jinja -c 16384`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia cualitativa, el modelo se posiciona frente a otros asistentes abiertos de ~9B en turco (como los derivados de Llama o Qwen ajustados al turco), pero no hay cifras verificables para comparar parametros activos, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Dem-Bilge-9B-Instruct-TR-GGUF | 9,03B | 16.384 recomendado (40.960 max.) | bilge-community-1.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de 9B: puede producir informacion erronea y cometer errores en calculos largos; la model card recomienda verificar datos y cuentas importantes.
- Sin acceso a internet: no conoce eventos actuales, precios ni el tiempo.
- La cuantizacion Q4_K_M reduce ligeramente la calidad respecto a los pesos bf16.
- El tokenizador generico `llama-bpe` puede dividir algunos textos con una diferencia de un token respecto al tokenizador original.
- No sustituye el criterio de profesionales en temas de salud, derecho o finanzas.
- Licencia bilge-community-1.0: al distribuir el modelo deben conservarse el aviso "Built with Bilge", el enlace a la licencia, las notificaciones (NOTICE) y las reglas de uso de marca (TRADEMARK.md); revisar el texto completo antes de uso comercial.
- Trabajo independiente: no ha sido probado ni aprobado por TUBITAK, no es una version oficial de Bilge y no esta afiliado a TUBITAK ni a TUBITAK BILGEM.
- Soporte linguistico limitado al turco; no se documentan capacidades multilingues.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF
- Modelo base (instruct): https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR
- Licencia Bilge Community: https://bilge.gov.tr/license
- Demo web (Dem): https://demasistan.com
- Perfil del colaborador merterbak: https://huggingface.co/merterbak
