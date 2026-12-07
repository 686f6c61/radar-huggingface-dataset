# mradermacher/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la colección de cuantizaciones estáticas en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario mradermacher. El modelo original es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones de parámetros activos por token, lo que lo sitúa en la gama de modelos eficientes en inferencia. La versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El repositorio ofrece once cuantizaciones estáticas que van desde Q2_K (25,1 GB) hasta Q8_0 (60,1 GB), todas generadas a partir de los pesos originales en safetensors. El dato de parámetros totales reportado en safetensors es de 56.376.690.560 (unos 56,4 mil millones), superior al nominal de 35B, lo que probablemente refleja la contabilidad de pesos del MoE incluyendo componentes auxiliares. El modelo está licenciado bajo Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que las cuantizaciones GGUF son la vía práctica para desplegar modelos MoE de gran tamaño en estaciones de trabajo y servidores sin GPU de datacenter. Con descargas superiores a 77.000, es una de las distribuciones más populares de este modelo base en el ecosistema local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 56.376.690.560 (según safetensors); nominal 35B |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (inglés, según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La model card del repositorio GGUF no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería a la model card del modelo base original, no incluida en la información disponible.

La contribución técnica de este repositorio es la cuantización estática de los pesos originales en safetensors a formato GGUF mediante el pipeline de mradermacher, con versiones que cubren desde 2 bits hasta 8 bits. El autor indica que las cuantizaciones ponderadas con imatrix están disponibles en un repositorio separado (Qwen4-35B-A3B-i1-GGUF), lo que sugiere que las versiones aquí publicadas son cuantizaciones estáticas sin matriz de importancia. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto conversacional: el tag "conversational" en el repositorio indica que el modelo está orientado a diálogo multi-turno.
- Razonamiento y generación de código: capacidades esperables en la familia Qwen, aunque no se detallan explícitamente en la model card del GGUF.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: la model card solo declara inglés ("en"); no se confirman otros idiomas.
- Modo thinking: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere integración con infraestructura de despliegue tipo Hugging Face Endpoints.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantización Q4_K_M (36,2 GB), el modelo puede ejecutarse en una GPU con 48 GB de VRAM o en configuraciones multi-GPU de consumo, permitiendo asistentes conversacionales privados sin dependencia de la nube.
- Prototipado de aplicaciones conversacionales: la naturaleza MoE con ~3B parámetros activos reduce la latencia por token, lo que lo hace adecuado para chatbots interactivos en los que la velocidad de respuesta es crítica.
- Evaluación de modelos MoE en investigación: investigadores que necesiten comparar el comportamiento de un MoE de 35B frente a modelos densos pueden usar estas cuantizaciones para experimentar con bajo coste de hardware.
- Generación de texto en pipelines de procesamiento por lotes: con Q8_0 (60,1 GB) se obtiene la máxima calidad de la cuantización estática para tareas de generación offline donde el throughput prima sobre la latencia.
- Integración en herramientas de escritorio: mediante llama.cpp u Ollama, el modelo puede incorporarse a asistentes de escritorio o IDE con la cuantización Q4_K_S (34,8 GB), marcada como "fast, recommended" por el autor.
- Fine-tuning ligero o experimentación con adaptadores: aunque el formato GGUF no está pensado para entrenamiento, sirve para validar el comportamiento del modelo base antes de invertir en ajuste fino sobre los pesos safetensors originales.
- Servicio de inferencia autoalojado: con el tag "endpoints_compatible", puede desplegarse en infraestructuras compatibles con endpoints para ofrecer una API de generación de texto interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: ~25,1 GB de pesos; requiere al menos 28-32 GB de VRAM o uso de offloading a RAM.
  - Q3_K_M: ~29,0 GB; requiere ~32-36 GB de VRAM.
  - Q4_K_M: ~36,2 GB; requiere ~40-44 GB de VRAM.
  - Q5_K_M: ~41,1 GB; requiere ~45-48 GB de VRAM.
  - Q6_K: ~51,4 GB; requiere ~56 GB de VRAM.
  - Q8_0: ~60,1 GB; requiere ~64-68 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2× RTX 4090 de 24 GB, 2× RTX A6000 de 48 GB) para las cuantizaciones mayores.
- GPU de consumo: las cuantizaciones Q2_K y Q3_K_S caben en una única RTX 4090 (24 GB) solo con offloading parcial a RAM del sistema; no caben íntegramente en VRAM de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere también soporte en infraestructura de endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura MoE con ~3B activos debería ofrecer throughput superior a un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este GGUF) | ~56,4B (nominal 35B) | ~3B | no disponible | Apache 2.0 | GGUF |
| Modelos MoE comparables de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas densas de ~30-35B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card solo declara inglés como idioma; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S, Q3_K_M) degradan la calidad; el autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M para uso general.
- Las cuantizaciones son estáticas (sin imatrix); el autor remite a un repositorio separado para versiones ponderadas de mayor calidad.
- El tamaño del repositorio (406 GB) implica descargas muy pesadas; conviene seleccionar una sola cuantización.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la licencia y condiciones del modelo base original (Qwen/Qwen4-35B-A3B) antes de desplegarlo en producción.
- El contexto máximo no está documentado en esta ficha; debe consultarse la model card del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
