# faradailab/guard-mica-v0.5

## Resumen

FaradAiGuard Mica v0.5-4B es un modelo de decisión de seguridad (SLM, *small language model*) de tipo *System 1*, diseñado para gobernar las llamadas a herramientas que realizan agentes de IA. Lo desarrolla FaradAiLab y se distribuye en formato GGUF cuantizado Q4_K_M, con un `Modelfile` preconfigurado que impone un *system prompt* y una gramática GBNF estricta. Su función no es conversacional generalista, sino clasificar cada invocación de herramienta de un agente como permitida (`ALLOW`) o bloqueada (`BLOCK`), devolviendo además una puntuación de riesgo, una justificación técnica y, cuando procede, un identificador CWE.

El modelo parte de `mradermacher/Mica-v0.5-4B-GGUF`, una cuantización GGUF del modelo Mica v0.5 de 4B parámetros con *backbone* Qwen. Sobre esa base, FaradAiLab ha añadido la capa de política de seguridad y el esquema de salida JSON validado por gramática, de modo que el modelo no puede emitir texto libre: la decodificación queda restringida a las cuatro claves del esquema. Con 4.326.350.848 parámetros totales y un repositorio de 2,8 GB, está pensado para ejecutarse en local con Ollama sin compilación ni configuración adicional.

Su relevancia actual es doble. Por un lado, aborda un problema real de los sistemas agénticos en producción: la necesidad de un punto de control determinista y de baja latencia entre el plan del agente y la ejecución de herramientas con efectos secundarios. Por otro, demuestra un patrón de empaquetado —modelo base cuantizado más gramática de salida más prompt de sistema embebido— que reduce la superficie de error de un clasificador de seguridad desplegado en el borde. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone Qwen (modelo base Mica v0.5-4B); detalles de capas y atención no disponibles |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo `guard-mica-v0.5.Q4_K_M.gguf`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (distribucion principal); pesos safetensors contabilizados en el repo (4.326.350.848 parametros) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el modelo base es Mica v0.5-4B, con *backbone* Qwen, y de que el autor lo describe como un modelo de decisión de "System 1": una clasificación rápida e intuitiva, en contraposición a un razonamiento deliberativo multi-paso. El pipeline declarado en Hugging Face no está disponible, y la model card no especifica número de capas, dimensión oculta, tipo de atención ni configuración de cabezas.

Tampoco se documentan los datos de entrenamiento: no se indica el número de tokens, la composición del corpus, ni si hubo fases de RLHF, DPO o ajuste supervisado específico para la tarea de seguridad. La innovación técnica destacable que sí está documentada es el empaquetado: un `Modelfile` de Ollama que fija el *system prompt* y una gramática GBNF que restringe la decodificación al esquema JSON de cuatro campos (`verdict`, `risk_score`, `reason`, `cwe`). Esto convierte al modelo en un clasificador con salida estructurada garantizada, lo que simplifica su integración en pipelines que necesitan parsear la decisión sin tolerancia a texto espurio.

## Capacidades

- Clasificación de decisiones de seguridad sobre invocaciones de herramientas de agentes: emite `ALLOW` o `BLOCK` con puntuación de riesgo entre 0.0 y 1.0.
- Salida JSON estricta validada por gramática GBNF: el modelo no puede generar texto fuera del esquema definido.
- Justificación técnica breve en el campo `reason`, orientada a auditoría y depuración de políticas.
- Mapeo a identificadores CWE cuando la decisión lo requiere, lo que facilita la trazabilidad con catálogos de vulnerabilidades.
- Ejecución local vía Ollama con un solo comando (`ollama run hf.co/faradailab/guard-mica-v0.5:latest`), sin compilación ni configuración manual.
- Compatibilidad declarada con *endpoints* (etiqueta `endpoints_compatible` en Hugging Face), lo que sugiere despliegue como servicio HTTP.
- Capacidad conversacional declarada en los metadatos del modelo, aunque la tarea principal es la clasificación de políticas.
- No se documentan capacidades de visión, audio, tool calling propio ni modo de razonamiento extendido.

## Casos de uso

