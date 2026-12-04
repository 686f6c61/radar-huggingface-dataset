# mrsirg97-rgb/osmos-evo-hy4

## Resumen

osmos-evo-hy4 es una cuantización optimizada del modelo Tencent Hy4-flash, un transformer de tipo Mixture of Experts (MoE) desarrollado por Tencent. El autor del repositorio, mrsirg97-rgb, publica un paquete de ficheros delta que, combinados con la cuantización Q3_K de AngelSlim, permiten ejecutar el modelo en una APU AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GB de memoria unificada. No se trata de un modelo nuevo, sino de una re-cuantización selectiva pensada para hardware de consumo de gama alta.

La propuesta técnica es interesante: en lugar de redistribuir los pesos completos (el repositorio pesa 83,9 GB pero los pesos reales se descargan de fuentes externas), el autor publica un delta que transforma la cuantización Q3_K de referencia en una mezcla de Q6_K para matrices densas y IQ4_XS para expertos enrutados. Según la model card, esto reduce la divergencia KL frente al modelo BF16 original entre un 23,5% y un 24% en dos conjuntos de evaluación, y mejora el throughput de decodificación de 17,2 a 19,5 tok/s en el hardware objetivo.

El modelo base cuenta con 154.603.487.232 parámetros totales (unos 154,6 mil millones) y está pensado para despliegue local en un único equipo con memoria unificada, apoyándose en decodificación especulativa mediante un drafter DFly2 incluido en la release original de Tencent. La licencia es la Tencent Hy License 1.0, que impone condiciones comerciales específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con tabla Engram y decodificación especulativa (drafter DFly2) |
| Parametros totales | 154.603.487.232 (~154,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Delta sobre Q3_K: matrices densas y cabeza de salida en Q6_K; expertos enrutados en IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | GGUF (delta en dos ficheros) + safetensors del drafter (model-00148-of-00148.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una tabla Engram que se transmite desde SSD durante la inferencia, mientras el resto de pesos permanece en memoria de GPU (unos 85 GB de los 121 GB mapeables en Strix Halo). La release original de Tencent incluye un drafter DFly2 para decodificación especulativa, que el paquete osmos-evo-hy4 reutiliza tal cual. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

El proceso de creación del delta, descrito en la model card, parte de la cuantización Q3_K de AngelSlim (`AngelSlim/Hy4-flash-GGUF`). Las matrices densas (atención, FFNs compartidas y densas, proyecciones Engram) y la cabeza de salida se re-cuantizan de Q8_0/BF16 a Q6_K mediante GPTQ, calibrado sobre sesiones privadas de codificación agéntica (32K tokens, no publicadas). Los expertos enrutados se re-cuantizan de Q3_K/Q4_K a IQ4_XS partiendo de los pesos BF16 originales de `tencent/Hy4-flash`, con una columna de matriz de importancia por experto calculada por osmos sobre las mismas sesiones. El resto de componentes (tabla Engram, embeddings, normas) se mantiene tal como lo publica AngelSlim.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Hy4-flash.
- Codificación agéntica: el calibrado del delta se realizó específicamente sobre sesiones de codificación con agentes, lo que sugiere un enfoque hacia este dominio.
- Decodificación especulativa mediante el drafter DFly2 incluido en la release original, que acelera la generación en el hardware objetivo.
- Ejecución local en un único equipo con memoria unificada (Strix Halo), sin necesidad de múltiples GPUs dedicadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo de ~154,6 mil millones de parámetros en una APU AMD Strix Halo: el paquete está diseñado explícitamente para este hardware, con todos los pesos en memoria de GPU y la tabla Engram transmitida desde SSD, lo que permite desplegar un modelo de gran tamaño sin GPUs dedicadas.
- Desarrollo asistido por agentes en local: el calibrado del delta se realizó sobre sesiones de codificación agéntica, por lo que el modelo está ajustado para flujos de trabajo con múltiples pasos y llamadas a herramientas en entornos de desarrollo.
- Prototipado de pipelines de codificación con requisitos de privacidad: al ejecutarse íntegramente en local, permite procesar código propietario sin enviarlo a servicios en la nube.
- Evaluación de cuantizaciones para investigación: el repositorio documenta métricas de divergencia KL y top-1 frente al modelo BF16, lo que lo convierte en un caso de estudio útil para investigar el impacto de re-cuantizaciones selectivas por tipo de tensor.
- Experimentación con decodificación especulativa: el drafter DFly2 y la comparativa de tok/s con y sin drafting permiten estudiar el rendimiento de esta técnica en hardware de consumo.
- Despliegue de un asistente de código en estación de trabajo única: con 19,5 tok/s en decodificación plana y 31,2 tok/s en modo drafted (mediana en sesión agéntica), es viable para uso interactivo individual.
- Benchmarking de hardware AMD gfx1151: el paquete sirve como referencia reproducible para medir rendimiento de LLMs grandes en Strix Halo.

## Benchmarks y rendimiento

La model card proporciona métricas de divergencia KL y top-1 frente al modelo BF16 original, así como throughput en un Strix Halo con perfil `low-power` y osmos 0.22.3 en modo greedy.

| Metrica | AngelSlim Q3_K (stock) | osmos-evo-hy4 |
|---|---:|---:|
| Wikipedia (8.190 tokens): KL / top-1 | 0,332 / 82,2% | 0,254 / 84,2% (-23,5% KL) |
| Sesiones de codificación agéntica (9.312 tokens, held out): KL / top-1 | 0,073 / 92,2% | 0,056 / 93,4% (-24% KL) |
| Decodificación plana (tok/s) | 17,2 (58,0 ms) | 19,5 (51,3 ms) |
| Sesión agéntica de 8 pasos, `--fast`: drafted / plain (tok/s) | 34,0 / 17,7 | 31,2 / 19,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 85 GB de los 121 GB mapeables por la GPU en Strix Halo; el resto de pesos (tabla Engram) se transmite desde SSD.
- Hardware objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada.
- GPUs dedicadas: no se documenta soporte para A100, H100 ni RTX 4090; el paquete está diseñado para memoria unificada de APU.
- ¿Cabe en GPU de consumo? No en GPUs dedicadas convencionales; sí en la APU Strix Halo con 128 GB.
- Opciones de despliegue: motor osmos 0.22.3 o superior (instalador `tools/install/osmos_install.py`), con opción `--serve` o `--rig`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 19,5 tok/s en decodificación plana (51,3 ms por token) y 31,2 tok/s en modo drafted dentro de una sesión agéntica de 8 pasos, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| osmos-evo-hy4 | ~154,6 mil millones | no disponible | GGUF (delta) | Tencent Hy License 1.0 | Strix Halo (memoria unificada) |
| Hy4-flash (Tencent, original) | ~154,6 mil millones | no disponible | safetensors | Tencent Hy License 1.0 | GPUs dedicadas de gran memoria |
| AngelSlim Hy4-flash-GGUF (Q3_K) | ~154,6 mil millones | no disponible | GGUF | Tencent Hy License 1.0 | Configuraciones GGUF genéricas |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos completos: el instalador descarga la cuantización Q3_K de AngelSlim y el drafter desde `tencent/Hy4-flash`, fijados a un commit y un SHA-256. Sin conexión a esos orígenes, el paquete no es funcional.
- El calibrado del delta se realizó sobre sesiones privadas de codificación agéntica no publicadas, lo que puede introducir sesgos hacia ese dominio y reducir el rendimiento en otras tareas.
- La decodificación especulativa no siempre acelera: en la sesión agéntica, el modo drafted (31,2 tok/s) es más lento que el stock (34,0 tok/s), aunque la decodificación plana mejora.
- El modelo base puede alucinar; no se documentan evaluaciones de factualidad ni de sesgos.
- No se dispone de información sobre idiomas soportados, lo que limita la evaluación de cobertura multilingüe.
- La Tencent Hy License 1.0 incluye la sección 10 con términos comerciales específicos para grandes negocios de Model-as-a-Service; es imprescindible revisar el fichero LICENSE antes de un uso comercial.
- Los ficheros son modificaciones del modelo de Tencent (sección 4(b) de la licencia) y la re-cuantización usa ggml (MIT).
- Solo se documenta compatibilidad con el motor osmos; no hay garantías de funcionamiento con otros runners GGUF.
- El rendimiento medido corresponde a un único perfil (`low-power`) y a una versión concreta de osmos (0.22.3); los resultados pueden variar con otras configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrsirg97-rgb/osmos-evo-hy4
- Repositorio del motor osmos: https://github.com/mrsirg97-rgb/libosmos
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantización de referencia: https://huggingface.co/AngelSlim/Hy4-flash-GGUF
