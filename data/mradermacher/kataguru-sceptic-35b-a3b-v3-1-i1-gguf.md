# mradermacher/Kataguru-Sceptic-35B-A3B-v3.1-i1-GGUF

## Resumen

Kataguru-Sceptic-35B-A3B-v3.1 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por kataguru (organización asociada al proyecto Datasein), especializado en código industrial, automatización de planta y programación de sistemas. La versión aquí documentada es una recuantización en formato GGUF realizada por mradermacher mediante quantizaciones ponderadas con imatrix, a partir del modelo base en bfloat16. El modelo cuenta con 35.247.133.824 parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token (la nomenclatura A3B indica parámetros activos), lo que permite un equilibrio entre capacidad y coste computacional en inferencia.

El modelo está orientado a dominios muy específicos: programación de autómatas (PLC), lenguajes de control industrial como IEC 61131-3, Structured Text, G-code, SCL de Siemens, así como protocolos de comunicación industrial (OPC-UA, EtherCAT, PROFINET) y entornos como TwinCAT de Beckhoff. Además, cubre programación de sistemas en Rust, C++ y Python, y declara capacidades de tool calling, function calling, razonamiento agéntico, RAG, matemáticas y visión (multimodal). Está entrenado o ajustado para inglés y finés.

La relevancia de esta ficha radica en que el repositorio original no incluye una model card detallada con especificaciones de arquitectura, contexto o benchmarks; la información disponible proviene de las etiquetas y metadatos del repositorio de recuantización. Por tanto, muchos datos técnicos deben marcarse como no disponibles. La licencia Apache 2.0 facilita su uso comercial, y el formato GGUF con quantizaciones i1 (imatrix) lo hace desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), etiquetada como qwen3_5_moe |
| Parametros totales | 35.247.133.824 |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix); quantizaciones estaticas en repositorio aparte |
| Idiomas soportados | ingles (en), fines (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (recuantizacion); el modelo base en safetensors y bfloat16 |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture of Experts etiquetada como qwen3_5_moe, lo que sugiere una variante derivada de la familia Qwen 3.5 con enrutamiento disperso. Con 35.247 millones de parámetros totales y aproximadamente 3.000 millones activos por token, el modelo sigue el patrón habitual de los MoE modernos: múltiples expertos por capa con un router que selecciona un subconjunto por token, reduciendo el coste de inferencia frente a un modelo denso del mismo tamaño. Sin embargo, la model card del repositorio no detalla el número de expertos, la dimensión de las capas, el mecanismo de atención ni la composición exacta de los datos de entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la mezcla del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Las etiquetas indican un ajuste orientado a dominios técnicos (código industrial, automatización, sistemas) y la inclusión de capacidades multimodales y de visión, aunque no se especifica la arquitectura del codificador visual. El repositorio de recuantización incluye un fichero imatrix (0,5 GB) generado a partir de datos de calibración, lo que permite producir quantizaciones ponderadas de mayor calidad que las estáticas. La recuantización fue realizada por mradermacher con la versión de quantize_version 2 y convert_type hf.

## Capacidades

- Generación de texto y razonamiento general, con etiquetas think para modos de razonamiento extendido (según las etiquetas del repositorio).
- Generación de código en dominios industriales: PLC, Structured Text (IEC 61131-3), G-code, SCL de Siemens, y entornos TwinCAT de Beckhoff.
- Programación de sistemas en Rust, C++ y Python.
- Soporte de tool calling y function calling, orientado a integración con agentes.
- Razonamiento agéntico multi-paso y soporte para pipelines RAG.
- Capacidades matemáticas y STEM.
- Capacidades multimodales y de visión (vision-language), según las etiquetas del repositorio.
- Multilingüe limitado a inglés y finés.
- Modelo etiquetado como uncensored (sin filtros de contenido declarados).
- Compatible con endpoints y despliegue en vLLM (etiqueta vllm).

## Casos de uso

- Generación de código PLC y Structured Text: el modelo puede producir bloques de programa en IEC 61131-3 para autómatas, incluyendo lógica de control, temporizadores y máquinas de estados, adecuado para ingenieros de automatización que necesitan borradores de código revisables.
- Programación de G-code y CNC: generación y revisión de trayectorias y ciclos de mecanizado, útil en entornos de fabricación donde se requiere asistencia para escribir o depurar G-code.
- Integración con TwinCAT y SCL de Siemens: asistencia en la escritura de código SCL para PLCs Siemens y en la configuración de proyectos TwinCAT de Beckhoff, reduciendo el tiempo de desarrollo en plantas industriales.
- Configuración de protocolos industriales: generación de descriptores y configuraciones para OPC-UA, EtherCAT y PROFINET, útil en tareas de integración de sistemas y puesta en marcha.
- Asistencia en programación de sistemas en Rust, C++ y Python: el modelo puede generar y revisar código de bajo nivel, útil en equipos que desarrollan firmware o herramientas de control.
- Agentes de soporte técnico con RAG: gracias a sus capacidades de tool calling y function calling, puede integrarse en un agente que consulte documentación técnica de fabricantes y responda consultas de operadores.
- Automatización de revisiones de seguridad funcional: apoyo en la redacción de documentación y comprobaciones relacionadas con functional safety, aunque siempre con revisión humana obligatoria.
- Análisis de imágenes técnicas: con sus capacidades de visión, puede asistir en la interpretación de esquemas, diagramas de planta o capturas de HMI, si bien la calidad de esta función no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,3 GB (i1-Q2_K) y 29,1 GB (i1-Q6_K) solo para los pesos; hay que añadir el espacio para el contexto KV cache, que depende de la longitud de contexto no documentada.
- GPU recomendadas: para las quantizaciones mayores (Q5_K_M, Q6_K) se recomienda una GPU de 32 GB o más, como A100 40 GB, H100 o RTX 5090. Para Q4_K_M (21,7 GB) basta con una RTX 4090 de 24 GB, aunque con margen ajustado para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con quantizaciones Q4_K_S o Q4_K_M; en GPUs de 16 GB solo con quantizaciones Q2_K o IQ3_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y vLLM para el modelo base en safetensors (la etiqueta vllm aparece en el repositorio). Para GGUF, llama.cpp y sus derivados.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 3.000 millones de parámetros activos, el throughput por token debería ser notablemente superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-v3.1 (i1-GGUF) | 35,2B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen3-30B-A3B | 30,5B | ~3B | 32K (extensible) | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-V2-Lite | 15,7B | ~2,4B | 128K | DeepSeek License | safetensors, GGUF |

La comparación con Qwen3-30B-A3B es la más directa por tamaño y número de parámetros activos, aunque el modelo aquí documentado está especializado en código industrial y automatización, mientras que Qwen3-30B-A3B es de propósito general. Mixtral 8x7B tiene más parámetros activos y un contexto documentado. DeepSeek-Coder-V2-Lite es una alternativa orientada a código con contexto largo, pero con licencia más restrictiva. No se dispone de datos de rendimiento comparativo para Kataguru-Sceptic.

## Limitaciones y advertencias

- La model card original no documenta la arquitectura interna, el contexto máximo ni los datos de entrenamiento, lo que dificulta evaluar su comportamiento en producción.
- Idiomas limitados a inglés y finés; el soporte de castellano no está declarado y probablemente sea deficiente.
- Modelo etiquetado como uncensored: puede generar contenido sin filtros, lo que requiere moderación adicional en aplicaciones expuestas a usuarios.
- Riesgo de alucinación en dominios técnicos de alta precisión (código PLC, G-code, configuraciones de red industrial); todo output debe ser revisado por un ingeniero cualificado antes de su uso en planta.
- Las capacidades de visión y multimodalidad están declaradas en las etiquetas pero no documentadas; su fiabilidad es desconocida.
- No hay benchmarks publicados que permitan validar el rendimiento frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría incorporar componentes con condiciones adicionales no reflejadas en el repositorio de recuantización.
- El repositorio de recuantización tiene 0 likes y 2064 descargas, lo que indica una adopción limitada y poca validación comunitaria.
- Las quantizaciones Q2_K y Q3_K_S pierden calidad de forma notable; para uso en producción se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face (recuantización GGUF): https://huggingface.co/mradermacher/Kataguru-Sceptic-35B-A3B-v3.1-i1-GGUF
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Quantizaciones estáticas: https://huggingface.co/mradermacher/Kataguru-Sceptic-35B-A3B-v3.1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Kataguru-Sceptic-35B-A3B-v3.1-i1-GGUF
- Repositorio de peticiones de recuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de quantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de la recuantización: https://www.nethype.de/
