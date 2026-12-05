# assetsart/lokal-n1-inkling-2-mini

## Resumen

lokal-n1-inkling-2-mini es un modelo de lenguaje multimodal (texto e imagen) de tipo mezcla de expertos (MoE) desarrollado por assetsart como un ajuste fino destilado del modelo Inkling-2-Mini de Thinking Machines Lab. El modelo parte de la arquitectura del original, con 24 capas de las cuales las 12 centrales se ejecutan tres veces por token, y ha sido reducido y cuantizado para caber en un solo GPU de consumo o en un Mac con 16 GB de memoria unificada. El resultado es un modelo de 18.400 millones de parametros totales y unos 2.600 millones activos por token, con un archivo de solo 6,5 GB.

El objetivo del proyecto es ofrecer una version compacta y practica del modelo original orientada a tareas de tool calling, generacion de codigo, trabajo web y flujos de agentes, manteniendo una ventana de contexto de hasta 1 millon de tokens. Para ello se eliminan expertos poco relevantes (se conservan 2.105 de 3.072), se reduce la precision de los pesos (expertos en 3 o 2 bits, atencion y codificador visual en 4 bits) y se reentrena por destilacion sobre datos publicos de uso de herramientas, agentes y codigo.

Es relevante ahora porque demuestra que un modelo MoE con capacidades de agente y contexto muy largo puede desplegarse en hardware asequible, con runtimes propios (lokal, un fork de vLLM y una implementacion MLX para Apple silicon) y una licencia Apache 2.0 que permite uso comercial. El modelo esta pensado principalmente para ingles y no esta afiliado ni respaldado por Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle en capas centrales (24 capas, las 12 centrales se ejecutan 3 veces por token) |
| Parametros totales | 18.400 millones (segun model card); 6.094.975.289 en safetensors del repo |
| Parametros activos | Aproximadamente 2.600 millones por token |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | Expertos en 3 o 2 bits; atencion, tablas de tokens y codificador visual en 4 bits; tag 8-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (no es un checkpoint de Transformers; requiere codigo propio `lokal_n1`) |

## Arquitectura y entrenamiento

El modelo hereda el diseno de "loop" de Inkling-2-Mini: 24 capas en las que las 12 centrales se reejecutan tres veces por token, con 8 expertos activados por token sobre un total reducido a 2.105 expertos (de los 3.072 originales), algunos de ellos reentrenados. La reduccion de tamano combina poda de expertos y cuantizacion agresiva: expertos en 3 o 2 bits y el resto de componentes (atencion, tablas de tokens, codificador visual) en 4 bits, lo que lleva el modelo de 19,5 GB a 6,5 GB. El codigo de inferencia es propio (`lokal_n1`) y no es compatible con el de Inkling 2.

El entrenamiento se realiza por destilacion: en cada posicion el modelo aprende la distribucion del siguiente token del modelo original, sobre datos publicos de uso de herramientas, agentes y codigo (Rust, TypeScript, Python, HTML, CSS, JavaScript), transcripciones multiagente generadas por el modelo original y datos de trabajo web (aplicaciones React + TypeScript + Tailwind, HTML/CSS, preguntas de frontend, paginas y componentes Tailwind, escenas Three.js). Ademas, se incorporan tres "habilidades" que el modelo original tenia en contexto y que lokal-n1 aprende sin ellas: karpathy-guidelines, vibe-arch y bun. Los archivos de habilidades estan disponibles en la carpeta `skills/` del repositorio.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (valores de 0 a 0.99, con niveles none, minimal, low, medium, high y max; por defecto 0.9).
- Tool calling y function calling, con soporte en el servidor compatible con OpenAI de lokal y en el fork de vLLM (parser `inkling`).
- Capacidades de agente y razonamiento multi-paso, orientadas a flujos de trabajo con herramientas.
- Generacion de codigo en Rust, TypeScript, Python, HTML, CSS y JavaScript.
- Trabajo web: generacion de aplicaciones React + TypeScript + Tailwind, componentes y paginas Tailwind, y escenas Three.js.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador visual cuantizado a 4 bits.
- Capacidades multilingues limitadas al ingles.
- Modo de pensamiento previo a la respuesta (etiquetas think gestionadas por el parser de razonamiento).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana extendida, adecuado para historiales extensos o documentacion de soporte adjunta.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o completar codigo en Rust, TypeScript, Python y JavaScript, con un servidor compatible con OpenAI.
- Desarrollo de frontend asistido: genera aplicaciones React + TypeScript + Tailwind y componentes, con habilidades integradas de arquitectura (vibe-arch) y estilo de codigo (karpathy-guidelines).
- Agentes autonomos con herramientas: su soporte de tool calling y razonamiento multi-paso permite construir agentes que ejecutan comandos (la implementacion MLX incluye una herramienta bash con confirmacion previa) y encadenan llamadas.
- Asistente de terminal: el runtime lokal incluye un chat de terminal y un servidor local, util para entornos de desarrollo sin dependencia de la nube.
- Procesamiento de imagenes y texto: al ser image-text-to-text, puede emplearse en tareas que combinen capturas, diagramas o interfaces con instrucciones textuales.
- Despliegue en hardware de consumo: con 6,5 GB de archivo y unos 7 GB de memoria en GPU (7,1 GB en Mac con MLX), es viable en un solo GPU o en un Mac de 16 GB para prototipado y uso personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta datos de velocidad de inferencia:

