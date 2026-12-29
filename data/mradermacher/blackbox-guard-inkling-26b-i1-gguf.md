# mradermacher/BLACKBOX-Guard-Inkling-26B-i1-GGUF

## Resumen
BLACKBOX-Guard-Inkling-26B-i1-GGUF es la version cuantizada en formato GGUF, generada con el metodo imatrix (i1) por el usuario mradermacher, del modelo BLACKBOX-Guard-Inkling-26B de blackboxai-org. Se trata de un modelo de 26.070.385.152 parametros (unos 26,07 mil millones) disenado especificamente para tareas de ciberseguridad y seguridad de agentes: actua como guardrail, auditor de trayectorias de agentes, detector de inyeccion de prompts y pieza de integracion con sistemas SIEM. La model card etiqueta el modelo como "looped-moe", lo que indica una arquitectura de mezcla de expertos con bucles recursivos, aunque los detalles concretos de capas, expertos y parametros activos no se detallan en la informacion disponible.

El modelo esta publicado bajo licencia Apache 2.0, con soporte declarado unicamente para ingles, y cuenta con mas de 7.000 descargas en el Hub, lo que refleja un interes creciente en herramientas de auditoria de agentes ejecutables en local. El repositorio GGUF ocupa 311,6 GB, con variantes que van desde 8,7 GB (IQ1_S) hasta 23,6 GB (Q6_K), lo que permite desplegarlo desde GPUs de consumo hasta servidores con aceleradores profesionales. La version cuantizada por mradermacher se publico el 20 de diciembre de 2026 y se actualizo el 29 de diciembre de 2026.

Al ser un modelo de guardrail orientado a agentes, su relevancia actual radica en que cubre un nicho poco poblado: modelos abiertos que no generan texto conversacional generico, sino que evalúan trayectorias de agentes, detectan ataques de prompt injection y generan alertas compatibles con SIEM. Su formato GGUF permite integrarlo en pipelines locales sin depender de APIs externas, algo critico en entornos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (mezcla de expertos con bucles recursivos), segun etiquetas del Hub; detalles adicionales no disponibles |
| Parametros totales | 26.070.385.152 (aproximadamente 26,07 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix); tambien existen cuantizaciones estaticas en el repo BLACKBOX-Guard-Inkling-26B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base usa formato transformers |

## Arquitectura y entrenamiento
La model card del repositorio cuantizado identifica el modelo base como blackboxai-org/BLACKBOX-Guard-Inkling-26B y lo etiqueta con los terminos "looped-moe", "guardrail", "trajectory-auditing", "prompt-injection", "siem" y "agent-safety". La arquitectura looped MoE implica que el modelo aplica bloques de mezcla de expertos de forma iterativa o recursiva, lo que en principio permite reutilizar parametros a lo largo de varias pasadas de computo. Sin embargo, no se ha publicado en la informacion disponible el numero de capas, el numero de expertos, la dimension del estado oculto ni el numero de tokens de entrenamiento.

Tampoco se detalla la composicion del dataset de entrenamiento, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del repositorio cuantizado menciona de forma explicita que se trata de un "vision model" y remite a los ficheros mmproj del repositorio estatico, lo que sugiere que el modelo base podria tener capacidad multimodal; no obstante, esta afirmacion no se acompana de especificaciones adicionales.

## Capacidades
- Evaluacion de seguridad de agentes: clasificacion de acciones y trayectorias de agentes para detectar comportamientos inseguros o no alineados.
- Auditoria de trayectorias (trajectory-auditing): analisis de secuencias multi-paso ejecutadas por agentes, lo que permite identificar desviaciones respecto a politicas.
- Deteccion de prompt injection: identificacion de intentos de manipulacion del prompt del sistema o del usuario.
- Generacion de alertas compatibles con SIEM: el modelo esta etiquetado para integrarse en flujos de seguridad empresarial.
- Funcion de guardrail: filtrado de entradas y salidas en aplicaciones con agentes LLM.
- Conversacional: etiquetado como "conversational" en el Hub, aunque su proposito principal es de auditoria y seguridad.
- Capacidad multimodal potencial: la model card indica que es "vision model", con ficheros mmproj en el repositorio estatico, aunque no se detalla el soporte concreto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido ("thinking mode"): no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata del Hub.

