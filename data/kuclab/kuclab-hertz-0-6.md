# KucLab/kuclab-hertz-0.6

## Resumen

KucLab Hertz 0.6 es un ajuste fino tipo LoRA del modelo google/gemma-4-12B-it, desarrollado por KucLab y orientado a tareas de ciencia, tecnologia, ingenieria y matematicas (STEM) y programacion en checo e ingles. Se distribuye bajo licencia Apache 2.0 y mantiene la arquitectura y el tamano del modelo base: 11.907.350.576 parametros (aproximadamente 11,95 mil millones), con una ventana de contexto nativa de 262.144 tokens.

El modelo resuelve un problema concreto: mejorar la precision en dominios cientificos y en terminologia tecnica bilingue checo-ingles sin perder la personalidad directa introducida en la version 0.5. Segun la model card, supera al modelo base en su benchmark propio MMLU-Pro STEM (79,2 % frente a 75,8 %) y mejora la resolucion limpia de respuestas, reduciendo del 19 % al 7,5 % los casos que requieren una segunda peticion de formato.

La relevancia actual del modelo esta en su transparencia metodologica: el autor documenta tres intentos de entrenamiento, incluidos los fallos, y publica los resultados de cada iteracion. Es un ajuste fino pequeno (2.932 filas de entrenamiento) sobre una base de 12B, lo que lo hace desplegable en hardware de consumo mediante cuantizacion GGUF Q4_K_M (aproximadamente 7,4 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino LoRA fusionado en los pesos base |
| Parametros totales | 11.907.350.576 (aproximadamente 11,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; sin extension efectiva (el intento con YaRN fallo por incompatibilidad con `rope_parameters`) |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 7,4 GB); pesos en bf16 tras la fusion del adaptador |
| Idiomas soportados | Checo (cs) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA sin fusionar |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer denso de 11,95B parametros con atencion multi-cabeza y configuracion RoPE anidada en `rope_parameters` (estructura separada por tipo de atencion). Sobre esa base se aplico un ajuste QLoRA con rango 16 y alpha 32, que posteriormente se fusiono en los pesos en bf16 y se cuantizo a GGUF Q4_K_M para su distribucion. El contexto se mantiene en los 262.144 tokens nativos: el autor intento extenderlo con escalado YaRN, pero el campo `rope_scaling` es un alias heredado que sobrescribe `rope_parameters` y rompe la exportacion a GGUF con `KeyError: 'full_attention'`, por lo que se descarto la extension.

El corpus de entrenamiento suma 2.932 filas: 1.994 filas de un corpus nuevo generado externamente y validado (0 filas malformadas, 0 instrucciones o salidas duplicadas, 0 tokens especiales, 0 filtraciones de identidad), 606 filas heredadas del corpus de Hertz 0.5, 309 filas de terminologia cientifica CS↔EN construidas de forma determinista a partir de una lista fija de terminos, 8 ejemplos de formato con respuesta primero y 15 filas de identidad escritas a mano. No se menciona RLHF ni DPO. La innovacion destacable no es arquitectonica sino metodologica: el autor documenta que las filas de consulta directa de terminos (una palabra por termino) provocaban memorizacion literal en lugar de aprendizaje de formacion de terminos, y que descartar por completo el corpus acumulado de versiones anteriores degradaba la terminologia checa; la solucion fue reintroducir 606 filas de refuerzo acumulativo y bajar el rango LoRA de 32 a 16.

## Capacidades

- Generacion de texto conversacional en checo e ingles, con formato de respuesta primero (answer-first).
- Razonamiento y resolucion de preguntas de nivel universitario en biologia, quimica, matematicas y fisica.
- Traduccion de terminologia cientifica entre checo e ingles en ambas direcciones, con mayor solidez en CS→EN (82,5 %) que en EN→CS (65,0 %).
- Programacion y desarrollo web, segun las etiquetas declaradas por el autor (programming, webdev).
- Personalidad definida mediante system prompt: identidad propia y tono directo e ingenioso, que requiere aplicar el Modelfile para activarse.
- Formato conversacional compatible con endpoints y con el pipeline text-generation.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistencia en estudios universitarios de STEM en checo: el modelo responde preguntas de biologia, quimica, matematicas y fisica con un 79,2 % de acierto en el subconjunto MMLU-Pro STEM del autor, adecuado para tutoria interactiva con contexto largo de apuntes o enunciados.
- Traduccion de documentacion cientifica CS↔EN: util para articulos, fichas tecnicas y glosarios, con la advertencia de que la direccion EN→CS rinde peor (65,0 %) y conviene revision humana en terminos especializados.
- Generacion y revision de codigo en entornos bilingues: las etiquetas de programacion y webdev indican uso previsto en tareas de desarrollo; al ser un modelo de 12B cabe en una GPU de consumo cuantizado, lo que permite integrarlo en flujos locales de autocompletado o revision de parches.
- Despliegue local con Ollama para equipos sin acceso a la nube: el GGUF Q4_K_M de aproximadamente 7,4 GB se ejecuta en GPUs consumer con 8-12 GB de VRAM, con la ventana de 262.144 tokens disponible para procesar repositorios o documentos extensos.
- Chatbot de soporte tecnico especializado: la ventana de contexto permite mantener conversaciones multi-turno con manuales o bases de conocimiento largas adjuntas, y el formato answer-first reduce las respuestas que requieren reformulacion.
- Normalizacion de terminologia en pipelines de datos cientificos: las 309 filas de terminologia determinista y el benchmark propio permiten usar el modelo para unificar terminos entre corpus checos e ingleses antes de indexarlos.
- Prototipado de asistentes con personalidad definida: el Modelfile incluido permite fijar identidad y tono de forma reproducible, util para demos y pruebas de producto.

## Benchmarks y rendimiento

MMLU-Pro STEM (240 preguntas reservadas, subconjunto propio del proyecto, misma cuantizacion Q4_K_M y mismo codigo de correccion):

| Area | Base | Hertz 0.4 | Hertz 0.5 | Hertz 0.6 |
|---|---|---|---|---|
| Biologia | 86,7 % | 76,7 % | 78,3 % | 91,7 % |
| Quimica | 61,7 % | 45,0 % | 53,3 % | 61,7 % |
| Matematicas | 83,3 % | 76,7 % | 78,3 % | 90,0 % |
| Fisica | 71,7 % | 56,7 % | 65,0 % | 73,3 % |
| Total | 75,8 % | 63,7 % | 68,8 % | 79,2 % |

Benchmark de terminologia cientifica checo-ingles (206 terminos reservados):

| Direccion | Hertz 0.3 | Hertz 0.5 | Hertz 0.6 |
|---|---|---|---|
| CS→EN | 79,6 % | 81,6 % | 82,5 % |
| EN→CS | 51,5 % | 69,9 % | 65,0 % |
| Total | 65,5 % | 75,7 % | 73,8 % |

Dato adicional: solo 18 de 240 respuestas (7,5 %) requirieron la repeticion de respaldo en Hertz 0.6, frente a 46 de 240 (19 %) en Hertz 0.5.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB en bf16 para los 11,95B parametros; aproximadamente 7,4 GB con GGUF Q4_K_M; alrededor de 4-5 GB con cuantizaciones Q3 o Q2, con perdida de calidad no evaluada por el autor.
- GPUs recomendadas: A100 40 GB o H100 para inferencia en bf16 con contexto largo; RTX 4090 (24 GB) para bf16 ajustado o Q8; RTX 3090, RTX 4080 y RTX 4070 Ti para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 8 GB o mas, aunque el contexto completo de 262.144 tokens exige mas memoria para la cache KV.
- Opciones de despliegue: llama.cpp, Ollama (via `ollama create` con el Modelfile del repositorio), y servidores compatibles con endpoints para los pesos safetensors. No se documenta soporte verificado de vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro STEM (benchmark propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KucLab Hertz 0.6 | 11,95B | 262.144 | 79,2 % | Apache 2.0 | Hugging Face, GGUF y LoRA |
| google/gemma-4-12B-it (base) | 11,95B | 262.144 | 75,8 % | Apache 2.0 | Hugging Face |
| KucLab Hertz 0.5 | 11,95B | 262.144 | 68,8 % | Apache 2.0 | Hugging Face |
| KucLab Hertz 0.4 | 11,95B | 262.144 | 63,7 % | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada; los unicos datos comparativos publicados son frente al modelo base y a versiones anteriores del mismo proyecto.

## Limitaciones y advertencias

- El benchmark MMLU-Pro STEM es un subconjunto propio de 240 preguntas, no el conjunto oficial completo, por lo que los porcentajes no son directamente comparables con cifras publicadas de otros modelos.
- La terminologia EN→CS retrocede respecto a Hertz 0.5 (65,0 % frente a 69,9 %); el autor reconoce que no logro igualar el pico anterior en ambas metricas a la vez.
- El corpus de entrenamiento es muy pequeno (2.932 filas), lo que limita la generalizacion fuera de los dominios cubiertos y aumenta el riesgo de sobreajuste al formato de respuesta primero.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de calibracion; el modelo puede generar terminos cientificos plausibles pero incorrectos, especialmente en la direccion EN→CS.
- Sesgos conocidos: no disponible; el autor no publica analisis de sesgos.
- Limitaciones de idioma: solo checo e ingles declarados; el rendimiento en castellano no esta evaluado.
- La identidad y personalidad del modelo dependen de aplicar el system prompt mediante el Modelfile; un `ollama pull` directo hace que el modelo se identifique como un Gemma generico.
- El contexto no se puede extender con YaRN en esta arquitectura sin romper la exportacion a GGUF; cualquier necesidad de mas de 262.144 tokens requiere otra tecnica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base google/gemma-4-12B-it, que conviene revisar antes de desplegar en produccion.
- No hay evidencia publicada de soporte de tool calling ni de uso en agentes; no debe asumirse en pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KucLab/kuclab-hertz-0.6
- Sitio del autor: https://kuclab.org
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelfile para Ollama: https://huggingface.co/KucLab/kuclab-hertz-0.6/resolve/main/Modelfile
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
