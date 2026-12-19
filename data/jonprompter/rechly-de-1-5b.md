# jonprompter/rechly-de-1.5b

## Resumen

Rechly-DE-1.5B es un modelo de lenguaje de 1.543.714.304 parametros publicado por jonprompter, orientado a tareas de contabilidad alemana: facturacion electronica (E-Rechnung, EN 16931, XRechnung 3.0, ZUGFeRD 2.3), preauditoria GoBD y clasificacion contable DATEV SKR03/SKR04. Segun la propia model card, no se trata de un ajuste fino: son los pesos sin cambios de Qwen/Qwen2.5-1.5B-Instruct acompanados de un system prompt largo que define el comportamiento contable. El autor indica que existe un modelo mas reciente, rechly-v6-2b, si bien afinado para la aplicacion Rechly.

El modelo se distribuye en formato GGUF Q4_K_M (fichero de 986 MB) y esta pensado para ejecutarse en local con Ollama, con un consumo de memoria de aproximadamente 2,1 GB usando el contexto por defecto de 32k. La propuesta de valor es la privacidad: ejecucion 100 % en dispositivo sin salida de red, alineada con los principios de proteccion de datos desde el diseno del RGPD.

Su relevancia actual viene del mandato de facturacion electronica en Alemania para 2025/2026 y de la necesidad de herramientas ligeras que asistan en la extraccion y el formateo de datos contables sin enviar informacion fiscal sensible a servicios en la nube. El autor advierte explicitamente de que el rendimiento en tareas contables es bajo en pruebas internas sinteticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k (contexto por defecto en Ollama) |
| Tipos de cuantizacion | GGUF Q4_K_M (986 MB) |
| Idiomas soportados | de, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2.5-1.5B-Instruct, un transformer decoder-only con 1.543.714.304 parametros. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos pertenecen al modelo original de Qwen y no se detallan aqui.

La peculiaridad de esta publicacion es que, segun el propio autor, los pesos no han sido modificados: el comportamiento contable se induce mediante un system prompt extenso incluido en el repositorio (junto con un Modelfile para Ollama). El repositorio tambien incluye herramientas Python independientes del modelo: generador ZUGFeRD, exportador DATEV y herramienta de redondeo. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Extraccion de datos de facturas a JSON estricto a partir de texto libre (text-to-invoice).
- Deteccion de supuestos fiscales alemanes: Kleinunternehmer (par. 19 UStG), Reverse Charge (par. 13b y 3a UStG) y exportacion (par. 4 num. 1a UStG).
- Extraccion de Leitweg-ID para E-Rechnung EN 16931 / XRechnung 3.0 (la exportacion UBL 2.1 XML se realiza con las herramientas Python del repositorio).
- Mapeo a cuentas DATEV SKR03/SKR04 (mas de 30 cuentas; el autor advierte de que algunas estan desactualizadas).
- Preauditoria GoBD (par. 14 Abs. 4) para detectar campos obligatorios ausentes en facturas entrantes.
- Redaccion de cartas de reclamacion de pago (Mahnwesen) en tres niveles.
- Reesquematizacion de lineas de factura B2B para convertir notas informales en textos de posicion profesionales.
- Soporte de conversacion multi-turno via API de Ollama.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de facturas a JSON: el modelo recibe el texto de una factura y devuelve un esquema JSON con importes, fechas y datos fiscales, util para alimentar un ERP sin salida de red.
- Clasificacion contable SKR03/SKR04: se le pide categorizar gastos (por ejemplo, comidas de negocios) y devuelve la cuenta sugerida, como asistente de primer nivel para gestores.
- Preauditoria GoBD de facturas entrantes: comprueba si faltan campos obligatorios antes de archivarlas, reduciendo el trabajo manual de revision.
- Redaccion de cartas de reclamacion de pago: genera borradores de Mahnwesen en tres niveles a partir de los datos basicos de la deuda.
- Generacion de borradores de factura para autonomos y pequenas empresas: convierte una descripcion informal en lineas de factura formales en aleman.
- Despliegue en entornos con requisitos estrictos de RGPD: al ejecutarse en local con Ollama y sin trafico de red, encaja en escenarios donde no se permite enviar datos fiscales a la nube.
- Asistencia en la preparacion de E-Rechnung: extrae datos y sugiere el tipo fiscal aplicable, que luego se valida con las herramientas Python del repositorio para generar ZUGFeRD o exportaciones DATEV.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Tareas de la app Rechly (prueba sintetica interna) | 29 de 203 correctas (14 %) | Suite interna sintetica; no es una auditoria oficial |
| Comparacion con rechly-v6-2b | 185 de 203 | Modelo mas reciente y afinado |
| Velocidad de generacion | ~73 tokens/s | Medido en Apple M1 Pro |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor aclara que las cifras reportadas provienen de pruebas sinteticas internas del proyecto.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2,1 GB en Ollama con el contexto por defecto de 32k; el fichero GGUF Q4_K_M ocupa 986 MB.
- GPU recomendadas: no se especifican; el autor solo reporta mediciones en Apple M1 Pro (~73 tokens/s). No indica pruebas en VPS ni en equipos de gama baja.
- Cabe en GPU de consumo: si, con 2-4 GB de VRAM disponibles; se puede ejecutar en CPU.
- Opciones de despliegue: Ollama (soportado y documentado con Modelfile), llama.cpp y cualquier runtime compatible con GGUF; no se mencionan vLLM ni TGI.
- Latencia y throughput: ~73 tokens/s en Apple M1 Pro; sin datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas Rechly | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rechly-DE-1.5B | 1,54 B | 32k | 29/203 (14 %) | Apache 2.0 | GGUF en Hugging Face |
| rechly-v6-2b | no disponible | no disponible | 185/203 | no disponible | Hugging Face (autor) |
| rechly-de-3b | no disponible | no disponible | no disponible | solo investigacion, sin uso comercial | Hugging Face (autor) |
| rechly-de-0.5b | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (autor) |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32k | no aplica (sin prompt contable) | Apache 2.0 | Hugging Face (Qwen) |

