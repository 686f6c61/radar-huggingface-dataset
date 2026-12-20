# ApertureInstitute/RexZar

## Resumen

RexZar es un modelo de generacion de texto publicado por ApertureInstitute bajo el identificador `ApertureInstitute/RexZar`, orientado a tareas de programacion y flujos de agentes. Se distribuye en formato GGUF para su uso con llama.cpp y se presenta como compatible con endpoints conversacionales, con etiquetas que lo describen como modelo para codigo, agente y subagente en ejecucion local. Su modelo base declarado es Nanbeige/Nanbeige4.3-3B, por lo que hereda la arquitectura y el tamano de ese modelo de 3.000 millones de parametros.

El modelo es relevante por su enfoque en despliegue local (GGUF, llama.cpp) y su orientacion a casos de uso de agentes y programacion, un nicho donde los modelos de 3B permiten ejecucion en hardware de consumo. La licencia WTFPL es extremadamente permisiva, lo que elimina friccion legal para uso comercial y modificaciones. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

La informacion publica disponible es limitada: no se detallan la longitud de contexto, los idiomas soportados ni resultados de benchmarks. El repositorio ocupa 14,5 GB, lo que sugiere la presencia de multiples cuantizaciones GGUF del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Nanbeige/Nanbeige4.3-3B); detalles no disponibles |
| Parametros totales | 3B (segun modelo base declarado; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible (etiqueta de idioma: en) |
| Licencia | WTFPL |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

RexZar se construye sobre Nanbeige/Nanbeige4.3-3B, un modelo de 3.000 millones de parametros con arquitectura transformer. No se dispone de informacion publica sobre el proceso de ajuste aplicado por ApertureInstitute: no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado. Las etiquetas del repositorio (coding, agent, felixitas, subagent) sugieren un ajuste orientado a programacion y a comportamiento de agente, pero no hay documentacion tecnica que lo confirme.

El formato de distribucion es GGUF, pensado para inferencia con llama.cpp, lo que facilita su ejecucion en CPU y GPU de consumo. No se documentan innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta de idioma `en`).
- Programacion y asistencia de codigo, segun las etiquetas `coding` y `agent`.
- Comportamiento de agente y subagente (etiquetas `agent` y `subagent`), aunque no se detalla el soporte de tool calling ni de razonamiento multi-paso.
- Compatibilidad con endpoints conversacionales (`endpoints_compatible`).
- Ejecucion local mediante llama.cpp en formato GGUF.
- Capacidades multilingues: no disponibles (solo se declara ingles).
- Vision, audio y modo de razonamiento extendido: no disponibles.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en editores o terminales mediante llama.cpp para autocompletado y explicacion de codigo, aprovechando su tamano de 3B para ejecucion en portatiles sin GPU dedicada.
- Agente de automatizacion de tareas de desarrollo: las etiquetas `agent` y `subagent` apuntan a su uso como componente de pipelines que descomponen tareas en subtareas, aunque el soporte real de tool calling debe validarse empiricamente.
- Chat conversacional en local: su compatibilidad con endpoints conversacionales permite desplegarlo como backend de una interfaz de chat con llama.cpp server, sin dependencia de la nube.
- Prototipado rapido de aplicaciones de IA: la licencia WTFPL y el formato GGUF facilitan la experimentacion y el empaquetado en productos sin restricciones legales.
- Educacion e investigacion: modelo ligero para estudiar tecnicas de ajuste y despliegue de agentes de codigo en entornos academicos con recursos limitados.
- Procesamiento por lotes en CPU: al ser GGUF, puede ejecutarse en servidores sin GPU para tareas de generacion de codigo o resumenes en volumen, aunque el rendimiento sera limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo de 3B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 2-3 GB de VRAM, pero este dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar ejecucion en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y en Apple Silicon, pero no hay datos oficiales.
- Ejecucion en CPU: viable con llama.cpp, dado el formato GGUF.
- Opciones de despliegue: llama.cpp (confirmado por etiquetas); vLLM, Ollama y TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RexZar | 3B (base Nanbeige4.3-3B) | no disponible | WTFPL | GGUF | Ajuste para codigo y agentes, acceso gated |
| Nanbeige4.3-3B | 3B | no disponible | no disponible | no disponible | Modelo base declarado |
| Otros modelos de 3B para codigo | 3B | no disponible | variable | GGUF/Safetensors | No se dispone de datos comparativos verificados |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Informacion tecnica muy escasa: sin datos de contexto, datasets, benchmarks ni proceso de entrenamiento, lo que dificulta evaluar su calidad frente a alternativas.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: inherente a modelos de 3B sin datos de evaluacion publicados.
- Soporte de tool calling y agentes: declarado en etiquetas pero no documentado ni verificado.
- Licencia WTFPL: muy permisiva, sin garantias; el autor no ofrece soporte ni responsabilidad.
- Recuento de parametros sin verificar: el tamano de 3B proviene del modelo base declarado, no de una verificacion independiente.
- Repositorio de 14,5 GB: sugiere multiples cuantizaciones, pero no se detallan cuales.

## Enlaces

- Hugging Face: https://huggingface.co/ApertureInstitute/RexZar
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
