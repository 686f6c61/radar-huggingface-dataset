# Eurdem/Defne-Bilge-9B-GGUF

## Resumen

Defne-Bilge-9B-GGUF es la distribucion en formato GGUF del modelo Defne-Bilge-9B, un asistente conversacional orientado al turco (turco primero, con soporte de ingles) desarrollado por el usuario Eurdem y derivado por ajuste fino de Bilge-9B-Base, modelo base creado por TUBITAK BILGEM. El paquete GGUF permite ejecutar el modelo en llama.cpp, Ollama y LM Studio sin necesidad de infraestructura GPU de datacenter, con cinco niveles de cuantizacion que van de 4,5 GB a 9,6 GB en disco.

El modelo tiene 9.031.693.312 parametros (aproximadamente 9B) y una ventana de contexto operativa de 8.192 tokens segun el ejemplo de uso documentado en la model card. Sus rasgos diferenciales son el soporte nativo de tool calling (function calling) mediante plantilla de chat embebida con `--jinja` y un modo de razonamiento opcional ("thinking mode") activable por peticion o mediante la etiqueta `/think` al final del mensaje.

La relevancia de esta ficha radica en que ofrece una alternativa de pesos abiertos y ejecutable localmente para casos de uso en turco con llamadas a herramientas, un nicho con pocas opciones de 9B cuantizables y con contexto suficiente para agentes multi-paso. La licencia es la Bilge Community License 1.0, propiedad de TUBITAK BILGEM, con condiciones de uso comercial que deben revisarse antes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla en la informacion disponible) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo oficial de llama-server) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (Bilge Community License 1.0, TUBITAK BILGEM) |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |
| Modelo base | Eurdem/Defne-Bilge-9B |
| Modelo de origen | Bilge-9B-Base (TUBITAK BILGEM) |
| Tamano del repositorio | 33,5 GB (incluye todas las cuantizaciones) |
| Plantilla de chat | Embebida en los GGUF (incluye tools y thinking) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Bilge-9B-Base ni los detalles de su entrenamiento. Por el conteo de parametros (9.031.693.312) y por el formato de despliegue (GGUF con plantilla Jinja y soporte de tool calling), se trata de un transformer decoder-only de la familia de los modelos densos de 9B, pero no hay informacion disponible en los materiales proporcionados sobre tipo de atencion, numero de capas, dimension oculta ni uso de tecnicas como GQA, RoPE o decodificacion especulativa.

Respecto al entrenamiento, la informacion disponible solo indica que Defne-Bilge-9B es un ajuste fino (fine-tune) de Bilge-9B-Base realizado por Eurdem, y que esta version GGUF es la cuantizacion de esos pesos. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF, DPO o SFT supervisado. Tampoco se detalla el procedimiento de cuantizacion (herramienta, calibracion, metodo de imatrix u otros). El modo de razonamiento opcional y el soporte de tool calling sugieren que el ajuste fino incluyo datos conversacionales con llamadas a funciones y trazas de razonamiento, pero se trata de una inferencia no confirmada en la documentacion.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Tool calling / function calling mediante plantilla de chat Jinja embebida; requiere `--jinja` en llama.cpp.
- Modo de razonamiento opcional ("thinking mode"), activable con `"chat_template_kwargs": {"enable_thinking": true}` en la peticion o anadiendo `/think` al final del mensaje.
- Capacidad declarada de razonamiento multi-paso y uso de agentes, derivada del soporte de tool calling y del modo de pensamiento.
- Capacidad bilingue turco-ingles, con orientacion "Turkish-first" segun la model card.
- Compatibilidad con endpoints de inferencia estandar (tag `endpoints_compatible` en el Hub).
- No se declaran capacidades de vision, audio, generacion de imagen ni matematica avanzada en la informacion disponible.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno con hasta 8.192 tokens de contexto, suficiente para historiales extensos y politicas de empresa, y su sesgo Turkish-first lo hace adecuado para mercados turcoparlantes.
- Agentes con acceso a herramientas en produccion: mediante tool calling con `--jinja`, puede invocar APIs (consultas a bases de datos, calendarios, sistemas de ticketing) en cadenas de razonamiento multi-paso.
- Asistentes de razonamiento con trazas verificables: el modo thinking permite obtener cadenas de razonamiento antes de la respuesta final, util en tareas de clasificacion, extraccion o analisis que requieren justificacion.
- Despliegue en local o edge: las cuantizaciones Q4_K_M (5,5 GB) y Q3_K_M (4,5 GB) permiten ejecutar el modelo en portatiles con 8-16 GB de RAM o en GPUs de consumo, sin depender de la nube.
- Prototipado rapido con Ollama o LM Studio: la plantilla de chat embebida y el comando `ollama run hf.co/Eurdem/Defne-Bilge-9B-GGUF:Q4_K_M` permiten poner en marcha un asistente turco con herramientas en minutos.
- Traduccion y asistencia bilingue turco-ingles: el modelo puede usarse para tareas de traduccion, resumen o reescritura entre ambos idiomas, aunque no se han publicado benchmarks que cuantifiquen su calidad.
- Chat de soporte tecnico con contexto de codigo o documentacion: la ventana de 8.192 tokens permite incluir fragmentos de manuales o ficheros de configuracion junto con la pregunta del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explicitamente a la ficha del modelo base (Eurdem/Defne-Bilge-9B) para consultar los resultados de pruebas, pero esos datos no se incluyen en los materiales proporcionados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun la cuantizacion (tamano de fichero mas overhead de contexto y KV cache):
  - Q8_0: 9,6 GB de pesos; ~11-12 GB en total con contexto de 8K.
  - Q6_K: 7,4 GB de pesos; ~9-10 GB en total.
  - Q5_K_M: 6,4 GB de pesos; ~8-9 GB en total.
  - Q4_K_M: 5,5 GB de pesos; ~7-8 GB en total.
  - Q3_K_M: 4,5 GB de pesos; ~6-7 GB en total.
