# Aleph-Alpha/Bienenelfe-Mini-Base

## Resumen

Bienenelfe-Mini-Base es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Aleph-Alpha, un laboratorio aleman de IA. Con 11.924.513.024 parametros totales, es la version base preentrenada de la familia Bienenelfe-Mini, publicada tras la fase de extension de contexto largo. El modelo esta disenado exclusivamente para investigacion sobre modelos de lenguaje y, en particular, sobre arquitecturas MoE, y no ha pasado por alineamiento de seguridad.

El modelo forma parte de una estrategia de publicacion por etapas: Aleph-Alpha libera un checkpoint tras cada fase de entrenamiento (preentrenamiento, mid-training y extension de contexto) para que los investigadores puedan estudiar que cambia en cada etapa o usarlos como punto de partida para sus propios ajustes supervisados o de refuerzo. El checkpoint principal es una fusion de los ultimos 17 checkpoints de mid-training (pasos 20.000 a 30.000) y de los pasos 500, 1.000 y 1.491 de la extension de contexto, entrenado sobre aproximadamente 12,1 billones de tokens.

Su relevancia actual radica en que ofrece una arquitectura MoE de ~12B parametros totales con un coste de inferencia reducido (parametros activos no disponibles en la informacion proporcionada), disenada para ejecutarse y entrenarse en hardware modesto. Soporta aleman e ingles, se distribuye bajo licencia Apache 2.0 y se sirve mediante vLLM con el plugin propietario `aleph-alpha-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 11.924.513.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (extension de contexto largo aplicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Bienenelfe-Mini-Base es un transformer con arquitectura de mezcla de expertos (MoE). El modelo paso por tres fases de entrenamiento documentadas: un preentrenamiento que finaliza en el checkpoint `pre-step291419-tokens10.0T` (10,0 billones de tokens), un mid-training que finaliza en `mid-m20-step30000-tokens12.0T` (12,0 billones de tokens) y una extension de contexto largo que finaliza en el checkpoint principal (12,1 billones de tokens). El checkpoint `main` es una fusion de los ultimos 17 checkpoints de mid-training (pasos 20.000 a 30.000) y de los pasos 500, 1.000 y 1.491 de la extension de contexto.

El modelo no fue entrenado con plantilla de chat: debe usarse con texto plano como prompt. No se dispone de informacion sobre la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) mas alla de la propia arquitectura MoE y la extension de contexto. El numero de parametros activos por token no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de texto en aleman e ingles (modelo base, sin plantilla de chat).
- Razonamiento y continuacion de texto en texto plano.
- Base para ajuste supervisado (SFT) y aprendizaje por refuerzo (RL) por parte de investigadores.
- Punto de partida para estudiar el efecto de cada etapa de entrenamiento (preentrenamiento, mid-training, extension de contexto).
- Adecuado para entornos de evaluacion, benchmarking e interpretabilidad.
- No dispone de tool calling, function calling, modo thinking, vision ni audio segun la informacion disponible.
- No dispone de capacidades de agente ni razonamiento multi-paso entrenadas explicitamente (es un modelo base).

## Casos de uso

- Investigacion sobre arquitecturas MoE: el modelo permite analizar el comportamiento de los expertos, el enrutamiento y el efecto del mid-training comparando los distintos checkpoints publicados como ramas.
- Punto de partida para SFT: investigadores pueden ajustar el modelo base con sus propios datasets supervisados para tareas concretas en aleman o ingles, aprovechando que es "lo bastante pequeno para ejecutarse y entrenarse en poco hardware".
- Entornos de RL: el modelo puede integrarse en pipelines de aprendizaje por refuerzo como politica inicial, tal como indica la model card.
- Evaluacion y benchmarking: sirve como referencia para comparar con otros modelos pequenos en tareas en ingles y aleman (los benchmarks de la model card llevan etiqueta EN/DE).
- Herramientas de interpretabilidad: al publicar checkpoints intermedios, permite estudiar que cambia en cada etapa de entrenamiento y analizar las representaciones internas.
- Estudio de la extension de contexto: la rama `long-m20-step1491-tokens12.1T` permite investigar como la extension de contexto afecta al rendimiento en tareas de contexto largo.
- Experimentacion con cuantizacion y despliegue: al ser un MoE de ~12B, es un candidato para probar tecnicas de cuantizacion y servir con vLLM en hardware de gama media.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion comparativa de preentrenamiento con modelos pequenos recientes (Marco-Nano, Gemma 4 E2B y otros), pero los valores numericos concretos no estan disponibles en la informacion proporcionada (la tabla aparece truncada). No se han podido extraer resultados numericos de MMLU, HumanEval, GSM8K ni de otros benchmarks.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 11.924.513.024 parametros totales, en precision completa (BF16) los pesos ocuparian aproximadamente 24 GB, por lo que cabria en una GPU de 24 GB o superior (por ejemplo, RTX 4090, A100 40 GB, H100). Con cuantizacion a 8 bits o 4 bits el requisito se reduciria, pero no se documentan formatos de cuantizacion soportados.
- GPU recomendadas: no especificadas en la informacion; por tamano, A100, H100 o RTX 4090 son opciones plausibles.
- Cabe en GPU consumer: probablemente si en RTX 4090 (24 GB) en BF16, segun el calculo de tamano; no confirmado por el autor.
- Opciones de despliegue: vLLM mediante el paquete `aleph-alpha-inference>=3` o la imagen de contenedor `ghcr.io/aleph-alpha/aleph-alpha-inference`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card compara Bienenelfe-Mini-Base con varios modelos pequenos recientes, entre ellos Marco-Nano y Gemma 4 E2B (cuyos parametros activos efectivos son 2,3B). Los valores numericos de la comparativa no estan disponibles en la informacion proporcionada.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bienenelfe-Mini-Base | 11,92B (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Marco-Nano | no disponible | no disponible | no disponible | no disponible |
| Gemma 4 E2B | no disponible (2,3B activos efectivos) | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento, contexto o parametros de los modelos alternativos.

## Limitaciones y advertencias

- Modelo base sin alineamiento de seguridad: puede producir salidas inseguras, daninas o inapropiadas.
- Uso previsto exclusivamente para investigacion; la model card indica explicitamente que no debe integrarse en sistemas de IA comercializados ni en sistemas de apoyo a decisiones.
- No fue entrenado con plantilla de chat; debe usarse con texto plano.
- Solo soporta aleman e ingles.
- Riesgo de alucinacion inherente a un modelo base sin ajuste.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto: la longitud exacta de contexto no se especifica; aunque se aplico extension de contexto, no se detalla la ventana final.
- La licencia Apache 2.0 permite uso comercial, pero la model card restringe el uso previsto a investigacion, lo que genera una tension entre licencia y uso recomendado.
- Requiere el paquete propietario `aleph-alpha-inference` y una version concreta de vLLM, lo que limita la portabilidad del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base
- Repositorio del paquete de inferencia: https://github.com/Aleph-Alpha/aleph-alpha-inference
- Modelo relacionado Bienenelfe 1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Imagen de contenedor: ghcr.io/aleph-alpha/aleph-alpha-inference
