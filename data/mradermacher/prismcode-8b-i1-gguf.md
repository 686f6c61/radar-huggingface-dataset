# mradermacher/PrismCode-8B-i1-GGUF

## Resumen

PrismCode-8B-i1-GGUF es la version cuantizada en formato GGUF del modelo PrismCode-8B, desarrollado originalmente por flintglass y cuantizado por mradermacher. Se trata de un modelo de lenguaje especializado en generacion de codigo, con especial enfasis en Python, construido sobre la arquitectura Qwen3 y afinado mediante tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization) sobre el corpus PrismCode-Hard-Corpus. El modelo cuenta con 8.190.735.360 parametros y esta publicado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que el repositorio ofrece un conjunto amplio de cuantizaciones (desde IQ1_S de 2,2 GB hasta Q6_K de 6,8 GB), lo que permite desplegar un modelo de 8B parametros especializado en codigo en hardware de consumo. El modelo base esta orientado a tareas de programacion, con soporte para Python y entrenamiento mediante refuerzo verificable, lo que lo hace adecuado para asistentes de codigo y pipelines de generacion automatica.

Esta ficha documenta principalmente la version cuantizada GGUF, que es la que se distribuye en este repositorio. Los detalles sobre la arquitectura interna, el contexto y los datos de entrenamiento del modelo base no estan completamente disponibles en la informacion proporcionada, por lo que se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3, segun tags del repositorio) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base PrismCode-8B se construye sobre la arquitectura Qwen3, segun los tags del repositorio, con 8.190.735.360 parametros totales. El entrenamiento incluye una fase de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), tecnicas de aprendizaje por refuerzo que emplean recompensas verificables, lo que resulta especialmente adecuado para tareas de codigo donde la correccion se puede comprobar automaticamente (por ejemplo, mediante tests unitarios o ejecucion). El dataset de entrenamiento es flintglass/PrismCode-Hard-Corpus, orientado a problemas de programacion de dificultad alta.

La version aqui documentada es una cuantizacion GGUF generada por mradermacher utilizando cuantizacion con imatrix (importance matrix), que mejora la calidad de las cuantizaciones de baja precision. El repositorio incluye tanto cuantizaciones estaticas (disponibles en un repositorio separado) como cuantizaciones i1 (con imatrix), que suelen ofrecer mejor relacion calidad/tamano que las cuantizaciones estaticas equivalentes. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de codigo, con especial enfasis en Python (segun los tags del repositorio).
- Razonamiento orientado a programacion y resolucion de problemas de codigo de dificultad alta (entrenado sobre PrismCode-Hard-Corpus).
- Entrenamiento mediante RLVR y GRPO, lo que sugiere capacidad para tareas con verificacion automatica de resultados.
- Soporte de conversacion multi-turno (tag "conversational" en el repositorio).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingues limitadas al ingles (idioma declarado: en).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en Python: el modelo esta especializado en codigo Python y puede integrarse en editores o IDEs para autocompletado, generacion de funciones y explicacion de codigo, aprovechando su entrenamiento en problemas de dificultad alta.
- Generacion de codigo en pipelines de CI/CD: dado su entrenamiento con recompensas verificables (RLVR), puede emplearse para generar parches o tests que se validen automaticamente en integracion continua.
- Resolucion de problemas de programacion competitiva: el corpus de entrenamiento (PrismCode-Hard-Corpus) y el uso de GRPO lo orientan a problemas de alta dificultad, adecuado para plataformas de evaluacion tipo EvalPlus.
- Despliegue en hardware de consumo: las cuantizaciones desde IQ1_S (2,2 GB) hasta Q6_K (6,8 GB) permiten ejecutar el modelo en GPUs de consumo o incluso en CPU con llama.cpp, facilitando prototipado local.
- Educacion y tutoria de codigo: el modelo puede explicar soluciones y guiar a estudiantes en problemas de programacion, con la ventaja de ejecutarse localmente y sin dependencia de APIs externas.
- Evaluacion de modelos de codigo: al estar disponible en multiples cuantizaciones, sirve como referencia para comparar el impacto de la cuantizacion en la calidad de generacion de codigo en entornos de investigacion.
- Integracion en herramientas de desarrollo con endpoints compatibles: el tag "endpoints_compatible" sugiere que puede servirse mediante APIs compatibles con OpenAI, facilitando su integracion en herramientas existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde aproximadamente 2,2 GB (IQ1_S) hasta 6,8 GB (Q6_K), mas el overhead de contexto y del runtime.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una RTX 3060 de 12 GB o superior puede alojar las cuantizaciones Q4_K_M y Q5_K_M con contexto moderado. Para Q6_K se recomienda 8 GB o mas de VRAM.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones caben en GPUs de consumo con 8 GB o mas de VRAM; las cuantizaciones mas bajas (IQ1_S a IQ3) pueden ejecutarse incluso en GPUs de 4-6 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere soporte para servidores de inferencia con API compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismCode-8B (este, cuantizado) | 8,19B | no disponible | Apache 2.0 | GGUF | Especializado en codigo Python, RLVR/GRPO |
| Qwen3-8B (base arquitectonica) | ~8B | no disponible | Apache 2.0 | safetensors/GGUF | Modelo generalista sobre el que se construye |
| Otros modelos de codigo 7-8B | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El modelo esta declarado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, Q2_K_S, Q2_K) pueden degradar significativamente la calidad de generacion de codigo; el autor las etiqueta como "for the desperate" o "very low quality".
- Riesgo de alucinacion en la generacion de codigo: como todo modelo de lenguaje, puede producir APIs inexistentes o logica incorrecta; se recomienda validacion automatica (tests) en produccion.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base (flintglass/PrismCode-8B) y de los datos de entrenamiento (PrismCode-Hard-Corpus) antes de un despliegue comercial.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de casos de uso con contextos largos.
- El repositorio tiene un numero muy bajo de likes (1) y fue creado recientemente (diciembre de 2026), por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/PrismCode-8B-i1-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-8B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/PrismCode-8B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#PrismCode-8B-i1-GGUF
- Dataset de entrenamiento: flintglass/PrismCode-Hard-Corpus (referenciado en la model card)
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
