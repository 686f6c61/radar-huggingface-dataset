# mradermacher/ArchyCore-Msirda-1.7B-i1-GGUF

## Resumen

ArchyCore-Msirda-1.7B-i1-GGUF es la versión cuantizada en formato GGUF del modelo ArchyCore-Msirda-1.7B, desarrollado por medismera y cuantizado por mradermacher. Se trata de un modelo de lenguaje compacto de 1.728 millones de parámetros, orientado a tareas de agente autónomo, tool calling, generación de código y razonamiento, con un enfoque declarado de "soberanía" y ausencia de rechazos (uncensored/abliterated). El repositorio recoge la familia completa de cuantizaciones i1 (imatrix), desde IQ1_S hasta Q6_K, lo que permite desplegarlo en hardware muy limitado.

La relevancia de esta ficha reside en su naturaleza de artefacto de cuantización: el modelo base es un transformer de 1.7B con soporte declarado para inglés y árabe, y la versión aquí descrita ofrece pesos listos para llama.cpp, Ollama y otros runtimes compatibles con GGUF. La model card no proporciona detalles sobre arquitectura interna, datos de entrenamiento ni longitud de contexto, por lo que buena parte de las especificaciones técnicas quedan marcadas como no disponibles.

El modelo se distribuye con licencia no disponible, lo que constituye un caveat relevante para uso comercial, y su orientación a "zero-refusal" implica riesgos de seguridad que deben evaluarse antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; etiqueta lfm3/liquid-ai en la model card, sin confirmar) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (familia i1 con imatrix) |
| Idiomas soportados | Ingles (en), arabe (ar) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors y bfloat16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base medismera/ArchyCore-Msirda-1.7B. Los tags de la model card incluyen referencias a "lfm3" y "liquid-ai", lo que sugiere una posible base Liquid Foundation Model, pero no se confirma en la documentacion proporcionada. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similar.

Lo que si es verificable es el proceso de cuantizacion: mradermacher ha generado cuantizaciones i1 (imatrix) a partir del modelo base, empleando un fichero imatrix (0.1 GB) para mejorar la calidad de las cuantizaciones de baja precision. El repositorio incluye tanto cuantizaciones estaticas (en el repo hermano -GGUF) como las i1 aqui listadas, ordenadas por tamano y con notas cualitativas del autor sobre que variantes ofrecen mejor relacion calidad/tamano (por ejemplo, IQ4_XS preferible a IQ4_NL, o IQ3_S por encima de Q3_K*).

## Capacidades

- Generacion de texto conversacional en ingles y arabe.
- Razonamiento y resolucion de tareas de varios pasos (multi-step reasoning), segun los tags del modelo.
- Tool calling y function calling, orientado a integracion en agentes.
- Generacion de codigo y tareas de ciberseguridad/red-team (declarado en los tags).
- Comportamiento "uncensored" y "abliterated" con enfoque zero-refusal.
- Orientado a despliegue en edge y entornos con recursos limitados (compact-llm, edge-ai, fast-inference).
- Compatibilidad declarada con vLLM, SGLang, Ollama y llama.cpp.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Agentes autonomos ligeros en edge: el modelo, con 1.7B parametros y cuantizaciones desde 0.6 GB, puede ejecutarse en dispositivos con poca memoria para orquestar tool calling y tareas de varios pasos en local.
- Asistente conversacional en arabe e ingles: su soporte bilingue declarado permite atender usuarios en ambos idiomas en aplicaciones de chat o atencion al cliente, siempre que se valide la calidad real por idioma.
- Generacion de codigo en entornos con GPU modesta: las cuantizaciones Q4_K_M (1.2 GB) permiten integrar el modelo en pipelines de asistencia a programacion sin depender de APIs externas.
- Pruebas de seguridad y red-team: su orientacion zero-refusal lo hace util en laboratorios controlados para generar cargas de prueba y escenarios adversarios, con las precauciones de aislamiento oportunas.
- Prototipado rapido de agentes con Ollama o llama.cpp: la disponibilidad de multiples cuantizaciones facilita iterar localmente antes de escalar a modelos mayores.
- Investigacion sobre alineacion y abliteration: como artefacto abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar con sus contrapartes alineadas.
- Despliegue en entornos sin conectividad: al ser GGUF y ejecutable en CPU, encaja en escenarios offline o air-gapped donde no se puede recurrir a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6-0.8 GB con IQ1/IQ2, 1.0-1.2 GB con IQ3/Q4, y 1.3-1.5 GB con Q5/Q6 (mas overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); en GPU de datacenter (A100, H100) el modelo queda sobredimensionado y se recomienda usar el base en bfloat16.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y runtimes compatibles con GGUF; el modelo base soporta vLLM y SGLang en formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ArchyCore-Msirda-1.7B-i1-GGUF | 1.7B | No disponible | No disponible | GGUF | Bilingue en/ar, uncensored, orientado a agentes |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (segun version) | Apache 2.0 (segun version) | safetensors, GGUF | Referencia compacta multilingue con licencia permisiva |
| Llama-3.2-1B-Instruct | 1.2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Amplio contexto, ecosistema consolidado |
| SmolLM2-1.7B-Instruct | 1.7B | 8K | Apache 2.0 | safetensors, GGUF | Alternativa compacta con licencia abierta |

Los datos de los modelos comparados se ofrecen como referencia general de categoria; no se dispone de comparaciones directas de rendimiento con ArchyCore-Msirda en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Modelo uncensored/abliterated: ausencia deliberada de capas de rechazo, con riesgo elevado de generar contenido danino, ilegal o inseguro; requiere filtros externos en produccion.
- Riesgo de alucinacion: inherente a modelos de 1.7B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Cobertura idiomatica limitada a ingles y arabe; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no documentada: no es posible planificar cargas con ventanas largas sin validacion empirica.
- Calidad de cuantizaciones muy bajas (IQ1, IQ2, Q2_K) degradada de forma notable; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Falta de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- El tag "lfm3"/"liquid-ai" no se confirma en la documentacion; tratar la arquitectura como no verificada.
- Fecha de creacion del repositorio (2026-12-07) posterior a la consulta habitual; verificar vigencia y posibles actualizaciones.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/ArchyCore-Msirda-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-1.7B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ArchyCore-Msirda-1.7B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ArchyCore-Msirda-1.7B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f81060
