# 0xzknw/LFM3-1.7B-EXL3-4.49bpw

## Resumen

LFM3-1.7B-EXL3-4.49bpw es una cuantizacion EXL3 del modelo LiquidAI/LFM3-1.7B, publicada por el usuario 0xzknw. Se trata de un checkpoint de pesos cuantizados en formato EXL3 (ExLlamaV3), no de pesos BF16 originales, pensado para ejecutarse en runtimes que soporten LFM3 y EXL3 MCG, como MLXL3 en Apple Silicon. El modelo base pertenece a la familia LFM3 de Liquid AI, orientada a generacion de texto y conversacion.

La receta de cuantizacion es mixta de 4, 5 y 6 bits, con una media de 4,4892703863 bits por peso sobre las proyecciones cuantizadas; el autor aclara que 4,49 bpw no es la tasa de bits del checkpoint completo. En una prueba con un pasaje de 499 tokens, la divergencia KL media fue de 0,018950 y la coincidencia de argmax del 91,58 %, por debajo del objetivo original del 92 %, un compromiso aceptado explicitamente por el autor.

Es relevante porque permite ejecutar un modelo de ~937 millones de parametros reales en entornos locales con requisitos de memoria reducidos, a costa de una perdida de fidelidad medida y documentada. El repositorio conserva informes de validacion y el manifiesto de la receta original, lo que facilita auditar el proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3; pesos en formato EXL3 MCG) |
| Parametros totales | 937.346.816 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixta 4/5/6 bits (media 4,4892703863 bpw sobre proyecciones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (checkpoint EXL3, no BF16) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. El checkpoint es una conversion a EXL3 del modelo LiquidAI/LFM3-1.7B mediante las herramientas de ExLlamaV3, con una receta de cuantizacion mixta que asigna 4, 5 o 6 bits a distintas proyecciones. El archivo `.safetensors` es un checkpoint EXL3 y requiere un runtime compatible con LFM3 y EXL3 MCG.

El proceso de cuantizacion fue evaluado por el autor: sobre un pasaje de 499 tokens se obtuvo una KL media de 0,018950 y una coincidencia de argmax del 91,58 %, por debajo del umbral del 92 % fijado como objetivo. El autor acepto este resultado y dejo constancia de que la puerta de validacion original queda fallida. Los informes de validacion, el manifiesto de origen y la model card archivada del modelo fuente estan incluidos en el repositorio. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion, segun el pipeline declarado (text-generation) y las etiquetas del repositorio (conversational).
- Capacidad de razonamiento, codigo, matematicas o vision: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante MLXL3, que incluye chat, un agente y un servidor compatible con la API de OpenAI.

## Casos de uso

- Prototipado local en Mac: el checkpoint esta empaquetado para MLXL3 en Apple Silicon, por lo que sirve para probar un modelo conversacional de ~937 millones de parametros sin GPU dedicada, usando el servidor compatible con OpenAI que incluye la aplicacion.
- Desarrollo de interfaces de chat: el modelo base esta etiquetado como conversational, lo que permite integrarlo en aplicaciones de chat multi-turno ejecutadas en local con MLXL3.
- Evaluacion de cuantizaciones: los informes de validacion incluidos (KL media, coincidencia de argmax) permiten comparar el impacto de la cuantizacion EXL3 frente a los pesos originales en tareas de generacion.
- Servidor local compatible con OpenAI: MLXL3 expone un endpoint compatible con la API de OpenAI, lo que facilita conectar herramientas existentes al modelo sin modificar el codigo cliente.
- Experimentacion con agentes: MLXL3 incluye un agente, lo que permite probar flujos de agente sobre el modelo en un entorno de escritorio.
- Reproducibilidad de recetas de cuantizacion: el manifiesto de origen y la model card archivada permiten reconstruir y auditar la receta de 4/5/6 bits aplicada al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta metricas de fidelidad de la cuantizacion sobre un unico pasaje de 499 tokens:

| Metrica | Valor |
|---|---|
| KL media | 0,018950 |
| Coincidencia de argmax | 91,58 % |
| Objetivo de coincidencia de argmax | 92 % (no alcanzado) |
| Bits por peso medios (proyecciones cuantizadas) | 4,4892703863 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 1,9 GB, lo que da una orientacion del espacio en disco necesario.
- GPU recomendadas: no disponible; el autor orienta el modelo a Apple Silicon mediante MLXL3 (Rust, MLX y Metal).
- Compatibilidad con GPU de consumo: no disponible; no se documentan requisitos de VRAM para GPUs NVIDIA o AMD.
- Opciones de despliegue: MLXL3 Desktop (version superior a 2.4.1 para la apertura directa desde el enlace `mlxl3://`) y cualquier runtime que soporte LFM3 y EXL3 MCG.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-EXL3-4.49bpw | 937.346.816 | no disponible | EXL3 safetensors | LFM Open License v1.0 | Hugging Face (411 descargas) |
| LiquidAI/LFM3-1.7B (modelo base) | no disponible | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantizacion no alcanza el objetivo de fidelidad del autor: la coincidencia de argmax es del 91,58 % frente al 92 % previsto, y la puerta de validacion original queda fallida.
- Las metricas de fidelidad se obtuvieron sobre un unico pasaje de 499 tokens, por lo que su representatividad es limitada.
- El archivo `.safetensors` es un checkpoint EXL3, no pesos BF16; no puede cargarse con runtimes estandar que no soporten LFM3 y EXL3 MCG.
- Los enlaces relativos de la model card archivada pueden no resolver, ya que describen el repositorio multi-variante retirado.
- Las afirmaciones de benchmarks del modelo original no validan por si mismas esta cuantizacion.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- La licencia LFM Open License v1.0 es de tipo "other"; deben revisarse sus terminos y el aviso de modificacion (NOTICE) antes de un uso comercial.
- El repositorio tiene 0 likes y 411 descargas, con actualizacion en diciembre de 2026; no hay evidencia de validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xzknw/LFM3-1.7B-EXL3-4.49bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- MLXL3 (aplicacion para Apple Silicon): https://github.com/0xZKnw/mlxl3
- ExLlamaV3 (formato EXL3 y herramientas de conversion): https://github.com/turboderp-org/exllamav3
- Liquid AI en Hugging Face: https://huggingface.co/LiquidAI
- Perfil del autor: https://huggingface.co/0xzknw
