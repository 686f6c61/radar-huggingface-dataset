# MABA-Studios-AI/Affan-AI-Engine-3.2-Mini

## Resumen

Affan AI Engine 3.2 Mini es un modelo de lenguaje de tipo decoder-only con arquitectura estilo Qwen3, desarrollado por MABA Studios (Muhammad Affan Bin Adnan) y publicado en Hugging Face bajo licencia Apache 2.0. Su principal caracteristica es la compresion extrema: los pesos se distribuyen en cuantizacion de 1 bit (`Q1_0`, aproximadamente 1,125 bits por peso), lo que reduce un modelo de unos 7.500 millones de parametros a un unico fichero GGUF de aproximadamente 1,06 GB. Esto lo hace ejecutable en hardware muy modesto, incluidos equipos de consumo y dispositivos con poca memoria.

El modelo esta orientado a tareas de ingenieria de software y matematicas: generacion, revision y depuracion de codigo, diseno de sistemas, analisis de algoritmos y resolucion de problemas matematicos con desarrollo paso a paso y formulas en LaTeX. La model card declara un contexto de 8.192 tokens con rope escalado mediante YaRN y un enfoque deliberado hacia lenguas de alfabeto latino (ingles principalmente), codigo y matematicas, excluyendo explicitamente idiomas de alfabetos no latinos.