- GPU recomendadas: no se especifican en la documentacion. Por tamano, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090 (con Q4_K_M o Q6_K), y en GPUs de datacenter como A100, H100 o L40S si se busca mayor throughput.
- Cabe en GPU de consumo: si, con Q4_K_M o Q3_K_M en tarjetas de 8-12 GB; Q8_0 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (`ollama run hf.co/Eurdem/Defne-Bilge-9B-GGUF:Q4_K_M`), LM Studio. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de una lista de alternativas comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos densos de ~9B en formato GGUF, pero los valores de rendimiento no estan disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Defne-Bilge-9B-GGUF | ~9B | 8.192 tokens (ejemplo de uso) | bilge-community-1.0 | GGUF (Q8_0 a Q3_K_M) | no disponible |
| Eurdem/Defne-Bilge-9B (base) | ~9B | no disponible | bilge-community-1.0 | safetensors (no confirmado) | no disponible |
| Bilge-9B-Base (TUBITAK BILGEM) | ~9B | no disponible | bilge-community-1.0 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo Turkish-first, su comportamiento en otros idiomas distintos del turco y el ingles no esta evaluado.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks publicados que midan fidelidad factual.
- Limitaciones de contexto: la ventana documentada en el ejemplo es de 8.192 tokens; no se confirma si el modelo soporta contextos mayores.
- Restricciones de licencia: la licencia bilge-community-1.0 es propiedad de TUBITAK BILGEM y remite a https://bilge.gov.tr/license; las condiciones de uso comercial deben revisarse antes de produccion. "Tubitak Bilge" es marca registrada de TUBITAK BILGEM y el termino "Bilge" en el nombre solo indica el origen del modelo.
- Aviso de no afiliacion: la model card aclara que este modelo no es una version oficial de TUBITAK BILGEM ni esta aprobado o respaldado por dicha institucion.
- Tool calling: requiere `--jinja` en llama.cpp; sin esa bandera, el soporte de herramientas no funciona correctamente.
- Modo thinking: es opcional y su calidad no esta evaluada en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion ni de validacion por la comunidad.
- La model card no documenta el procedimiento de cuantizacion ni la perdida de calidad esperada en Q3_K_M y Q4_K_M.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Eurdem/Defne-Bilge-9B-GGUF
- Modelo base (fine-tune completo): https://huggingface.co/Eurdem/Defne-Bilge-9B
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
- Fichero de licencia en el repositorio: LICENSE
- Politica de marca: TRADEMARK.md
- Modelo de origen Bilge-9B-Base (TUBITAK BILGEM): no se proporciona enlace en la informacion disponible.