- Gobernanza de llamadas a herramientas en agentes autónomos: antes de que el agente ejecute una herramienta (por ejemplo, una consulta SQL o una llamada a una API externa), el orquestador envía la acción a guard-mica-v0.5 y solo procede si el veredicto es `ALLOW`. La salida JSON estricta permite integrarlo como middleware sin lógica de parseo frágil.
- Pasarela de seguridad para agentes de código: en un pipeline donde un agente genera y aplica parches, el guard evalúa cada operación de escritura o comando de shell y bloquea las que puntúa como riesgo alto, adjuntando el CWE correspondiente para el registro de auditoría.
- Cumplimiento y trazabilidad: el campo `reason` y el `risk_score` numérico permiten registrar cada decisión con una justificación legible, lo que facilita revisiones posteriores y evidencias para auditorías de seguridad.
- Filtrado previo de prompts y acciones en asistentes corporativos: desplegado en local con Ollama, actúa como primera línea de defensa de baja latencia antes de que la petición llegue a un modelo mayor, reduciendo coste y exposición de datos.
- Entornos con requisitos de soberanía del dato: al ejecutarse íntegramente en infraestructura propia con un GGUF de 2,8 GB, es apto para organizaciones que no pueden enviar decisiones de seguridad a APIs externas.
- Pruebas de regresión de políticas de seguridad: al ser determinista en su esquema de salida, sirve para construir suites de evaluación que verifiquen que un cambio de política no altera veredictos esperados sobre un conjunto de acciones de referencia.
- Prototipado rápido de guardarraíles: el comando único de Ollama permite validar la viabilidad de un guardarraíl basado en modelo en cuestión de minutos, antes de invertir en un despliegue con vLLM o TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2,8 GB, por lo que la inferencia cabe holgadamente en GPUs con 4 GB o más de VRAM; con offload a CPU es viable en sistemas con 8 GB de RAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegues de alta concurrencia, una A100 o H100 permitiría servir muchas instancias en paralelo, aunque el tamaño del modelo no las hace necesarias.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer con al menos 4 GB de VRAM.
- Opciones de despliegue: Ollama (soporte oficial vía `hf.co/faradailab/guard-mica-v0.5`), llama.cpp al ser GGUF, y servidores compatibles con endpoints según la etiqueta `endpoints_compatible`. vLLM y TGI requerirían pesos en safetensors y no están documentados para esta distribución.
- Latencia y throughput estimados: no disponibles. Por el tamaño (4B en Q4_K_M) y la tarea de clasificación de System 1, cabe esperar latencias bajas, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| faradailab/guard-mica-v0.5 | 4,3B | no disponible | GGUF Q4_K_M | Apache 2.0 | Guardarraíl de seguridad con salida JSON estricta |
| mradermacher/Mica-v0.5-4B-GGUF (modelo base) | 4B | no disponible | GGUF | no disponible en la informacion | Modelo base generalista cuantizado |
| Alternativas de clasificacion de seguridad | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con otros modelos de guardarraíl de la misma categoría. La comparación más directa es con su propio modelo base, del que se diferencia por el empaquetado de política y la gramática de salida.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluación de equidad; al ser un clasificador de seguridad, los falsos positivos y falsos negativos tienen impacto operativo directo y no se han publicado tasas de error.
- Riesgo de alucinación en el campo `reason`: aunque el esquema JSON está garantizado por gramática, la justificación textual puede ser plausible pero incorrecta; debe tratarse como indicio, no como prueba.
- Longitud de contexto no disponible: se desconoce cuánta información de la llamada a la herramienta puede evaluar el modelo, lo que limita el diseño de prompts de gobernanza con payloads grandes.
- Idiomas no declarados: no hay garantía de comportamiento correcto fuera del inglés, y la justificación técnica podría degradarse en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (`mradermacher/Mica-v0.5-4B-GGUF`) tiene licencia no especificada en la información disponible; conviene verificar la cadena de licencias antes de un despliegue comercial.
- El modelo está empaquetado para Ollama con un `Modelfile` que fija el *system prompt*; modificar ese prompt o la gramática puede alterar el comportamiento de forma no documentada.
- Con 147 descargas y 0 *likes* en el momento de la consulta, la validación por parte de la comunidad es muy limitada; no debe tratarse como un componente de seguridad maduro sin evaluación propia.
- La fecha de creación del repositorio (2026-10-29) y la de actualización (2026-11-03) indican un artefacto muy reciente, con escaso historial de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/faradailab/guard-mica-v0.5
- Repositorio del proyecto: https://github.com/FaradAiLab/FaradAiGuard
- Modelo base: https://huggingface.co/mradermacher/Mica-v0.5-4B-GGUF
