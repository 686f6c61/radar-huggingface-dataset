# easyminnn/univtac-put-bottle-in-shelf-pt40k-preserve-s4-bs256-5k

## Resumen

`easyminnn/univtac-put-bottle-in-shelf-pt40k-preserve-s4-bs256-5k` es un checkpoint de pesos de política (policy weights) para robótica de manipulación, publicado por el usuario `easyminnn` en Hugging Face. Se trata de los pesos finales EMA de la iteración 5.000 de un entrenamiento de un modelo de política visomotora/táctil denominado internamente "cosmos3-tactile-wam" dentro del framework `cosmos-framework`. El identificador del repositorio indica que la tarea entrenada es "put bottle in shelf" (colocar una botella en una estantería) con una configuración de entrenamiento concreta (`pt40k`, `preserve`, `s4`, `bs256`, `5k`).

El modelo no es un modelo de lenguaje generalista, sino un modelo de política para control robótico, probablemente con entrada multimodal (visión y tacto, dado el nombre "tactile-wam"). El repositorio ocupa 32,0 GB y contiene únicamente los pesos de política finales en formato bf16 y torch DCP (Distributed Checkpoint), sin estado del optimizador. No hay información pública sobre arquitectura, número de parámetros, licencia ni idiomas soportados.

Su relevancia es reducida fuera del contexto del proyecto de investigación que lo generó: se trata de un artefacto de entrenamiento intermedio/final de un experimento concreto, sin model card descriptiva, sin benchmarks publicados y sin pipeline declarado en Hugging Face. Resulta útil únicamente para reproducir o continuar el experimento en el framework `cosmos-framework`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre interno sugiere un modelo de política visomotora/táctil, "cosmos3-tactile-wam") |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint), bf16, sin estado del optimizador |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura. El nombre del repositorio y la ruta interna (`cosmos3-tactile-wam/univtac/univtac_put_bottle_in_shelf_pt40k_preserve_s4_bs256_5k`) indican que se trata de un modelo de política ("wam" podría corresponder a un modelo de acción/mundo, y "tactile" sugiere incorporación de modalidad táctil) entrenado dentro del framework `cosmos-framework` (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`).

Los pesos publicados corresponden a la iteración 5.000 (`iter_000005000/model`), etiquetados como pesos finales EMA de la política, escritos por el componente `FinalEMAWeights`. El identificador del experimento sugiere una configuración con batch size 256 (`bs256`), 5.000 iteraciones (`5k`), y posiblemente un preentrenamiento de 40.000 pasos (`pt40k`) con una estrategia de preservación (`preserve`) y un esquema `s4`. No se detalla el número de tokens, composición del dataset, ni si se empleó RLHF, DPO o aprendizaje por imitación.

## Capacidades

- Control robótico de manipulación para la tarea específica "put bottle in shelf" (colocar una botella en una estantería).
- Posible integración de percepción táctil además de visión, según el nombre interno "tactile-wam".
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni multilingüismo.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documentan capacidades especiales como modo de pensamiento, visión general o audio fuera del contexto robótico.

## Casos de uso

- Reproducción de experimentos de investigación en manipulación robótica: el checkpoint permite cargar los pesos finales EMA en el framework `cosmos-framework` para reproducir los resultados de la iteración 5.000 del experimento "put bottle in shelf".
- Evaluación de políticas visomotrices/táctiles: sirve como punto de partida para comparar el rendimiento de una política entrenada con configuración `pt40k-preserve-s4-bs256-5k` frente a otras variantes del mismo framework.
- Fine-tuning posterior en tareas de manipulación relacionadas: al ser pesos de política en bf16 sin estado del optimizador, pueden reutilizarse como inicialización para nuevos entrenamientos en el mismo entorno.
- Integración en pipelines de simulación robótica: los pesos pueden cargarse en un entorno simulado compatible con el framework para evaluar la política antes de transferirla a un robot real.
- Análisis de estrategias de preservación (`preserve`) y EMA: el checkpoint permite estudiar el efecto de las técnicas de preservación y averaging de pesos aplicadas durante el entrenamiento.
- Referencia para desarrollo de modelos táctiles: dado el carácter "tactile" del modelo, puede servir como base para investigaciones sobre fusión de modalidades táctiles y visuales en políticas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB en bf16, lo que sugiere que la carga completa de los pesos requiere del orden de decenas de GB de memoria, pero no se especifica el desglose ni el número de parámetros.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint (32 GB), es probable que requiera GPU de clase数据中心 (A100, H100) o múltiples GPU consumer, pero no hay datos confirmados.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: no se documentan opciones estándar como vLLM, llama.cpp, Ollama o TGI. El despliegue esperado es mediante el framework `cosmos-framework` (código en `github.com/jiminlx/cosmos-framework`, rama `alin-dev`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada, y el artefacto carece de especificaciones suficientes (parámetros, contexto, benchmarks) para establecer una comparativa rigurosa con otras políticas robóticas o modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; al ser una política robótica, el riesgo relevante es de fallos de control o comportamientos inseguros en manipulación física, no documentados.
- Limitaciones de contexto o idioma: no disponibles; el modelo no es lingüístico.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse ningún permiso de uso comercial. Debe contactarse con el autor antes de cualquier uso en producción.
- Caveats para producción: el repositorio contiene únicamente pesos de política finales EMA (bf16, torch DCP) sin estado del optimizador, sin model card descriptiva, sin pipeline declarado y con 0 descargas y 0 likes. Es un artefacto de investigación de un experimento concreto, no un modelo listo para producción. Requiere el código y la configuración del framework `cosmos-framework` (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`) para su carga y uso. El tamaño de 32 GB y la ausencia de documentación sobre arquitectura dificultan su evaluación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/easyminnn/univtac-put-bottle-in-shelf-pt40k-preserve-s4-bs256-5k
- Código del framework: https://github.com/jiminlx/cosmos-framework (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`)
