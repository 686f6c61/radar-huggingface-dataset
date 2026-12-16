# abdullahdogan/Sezgi-Bilge-9B-Instruct-TR-GGUF

## Resumen

Sezgi-Bilge-9B-Instruct-TR-GGUF es la distribucion en formato GGUF del modelo Sezgi-Bilge-9B-Instruct-TR, un modelo de chat y tool calling en turco afinado por el usuario abdullahdogan a partir de Bilge-9B-base, el modelo base desarrollado por TUBITAK BILGEM. El modelo resuelve la necesidad de un asistente conversacional de calidad en turco con soporte de llamada a herramientas, algo poco cubierto por los modelos abiertos habituales, que suelen estar dominados por el ingles y el chino.

El repositorio incluye dos cuantizaciones GGUF (Q8_0 y Q4_K_M) pensadas para ejecucion local con llama.cpp y herramientas compatibles. El modelo tiene 9.031.693.312 parametros (aproximadamente 9B) y una licencia propia, Bilge Community License 1.0, que condiciona el uso comercial. Es relevante ahora porque el ecosistema turco de IA abierta esta empezando a producir modelos propios y este es uno de los primeros ejemplos con soporte explicito de tool calling y plantilla ChatML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bilge-9B-base de TUBITAK BILGEM; detalles en la model card principal) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (9,6 GB) y Q4_K_M (5,5 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se proporcionan detalles de la arquitectura interna en la informacion disponible. El modelo es un fine-tune instructivo de Bilge-9B-base, desarrollado por TUBITAK BILGEM, orientado a conversacion y tool calling en turco. La model card indica que los resultados, el entrenamiento y las debilidades se documentan en la model card del modelo principal (abdullahdogan/Sezgi-Bilge-9B-Instruct-TR), no en este repositorio GGUF.

Un detalle tecnico relevante es que el modelo emplea un tokenizador propio de Bilge (pre-tokenizer `bilge`), que requiere una version de llama.cpp del 12 de diciembre de 2026 o posterior (commit `65c49a2` o mas nuevo). Las versiones anteriores, incluida la release v1.1.1, no reconocen el tokenizador y rechazan el archivo. Las pruebas del autor se realizaron con el modelo sin fusionar en 4 bits NF4; la perdida de calidad de estos GGUF no se midio por separado.

## Capacidades

- Generacion de texto conversacional en turco con plantilla ChatML.
- Tool calling / function calling, con definiciones de herramientas incluidas en la plantilla de chat.
- Razonamiento multi-turno dentro de una conversacion.
- Capacidad de agente en la medida en que el tool calling lo permite.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think no mencionadas).

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo esta afinado para chat multi-turno en turco y puede gestionar conversaciones con un tono natural, aunque la longitud de contexto no esta documentada y habria que validarla antes de desplegarlo.
- Integracion de herramientas en aplicaciones turcas: gracias al soporte de tool calling con ChatML, puede invocar funciones definidas por el desarrollador (consultas a bases de datos, APIs internas) en un pipeline de agentes.
- Ejecucion local en portatil o estacion de trabajo: la cuantizacion Q4_K_M (5,5 GB) permite correr el modelo en GPU de consumo con llama.cpp, util para prototipado sin depender de la nube.
- Chatbot de soporte interno para empresas turcas: al ser un modelo de 9B con licencia comunitaria, se puede desplegar en infraestructura propia con llama-server y exponer una API compatible con OpenAI.
- Generacion de respuestas en turco para formularios y correos: el modelo puede redactar texto en turco de forma controlada, aunque conviene revisar la salida por el riesgo de alucinacion.
- Pruebas de concepto de agentes en turco: sirve para evaluar flujos de tool calling en un idioma distinto del ingles antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo principal para ver resultados, entrenamiento y debilidades.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (5,5 GB) cabe en GPUs de 8 GB; Q8_0 (9,6 GB) requiere al menos 12 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para Q8_0; cualquier GPU de 8 GB o superior para Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores con Q4_K_M; en GPUs de 8 GB con Q4_K_M ajustando el contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con `--jinja --repeat-penalty 1.0`; herramientas que empaqueten llama.cpp deben usar una version del 12 de diciembre de 2026 o posterior.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoria (modelos turcos de ~9B con tool calling) en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como todo modelo de 9B, conviene validar salidas en produccion.
- Limitaciones de idioma: solo turco; no se garantiza un rendimiento correcto en otros idiomas.
- Restricciones de licencia: Bilge Community License 1.0 (https://bilge.gov.tr/license); es una licencia "other" que hay que revisar antes de uso comercial. El modelo deriva de Bilge-9B de TUBITAK BILGEM y no esta afiliado ni respaldado por TUBITAK o BILGEM.
- Repetition penalty: debe mantenerse en 1,0; valores superiores degeneran el turco segun las pruebas del autor.
- Compatibilidad: requiere llama.cpp del 12 de diciembre de 2026 o posterior (commit `65c49a2`); versiones anteriores rechazan el tokenizador.
- Herramientas en llama-server: la pagina web de chat puede enviar sus propias definiciones de herramientas en cada mensaje, lo que alarga el prompt; desactivarlas si las respuestas son lentas o el modelo invoca herramientas no proporcionadas.
- Perdida de calidad de las cuantizaciones GGUF no medida por separado respecto al modelo en 4 bits NF4.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abdullahdogan/Sezgi-Bilge-9B-Instruct-TR-GGUF
- Modelo principal: https://huggingface.co/abdullahdogan/Sezgi-Bilge-9B-Instruct-TR
- Licencia: https://bilge.gov.tr/license