Es relevante ahora porque demuestra hasta donde llega la compresion agresiva de pesos: ofrece la huella de un modelo pequeno con la estructura de uno de 8B, habilitando asistentes privados y offline en portatiles o equipos sin GPU dedicada. La contrapartida es que el autor no publica resultados de benchmarks, por lo que la calidad real frente a versiones en mayor precision debe validarse en tareas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Qwen3 (36 capas, hidden size 4096, 32 cabezas de atencion, 8 cabezas KV) |
| Parametros totales | 7.531.205.632 (segun safetensors); la model card indica 8,2B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (rope escalado con YaRN) |
| Tipos de cuantizacion | 1 bit `Q1_0` (~1,125 bits por peso); unico fichero GGUF publicado |
| Idiomas soportados | Lenguas de alfabeto latino (ingles y similares), codigo y matematicas; no soporta alfabetos no latinos (arabe, chino, cirilico, devanagari) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Affan-AI-Engine-3.2-Mini.gguf`, ~1,06 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Qwen3 con 36 capas, dimension oculta de 4096, 32 cabezas de atencion y 8 cabezas KV (GQA), lo que reduce el coste de memoria de la cache KV durante la inferencia. El contexto de 8.192 tokens se obtiene mediante escalado de rope con YaRN. La model card no detalla el proceso de entrenamiento: no se especifica el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste por instrucciones. Tampoco se documenta ninguna innovacion de decodificacion (por ejemplo, decodificacion especulativa) mas alla de la propia cuantizacion.

La innovacion tecnica destacable es la compresion a 1 bit por peso: el modelo se distribuye exclusivamente en formato `Q1_0`, un esquema de cuantizacion extremo que exige versiones recientes de llama.cpp o LM Studio para cargarse correctamente. El autor advierte que versiones antiguas del runtime pueden fallar al leer el fichero. No se aporta informacion sobre el metodo exacto de cuantizacion (calibracion, datos de calibracion, etc.).

## Capacidades

- Generacion de texto conversacional y respuestas tecnicas estructuradas.
- Codigo full-stack: escritura, revision y depuracion, con bloques de codigo etiquetados por lenguaje.
- Diseno de sistemas y analisis de algoritmos.
- Matematicas: calculo, algebra lineal, matematicas discretas y logica, con desarrollo paso a paso y formulas en LaTeX.
- Documentacion tecnica y explicaciones estructuradas.
- Uso en entornos de agente y asistente; la model card indica que esta "listo para tool-use", aunque no detalla el formato de function calling.
- Modo de razonamiento visible en LM Studio (la model card menciona que el "thinking" aparece en la caja de razonamiento de LM Studio).
- Multilingue limitado a lenguas de alfabeto latino.
- Politica de rechazo ante solicitudes daninas (malware, diseno de armas), manteniendo ayuda en seguridad defensiva y educacion.

## Casos de uso

- Asistente de codigo offline en portatil: con ~1 GB de pesos y contexto de 8.192 tokens, puede cargarse en un equipo sin GPU dedicada para autocompletado, revision de funciones y explicacion de errores de compilacion en local, sin enviar codigo a la nube.
- Depuracion en entornos aislados: util en maquinas air-gapped o con requisitos de privacidad donde no es viable desplegar modelos de mayor tamano; el modelo cabe en memoria RAM de un equipo de gama media.
- Apoyo a estudiantes de matematicas: resolucion de ejercicios de calculo y algebra lineal con desarrollo paso a paso y LaTeX, adecuado para integrarse en herramientas de estudio.
- Documentacion tecnica automatizada: generacion de READMEs, docstrings y guias a partir de fragmentos de codigo, aprovechando su formato de salida conciso y estructurado.
- Asistente de terminal o CLI: integrable en flujos de agente con presets de muestreo definidos (Coding, Balanced, Creative) para tareas de shell scripting y automatizacion.
- Prototipado rapido de agentes: su bajo coste de despliegue permite iterar sobre prompts y flujos multi-paso en hardware de desarrollo antes de migrar a un modelo mayor.
- Educacion en seguridad defensiva: analisis de fragmentos de codigo sospechoso y explicacion de conceptos de seguridad, dado su politica de rechazo de contenido ofensivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha publicado numeros de benchmark y recomienda probar el modelo en las tareas propias del usuario.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,1-1,5 GB para los pesos, mas la cache KV para 8.192 tokens (con 8 cabezas KV y 36 capas, la cache es moderada pero no se publica su tamano exacto).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 2 GB o mas de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050, RTX 4060), y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna acelera la inferencia. Para mayor throughput, A100/H100 no son necesarias dado el tamano, pero pueden usarse en despliegues multi-usuario.
- Opciones de despliegue: llama.cpp (build reciente con soporte `Q1_0`), LM Studio (busqueda directa del modelo), y cualquier runtime GGUF actualizado. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo afirma "fast-inference" e "instant on-device inference" sin cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparacion se limita a caracteristicas estructurales. Las alternativas indicadas son referencias generales de la categoria de modelos pequenos/eficientes; los datos de estas alternativas no provienen de la informacion proporcionada y deben verificarse en sus fichas oficiales.

| Modelo | Parametros | Contexto | Cuantizacion destacada | Licencia | Notas |
|---|---|---|---|---|---|
| Affan AI Engine 3.2 Mini | 7,5B (declarado 8,2B) | 8.192 | 1 bit `Q1_0` (~1,06 GB) | Apache 2.0 | Sin benchmarks publicados; enfoque en codigo y matematicas |
| Qwen3 (variantes pequenas) | no disponible | no disponible | multi-bit | Apache 2.0 (segun familia Qwen) | Arquitectura de referencia del modelo; datos no disponibles en esta ficha |
| Modelos 7-8B en Q4_K_M | ~7-8B | variable | 4 bits (~4-5 GB) | variable | Mayor huella de memoria; calidad potencialmente superior a 1 bit |

La comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- La cuantizacion a 1 bit puede degradar la calidad respecto a versiones en mayor precision; el autor lo reconoce y no aporta benchmarks que lo cuantifiquen.
- Riesgo de alucinacion y errores en codigo y calculos: la model card recomienda verificar cualquier resultado importante.
- Contexto limitado a 8.192 tokens, insuficiente para bases de codigo grandes o documentos extensos.
- Soporte linguistico restringido a alfabetos latinos; no apto para arabe, chino, cirilico o devanagari.
- No destinado a decisiones medicas, legales o de alto riesgo sin revision humana.
- Requiere runtimes actualizados (llama.cpp, LM Studio) con soporte `Q1_0`; versiones antiguas pueden fallar al cargar el fichero.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo no publica evaluaciones de sesgo ni de robustez.
- El numero de parametros declarado en la model card (8,2B) difiere del recuento real en safetensors (7.531.205.632), lo que conviene tener en cuenta al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MABA-Studios-AI/Affan-AI-Engine-3.2-Mini
- Organizacion MABA Studios: https://huggingface.co/MABA-Studios-AI
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp (runtime recomendado): no disponible en la informacion proporcionada
- LM Studio (runtime recomendado): no disponible en la informacion proporcionada
