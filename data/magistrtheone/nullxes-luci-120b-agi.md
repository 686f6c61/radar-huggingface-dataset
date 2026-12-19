# MagistrTheOne/NULLXES-LUCI-120B-AGI

## Resumen

NULLXES LUCI 120B AGI, tambien conocido como THE LIGHTBRINGER, es un modelo de lenguaje de pesos abiertos desarrollado por NULLXES GROUP (fundado por Maxim Olegovich Onyushko) y publicado en diciembre de 2026. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 120.095.325.648 parametros totales, construido sobre la clase `GptOssForCausalLM` de Transformers y derivado del checkpoint NULLXES KLAREN 4E ZUM 30B mediante una expansion de expertos de 48 a 198 por capa.

El modelo esta orientado a razonamiento, ingenieria de software, analisis tecnico, resolucion de problemas asistida por herramientas y flujos de trabajo agente multi-paso. Incorpora un protocolo de sistema propio (System Protocol V3.1), compatibilidad nativa con el formato Harmony de GPT-OSS y un runtime externo de ejecucion de agentes (Agent Core V1.0) con 18 herramientas registradas.

Su relevancia actual radica en la combinacion de una ventana de contexto maxima de 131.072 posiciones (con atencion deslizante alternada y escalado RoPE YaRN), soporte nativo de tool calling y function calling, y un formato de chat Harmony que facilita la integracion con runtimes de agentes. La licencia es la NULLXES Community License v1, una licencia "other" no estandar que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM, Mixture of Experts (MoE) |
| Parametros totales | 120.095.325.648 |
| Parametros activos | no disponible (4 expertos seleccionados por token y capa de 198) |
| Longitud de contexto | 131.072 posiciones maximas; contexto inicial 4.096; ventana deslizante de 128 |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | nullxes-community-license-v1 (license: other) |
| Formato de pesos | Safetensors (25 shards, 411 tensores, 223,70 GiB en BF16) |

Datos arquitectonicos adicionales: 24 capas de transformer, 198 expertos por capa (4.752 instancias totales), 4 expertos seleccionados por token y capa, hidden size de 2.880, intermediate size de 2.880, 64 cabezas de atencion, 8 cabezas key-value, dimension de cabeza de 64, vocabulario de 201.088 tokens, atencion alternada deslizante y completa, RoPE con YaRN (factor 32, theta 150.000).

## Arquitectura y entrenamiento

LUCI emplea una arquitectura transformer de tipo Mixture of Experts con 24 capas y 198 expertos por capa, de los cuales se activan 4 por token y capa. La atencion alterna capas de atencion deslizante (ventana de 128) con capas de atencion completa, y utiliza RoPE con escalado YaRN (factor 32, theta 150.000) para extender la longitud de contexto hasta 131.072 posiciones. El vocabulario es de 201.088 tokens.

