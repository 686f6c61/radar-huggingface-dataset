# Aleph-Alpha/Bienenelfe-Mini-Base

## Resumen

Bienenelfe-Mini Base es el modelo base preentrenado de la familia Bienenelfe-Mini, desarrollada por Aleph-Alpha. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 11.924.513.024 parametros totales, disenado especificamente para procesar texto en aleman e ingles. Su publicacion forma parte de una estrategia de liberacion por etapas (base, SFT y RL) que permite a la comunidad investigadora estudiar que aporta cada fase de entrenamiento.

El modelo ha sido sometido a una extension de contexto largo tras su preentrenamiento, y su checkpoint principal (`main`) es una fusion de los ultimos 17 checkpoints de mid-training (pasos 20.000 a 30.000) junto con los pasos 500, 1.000 y 1.491 de la fase de extension de contexto, alcanzando aproximadamente 12,1 billones de tokens vistos durante el entrenamiento. No incluye plantilla de chat: debe utilizarse con texto plano como prompt.

La relevancia de este lanzamiento radica en su tamano contenido (apto para ejecutarse y entrenarse con hardware modesto) y en su naturaleza de modelo base sin alineamiento de seguridad, lo que lo convierte en un punto de partida idoneo para investigacion en arquitecturas MoE, pipelines de fine-tuning supervisado, entornos de aprendizaje por refuerzo y herramientas de interpretabilidad. El autor advierte explicitamente que no esta pensado para integracion en sistemas de IA desplegados en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 11.924.513.024 (11,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (extension de contexto largo aplicada; sin cifra explicita en la informacion) |
| Tipos de cuantizacion | no disponible para el modelo base (existe GGUF para la version RL) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria de inferencia | vLLM (requiere el plugin `aleph-alpha-inference`) |
| Tamano del repositorio | 71,6 GB |
| Tokens de entrenamiento | ~12,1 billones (checkpoint final) |
| Etiqueta de pipeline | text-generation |

## Arquitectura y entrenamiento

Bienenelfe-Mini Base emplea una arquitectura Mixture-of-Experts, segun la etiqueta `moe` de su model card. El modelo fue preentrenado hasta los 10,0 billones de tokens (checkpoint `pre-step291419-tokens10.0T`), tras lo cual se realizo una fase de mid-training que alcanzo los 12,0 billones de tokens (fusion de los ultimos 20 checkpoints, pasos 18.125 a 30.000). Posteriormente se aplico una extension de contexto largo, cuyos pasos 500, 1.000 y 1.491 se fusionaron con los ultimos 17 checkpoints de mid-training para producir el modelo base final `main`, con aproximadamente 12,1 billones de tokens acumulados.

El modelo se distribuye con multiples checkpoints accesibles como ramas del repositorio: `pre-step291419-tokens10.0T` (fin del preentrenamiento), `mid-m20-step30000-tokens12.0T` (fusion de los ultimos 20 checkpoints de mid-training) y `long-m20-step1491-tokens12.1T` (checkpoint final con extension de contexto). Esta granularidad permite a los investigadores estudiar la evolucion del modelo a lo largo de las distintas fases. No se especifica en la informacion disponible el numero de expertos, la estrategia de enrutamiento ni la composicion exacta del dataset de entrenamiento, mas alla de que cubre aleman e ingles.

## Capacidades

- Generacion de texto en aleman e ingles como modelo base (sin plantilla de chat; se debe usar texto plano como prompt).
- Capacidad de continuacion de texto y modelado del lenguaje, adecuada para evaluacion de conocimiento linguistico.
- Soporte para fine-tuning supervisado (SFT) y aprendizaje por refuerzo (RL) como punto de partida investigador.
- Apto para entornos de evaluacion y benchmarking de modelos MoE.
- Utilizable en herramientas de interpretabilidad y analisis de comportamiento interno.
- No dispone de tool calling, function calling ni soporte de agentes de forma nativa (es un modelo base).
- No dispone de capacidades multimodales (vision, audio) segun la informacion disponible.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Capacidades multilingues limitadas a aleman e ingles.

## Casos de uso

- Investigacion sobre arquitecturas MoE: el modelo permite analizar el comportamiento de los expertos, el enrutamiento y la especializacion interna, dado que se publican checkpoints intermedios y finales para su estudio comparativo.
- Fine-tuning supervisado para dominios especificos en aleman: al ser un modelo base sin alineamiento, los investigadores pueden aplicar SFT sobre datos propios del dominio (legal, medico, industrial) partiendo de un modelo con buen conocimiento del aleman.
- Entornos de aprendizaje por refuerzo: el checkpoint base sirve como inicializacion para pipelines de RLHF o RLVR, permitiendo estudiar como cambia el modelo tras cada fase de entrenamiento.
- Evaluacion y benchmarking de modelos pequenos: su tamano (11,9 B totales) y su licencia Apache 2.0 lo hacen adecuado para reproducir evaluaciones comparativas frente a otros modelos MoE y densos de tamano similar.
- Herramientas de interpretabilidad: los investigadores pueden inspeccionar activaciones, atencion y patrones de enrutamiento en un modelo con contexto extendido y pesos abiertos.
- Experimentacion academica con hardware modesto: el modelo esta disenado para ejecutarse y entrenarse con recursos limitados, lo que facilita su uso en laboratorios con una o pocas GPU.
- Estudio de la extension de contexto: las ramas de checkpoint permiten comparar el comportamiento antes y despues de la extension de contexto largo en tareas de recuperacion y comprension de documentos extensos.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de preentrenamiento entre modelos base, con etiquetas de idioma (EN/DE) y agrupacion por parametros activos (MoE de 0,6-1 B y 3-4 B; densos de 0,8-1,1 B, 1,6-2,5 B y 4 B). Sin embargo, los valores numericos concretos de los benchmarks no estan disponibles en la informacion proporcionada (la tabla aparece truncada). Los modelos de comparacion mencionados incluyen Gemma 4 E2B (con 2,3 B de parametros efectivos) y los modelos de mayor tamano Bienenelfe 1.1 y Bienenelfe 1.0, que se excluyen de la comparativa principal.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11,9 B parametros totales, en precision completa (bf16/fp16) se requieren aproximadamente 24 GB solo para pesos; en cuantizacion de 8 bits, unos 12 GB; en 4 bits, unos 6-7 GB (estimaciones teoricas, no confirmadas en la informacion).
- GPU recomendadas: para bf16 se necesitan GPU con 24 GB o mas (RTX 3090/4090, A10G, L4 con cuantizacion, A100 40/80 GB, H100). Para cuantizacion 4-8 bits, GPU consumer de 8-16 GB podrian ser suficientes, aunque el modelo base no publica GGUF oficial (solo la version RL lo hace).
- Cabe en GPU consumer: si, en configuraciones cuantizadas; en bf16 cabe en RTX 3090/4090 (24 GB) con margen limitado para el contexto.
- Opciones de despliegue: vLLM es la via oficial, requiriendo el paquete `aleph-alpha-inference>=3` (plugin de vLLM para Bienenelfe) o la imagen de contenedor `ghcr.io/aleph-alpha/aleph-alpha-inference`. El modelo se sirve con `vllm serve Aleph-Alpha/Bienenelfe-Mini-Base` y se consulta via el endpoint `/v1/completions`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini Base | 11,9 B totales | MoE | no disponible (contexto extendido) | Apache 2.0 | Hugging Face (safetensors, vLLM) |
| Gemma 4 E2B | 2,3 B efectivos | MoE | no disponible | no disponible en la informacion | no disponible en la informacion |
| Bienenelfe 1.1 | mayor que Mini | MoE | no disponible | no disponible en la informacion | Hugging Face |
| Bienenelfe 1.0 | mayor que Mini | MoE | no disponible | no disponible en la informacion | no disponible en la informacion |

La model card situa a Bienenelfe-Mini Base en la categoria de modelos MoE con 0,6-1 B de parametros activos, comparandolo con modelos densos de 0,8-1,1 B, 1,6-2,5 B y 4 B. Los datos numericos de rendimiento por benchmark no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin alineamiento de seguridad: puede generar contenido inseguro, danino o inapropiado; el autor advierte explicitamente que no debe integrarse en sistemas de IA comercializados ni en sistemas de apoyo a decisiones.
- Sin plantilla de chat: debe usarse con texto plano; no es adecuado para dialogos multi-turno sin un fine-tuning previo.
- Idiomas limitados a aleman e ingles; no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje preentrenados, no mitigado por RLHF.
- No dispone de tool calling, agentes ni capacidades multimodales.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe explicitamente el uso en sistemas desplegados en produccion; esta restriccion de uso previsto debe tenerse en cuenta.
- El despliegue requiere el plugin propietario `aleph-alpha-inference` y una version concreta de vLLM, lo que anade dependencia de tooling especifico.
- La longitud exacta de contexto no se especifica en la informacion disponible, aunque se aplico una fase de extension de contexto largo.
- El modelo no ha sido evaluado con datos de benchmarks numericos accesibles en la informacion proporcionada, lo que limita la comparacion cuantitativa con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base
- Version SFT: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- Version RL: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Version GGUF (RL): https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Modelo Bienenelfe 1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Repositorio del paquete de inferencia: https://github.com/Aleph-Alpha/aleph-alpha-inference
- Imagen de contenedor: ghcr.io/aleph-alpha/aleph-alpha-inference
