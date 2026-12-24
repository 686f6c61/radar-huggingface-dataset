# ExclusiveMoviesOfficial/gpt-oss-20b

## Resumen

gpt-oss-20b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, disenado para razonamiento, tareas agenticas y casos de uso locales o especializados. Emplea una arquitectura Mixture of Experts (MoE) con 21.000 millones de parametros totales y 3.600 millones de parametros activos por token, lo que permite una inferencia de baja latencia en hardware de consumo. Fue entrenado con cuantizacion MXFP4 de los pesos del MoE, de modo que el modelo cabe en 16 GB de memoria, y sigue el formato de respuesta "harmony" de OpenAI.

La relevancia de este modelo radica en su licencia Apache 2.0 permisiva, que facilita la experimentacion, el ajuste fino y el despliegue comercial sin restricciones de tipo copyleft. Incluye capacidad de razonamiento configurable (bajo, medio, alto), acceso completo a la cadena de pensamiento y soporte nativo para llamada a funciones, navegacion web, ejecucion de codigo Python y salidas estructuradas.

Esta ficha corresponde a la republicacion realizada por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD), que copia los pesos de `openai/gpt-oss-20b` en la revision `6cee5e81ee83917806bbde320786a8fb61efebee` sin modificaciones: los 16 archivos comparados por sha256 son identicos byte a byte al repositorio original. No se ha entrenado, ajustado ni evaluado nada por parte de este republicador. El repositorio ocupa 41,3 GB y tiene 161 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 21.000 millones (21B) |
| Parametros activos | 3.600 millones (3,6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (post-entrenamiento, pesos del MoE); 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

gpt-oss-20b es un transformer de tipo Mixture of Experts con 21B parametros totales y 3,6B activos. Los pesos del MoE fueron cuantizados en MXFP4 durante el post-entrenamiento, lo que reduce el requisito de memoria hasta 16 GB y permite ejecutar el modelo en una unica GPU de consumo. Todos los benchmarks publicados por el autor original se realizaron con esta misma cuantizacion MXFP4, lo que garantiza que las cifras reflejan el estado real de los pesos distribuidos.

El modelo fue entrenado siguiendo el formato de respuesta "harmony" de OpenAI, que debe aplicarse siempre: el modelo no funciona correctamente sin el. Incluye un modo de razonamiento con esfuerzo configurable (bajo, medio, alto) y expone la cadena de pensamiento completa para depuracion y confianza en las salidas. El repositorio original es ajustable mediante fine-tuning de parametros. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento configurable (esfuerzo bajo, medio, alto).
- Exposicion completa de la cadena de pensamiento (etiquetas think) para depuracion.
- Llamada a funciones y soporte de tool calling nativo.
- Capacidades agenticas: navegacion web, ejecucion de codigo Python y salidas estructuradas.
- Fine-tuning de parametros para personalizacion.
- Compatible con el formato harmony de OpenAI (obligatorio para su uso correcto).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de vision y audio: no disponible.

## Casos de uso

- Atendimiento al cliente automatizado: el modelo gestiona conversaciones multi-turno y puede integrarse en servidores compatibles con OpenAI (vLLM o Transformers Serve) para desplegar un backend conversacional con licencia Apache 2.0 sin riesgo de copyleft.
- Generacion de codigo en produccion: el soporte nativo de ejecucion de codigo Python y salidas estructuradas permite construir asistentes que validan codigo generado en pipelines de CI/CD antes de fusionarlo.
- Agentes autonomas de navegacion web: la capacidad nativa de navegacion web y tool calling lo hace adecuado para agentes que consultan documentacion, extraen datos de paginas o automatizan flujos de busqueda.
- Razonamiento asistido en local: con 3,6B parametros activos y cuantizacion MXFP4, corre en una GPU de consumo dentro de 16 GB, por lo que sirve para prototipado y pruebas offline en portatiles o estaciones de trabajo.
- Extraccion de datos estructurados: las salidas estructuradas permiten convertir texto libre en JSON o esquemas predefinidos para alimentar bases de datos o APIs internas.
- Debugging de cadenas de razonamiento: al exponer la cadena de pensamiento completa, investigadores pueden auditar por que el modelo llega a una conclusion y ajustar el esfuerzo de razonamiento segun la latencia objetivo.
- Clasificacion con razonamiento en lote: el modo de esfuerzo bajo reduce la latencia para tareas de clasificacion, enrutamiento o filtrado a gran escala donde no se necesita cadena de pensamiento larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original remite a la revision fuente (`openai/gpt-oss-20b`) para las reclamaciones de evaluacion del autor original, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GB en cuantizacion MXFP4 (dato de la model card del autor original).
- GPU recomendadas: una unica GPU de 16-24 GB; para la variante gpt-oss-120b se indica H100 o MI300X de 80 GB. No se especifican modelos concretos para la variante de 20B en la informacion disponible.
- Cabe en GPU de consumo: si, segun el requisito de 16 GB en MXFP4 (por ejemplo, tarjetas con al menos 16 GB de memoria). No se enumeran modelos concretos en la informacion disponible.
- Opciones de despliegue: Transformers (pipeline), Transformers Serve (servidor compatible con OpenAI), vLLM (version 0.10.1+gptoss con wheel CUDA 128) y el paquete `openai-harmony` para aplicar el formato manualmente. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b (esta ficha) | 21B | 3,6B | no disponible | Apache 2.0 | Hugging Face, Transformers, vLLM |
| gpt-oss-120b | 117B | 5,1B | no disponible | Apache 2.0 | Hugging Face, single 80GB GPU (H100, MI300X) |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa disponible en la informacion proporcionada es con gpt-oss-120b, la variante mayor de la misma serie, pensada para produccion y uso general con alto razonamiento, que cabe en una unica GPU de 80 GB. No se dispone de datos de modelos comparables de otros autores.

## Limitaciones y advertencias

- El modelo debe usarse obligatoriamente con el formato "harmony"; sin el no funciona correctamente.
- La cadena de pensamiento completa no esta pensada para mostrarse a usuarios finales.
- Este repositorio es una republicacion de terceros (ExclusiveMoviesOfficial / EXCLUSIVE MOVIES LTD): los archivos son identicos al original `openai/gpt-oss-20b`, pero las afirmaciones de entrenamiento y evaluacion corresponden al autor original y no han sido verificadas por el republicador.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- Longitud de contexto y composicion del dataset: no disponibles.
- Licencia Apache 2.0 permisiva, sin restricciones de tipo copyleft ni riesgo de patentes segun la model card; conviene verificar el archivo LICENSE (11.357 bytes, texto Apache 2.0) antes de uso comercial.
- Requisito de 16 GB de memoria en MXFP4; el throughput y la latencia reales no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face (esta republicacion): https://huggingface.co/ExclusiveMoviesOfficial/gpt-oss-20b
- Provenance, archivo por archivo: https://huggingface.co/ExclusiveMoviesOfficial/gpt-oss-20b/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Repositorio original: https://huggingface.co/openai/gpt-oss-20b
- Paper (arXiv 2508.10925): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Sitio del modelo: https://gpt-oss.com
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Paquete harmony: https://github.com/openai/harmony
- Variante mayor: https://huggingface.co/openai/gpt-oss-120b
