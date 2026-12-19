# Aleph-Alpha/Bienenelfe-Mini-Base

## Resumen

Bienenelfe-Mini Base es el modelo base preentrenado de la familia Bienenelfe-Mini, desarrollada por Aleph-Alpha. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 11.924.513.024 parámetros totales según los metadatos del Hub, orientado a la generación de texto en alemán e inglés. Corresponde a la etapa posterior a la extensión de contexto largo y se publica sin plantilla de chat: debe utilizarse con texto plano como entrada.

El modelo forma parte de una release escalonada que publica un checkpoint por cada fase de entrenamiento (base, SFT y RL), de modo que la comunidad investigadora pueda estudiar qué cambia en cada etapa o reutilizar los pesos como punto de partida para sus propios procesos de ajuste supervisado o aprendizaje por refuerzo. Aleph-Alpha lo describe explícitamente como un modelo destinado a investigación sobre modelos de lenguaje y, en particular, sobre arquitecturas MoE, y no como un componente para sistemas en producción.

Su relevancia actual radica en dos factores: por un lado, es lo bastante pequeño como para ejecutarse y entrenarse con hardware modesto; por otro, se distribuye bajo licencia Apache 2.0, lo que facilita su uso experimental y su integración en pipelines de evaluación e interpretabilidad sin las restricciones habituales de otras familias de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 11.924.513.024 (aproximadamente 11,9 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (se menciona extension de contexto largo, sin cifra) |
| Tipos de cuantizacion | No disponible para este checkpoint base; existe version GGUF de la etapa RL (Bienenelfe-Mini-GGUF) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 71,6 GB) |

## Arquitectura y entrenamiento

Bienenelfe-Mini Base es un modelo transformer con arquitectura de mezcla de expertos (MoE), tal como indican las etiquetas del Hub y la model card. No se han publicado en la informacion disponible detalles sobre el numero de expertos, el mecanismo de enrutamiento, la dimension oculta ni el numero de capas. El checkpoint `main` es una fusion de los ultimos 17 checkpoints de mid-training (pasos 20.000 a 30.000) junto con los pasos 500, 1.000 y 1.491 de la fase de extension de contexto largo, tambien accesible como rama `long-m20-step1491-tokens12.1T`.

El volumen de entrenamiento acumulado se deduce de los nombres de las ramas: el checkpoint `pre-step291419-tokens10.0T` marca el final del preentrenamiento con 10,0 billones de tokens, mientras que `mid-m20-step30000-tokens12.0T` corresponde a una fusion de los ultimos 20 checkpoints de mid-training (pasos 18.125 a 30.000) con 12,0 billones de tokens. La rama principal alcanza los 12,1 billones de tokens tras la extension de contexto. No se especifica en la informacion disponible la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en esta etapa (la model card indica que es un modelo base sin alineamiento de seguridad y sin plantilla de chat).

## Capacidades

- Generacion de texto en aleman e ingles mediante completado de texto plano (sin plantilla de chat).
- Modelado de lenguaje autoregresivo para investigacion y experimentacion.
- Punto de partida para ajuste supervisado (SFT) y aprendizaje por refuerzo (RL), segun el uso previsto declarado por el autor.
- Evaluacion comparativa frente a otros modelos pequenos en benchmarks con etiqueta de idioma EN y DE.
- Soporte de inferencia mediante vLLM a traves del plugin de Bienenelfe incluido en el paquete `aleph-alpha-inference`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion sobre arquitecturas MoE: el modelo permite estudiar el comportamiento de una mezcla de expertos de ~11,9 mil millones de parametros totales en un entorno controlado, comparando checkpoints intermedios (`pre-step291419-tokens10.0T`, `mid-m20-step30000-tokens12.0T`) para analizar como evoluciona el enrutamiento y la especializacion de expertos durante el entrenamiento.
- Ajuste supervisado como linea base: investigadores que necesiten un modelo base bilingue aleman-ingles pueden aplicar SFT sobre Bienenelfe-Mini Base y comparar los resultados con la etapa SFT oficial publicada por Aleph-Alpha.
- Entornos de aprendizaje por refuerzo: el checkpoint base sirve como politica inicial en entornos RL de investigacion, dado que el autor lo declara apto para pipelines de RL y evaluacion.
- Herramientas de interpretabilidad: al ser un modelo pequeno y con checkpoints intermedios accesibles por rama, resulta adecuado para analisis de activaciones, sondas lineales y estudios de representaciones internas en modelos MoE.
- Evaluacion y benchmarking: el modelo puede integrarse en harness de evaluacion para medir rendimiento en tareas de generacion de texto en aleman e ingles, comparandolo con modelos densos de tamano similar.
- Experimentacion con extension de contexto: las ramas de mid-training y de extension de contexto permiten reproducir y analizar el efecto de la extension de contexto largo sobre las capacidades del modelo.
- Docencia y formacion: su tamano reducido permite ejecutarlo y entrenarlo con hardware limitado, lo que lo hace util en cursos y talleres sobre modelos de lenguaje y arquitecturas MoE.