El modelo se obtiene expandiendo el checkpoint NULLXES KLAREN 4E ZUM 30B (30.474.330.048 parametros, 48 expertos por capa) a 198 expertos por capa, lo que anade 89.620.995.600 parametros, 150 expertos adicionales por capa y 3.600 instancias de experto nuevas, con 144 tensores expandidos y 267 tensores sin cambios. Los valores de parametros originales se preservan bit a bit y los expertos adicionales se inicializan de forma determinista a partir de expertos existentes. La configuracion inicial del router impide seleccionar los expertos nuevos durante la inferencia base; la activacion, sincronizacion, especializacion y entrenamiento adicional de esos expertos son etapas de desarrollo separadas. La propia model card advierte de que el aumento del numero de parametros no establece por si solo un aumento equivalente de capacidades aprendidas. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con soporte de mensajes de sistema, desarrollador, usuario y asistente.
- Razonamiento con tres modos de esfuerzo configurables: INSTANT (bajo, presupuesto de 256 tokens), THINK (medio, 384 tokens) y MAX (alto, 512 tokens), segun los perfiles del protocolo de sistema.
- Soporte nativo de tool calling y function calling mediante el formato Harmony: declaraciones de funciones, argumentos JSON, llamadas secuenciales y canal de respuesta de herramienta.
- Canales diferenciados de analisis, comentario y salida final dentro del protocolo Harmony.
- Ejecucion agente multi-paso con el runtime Agent Core V1.0, que incluye 18 herramientas registradas, validacion de JSON Schema, descubrimiento dinamico de herramientas, memoria persistente, planificacion, registro de ejecucion y confirmacion de permisos.
- Herramientas disponibles: calculadora aritmetica, busqueda web con URLs y fragmentos, y operaciones de sistema de archivos (listado de directorios, lectura UTF-8, escritura con control de permisos y busqueda de contenido en el espacio de trabajo), entre otras del total de 18.
- Ciclo operativo definido: OBSERVE, UNDERSTAND, PLAN, EXECUTE, VERIFY, EVALUATE, ADAPT.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Agentes autonomos multi-paso: el modelo puede orquestar tareas largas combinando planificacion, llamadas secuenciales a herramientas y verificacion de resultados gracias al runtime Agent Core y al ciclo operativo definido en el protocolo de sistema.
- Ingenieria de software asistida: con soporte de function calling y herramientas de sistema de archivos (lectura, escritura, busqueda de contenido), puede integrarse en flujos de edicion de codigo y revision de repositorios dentro de un espacio de trabajo controlado.
- Investigacion y analisis tecnico con busqueda web: la herramienta `web_search` devuelve URLs y fragmentos, lo que permite construir pipelines de investigacion que citan fuentes en lugar de depender solo del conocimiento parametrico.
- Atencion al cliente automatizada: la ventana de contexto de hasta 131.072 posiciones y el soporte de conversaciones multi-turno con roles diferenciados permiten gestionar hilos largos con historial extenso.
- Automatizacion de calculo y verificacion: la herramienta `calculator` y los modos de razonamiento con presupuesto de tokens permiten tareas aritmeticas verificables dentro de flujos agenticos.
- Integracion en runtimes compatibles con Harmony: al validar los siete tokens especiales de Harmony y el SDK `openai-harmony` 0.0.8, el modelo puede desplegarse en infraestructuras que ya hablan ese formato de respuesta sin adaptadores personalizados.
- Planificacion de horizonte largo: el protocolo incluye secciones especificas de agencia autonoma y planificacion de largo horizonte, adecuadas para tareas que requieren mantener estado y memoria persistente entre pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 223,70 GiB solo de pesos (25 shards, 411 tensores), mas overhead de activaciones y cache KV; no cabe en GPUs de consumo.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano de pesos en BF16 se requiere un nodo multi-GPU de clase centro de datos (varias A100/H100 de 80 GB) o cuantizacion agresiva no documentada.
- Cabe en consumer GPU: no en BF16; no se documentan cuantizaciones (GGUF, AWQ, GPTQ) que permitan reducir el footprint.
- Opciones de despliegue: la model card solo indica `transformers` como libreria; no se documentan vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` aparece en los metadatos del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el propio checkpoint base sirve de comparacion interna:

| Modelo | Parametros | Capas | Expertos/capa | Expertos activos | Contexto | Licencia |
|---|---:|---:|---:|---:|---:|---|
| NULLXES KLAREN 4E ZUM 30B | 30.474.330.048 | 24 | 48 | 4 | no disponible | no disponible |
| NULLXES LUCI 120B AGI | 120.095.325.648 | 24 | 198 | 4 | 131.072 | nullxes-community-license-v1 |

No se identifican en la informacion disponible alternativas externas de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El aumento de parametros de 30B a 120B se debe a una expansion de expertos; la model card advierte explicitamente de que el numero de parametros no implica un aumento equivalente de capacidades aprendidas.
- Los expertos anadidos se inicializan de forma determinista a partir de expertos existentes y el router inicial impide seleccionarlos durante la inferencia base; su activacion, sincronizacion, especializacion y entrenamiento adicional son etapas separadas no completadas segun la informacion disponible.
- No se documentan datos de entrenamiento, composicion del dataset ni procesos de alineacion (RLHF/DPO), lo que impide evaluar sesgos conocidos.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks publicados.
- Idiomas soportados: no disponible, lo que limita la evaluacion de cobertura multilingue.
- Licencia NULLXES Community License v1 (license: other): no es una licencia open source estandar; deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de produccion.
- El footprint de pesos en BF16 (223,70 GiB) exige infraestructura multi-GPU de centro de datos; no se documentan cuantizaciones para reducir requisitos.
- Los presupuestos de tokens de los modos de razonamiento (256/384/512) son ajustes de perfil del sistema; el comportamiento real depende del runtime de inferencia.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-19), lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/MagistrTheOne/NULLXES-LUCI-120B-AGI
- Modelo base: https://huggingface.co/MagistrTheOne/NULLXES-KLAREN-4E-ZUM-30B
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/MagistrTheOne/NULLXES-LUCI-120B-AGI/blob/main/LICENSE
- Contacto indicado en la model card: ceo@nullxes.com
