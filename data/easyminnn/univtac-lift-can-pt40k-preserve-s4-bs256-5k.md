# easyminnn/univtac-lift-can-pt40k-preserve-s4-bs256-5k

## Resumen

`univtac-lift-can-pt40k-preserve-s4-bs256-5k` es un checkpoint de pesos (solo politica final, EMA, en bf16 y formato torch DCP) publicado por el usuario `easyminnn` en Hugging Face. Por el nombre del repositorio y la model card, se trata de un modelo de tipo *tactile world-action model* (WAM) orientado a tareas de manipulación robótica, concretamente a una tarea de "lift can" (levantar una lata) entrenada con el framework `cosmos-framework` del autor `jiminlx`.

El repositorio contiene únicamente los pesos finales de la iteración 5000 (`iter_000005000/model`), sin estado del optimizador, y ocupa 32,0 GB. La model card referencia la configuración de entrenamiento (`config.yaml`), el comando de lanzamiento (`launch_info.yaml`) y el directorio de ejecución original en un almacenamiento DDN de NAVER.

No se dispone de información pública sobre arquitectura, número de parámetros, licencia, idiomas ni resultados de benchmarks. La ficha se redacta con los datos disponibles y marca explícitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo world-action model / politica para manipulación robótica, según el nombre del repo y la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint), bf16, solo pesos EMA finales |

## Arquitectura y entrenamiento

La model card indica que se trata de los pesos finales de la política (EMA) de la iteración 5000, escritos por el componente `FinalEMAWeights`. No se incluye estado del optimizador. El entrenamiento se realizó con el framework `cosmos-framework` (repositorio `github.com/jiminlx/cosmos-framework`, rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`).

El nombre del checkpoint sugiere una configuración de entrenamiento con `pt40k` (posiblemente 40 000 pasos previos de preentrenamiento), `preserve-s4`, `bs256` (tamaño de batch 256) y `5k` (5000 iteraciones de la fase actual). La tarea parece ser "lift can" dentro de un conjunto de tareas `univtac`. No se dispone de detalles sobre la composición del dataset, número de tokens, uso de RLHF/DPO ni innovaciones técnicas concretas.

## Capacidades

- Política de control para manipulación robótica (según el nombre del repositorio y la model card, tarea "lift can").
- Posible integración con el framework `cosmos-framework` para entrenamiento e inferencia.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo.
- No se documenta ningún modo especial (thinking, visión, audio, etc.).

## Casos de uso

- Investigación en manipulación robótica: el checkpoint puede cargarse en el framework `cosmos-framework` para reproducir o continuar el entrenamiento de la tarea "lift can" con la configuración `config.yaml`.
- Evaluación de políticas entrenadas: los pesos EMA finales permiten evaluar el rendimiento de la política tras 5000 iteraciones sin necesidad de reconstruir el estado del optimizador.
- Punto de partida para fine-tuning: al ser pesos bf16 en torch DCP, pueden servir como inicialización para nuevas tareas de manipulación dentro del mismo framework.
- Comparación de configuraciones: el nombre del checkpoint (`pt40k`, `preserve-s4`, `bs256`, `5k`) facilita comparar esta ejecución con otras variantes del mismo proyecto.
- Reproducibilidad de experimentos: la model card incluye el commit exacto del código y las rutas del directorio de ejecución original, lo que permite reconstruir el entorno de entrenamiento.
- Integración en pipelines de simulación robótica: si el framework lo soporta, los pesos podrían desplegarse en entornos simulados para validar la política antes de transferirla a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB en bf16, lo que da una cota inferior aproximada del espacio necesario para cargar los pesos completos (sin contar activaciones ni buffers).
- GPU recomendadas: no disponible. Por el tamaño del checkpoint (32 GB), se requerirían GPU con al menos 32-40 GB de VRAM para cargar los pesos en bf16 (por ejemplo, A100 40/80 GB, H100, o configuraciones multi-GPU).
- Compatibilidad con GPU de consumo: poco probable en una sola GPU de consumo (RTX 4090 tiene 24 GB), salvo cuantización o sharding, no documentados.
- Opciones de despliegue: no disponible. El formato torch DCP sugiere carga mediante PyTorch y el framework `cosmos-framework`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin documentación de arquitectura, parámetros ni datos de entrenamiento: difícil evaluar idoneidad para producción.
- Solo se publican pesos EMA finales, sin estado del optimizador: no permite reanudar el entrenamiento exactamente desde la iteración 5000.
- El repositorio ocupa 32,0 GB, lo que implica requisitos de almacenamiento y VRAM considerables.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero no se documenta el dominio de generalización de la política.
- La model card referencia rutas internas (`/data/...`) y un almacenamiento DDN de NAVER que no son accesibles públicamente.
- No se documenta soporte multilingüe ni de texto; el uso previsto parece limitado a control robótico.
- Verificar la compatibilidad del commit `b903e790b5e76ecc11e06003b60994137860e930` de `cosmos-framework` antes de intentar cargar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-lift-can-pt40k-preserve-s4-bs256-5k
- Código del framework: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
