# jsantillana/vectrayx-vision-1b-checks

## Resumen

VectraYX-Vision-1B es un modelo vision-lenguaje de menos de 2.000 millones de parametros especializado en imagenes del dominio de la ciberseguridad en espanol y LATAM. Lo desarrolla el autor independiente jsantillana y se publica en Hugging Face junto al paper arXiv 2608.08477. El modelo resuelve el problema de interpretar capturas de pantalla, paneles de alertas, trazas y artefactos visuales de seguridad respondiendo en espanol, algo que los VLM genericos cubren de forma deficiente en ese idioma y dominio.

La arquitectura combina un codificador visual SigLIP-so400m congelado con un decodificador de 1.040 millones de parametros especifico para seguridad en espanol/LATAM, unidos mediante un adaptador MLP. El diseno prioriza el razonamiento visual estructurado mediante etiquetas think nativas y la invocacion de herramientas a traves del Model Context Protocol con etiquetas tool_call.

Es relevante porque ocupa un nicho poco atendido: analisis de imagenes de ciberseguridad en castellano con un tamano que, en teoria, permite despliegue en hardware modesto. Sin embargo, el repositorio ocupa 919 GB, la licencia no esta declarada y no hay descargas ni validacion de la comunidad, lo que condiciona seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador SigLIP-so400m congelado + adaptador MLP + decodificador transformer de 1,04B |
| Parametros totales | Inferior a 2B (decodificador de 1,04B; codificador SigLIP-so400m adicional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Espanol y variantes LATAM (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio ocupa 919 GB, compatible con multiples checkpoints) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de acoplamiento tipo LLaVA: un codificador visual SigLIP-so400m permanece congelado y sus representaciones se proyectan mediante un MLP hacia el espacio de un decodificador de 1.040 millones de parametros entrenado para seguridad en espanol/LATAM. La innovacion declarada es el razonamiento visual estructurado nativo: el decodificador emite etiquetas think para cadenas de razonamiento y etiquetas tool_call para invocar herramientas mediante el Model Context Protocol.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la estrategia de alineacion. Tampoco se detalla la longitud de contexto soportada ni si el decodificador parte de un modelo base publico. La model card unicamente remite al paper para los detalles tecnicos.

## Capacidades

- Generacion de texto y razonamiento visual sobre imagenes: interpretacion de capturas de pantalla, paneles de alertas, diagramas de red y artefactos de seguridad.
- Razonamiento estructurado mediante etiquetas think nativas, que separan la cadena de razonamiento de la respuesta final.
- Invocacion de herramientas a traves del Model Context Protocol con etiquetas tool_call, lo que habilita flujos agenticos.
- Respuesta en espanol y variantes LATAM como idioma principal de interaccion.
- Capacidad multimodal image-text-to-text segun el pipeline declarado en Hugging Face.
- Soporte de agentes y razonamiento multi-paso, derivado de la combinacion de think y tool_call.
- No se documentan capacidades de audio, video ni generacion de imagenes.

## Casos de uso

- Triaje de alertas de SIEM: el modelo puede recibir capturas de paneles de alertas y generar un resumen en espanol con el razonamiento intermedio visible, lo que facilita la revision por analistas de nivel 1.
- Analisis de capturas de phishing: interpretacion de correos y paginas sospechosas en imagen para extraer indicadores y explicar el vector de ataque en castellano.
- Asistencia a analistas SOC hispanohablantes: respuestas en espanol/LATAM sobre artefactos visuales, reduciendo la friccion idiomatica frente a VLM genericos entrenados principalmente en ingles.
- Enriquecimiento de tickets de soporte de seguridad: a partir de una captura adjunta, el modelo genera una descripcion estructurada y propone la herramienta de investigacion adecuada mediante tool_call.
- Formacion y concienciacion: generacion de explicaciones didacticas sobre imagenes de incidentes reales o simulados para programas de formacion interna.
- Automatizacion agentica con MCP: integracion en un orquestador que expone herramientas de consulta de reputacion, escaneo o busqueda de IoCs, donde el modelo decide que herramienta invocar y con que parametros.
- Documentacion de incidentes: transcripcion y descripcion de evidencias visuales para informes post-incidente en espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del decodificador (1,04B) y del codificador SigLIP-so400m, una inferencia en FP16 requeriria del orden de 4-6 GB, y en cuantizacion de 8 bits o 4 bits podria situarse por debajo de 4 GB, aunque son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar funcionamiento en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100, sin datos de validacion.
- Cabe en GPU de consumo: previsiblemente si, en modelos con 8 GB o mas de VRAM, sujeto a confirmacion.
- Opciones de despliegue: no documentadas. El pipeline image-text-to-text es compatible con frameworks como vLLM o TGI si los pesos se publican en safetensors, y con llama.cpp/Ollama solo si existen conversiones GGUF, que no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VectraYX-Vision-1B | <2B (decoder 1,04B) | No disponible | Ciberseguridad espanol/LATAM | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-VL-3B | 3B aprox. | No disponible en esta ficha | Vision-lenguaje generalista | Apache 2.0 (tipicamente) | Amplia adopcion |
| SmolVLM-2B | 2B aprox. | No disponible en esta ficha | Vision-lenguaje generalista | Apache 2.0 (tipicamente) | Amplia adopcion |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo analizado ni de benchmarks que permitan una comparacion cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es un bloqueo para produccion hasta que el autor la especifique.
- Ausencia total de validacion externa: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso real.
- Repositorio de 919 GB: el almacenamiento y la descarga son costosos y sugieren la presencia de multiples checkpoints u optimizadores, no un unico conjunto de pesos de inferencia.
- Riesgo de alucinacion en dominios de seguridad: un VLM pequeno especializado puede generar indicadores o explicaciones plausibles pero incorrectas, con impacto directo en decisiones de triaje.
- Sesgo de dominio e idioma: entrenado para espanol/LATAM y ciberseguridad, por lo que su rendimiento fuera de ese ambito sera previsiblemente pobre.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones largas o documentos extensos.
- Ausencia de datos de entrenamiento y alineacion: no se puede evaluar el riesgo de sesgos ni la calidad de las respuestas.
- No apto para decisiones automatizadas sin supervision humana en entornos de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsantillana/vectrayx-vision-1b-checks
- Paper: https://huggingface.co/papers/2608.08477
- Referencia arXiv: arxiv:2608.08477
