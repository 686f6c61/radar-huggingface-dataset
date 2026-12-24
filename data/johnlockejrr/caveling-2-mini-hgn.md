# johnlockejrr/Caveling-2-Mini-HGN

## Resumen

Caveling-2-Mini-HGN es un modelo de generación de texto derivado de la familia Caveling-2-Mini (que a su vez procede de thinkingmachines/Inkling-2-Mini y peonist-ai/halogen-inkling-2-mini), publicado por el usuario johnlockejrr en Hugging Face bajo licencia Apache 2.0. Según las etiquetas de la ficha, se trata de una arquitectura MoE (mixture of experts) empaquetada en el formato "halogen" y orientada específicamente a su ejecución en hardware AMD Ryzen AI Max "Strix Halo" con GPU integrada de arquitectura gfx1151 mediante ROCm.

El modelo es relevante por su enfoque de despliegue: en lugar de un checkpoint convencional, distribuye los pesos en un formato propietario denominado halogen/inkling/HGN diseñado para aprovechar un APU de memoria unificada (hasta 36,4 GB de repositorio), lo que permite ejecutar un modelo MoE de mayor tamaño en un único equipo de sobremesa o portátil sin GPU dedicada de gran VRAM. Se trata de una preview, con 0 descargas y 1 like en el momento de la consulta.

La información pública disponible es escasa: no se publican número de parámetros, longitud de contexto, idiomas ni resultados de benchmarks en los metadatos consultados. Esta ficha recoge únicamente lo verificable y marca como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según etiquetas de la ficha; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato propietario halogen/HGN; no se indica GGUF, AWQ, GPTQ ni FP8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | halogen (etiquetas: halogen, inkling, hgn); librería declarada: halogen |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID en Hugging Face | johnlockejrr/Caveling-2-Mini-HGN |
| Autor | johnlockejrr |
| Pipeline | text-generation |
| Librería | halogen |
| Tamaño del repositorio | 36.4 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Modelo base | thinkingmachines/Inkling-2-Mini, peonist-ai/halogen-inkling-2-mini, caveman-so/caveling-2-mini |
| Fecha de creación | 2026-12-02 |
| Última actualización | 2026-12-16 |
| Etiquetas de hardware | strix-halo, gfx1151, rocm, amd |
| Estado | preview |

## Arquitectura y entrenamiento

Las etiquetas de la ficha indican una arquitectura MoE (mixture of experts) y una cadena de derivación en tres pasos: thinkingmachines/Inkling-2-Mini como modelo de origen, peonist-ai/halogen-inkling-2-mini como adaptación al formato halogen, y caveman-so/caveling-2-mini como base inmediata de este checkpoint. El modelo se empaqueta en lo que la ficha llama formato halogen (también referido con las siglas HGN), consumido por la librería del mismo nombre.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de ajuste fino supervisado, RLHF o DPO, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, expertos compartidos, etc.). Tampoco se describe si el ajuste respecto a la base caveman-so/caveling-2-mini introduce cambios específicos para despliegue en ROCm o es meramente una conversión de formato. Todos estos puntos deben considerarse no disponibles.

## Capacidades

- Generación de texto en modalidad causal (pipeline text-generation), según la ficha del modelo.
- Arquitectura MoE, lo que en principio permite activar solo un subconjunto de expertos por token; el número de parámetros activos no está publicado, por lo que no puede cuantificarse la ventaja de coste.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; las etiquetas de idioma no están informadas.
- Modo de razonamiento (etiquetas think): no disponible.
- Optimización declarada para hardware AMD Strix Halo (gfx1151) con ROCm mediante el formato halogen.

## Casos de uso

