# ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario ggufvault. El modelo base lo desarrolla Zyphra y emplea la arquitectura ZayaForCausalLM, con 9,51 mil millones de parámetros según la model card y 8.840.069.624 parámetros de pesos completos según los metadatos del Hub. Está orientado a generación de texto en inglés y a despliegue local mediante llama.cpp, Ollama, LM Studio o Jan.

La relevancia de esta ficha reside en que ofrece versiones cuantizadas IQ4_NL e IQ4_XS con calibración por matriz de importancia (imatrix), lo que permite ejecutar un modelo de unos 9,5B parámetros en equipos con 6,2-6,6 GB de VRAM. El modelo base incorpora etiquetas y rasgos asociados a decodificación especulativa, mixture-of-experts, tool calling y modo conversacional, aunque la model card de la cuantización no detalla el entrenamiento ni los datos del modelo original.

La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribución. La ventana de contexto declarada es de 131.072 tokens, aunque los ejemplos de ejecución de la model card utilizan 16.384 y 32.768 tokens como configuración práctica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal; etiquetas de mixture-of-experts y speculative-decoding en el modelo base) |
| Parámetros totales | 9,51B según la model card; 8.840.069.624 según metadatos del Hub |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | IQ4_NL (~4,50 bpw) e IQ4_XS (~4,25 bpw), ambas con imatrix |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado para llama.cpp); modelo base en safetensors vía transformers |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura ZayaForCausalLM, un transformer causal de unos 9,5B parámetros. Las etiquetas del repositorio mencionan mixture-of-experts y decodificación especulativa, pero la model card de la cuantización no aporta detalles sobre el número de expertos, los parámetros activos ni el mecanismo exacto de decodificación especulativa. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La cuantización se ha realizado con llama.cpp usando cuantización ponderada por matriz de importancia (imatrix), con un fichero de calibración `imatrix.dat` incluido en el repositorio y un corpus de calibración identificado como `bartowski_v6` de 40 fragmentos. La model card menciona además una protección de tensores denominada `sota_protect`. No se especifica el método de entrenamiento ni los datos del modelo original más allá de lo indicado.

## Capacidades

- Generación de texto conversacional en inglés con formato de prompt ChatML.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` y una sección de herramientas en el prompt de sistema.
- Capacidades de razonamiento multi-paso y agentes, inferidas de las etiquetas `tool-calling` y `conversational`, aunque no se documentan evaluaciones específicas.
- Decodificación especulativa, según las etiquetas del modelo base; no se detalla su implementación en la cuantización GGUF.
- Contexto largo de hasta 131.072 tokens, con ejemplos prácticos configurados a 16.384 y 32.768 tokens.
- Capacidad multilingüe limitada al inglés según el campo `language`.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés con contexto de hasta 131.072 tokens, lo que permite mantener historiales largos y documentación de referencia en la misma ventana. Su formato ChatML y su soporte de tool calling facilitan la integración con sistemas de tickets y bases de conocimiento.
- Asistentes locales con tool calling: mediante el formato de herramientas en el prompt de sistema y los bloques `<tool_call>`, el modelo puede invocar funciones definidas por el usuario en aplicaciones de escritorio o servidores locales gestionados con llama.cpp u Ollama.
- Generación de código en pipelines de desarrollo: el modelo puede integrarse en servidores OpenAI-compatibles de llama.cpp (`llama-server`) para autocompletado, revisión o generación de fragmentos de código en inglés, con despliegue en GPU de consumo gracias a las cuantizaciones de 5,14-5,40 GB.
- Procesamiento de documentos largos: con 131.072 tokens de contexto, es adecuado para resumir, extraer información o responder preguntas sobre documentos extensos en inglés, ejecutándose en local con 6,2-6,6 GB de VRAM.
- Agentes de automatización de tareas: la combinación de tool calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten comandos o encadenen llamadas a herramientas en entornos controlados.
- Despliegue en estaciones de trabajo sin conexión: las cuantizaciones IQ4_XS e IQ4_NL están pensadas para LM Studio, Jan, Ollama y Open WebUI, lo que facilita su uso en entornos con requisitos de privacidad o sin acceso a internet.
- Prototipado de aplicaciones conversacionales: el formato ChatML y la compatibilidad con endpoints OpenAI permiten sustituir APIs externas por una instancia local durante el desarrollo y las pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,2 GB con IQ4_XS y 6,6 GB con IQ4_NL, según la model card.
- GPU recomendadas: no se especifican modelos concretos. Por el tamaño de las cuantizaciones, caben en GPU de consumo con 8 GB o más de VRAM, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 o superiores; en GPU profesionales como A100 o H100 se puede usar con holgura, aunque no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, con las cuantizaciones IQ4_XS e IQ4_NL en tarjetas de 8 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante conexión OpenAI-compatible. La model card incluye configuraciones para Ollama Modelfile y llama-swap.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base Zyphra/ZAYA1.5-8B-Diffusion comparte arquitectura y licencia Apache 2.0, pero no se han publicado comparativas de rendimiento en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-i1-GGUF (IQ4_XS) | 9,51B (model card) | 131.072 | Apache 2.0 | GGUF | no disponible |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | 9,51B (model card) | 131.072 | Apache 2.0 | safetensors | no disponible |
| Alternativas de ~8-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente en inglés, puede presentar sesgos culturales y lingüísticos propios de ese dominio.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir información incorrecta, especialmente en contextos largos o con tool calling.
- Limitaciones de contexto e idioma: el soporte multilingüe se limita al inglés según el campo `language`; el contexto máximo declarado es de 131.072 tokens, pero los ejemplos prácticos usan 16.384 y 32.768 tokens, y no se documenta el rendimiento real en ventanas extremas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución con atribución; no se indican restricciones adicionales en la model card.
- Caveats para producción: las cuantizaciones IQ4_NL e IQ4_XS introducen pérdida de precisión frente al modelo base; la model card no incluye evaluaciones comparativas de calidad. La arquitectura ZayaForCausalLM debe ser soportada por la versión de llama.cpp utilizada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación. La model card no detalla el entrenamiento del modelo base ni sus datos, lo que limita la evaluación de riesgos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Fichero IQ4_XS: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF/resolve/main/ZAYA1.5-8B-Diffusion.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF/resolve/main/ZAYA1.5-8B-Diffusion.i1-IQ4_NL.gguf
- Fichero imatrix: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
