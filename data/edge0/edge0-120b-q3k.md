# Edge0/Edge0-120B-q3k

## Resumen

Edge0-120B-q3k es una cuantizacion GGUF de 4 bits del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario Edge0 bajo la licencia edge0-community-model-1.0. Se trata de un modelo de tipo Mixture-of-Experts (MoE) orientado a inferencia en el borde (edge-inference), con etiquetas que indican soporte para agentes, generacion de codigo y ejecucion sobre CUDA. El repositorio ocupa 97,3 GB y acumula 16.143 descargas y 27 likes en el Hub de Hugging Face.

El modelo emplea una variante denominada "latent-moe" segun las etiquetas del autor, y se distribuye en formato GGUF, lo que facilita su despliegue en entornos con recursos limitados mediante motores de inferencia compatibles. La ficha tecnica del autor no incluye informacion detallada sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que varios parametros clave quedan como no disponibles.

Su relevancia actual radica en la creciente demanda de modelos MoE comprimidos a 4 bits que puedan ejecutarse en hardware de consumo o en el borde sin renunciar a capacidades de agente y codigo, aunque la ausencia de documentacion tecnica detallada limita la evaluacion rigurosa de su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (latent-moe, segun etiquetas del autor); detalles internos no disponibles |
| Parametros totales | 4.947.698.560 (metadatos del Hub); la denominacion "120B" del nombre no coincide con este dato |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (GGUF, q3k) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Tamano del repositorio | 97,3 GB |
| Libreria | edge0 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es una cuantizacion a 4 bits en formato GGUF de Qwen/Qwen3.8-Flash-Next, con arquitectura de tipo Mixture-of-Experts segun las etiquetas del autor ("moe", "latent-moe"). No se dispone de detalles sobre el numero de expertos, la dimension oculta, el mecanismo de atencion ni la composicion del dataset de entrenamiento del modelo base.

Tampoco se documenta si el modelo base fue entrenado con tecnicas de RLHF, DPO u otras variantes de ajuste por preferencias, ni si la cuantizacion introduce innovaciones tecnicas adicionales mas alla de la compresion a 4 bits. La etiqueta "latent-moe" sugiere una variante de MoE con representaciones latentes, pero no se aporta documentacion tecnica que la respalde.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag "conversational").
- Soporte para agentes y razonamiento multi-paso (tags "agent").
- Generacion de codigo (tag "coding").
- Inferencia en el borde (tag "edge-inference").
- Ejecucion sobre CUDA (tag "cuda").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede desplegarse en formato GGUF mediante motores compatibles para autocompletar y generar codigo en entornos de desarrollo sin conexion a la nube, aprovechando su etiqueta "coding" y su cuantizacion a 4 bits que reduce los requisitos de memoria.
- Agentes autonomos en el borde: gracias a la etiqueta "agent" y a la orientacion "edge-inference", puede integrarse en flujos de razonamiento multi-paso ejecutados en dispositivos con GPU CUDA de gama media.
- Generacion de texto conversacional en produccion: el pipeline text-generation y la etiqueta "conversational" permiten usarlo como backend de chatbots o asistentes con despliegue compatible con endpoints.
- Prototipado rapido de aplicaciones de IA: al estar en formato GGUF y ser compatible con endpoints, facilita pruebas locales antes de migrar a modelos mayores o a servicios gestionados.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de la cuantizacion 4-bit sobre el modelo base Qwen/Qwen3.8-Flash-Next en tareas de codigo y agentes.
- Despliegue en entornos con restricciones de red: al ser un modelo descargable y ejecutable localmente, sirve para escenarios con requisitos de privacidad o sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 97,3 GB, por lo que se requiere al menos esa cantidad de almacenamiento y una VRAM proporcional al peso cargado en memoria (los metadatos del Hub indican 4.947.698.560 parametros, lo que a 4 bits supondria del orden de 2,5-3 GB, pero esta cifra no es coherente con el tamano del repo y debe tratarse con cautela).
- GPU recomendadas: no disponible; la etiqueta "cuda" indica compatibilidad con GPU NVIDIA, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible; la orientacion "edge-inference" sugiere que puede ejecutarse en hardware de gama media, pero no se confirma.
- Opciones de despliegue: formato GGUF, compatible con motores de inferencia que soporten dicho formato (llama.cpp, Ollama, entre otros); la libreria "edge0" sugiere un runtime propio del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos comparables de la misma categoria (MoE cuantizados a 4 bits para edge-inference).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como modelo generativo de texto, presenta el riesgo habitual.
- Limitaciones de contexto o idioma: no disponible; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia edge0-community-model-1.0 (etiquetada como "other") puede imponer condiciones especificas para uso comercial; es necesario consultar el archivo LICENSE del repositorio antes de usarlo en produccion.
- Inconsistencia en el nombre y los metadatos: el nombre del modelo indica "120B", pero los metadatos del Hub reportan 4.947.698.560 parametros y el repositorio ocupa 97,3 GB; esta discrepancia debe verificarse antes de asumir requisitos de hardware.
- Ausencia de documentacion tecnica: no hay informacion sobre arquitectura interna, datos de entrenamiento, contexto o benchmarks, lo que dificulta la evaluacion rigurosa para produccion.
- Dependencia de un runtime especifico: la libreria "edge0" puede requerir herramientas propias del autor, lo que limita la portabilidad frente a motores estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Edge0/Edge0-120B-q3k
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