## Casos de uso
- Guardrail en agentes de atencion al cliente: el modelo se coloca como filtro entre el usuario y el agente principal para bloquear intentos de prompt injection y acciones no autorizadas, con alertas enviadas a un SIEM.
- Auditoria post-hoc de trayectorias de agentes autonomos: se pasan al modelo los registros de acciones ejecutadas por un agente (llamadas a herramientas, argumentos, respuestas) para que emita una evaluacion de riesgo antes de desplegar cambios.
- Monitorizacion en tiempo real de pipelines de agentes en produccion: integracion con sistemas de observabilidad que reenvian eventos al modelo, que devuelve etiquetas de seguridad compatibles con alertas SIEM.
- Proteccion frente a prompt injection en asistentes corporativos: el modelo evalua prompts entrantes y detecta instrucciones anomalas antes de que lleguen al LLM principal, actuando como capa defensiva adicional.
- Red teaming automatizado: generacion de escenarios de ataque y clasificacion de si un intento de manipulacion ha tenido exito, ayudando a iterar sobre defensas.
- Analisis forense de incidentes: revision de trazas de agentes comprometidos para reconstruir la secuencia de acciones maliciosas y priorizar la respuesta.
- Integracion en SOC (Security Operations Center): enriquecimiento de alertas con evaluaciones del modelo para reducir falsos positivos en incidentes relacionados con IA generativa.
- Evaluacion de politicas de seguridad en despliegues locales: al ejecutarse con llama.cpp u Ollama sobre hardware local, permite auditar agentes en entornos con requisitos de soberania de datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (segun cuantizacion, con la regla aproximada de tamano del fichero + 20-30 % de overhead para KV cache y buffers):
  - i1-IQ1_S (8,7 GB): aproximadamente 10-11 GB de VRAM.
  - i1-Q2_K (11,0 GB): aproximadamente 13-14 GB.
  - i1-IQ3_S / i1-Q3_K_S (12,7 GB): aproximadamente 15-16 GB.
  - i1-Q4_K_M (17,6 GB, recomendado): aproximadamente 21-22 GB.
  - i1-Q5_K_M (20,0 GB): aproximadamente 24-25 GB.
  - i1-Q6_K (23,6 GB): aproximadamente 28-30 GB.
- GPU recomendadas: para Q4_K_M o superiores, RTX 4090 (24 GB) resulta justa; se recomienda A6000, L40S o A100 40 GB. Para cuantizaciones Q2/IQ2, cabe en RTX 4080/4090 y en A10G 24 GB. Para Q6_K se recomienda A100 40 GB, H100 o L40S.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones hasta Q4_K_M; en RTX 3080/3090 (10-24 GB) con cuantizaciones IQ2/IQ3; en GPUs de 16 GB solo con cuantizaciones IQ2 o inferiores.
- Opciones de despliegue: llama.cpp (recomendado para GGUF), Ollama, LM Studio, llama-cpp-python; vLLM requiere ficheros en safetensors del modelo base (no disponibles en este repo). La libreria declarada en el Hub es transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (guardrails de agentes con arquitectura looped MoE).

## Limitaciones y advertencias
- Idioma: el modelo solo declara soporte para ingles, por lo que su uso con prompts o trazas en castellano puede degradar la precision.
- Arquitectura y detalles de entrenamiento no documentados en la model card del repositorio cuantizado: no se han publicado datos sobre dataset, proceso de alineamiento ni evaluaciones de seguridad, lo que dificulta estimar sesgos.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir alertas o evaluaciones inventadas; se recomienda validacion humana o reglas deterministas complementarias.
- Contexto desconocido: la longitud de contexto no esta disponible; para trayectorias de agentes largas habra que trocear los registros, lo que puede afectar a la deteccion de ataques de varios pasos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base por si hubiera condiciones adicionales no reflejadas en la model card.
- Cuantizaciones extremas (IQ1, IQ2): la model card advierte explicitamente de que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality"; pueden mermar la fiabilidad del modelo como guardrail.
- La afirmacion de que es un "vision model" proviene del texto de la model card; si se necesita la componente multimodal, habra que recuperar los ficheros mmproj del repositorio estatico, y su soporte no esta verificado.
- No es un modelo de proposito general: no se recomienda para generacion de texto abierta, codigo o matematicas fuera de tareas de auditoria de seguridad.
- Repositorio de 311,6 GB: la descarga de todas las cuantizaciones es pesada; conviene seleccionar unicamente el fichero GGUF necesario.

## Enlaces
- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/BLACKBOX-Guard-Inkling-26B-i1-GGUF
- Repositorio del modelo base: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-Inkling-26B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/BLACKBOX-Guard-Inkling-26B-GGUF
- Pagina de mradermacher para el modelo: https://hf.tst.eu/model#BLACKBOX-Guard-Inkling-26B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/... (enlace truncado en la model card)