- Inferencia local en equipos con APU AMD Ryzen AI Max (Strix Halo) y memoria unificada: el modelo está empaquetado en formato halogen específicamente para gfx1151 y ROCm, lo que permite ejecutarlo en un portátil o mini-PC sin GPU dedicada de gran VRAM.
- Laboratorios de investigación con hardware AMD: sirve como banco de pruebas para evaluar el rendimiento real de un MoE en ROCm frente a CUDA, dado su tag explícito de rocm y gfx1151.
- Prototipado de aplicaciones de generación de texto en local: al ser un modelo "mini" de una familia mayor (Caveling-2-Mini), encaja en entornos de desarrollo donde se quiere iterar sin coste de API, siempre que se acepte la licencia restringida de acceso.
- Evaluación de toolchains alternativas: la librería halogen no es estándar (no es transformers, vLLM ni llama.cpp), por lo que el modelo es útil para desarrolladores que quieran probar pipelines de carga y tokenización no convencionales.
- Servicios de texto en borde (edge) con presupuesto energético ajustado: un APU con memoria unificada consume menos que una GPU de centro de datos, y un modelo etiquetado como preview sirve para pruebas de concepto antes de comprometer infraestructura.
- Comparativas internas de cuantización: al derivar de una cadena de conversiones (Inkling-2-Mini → halogen-inkling-2-mini → caveling-2-mini → Caveling-2-Mini-HGN), permite estudiar las pérdidas de calidad introducidas por cada paso de reformateo para un caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha de Hugging Face no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, y tampoco se han encontrado resultados de velocidad de generación (tokens por segundo) para gfx1151/ROCm en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 36.4 GB. Al no publicarse la cuantización ni el desglose de pesos, no puede estimarse con precisión la memoria mínima de inferencia; a título orientativo, el tamaño del repo marca un suelo cercano a esa cifra si se cargan todos los pesos en memoria, sin contar el KV cache, cuyo tamaño depende de la longitud de contexto (no disponible).
- Hardware objetivo declarado: AMD Ryzen AI Max con GPU integrada gfx1151 (Strix Halo) y stack ROCm, según las etiquetas.
- GPU dedicadas recomendadas: no disponible; no se indican requisitos para A100, H100, RTX 4090 u otras.
- Compatibilidad con GPU de consumo: no está confirmada. Las etiquetas apuntan exclusivamente a Strix Halo/AMD; no hay evidencia de soporte en tarjetas NVIDIA de consumo.
- Opciones de despliegue: librería halogen (declarada en la ficha). No se indica soporte para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput estimados: no disponibles.
- Requisito de acceso: el modelo es gated, por lo que es necesario autenticarse y aceptar las condiciones en Hugging Face antes de descargar 36.4 GB de pesos.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| johnlockejrr/Caveling-2-Mini-HGN | Este modelo | no disponible | no disponible | Apache 2.0 | Gated en Hugging Face, 36.4 GB, formato halogen |
| caveman-so/caveling-2-mini | Modelo base directo | no disponible | no disponible | no disponible | En Hugging Face (referenciado como base) |
| peonist-ai/halogen-inkling-2-mini | Base intermedia (formato halogen) | no disponible | no disponible | no disponible | En Hugging Face (referenciado como base) |
| thinkingmachines/Inkling-2-Mini | Modelo de origen | no disponible | no disponible | no disponible | En Hugging Face (referenciado como base) |

No se dispone de parámetros, contexto, benchmarks ni condiciones de licencia de las tres alternativas citadas en los datos proporcionados, por lo que la comparativa cuantitativa no puede completarse. No se conocen modelos comparables fuera de esta cadena de derivación que estén documentados en la información disponible.

## Limitaciones y advertencias

- Estado de preview: la propia etiqueta indica "preview"; no hay garantía de estabilidad de pesos, formato ni resultados.
- Ausencia total de benchmarks: no es posible evaluar la calidad del modelo frente a alternativas; cualquier decisión de producción basada en calidad sería a ciegas.
- Formato propietario: el formato halogen/HGN y su librería no son estándar, lo que limita la portabilidad a ecosistemas consolidados (llama.cpp, vLLM, TGI) y puede implicar dependencias frágiles o poco mantenidas.
- Dependencia de hardware concreto: las etiquetas apuntan a AMD Strix Halo (gfx1151) con ROCm; el rendimiento o incluso la ejecución en otro hardware no está documentado.
- Acceso restringido (gated): requiere aceptar condiciones y autenticación; no es un modelo de descarga abierta inmediata pese a la licencia Apache 2.0.
- Licencia: Apache 2.0 en la ficha, permisiva para uso comercial, pero las condiciones específicas del acceso gated en Hugging Face pueden añadir restricciones que deben revisarse antes de usar el modelo en producción.
- Idiomas no informados: no puede asumirse calidad en castellano ni en otros idiomas distintos del que se usara en el modelo de origen.
- Sesgos y alucinaciones: no disponibles; al no existir model card detallada, no hay documentación sobre evaluación de sesgos, tasas de alucinación ni mitigaciones aplicadas.
- Contexto desconocido: no puede dimensionarse el KV cache ni planificarse cargas de memoria de manera fiable; el repo de 36.4 GB más el KV cache determinará el hardware real necesario.
- Cadena de derivación de tres saltos: cada conversión intermedia (Inkling-2-Mini → halogen-inkling-2-mini → caveling-2-mini → este checkpoint) puede haber introducido degradaciones no documentadas.
- Sin adopción observable: 0 descargas y 1 like en el momento de la consulta; no hay comunidad que haya validado el funcionamiento real.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Caveling-2-Mini-HGN
- Modelo base directo: https://huggingface.co/caveman-so/caveling-2-mini
- Base intermedia (formato halogen): https://huggingface.co/peonist-ai/halogen-inkling-2-mini
- Modelo de origen: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