## Benchmarks y rendimiento

La model card incluye una seccion de evaluacion con tablas comparativas de modelos preentrenados (Bienenelfe-Mini Base frente a otros modelos MoE y densos de distintos rangos de parametros activos, con benchmarks etiquetados EN o DE). Sin embargo, los valores numericos de esas tablas no estan presentes en la informacion proporcionada, por lo que no es posible reproducirlos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa basada en el tamano del repo (71,6 GB en safetensors, probablemente en precision de 16 bits), la inferencia en precision completa requeriria del orden de 24 GB o mas de VRAM, aunque este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. El autor indica que el modelo es lo bastante pequeno como para ejecutarse y entrenarse con poco hardware, sin especificar modelos de GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el autor sugiere que el hardware necesario es modesto.
- Opciones de despliegue: vLLM con el plugin de Bienenelfe incluido en el paquete `aleph-alpha-inference` (instalable via `pip install 'aleph-alpha-inference>=3'` o mediante la imagen de contenedor `ghcr.io/aleph-alpha/aleph-alpha-inference`). El ejemplo de la model card usa `vllm serve Aleph-Alpha/Bienenelfe-Mini-Base` y el endpoint `/v1/completions`. Existe una version GGUF para la etapa RL (Bienenelfe-Mini-GGUF), no para este checkpoint base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card presenta una comparativa con modelos preentrenados de categorias MoE (0,6-1B de parametros activos) y densos (0,8-1,1B, 1,6-2,5B y 4B), incluyendo referencias a Gemma 4 E2B (con 2,3B de parametros efectivos) y a los modelos mayores de la propia familia, Bienenelfe 1.1 y Bienenelfe 1.0. Los resultados numericos de esa tabla no estan disponibles en la informacion proporcionada.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini Base | ~11,9B | No disponible | No disponible | Apache 2.0 | Hugging Face (Aleph-Alpha) |
| Gemma 4 E2B | No disponible | 2,3B efectivos | No disponible | No disponible en la informacion | No disponible en la informacion |
| Bienenelfe 1.1 | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face (Aleph-Alpha) |
| Bienenelfe 1.0 | No disponible | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- Modelo base sin alineamiento de seguridad: el autor advierte explicitamente de que puede producir salidas inseguras, daninas o inapropiadas.
- No debe integrarse en sistemas de IA comercializados o puestos en servicio, ni como componente de sistemas de apoyo a la decision, segun la model card.
- No dispone de plantilla de chat: debe utilizarse con texto plano; no es adecuado para conversacion multi-turno sin ajuste previo.
- Cobertura linguistica limitada a aleman e ingles; no se documenta soporte para otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible, aunque se menciona una fase de extension de contexto largo.
- Riesgo de alucinacion: no se documenta de forma especifica, pero es inherente a un modelo base sin ajuste.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Aunque la licencia es Apache 2.0, el uso previsto declarado por el autor es exclusivamente de investigacion; conviene revisar los terminos antes de cualquier despliegue.
- Requiere el paquete `aleph-alpha-inference` y su plugin de vLLM para la inferencia; no se garantiza compatibilidad con otras herramientas de despliegue para este checkpoint base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base
- Etapa SFT: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- Etapa RL: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Version GGUF de la etapa RL: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Modelo mayor de la familia: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Repositorio del paquete de inferencia: https://github.com/Aleph-Alpha/aleph-alpha-inference