La comparativa con modelos de otras familias orientados a contabilidad alemana no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en tareas contables: solo 29 de 203 tareas correctas (14 %) en la suite interna; el autor recomienda verificar cada respuesta.
- No es un modelo afinado: los pesos son identicos a Qwen2.5-1.5B-Instruct; el comportamiento depende del system prompt y puede degradarse fuera de ese contexto.
- Riesgo de alucinacion en datos fiscales: importes, cuentas SKR y tipos impositivos pueden ser incorrectos; algunas cuentas publicadas estan desactualizadas segun el autor.
- No constituye asesoramiento fiscal: el autor excluye explicitamente su uso como sustituto de un Steuerberater (StBerG / RDG).
- Idiomas limitados a aleman e ingles; no se garantiza calidad en otras lenguas.
- Cumplimiento RGPD: la ejecucion local favorece la proteccion de datos, pero la responsabilidad legal recae en el responsable del tratamiento (Art. 4(7) RGPD).
- Benchmarks internos y sinteticos: no equivalen a una auditoria gubernamental ni a una certificacion de terceros.
- Marcas de terceros: DATEV y ZUGFeRD son marcas registradas; el proyecto no esta afiliado ni respaldado por DATEV eG ni FeRD.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines automatizados complejos.
- Existe un modelo mas reciente (rechly-v6-2b) con mejor rendimiento reportado; para nuevos proyectos conviene evaluarlo.

## Enlaces

- Hugging Face: https://huggingface.co/jonprompter/rechly-de-1.5b
- Repositorio GitHub: https://github.com/myaxyo/rechly_llm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo mas reciente: https://huggingface.co/jonprompter/rechly-v6-2b
- Variante 3B: https://huggingface.co/jonprompter/rechly-de-3b
- Variante 0.5B: https://huggingface.co/jonprompter/rechly-de-0.5b
- Sitio del proyecto: https://rechly.de
