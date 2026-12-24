# ExclusiveMovies/Muse-Glimmer-30B

## Resumen

Muse Glimmer-30B es un modelo de lenguaje causal de tipo denso con codificador de percepcion dedicado, desarrollado por Meta Superintelligence Lab y publicado en agosto de 2026 bajo licencia Apache 2.0. Con aproximadamente 29,6 mil millones de parametros (29.776.626.688 segun los metadatos del Hub), esta disenado para tareas agenticas autonomas ejecutadas en hardware de consumo, sin necesidad de infraestructura en la nube ni acceso a red.

El modelo combina razonamiento en multiples pasos, uso fiable de herramientas (tool calling), comprension multimodal de entrada (texto e imagenes intercaladas) y recuperacion ante fallos dentro de un mismo modelo. Su contexto supera los 131.072 tokens y emplea un patron de atencion hibrido local/global con ventana deslizante de 2048 tokens, lo que reduce el coste de la cache KV en secuencias largas.

Su relevancia actual radica en el enfoque de despliegue local: la cuantizacion a 4 bits reduce el modelo a menos de 20 GB, y la decodificacion especulativa mediante un drafter DFlash de difusion por bloques multiplica por 3,1 el rendimiento en una RTX 5090 (de 74,9 a 233,4 tokens por segundo). Es, por tanto, una propuesta orientada a agentes que corren en un portatil o en un equipo con 24-32 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (29.776.626.688 segun metadatos del Hub), incluido el codificador de vision (~1,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | Full precision, K-Quant-Dynamic (objetivo 32 GB VRAM), K-Quant-17GB (objetivo 24 GB VRAM); compresion a ~4 bits |
| Idiomas soportados | Entrenado con datos de mas de 100 idiomas (la model card no detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de arquitectura: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta (gated attention), cabeceras Q/KV 32/2 (GQA 16:1), dimension de cabecera 128, FFN SwiGLU con dimension intermedia 19.968, codificacion posicional RoPE (theta = 500.000) solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), hasta 4.096 tokens visuales por imagen, corte de conocimiento el 4 de enero de 2026.

## Arquitectura y entrenamiento

Muse Glimmer-30B es un transformer causal denso de 52 capas con un patron de atencion alterno que intercala tres capas locales (ventana deslizante de 2048 tokens) por cada capa global. Este diseno limita el crecimiento de la cache KV en contextos largos, algo critico para un modelo pensado para ejecutarse en 24 GB de VRAM. Las capas locales usan RoPE con theta de 500.000. La atencion con compuerta y la relacion GQA de 16:1 (32 cabeceras de consulta frente a 2 de clave/valor) reducen aun mas el coste de memoria durante la inferencia.

La parte multimodal la aporta un codificador ViT-G/14 de aproximadamente 1,8B de parametros, 50 capas, anchura 1536 y tamano de parche 14, que acepta imagenes de hasta 4.096 tokens visuales cada una. El modelo fue destilado de Muse Spark y entrenado con contenido multimodal procedente de datos publicamente disponibles, datos de terceros e informacion de productos y servicios de Meta, curado por redes de proveedores externos y personal de Meta. La model card no indica el numero total de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

La innovacion tecnica mas destacable es el drafter DFlash (arxiv:2602.06036), un modelo de difusion por bloques que predice bloques de 16 tokens en un unico paso hacia delante y que el modelo principal verifica en paralelo. El drafter tiene 5 capas, atencion con ventana deslizante de 2048 en todas las capas, 32 cabeceras de consulta y 8 de clave/valor, y toma caracteristicas de las capas {1, 13, 25, 37, 49} del modelo objetivo. Se distribuyen versiones cuantizadas del drafter para minimizar el consumo de memoria adicional.

## Capacidades

- Generacion de texto y razonamiento en multiples pasos sobre horizontes largos, con planes coherentes en flujos de trabajo extendidos.
- Uso fiable de herramientas (tool calling / function calling) con esquemas precisos a lo largo de cadenas largas de invocaciones.
- Ejecucion end-to-end de tareas agenticas dentro de scaffolds (OpenClaw, Hermes Agent y otros patrones de orquestacion).
- Recuperacion ante fallos: cuando una llamada a herramienta falla o devuelve un resultado inesperado, el modelo diagnostica el error y reintenta en lugar de detenerse.
- Entrada multimodal intercalada de texto e imagenes (capturas de pantalla, graficos, documentos); la salida es unicamente texto.
- Soporte multilingue: datos de entrenamiento de mas de 100 idiomas.
- Esfuerzo de razonamiento controlable: distintos niveles de intensidad de razonamiento para equilibrar calidad y velocidad.
- Compatible con el pipeline `image-text-to-text` de transformers y con endpoints compatibles.

## Casos de uso

- Agentes de escritorio autonomos: el modelo puede interpretar capturas de pantalla mediante el codificador de vision (hasta 4.096 tokens visuales por imagen), decidir la siguiente accion y ejecutar tool calls en bucle sobre un scaffold como OpenClaw, gracias a su capacidad de recuperacion ante fallos cuando una accion no produce el resultado esperado.
- Depuracion y resolucion de incidencias en repositorios de codigo: evaluado en SWE-Bench, puede leer el arbol del proyecto, ejecutar herramientas de build y test, diagnosticar errores y aplicar parches en un ciclo de multiples pasos con contexto de 131.072 tokens, suficiente para incluir varios ficheros y el historial de la sesion.
- Busqueda profunda y sintesis documental (DeepSearch QA): encaja en flujos donde el agente lanza consultas, lee resultados y sintetiza respuestas con citas; el contexto largo permite acumular decenas de paginas de evidencia sin truncar.
- Automatizacion de flujos con MCP (MCP-Atlas): al invocar herramientas con esquemas precisos y mantener coherencia entre turnos, es adecuado para orquestar servidores MCP encadenados (ficheros, correo, calendario, APIs internas).
- Asistencia conversacional local con privacidad: al ejecutarse completamente en el dispositivo sin red, sirve para atencion interna o soporte sobre documentos sensibles (contratos, informes escaneados) que no pueden salir a un servicio en la nube.
- Analisis de documentos e informes financieros con graficos: la entrada multimodal permite pasar tablas y grafos junto con preguntas; combinado con el razonamiento de multiples pasos, puede extraer cifras, cruzarlas y redactar resumenes.
- Tutoria o asistencia multilingue: con entrenamiento en mas de 100 idiomas, puede gestionar conversaciones en varios idiomas dentro de la misma sesion, util en equipos distribuidos.
- Evaluacion comparativa de agentes (tau3-Bench): su simetria con benchmarks de tareas multi-turno lo hace apto como modelo de referencia para montar arneses de evaluacion locales.

## Benchmarks y rendimiento

La model card menciona como evaluados los benchmarks DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, pero no publica las puntuaciones numericas obtenidas. Los unicos datos cuantitativos disponibles son las mediciones de degradacion por cuantizacion y de velocidad de generacion.

Degradacion por cuantizacion (media de precision en 15 benchmarks comunes):

| Configuracion | Degradacion | Hardware objetivo |
|---|---|---|
| Full precision | - | 64 GB VRAM |
| K-Quant-Dynamic | 0,2% | 32 GB VRAM |
| K-Quant-17GB | 1,0% | 24 GB VRAM |

Velocidad de generacion con K-Quant-17GB y drafter DFlash cuantizado (batch size 1, decodificacion greedy):

| GPU | Sin especulacion (tok/s) | Con DFlash (tok/s) | Aceleracion |
|---|---|---|---|
| Nvidia RTX 5090 | 74,9 | 233,4 | 3,1x |
| Apple M4 Max | 23,7 | 37,8 | 1,5x |
| Apple M5 Max | 26,6 | 50,2 | 1,8x |

No se han publicado resultados numericos de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20 GB en cuantizacion de 4 bits para los pesos del modelo de lenguaje; 24 GB de VRAM es el objetivo declarado para K-Quant-17GB (late el KV cache, el codificador de vision y el drafter), 32 GB para K-Quant-Dynamic y 64 GB para precision completa.
- GPU recomendadas: RTX 5090 (233,4 tok/s con especulacion, 74,9 sin ella) para escritorio; configuraciones de 32 GB o 64 GB de VRAM para cuantizaciones superiores.
- Hardware Apple Silicon: validado en MacBook M4 Max (37,8 tok/s con DFlash) y M5 Max (50,2 tok/s con DFlash), lo que confirma ejecucion en equipos portatiles.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (p. ej. RTX 4090 o RTX 5090) con la cuantizacion K-Quant-17GB.
- Opciones de despliegue: transformers (libreria oficial declarada) y endpoints compatibles; la model card no confirma soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 3,1x de aceleracion en RTX 5090 con decodificacion especulativa, suficiente segun la model card para conversacion fluida e interaccion agentica en tiempo real en local.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de Muse Glimmer-30B en la informacion proporcionada, por lo que la comparacion se limita a aspectos estructurales.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Despliegue local |
|---|---|---|---|---|---|
| Muse Glimmer-30B | ~29,6B densos (incl. ~1,8B de vision) | 131.072+ | Entrada texto e imagen | Apache 2.0 | Si, desde 24 GB VRAM con cuantizacion de 4 bits |
| Muse Spark | No disponible | No disponible | No disponible | No disponible | Referencia de destilacion; datos no disponibles |
| Alternativas de ~30B densos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos de la misma categoria; los datos de Muse Spark solo constan como origen de la destilacion.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de generacion libre, puede inventar resultados de herramientas, codigo o citas; en flujos agenticos conviene verificar los resultados antes de acciones irreversibles.
- Sesgos: la model card no documenta analisis de sesgos. Los datos de entrenamiento incluyen contenido de productos y servicios de Meta, lo que puede introducir sesgos de dominio.
- Idiomas: se declara entrenamiento en mas de 100 idiomas, pero no se detalla la lista ni la calidad por idioma; el rendimiento fuera de los idiomas mayoritarios es incierto.
- Multimodalidad asimetrica: solo admite entrada de imagen y texto, con salida exclusivamente de texto; no genera imagenes ni audio.
- Limites de contexto: aunque se declara 131.072+ tokens, las capas locales tienen ventana de 2048 y dependen de las capas globales para la memoria a largo alcance; los detalles de calidad en el extremo del contexto no estan publicados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no impone restricciones de uso en la informacion disponible.
- Caveats de produccion: la degradacion de 1,0% en K-Quant-17GB se mide sobre 15 benchmarks no detallados; en tareas criticas conviene validar con datos propios. El drafter DFlash anade complejidad operativa y su memoria adicional debe considerarse dentro del presupuesto de VRAM.
- El repositorio tiene 72 descargas y 0 likes en el momento de la consulta, con etiqueta de autor ExclusiveMovies mientras la model card atribuye el desarrollo a Meta Superintelligence Lab; procede verificar la procedencia antes de un uso en produccion.
- Fecha de corte de conocimiento: 4 de enero de 2026; no conoce eventos posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/Muse-Glimmer-30B
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper de DFlash (decodificacion especulativa por difusion de bloques): https://arxiv.org/abs/2602.06036
- Paper adicional referenciado en las etiquetas: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