| Runtime | Hardware | 1 peticion (tok/s) | 8 peticiones (tok/s) | 32 peticiones (tok/s) |
|---|---|---|---|---|
| lokal | RTX PRO 6000 Blackwell | 200 | 1.159 | 2.804 |
| vLLM (fork) | RTX PRO 6000 Blackwell | 179 | 999 | 2.775 |

Lectura de prompt: aproximadamente 4.400 tokens/s con un prompt de 1K tokens (medido con lokal). Mediciones realizadas tras calentamiento, 256 tokens por peticion, media de tres ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 7 GB en GPU mas el contexto; 7,1 GB en Mac (MLX). El archivo del modelo ocupa 6,5 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (medido); cualquier GPU NVIDIA con al menos 8 GB de VRAM deberia poder alojar el modelo, aunque no se especifican minimos oficiales.
- Cabe en GPU de consumo: si, con aproximadamente 7 GB de memoria; tambien en un Mac con 16 GB de memoria unificada mediante MLX.
- Opciones de despliegue: runtime lokal (binario con kernels CUDA propios y servidor compatible con OpenAI), fork de vLLM (`AssetsArt/vllm`, rama `lokal-n1`) y MLX para Apple silicon.
- Latencia y throughput: ver tabla de velocidad; 200 tok/s con una peticion y hasta 2.804 tok/s agregados con 32 peticiones en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lokal-n1-inkling-2-mini | 18,4B totales / ~2,6B activos | 1M tokens | Apache 2.0 | Hugging Face, runtime propio, fork vLLM, MLX |
| thinkingmachines/Inkling-2-Mini (modelo base) | no disponible | 1M tokens | Apache 2.0 | Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse sobre datos publicos y transcripciones generadas por el modelo original, puede heredar sesgos de estos.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo, puede producir respuestas incorrectas, especialmente en tareas de codigo o datos facticos.
- Limitaciones de contexto o idioma: solo soporta ingles; aunque el contexto llega a 1M tokens, el rendimiento real con contextos muy largos no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe consultar `LICENSE` y `NOTICE`; el modelo no esta afiliado ni respaldado por Thinking Machines Lab.
- Caveat de produccion: no es un checkpoint de Transformers; requiere el codigo propio `lokal_n1`, el fork de vLLM o la implementacion MLX. Se recomienda temperatura entre 0,6 y 1,0 y evitar 0, ya que respuestas largas con decodificacion greedy pueden entrar en bucle.
- El numero de parametros reportado en la model card (18,4B) no coincide con el recuento de safetensors del repositorio (6.094.975.289), probablemente por la cuantizacion; conviene verificarlo antes de dimensionar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/assetsart/lokal-n1-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio lokal: https://github.com/AssetsArt/lokal
- Fork de vLLM: https://github.com/AssetsArt/vllm/tree/lokal-n1
- Habilidades karpathy-guidelines: https://github.com/multica-ai/andrej-karpathy-skills
- Habilidad vibe-arch: https://github.com/AssetsArt/vibe-arch
