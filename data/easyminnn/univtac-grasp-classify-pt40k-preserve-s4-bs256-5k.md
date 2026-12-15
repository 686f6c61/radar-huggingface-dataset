# easyminnn/univtac-grasp-classify-pt40k-preserve-s4-bs256-5k

## Resumen

`univtac-grasp-classify-pt40k-preserve-s4-bs256-5k` es un checkpoint de pesos finales (EMA, iteración 5000) de un modelo de política entrenado en el framework Cosmos, publicado por el usuario `easyminnn` en Hugging Face. Por el nombre y la ruta interna (`cosmos3-tactile-wam/univtac/univtac_grasp_classify...`) se trata de un modelo de tipo "world-action model" táctil orientado a clasificación de agarres (grasp classification), es decir, una política para robótica manipulativa que consume señales táctiles y produce decisiones de agarre.

El repositorio contiene únicamente los pesos finales en formato bf16 y torch DCP (`iter_000005000/model`), sin estado del optimizador, y ocupa 32,0 GB. No se publica información sobre arquitectura, número de parámetros, contexto, licencia ni idiomas, y el modelo no registra descargas ni likes en el momento de la consulta.

Su relevancia es limitada fuera del contexto del proyecto original: es un artefacto de investigación reproducible (se referencia el commit exacto del código y la configuración de entrenamiento) más que un modelo listo para uso general. No hay model card descriptiva ni datos de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (framework Cosmos, tipo tactile WAM según la ruta del run) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP en bf16 (`iter_000005000/model`) |
| Tamano del repositorio | 32,0 GB |
| Iteracion del checkpoint | 5000 (EMA final) |
| Pipeline de Hugging Face | no disponible |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada. La model card indica que los pesos provienen de un entrenamiento en el framework `cosmos-framework` (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`) con el identificador de run `univtac-grasp-classify-pt40k-preserve-s4-bs256-5k`, lo que sugiere un entrenamiento de clasificación de agarre con señales táctiles (`tactile-wam`), preentrenamiento de 40k pasos (`pt40k`), tamaño de batch 256 (`bs256`) y 5k iteraciones adicionales.

El checkpoint publicado corresponde a los pesos EMA finales (`FinalEMAWeights`), sin estado del optimizador. No se especifican el número de tokens, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Clasificación de agarres (grasp classification) en el dominio robótico, según el nombre del run.
- Procesamiento de señales táctiles, según la ruta `cosmos3-tactile-wam`.
- Generación de texto: no disponible.
- Razonamiento, código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en manipulación robótica táctil: el checkpoint puede cargarse en el framework Cosmos (commit indicado) para reproducir experimentos de clasificación de agarre sobre datos táctiles.
- Evaluación de políticas de agarre en simulación: los pesos EMA finales permiten medir el rendimiento de la política tras 5000 iteraciones de entrenamiento en el entorno de evaluación del proyecto.
- Punto de partida para fine-tuning: al ser pesos bf16 sin estado del optimizador, son adecuados como inicialización para nuevos experimentos de clasificación de agarre en el mismo framework.
- Comparación de configuraciones de entrenamiento: el nombre del run codifica hiperparámetros (pt40k, preserve, s4, bs256, 5k), lo que facilita compararlo con otros checkpoints del mismo autor.
- Reproducibilidad de resultados: la referencia explícita al commit y a la configuración (`config.yaml`, `launch_info.yaml`) permite reconstruir el pipeline de entrenamiento.
- Integración en pipelines de robótica de laboratorio: siempre que se disponga del código y de las dependencias del framework Cosmos, el modelo puede servir como componente de decisión de agarre en un sistema de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB en bf16, por lo que la carga completa de los pesos requiere al menos ese orden de memoria, aunque no se detalla el desglose entre política y otros componentes.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (los pesos están en torch DCP, formato nativo de PyTorch Distributed Checkpoint, no en GGUF ni safetensors estándar).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (world-action models táctiles para clasificación de agarre) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Ausencia de model card descriptiva: no hay información sobre arquitectura, datos de entrenamiento, evaluación ni uso previsto.
- Licencia no especificada: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue.
- Formato de pesos propietario del framework (torch DCP): requiere el código de `cosmos-framework` en el commit exacto para su carga.
- Checkpoint de investigación: sin métricas publicadas, no hay evidencia de rendimiento en producción.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible.
- Tamaño del repositorio (32,0 GB): coste de almacenamiento y de transferencia elevado para un modelo sin documentación asociada.
- Sin descargas ni likes registrados: no hay señal de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-grasp-classify-pt40k-preserve-s4-bs256-5k
- Código del framework: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
