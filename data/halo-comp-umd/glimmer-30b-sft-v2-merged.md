# halo-comp-umd/glimmer-30b-sft-v2-merged

## Resumen

Muse Glimmer es un modelo de lenguaje causal denso de aproximadamente 30.000 millones de parametros (29,6B incluyendo el codificador visual) desarrollado por Meta Superintelligence Lab, con fecha de publicacion en agosto de 2026. Se presenta como un modelo destilado de Muse Spark y disenado especificamente para tareas agenticas autonomas ejecutadas en hardware de consumo, sin necesidad de infraestructura en la nube ni acceso a red. Combina razonamiento multi-paso, uso fiable de herramientas, comprension multimodal y recuperacion ante fallos en un unico modelo.

La arquitectura es un transformer causal denso con atencion agrupada (GQA 16:1), patron de atencion hibrido local/global con ventana deslizante de 2048 tokens y atencion con compuertas, ademas de un codificador de percepcion ViT-G/14 de aproximadamente 1,8B de parametros que permite entrada intercalada de texto e imagenes. La longitud de contexto declarada supera los 131.072 tokens.

Su relevancia actual radica en la optimizacion para despliegue local: mediante cuantizacion a 4 bits el modelo cabe en 24-32 GB de VRAM con una degradacion declarada de entre 0,2% y 1,0% en tareas agenticas, y se acompana de un modelo borrador de decodificacion especulativa basado en DFlash que multiplica por hasta 3,1x la velocidad de generacion en una RTX 5090. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | 29.776.626.688 (~29,6B, incluye codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | Full precision, K-Quant-Dynamic (32 GB VRAM), K-Quant-17GB (24 GB VRAM); pesos comprimidos a ~4 bits |
| Idiomas soportados | Entrenado con datos de mas de 100 idiomas (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otras especificaciones: dimension oculta 6656; 52 capas; patron de atencion [Local, Local, Local, Global] repetido; ventana deslizante 2048; atencion con compuertas; 32 cabezas de consulta y 2 de clave/valor (GQA 16:1); dimension de cabeza 128; FFN SwiGLU con dimension intermedia 19.968; RoPE con theta 500.000 solo en capas locales; vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales); maximo de 4.096 tokens visuales por imagen; modalidades de entrada texto e imagen, salida texto; corte de conocimiento el 4 de enero de 2026.

## Arquitectura y entrenamiento

El modelo emplea un transformer causal denso con un patron de atencion hibrido que alterna tres capas locales (ventana deslizante de 2048 tokens) por cada capa global, lo que reduce el coste computacional en contextos largos manteniendo acceso global periodico. La atencion usa GQA con ratio 16:1 (32 cabezas de consulta frente a 2 de clave/valor) y compuertas de atencion. La codificacion posicional RoPE con theta 500.000 se aplica unicamente en las capas locales. El codificador de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y patch de 14, con aproximadamente 1,8B de parametros, que permite procesar hasta 4.096 tokens visuales por imagen.

El modelo se describe como destilado de Muse Spark. Los datos de entrenamiento son contenido multimodal procedente de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados por redes de proveedores externos y personal de Meta. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovaciones destacables, el modelo incorpora un modo de esfuerzo de razonamiento controlable (distintas intensidades de razonamiento para equilibrar calidad y velocidad) y se distribuye con un modelo borrador de decodificacion especulativa basado en DFlash, un modelo de difusion por bloques que propone bloques de 16 tokens en una sola pasada y que el modelo principal verifica en paralelo. El borrador tiene 5 capas, atencion de ventana deslizante de 2048 en todas las capas, 32 cabezas de consulta y 8 de clave/valor, y toma caracteristicas ocultas de las capas 1, 13, 25, 37 y 49 del modelo objetivo.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extendidos.
- Comprension multimodal de entrada: texto e imagenes intercaladas, incluyendo capturas de pantalla, graficos y documentos.
- Uso fiable de herramientas (tool calling / function calling) con esquemas precisos a lo largo de flujos prolongados.
- Recuperacion ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Completado de tareas agenticas de extremo a extremo, incluyendo escritura y depuracion de codigo.
- Compatibilidad con andamiajes de orquestacion agentica como OpenClaw y Hermes Agent.
- Esfuerzo de razonamiento controlable para ajustar el equilibrio entre calidad y velocidad.
- Capacidades multilingues: entrenado con datos de mas de 100 idiomas.
- Modo de razonamiento con etiquetas think (segun la model card, el modelo encadena razonamiento antes de responder).

## Casos de uso

- Agentes autonomicos locales: el modelo puede ejecutar tareas de varios pasos completamente en el dispositivo, sin nube ni red, gracias a su contexto de 131.072+ tokens y a su capacidad de recuperacion ante fallos en llamadas a herramientas.
- Automatizacion de soporte tecnico multi-turno: gestiona conversaciones largas manteniendo el contexto y consultando herramientas internas mediante function calling con esquemas precisos.
- Ingenieria de software asistida: resolucion de incidencias y depuracion de codigo dentro de andamiajes tipo SWE-Bench, con capacidad de escribir, probar y corregir codigo de forma iterativa.
- Analisis de documentos y capturas de pantalla: el codificador visual permite interpretar graficos, tablas e interfaces junto al texto de la conversacion, util para agentes que operan sobre interfaces de usuario.
- Busqueda profunda y sintesis de informacion: adecuado para flujos tipo DeepSearch QA donde el modelo encadena consultas a herramientas y razona sobre resultados intermedios.
- Asistentes de escritorio en hardware de consumo: con la cuantizacion K-Quant-17GB cabe en 24 GB de VRAM y permite interaccion en tiempo real con decodificacion especulativa (hasta 233 tok/s en RTX 5090).
- Orquestacion de herramientas empresariales mediante MCP: integrable en flujos MCP-Atlas para invocar servicios con esquemas estrictos a lo largo de cadenas largas de llamadas.

## Benchmarks y rendimiento

La model card menciona evaluaciones en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, pero no publica los valores numericos obtenidos en ninguno de ellos. Los unicos datos cuantitativos disponibles son los de velocidad de generacion y degradacion por cuantizacion.

| Metrica | Full precision | K-Quant-Dynamic | K-Quant-17GB |
|---|---|---|---|
| Degradacion media (15 benchmarks) | - | 0,2% | 1,0% |
| Hardware objetivo | 64 GB VRAM | 32 GB VRAM | 24 GB VRAM |

| GPU | Sin especulacion (tok/s) | Con DFlash (tok/s) | Aceleracion |
|---|---|---|---|
| Nvidia RTX 5090 | 74,9 | 233,4 | 3,1x |
| Apple M4 Max | 23,7 | 37,8 | 1,5x |
| Apple M5 Max | 26,6 | 50,2 | 1,8x |

No se han publicado resultados numericos de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 64 GB en precision completa; 32 GB con K-Quant-Dynamic; 24 GB con K-Quant-17GB (pesos del modelo de lenguaje por debajo de 20 GB, dejando margen para cache KV, codificador visual y borrador especulativo).
- GPU recomendadas: Nvidia RTX 5090 (medida oficialmente), configuraciones de 24 GB y 32 GB; Apple Silicon M4 Max y M5 Max medidos oficialmente.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (por ejemplo RTX 4090 o RTX 5090) con la cuantizacion K-Quant-17GB.
- Opciones de despliegue: transformers (libreria declarada); la model card no detalla soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 233,4 tok/s con especulacion en RTX 5090 (74,9 sin ella); 50,2 tok/s en M5 Max; 37,8 tok/s en M4 Max, con tamano de lote 1.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural, Muse Glimmer se situa en la categoria de modelos densos de ~30B con capacidades multimodales y agenticas; sus rasgos diferenciadores declarados son el contexto de 131.072+ tokens, la licencia Apache 2.0 y la optimizacion para despliegue local en 24 GB de VRAM con decodificacion especulativa incluida.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer-30B | ~29,6B | 131.072+ | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado resultados numericos de benchmarks de calidad, lo que impide verificar de forma independiente el rendimiento declarado en tareas agenticas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card no documenta tasas de error ni mitigaciones especificas.
- No se detalla la lista concreta de idiomas soportados, solo que se entreno con datos de mas de 100 idiomas; el rendimiento por idioma es desconocido.
- La fecha de corte de conocimiento es el 4 de enero de 2026; el modelo no conoce eventos posteriores.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo se describe como destilado de Muse Spark; conviene revisar las condiciones de los datos de entrenamiento de terceros antes de un despliegue comercial.
- El rendimiento en hardware de consumo depende de la cuantizacion: la variante K-Quant-17GB introduce una degradacion media del 1,0% en 15 benchmarks.
- El modelo es de entrada texto e imagen con salida solo de texto; no soporta generacion de imagenes ni audio.
- La compatibilidad con andamiajes agenticos se declara para OpenClaw y Hermes Agent, pero no se detallan integraciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/halo-comp-umd/glimmer-30b-sft-v2-merged
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper de DFlash (decodificacion especulativa por difusion de bloques): https://arxiv.org/abs/2602.06036
- Paper adicional referenciado en los tags: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
