# jdmoore0883/Bimo-7B-CyberAgent-GGUF

## Resumen

Bimo-7B-CyberAgent-GGUF es la versión cuantizada en formato GGUF del modelo iBimo-o/Bimo-7B-CyberAgent, un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) especializado en ciberseguridad. Lo publica el usuario jdmoore0883 como conversión para inferencia local con llama.cpp, mientras que el modelo original es obra de Saim Azam (iBimo-o). La arquitectura subyacente es Qwen2, según las etiquetas del repositorio, y la licencia es Apache-2.0.

El modelo resuelve la necesidad de disponer de un asistente local orientado a tareas de seguridad defensiva, aprendizaje y pruebas de seguridad autorizadas, sin depender de servicios en la nube. Su relevancia práctica radica en que ofrece pesos en cuantizaciones Q4_K_M, Q5_K_M y Q8_0, lo que permite ejecutarlo en hardware de consumo, y en que incluye metadatos de escalado YaRN para extender el contexto nativo de 8.192 tokens hasta 32.768 tokens.

La conversión se realizó con llama.cpp b12374 mediante convert_hf_to_gguf.py en bf16 y posterior cuantización con llama-quantize, sin matriz de importancia. Los pesos no se han modificado más allá de la cuantización. La model card advierte de que el modelo puede inventar CVE, versiones, flags o comandos, y de que la calidad en contexto largo más allá de los 8.192 tokens nativos no es uniforme en toda la ventana de 32.768.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, según etiquetas del repo) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; 32.768 tokens mediante YaRN (factor 4) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (conversión base en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención causal estándar. El repositorio no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta ninguna innovación técnica específica más allá de la especialización temática en ciberseguridad declarada en las etiquetas y en el nombre del modelo.

El proceso de conversión sí está documentado: se generó un GGUF en bf16 con llama.cpp b12374 usando convert_hf_to_gguf.py y se cuantizó con llama-quantize sin matriz de importancia. Los metadatos de rope-scaling YaRN (factor 4 sobre los 8.192 tokens originales) están incluidos en el propio GGUF, de modo que no se necesitan flags adicionales para activar el contexto extendido. El modelo upstream corresponde al commit 9c1954d83d1768720912a8ebdff5db1fdcfb4f87.

## Capacidades

- Generación de texto conversacional orientada a dominios de ciberseguridad (defensa, aprendizaje y pruebas autorizadas).
- Razonamiento y asistencia técnica sobre conceptos, herramientas y procedimientos de seguridad.
- Soporte de tool calling parcial: el modelo puede emitir llamadas en JSON con la forma `{"name": ..., "arguments": {...}}`, aunque a menudo sin las etiquetas tool_call, por lo que el campo tool_calls queda vacío y hay que parsear el contenido manualmente.
- Plantilla de chat incluida, pero que no renderiza una lista de herramientas; las herramientas deben describirse en el mensaje de sistema.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo thinking, visión o audio: no disponible (no se documentan).

## Casos de uso

- Asistente local de consulta sobre seguridad defensiva: el modelo puede responder preguntas sobre conceptos, configuraciones y buenas prácticas en un entorno sin conexión, ejecutado con llama-server y una ventana de hasta 16.384 tokens en la configuración de ejemplo.
- Análisis y explicación de comandos y configuraciones: útil para revisar flags, parámetros y políticas, siempre con verificación humana dado el riesgo de invención de flags o versiones.
- Formación y laboratorios de ciberseguridad: sirve como tutor para practicar conceptos y procedimientos en entornos autorizados, con cuantización Q4_K_M para equipos modestos.
- Generación de borradores de scripts de automatización defensiva: el modelo puede proponer fragmentos de código o comandos que luego se revisan y validan antes de ejecutarse.
- Integración en pipelines con tool calling supervisado: dado que emite llamadas JSON en el contenido, se puede integrar en un orquestador que parsee ese contenido y coloque la ejecución de herramientas detrás de un paso de confirmación.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (4,68 GB) y Q5_K_M (5,44 GB) permiten ejecución local en hardware asequible para tareas de asistencia y estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 4,68 GB de pesos más overhead de contexto y KV cache; Q5_K_M unos 5,44 GB; Q8_0 unos 8,10 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, las cuantizaciones Q4_K_M y Q5_K_M son compatibles con GPUs de consumo con 8 GB o más de VRAM, y Q8_0 requiere alrededor de 10-12 GB para operar con contexto amplio.
- Cabe en GPU de consumo: sí, al menos en las cuantizaciones Q4_K_M y Q5_K_M; Q8_0 en GPUs de gama alta de consumo.
- Opciones de despliegue: llama.cpp (llama-server, llama-quantize), y por extensión cualquier runtime compatible con GGUF; el repo está etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bimo-7B-CyberAgent-GGUF | 7,6 B | 8.192 nativo / 32.768 YaRN | Apache-2.0 | GGUF | Especializado en ciberseguridad; tool calling parcial |
| Modelo base iBimo-o/Bimo-7B-CyberAgent | 7,6 B | no disponible | Apache-2.0 | safetensors (upstream) | Mismo modelo sin cuantizar |
| Alternativas Qwen2 de 7B | ~7 B | variable según variante | variable | safetensors/GGUF | No se dispone de datos comparativos de rendimiento en la información proporcionada |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo puede estar confiadamente equivocado: puede inventar CVE, versiones, flags o comandos; es obligatorio verificar todo antes de actuar y mantener un humano en el bucle.
- Una llamada a herramienta bien formada puede seguir siendo una acción incorrecta; la ejecución de herramientas debe colocarse detrás de un paso de revisión o confirmación.
- La calidad en contexto largo más allá de los 8.192 tokens nativos (extendido por YaRN hasta 32.768) no es uniforme en toda la ventana.
- La cuantización puede reducir la calidad, de forma más notable en Q4_K_M.
- La plantilla de chat incluida no renderiza una lista de herramientas, por lo que pasar tools a la API compatible con OpenAI de llama-server no tiene efecto sobre el prompt; hay que describir las herramientas en el mensaje de sistema.
- El modelo a menudo emite la llamada a herramienta en el contenido del mensaje sin las etiquetas tool_call, de modo que tool_calls queda vacío y hay que parsear el contenido.
- Uso restringido a trabajo defensivo, aprendizaje y pruebas de seguridad autorizadas.
- Idiomas soportados y sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache-2.0, que permite uso comercial, pero sujeta a las condiciones de la licencia y a las advertencias de uso responsable del modelo upstream.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jdmoore0883/Bimo-7B-CyberAgent-GGUF
- Modelo base upstream: https://huggingface.co/iBimo-o/Bimo-7B-CyberAgent
- Commit upstream: 9c1954d83d1768720912a8ebdff5db1fdcfb4f87
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
