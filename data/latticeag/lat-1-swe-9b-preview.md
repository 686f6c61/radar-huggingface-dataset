# LatticeAG/LAT-1-SWE-9B-Preview

## Resumen

LAT-1-SWE-9B-Preview es un modelo de lenguaje especializado en ingenieria de software (SWE, *software engineering*) publicado por LatticeAG en Hugging Face. El identificador y las etiquetas indican que se trata de un modelo con arquitectura Mixture-of-Experts (MoE) construido mediante *weight surgery* sobre una base de la familia Qwen (etiqueta `qwen4`), con un total de 36.379.587.712 parametros almacenados en pesos y una designacion comercial de "9B", lo que sugiere aproximadamente 9 mil millones de parametros activos por token. Se distribuye en formato GGUF para su uso con llama.cpp y esta etiquetado como compatible con endpoints conversacionales.

El modelo se presenta como una *preview*, es decir, una version preliminar orientada a tareas de codigo y resolucion de problemas de ingenieria de software. La tecnica de *weight surgery* implica que los pesos originales de la base fueron modificados estructuralmente (por ejemplo, expandiendo capas densas a expertos o reorganizando el modelo), lo que es relevante tecnicamente porque permite obtener un MoE a partir de un checkpoint denso existente, aunque tambien introduce riesgos de degradacion si el proceso no esta bien validado.

La relevancia actual del modelo radica en su enfoque vertical: en lugar de competir como modelo generalista, apunta a agentes de codigo, reparacion de bugs y automatizacion de pipelines. Sin embargo, la ficha publica es extremadamente escasa (23 descargas, 2 likes, sin pipeline declarado ni idiomas listados), por lo que muchos datos tecnicos deben considerarse no disponibles a partir de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de base Qwen mediante *weight surgery*; transformer con capas de expertos segun etiquetas |
| Parametros totales | 36.379.587.712 (metadatos del Hub) |
| Parametros activos | aproximadamente 9B (inferido de la designacion "9B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo contiene pesos GGUF); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico formato listado en el repo) |

## Arquitectura y entrenamiento

La informacion disponible indica una arquitectura MoE obtenida por *weight surgery* sobre un modelo base de la familia Qwen (etiqueta `qwen4`). El termino *weight surgery* hace referencia a la modificacion directa de los pesos de un checkpoint denso para transformarlo en una estructura con multiples expertos, tipicamente replicando o dividiendo matrices de las capas feed-forward y anadiendo un router. Este enfoque permite reutilizar el conocimiento del modelo original, pero exige un proceso de ajuste posterior para que el enrutamiento de expertos aprenda a especializarse; sin ese ajuste, el modelo puede comportarse de forma inestable.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado especifico para tareas SWE. Tampoco se documentan innovaciones como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Todos estos datos deben considerarse no disponibles a partir de la informacion proporcionada.

## Capacidades

- Generacion de codigo y asistencia a programacion, segun la etiqueta `code` del repositorio.
- Resolucion de tareas de ingenieria de software (SWE), coherente con el nombre del modelo.
- Conversacion multi-turno, indicada por la etiqueta `conversational`.
- Compatibilidad con endpoints conversacionales (`endpoints_compatible`).
- Inferencia mediante llama.cpp, dado el formato GGUF y la etiqueta correspondiente.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Vision, audio o modo thinking: no documentado.

## Casos de uso

- Reparacion automatica de bugs en repositorios: el modelo puede recibir un *issue* y el contexto del codigo afectado para proponer un parche, aprovechando su especializacion SWE y su formato conversacional para iterar sobre la solucion.
- Agente de codigo en pipelines de CI/CD: integrado mediante llama.cpp o un servidor compatible con endpoints, puede generar y validar parches ante fallos de tests, reduciendo la intervencion manual en tareas repetitivas.
- Asistente de revision de codigo: con capacidad conversacional, puede analizar diffs y senalar problemas de estilo, seguridad o logica en un flujo de pull requests.
- Generacion de tests unitarios: dado un modulo de codigo, el modelo puede proponer casos de prueba, una tarea acotada donde un MoE de ~9B activos ofrece buen equilibrio entre coste y calidad.
- Documentacion tecnica automatizada: puede redactar docstrings y documentacion de API a partir del codigo fuente, aprovechando su entrenamiento orientado a codigo.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp en hardware de gama alta para desarrolladores que necesiten privacidad del codigo sin enviar datos a la nube.
- Chatbot de soporte para desarrolladores: puede responder dudas sobre APIs y patrones de codigo en un entorno conversacional, aunque la ausencia de datos de idiomas obliga a validar su comportamiento en castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 36.379.587.712 parametros totales, en cuantizacion Q4 el modelo ocuparia aproximadamente 20-22 GB; en Q8, alrededor de 38-40 GB; en FP16, unos 72 GB. Estas cifras son estimaciones basadas en el recuento de parametros, no datos publicados.
- GPU recomendadas: para FP16, A100 80 GB o H100; para Q8, A100 40 GB o dos RTX 4090; para Q4, una RTX 4090 (24 GB) o RTX 3090 quedaria al limite y podria requerir offloading parcial a CPU.
- Cabe en GPU de consumo: probablemente en Q4 con una RTX 4090 o 3090, con posible *offloading*; en Q8 no cabe en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp (soporte nativo por el formato GGUF), Ollama y servidores compatibles con la API de endpoints. vLLM y TGI no estan confirmados para este checkpoint GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LAT-1-SWE-9B-Preview | 36,4B totales / ~9B activos | no disponible | Apache 2.0 | GGUF | Especializado SWE, *weight surgery* sobre Qwen |
| Qwen2.5-Coder-7B | 7B densos | 128K (en la familia Qwen2.5-Coder) | Apache 2.0 | safetensors, GGUF | Referencia estable en codigo, ampliamente validada |
| DeepSeek-Coder-V2-Lite | 16B totales / 2,4B activos | 128K | DeepSeek License | safetensors, GGUF | MoE de codigo con benchmarks publicos |
| CodeLlama-13B | 13B densos | 16K | Llama 2 License | safetensors, GGUF | Base clasica de codigo, licencia mas restrictiva |

La comparativa es orientativa: para LAT-1-SWE-9B-Preview no hay benchmarks publicos, contexto declarado ni confirmacion de los parametros activos, por lo que la comparacion de rendimiento no puede establecerse con rigor.

## Limitaciones y advertencias

- Modelo en estado *preview*: no debe asumirse estabilidad ni calidad de produccion; la model card publica es practicamente inexistente.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- La tecnica de *weight surgery* puede introducir degradaciones sutiles en el enrutamiento de expertos y en la coherencia general; conviene validar con evaluaciones propias antes de desplegar.
- No hay datos publicados de benchmarks, contexto, idiomas ni composicion del entrenamiento, lo que impide evaluar sesgos y riesgos de alucinacion de forma fundamentada.
- Riesgo de alucinacion en codigo: como cualquier modelo generativo, puede producir APIs inexistentes o parches que compilan pero no resuelven el problema; es imprescindible ejecutar tests.
- Idiomas no declarados: el soporte de castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de una base Qwen conviene verificar que la licencia de la base original sea compatible con la redistribucion.
- Con 23 descargas, la comunidad es minima; no hay evidencia de uso en produccion ni issues resueltos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LatticeAG/LAT-1-SWE-9B-Preview
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
