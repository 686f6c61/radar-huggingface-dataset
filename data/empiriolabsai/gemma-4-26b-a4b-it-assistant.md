# empiriolabsai/gemma-4-26B-A4B-it-assistant

## Resumen

Gemma 4 26B A4B it assistant es un checkpoint drafter de Multi-Token Prediction (MTP) desarrollado por Google DeepMind, publicado como parte de la familia Gemma 4. No es un modelo generativo independiente, sino un modelo auxiliar mas pequeno y rapido que se acopla al modelo objetivo Gemma 4 26B A4B para acelerar la decodificacion especulativa: predice varios tokens por delante que el modelo grande verifica en paralelo, logrando hasta 3x de speedup en decodificacion sin alterar la calidad de la salida. El repositorio analizado es un mirror sin modificaciones del original de Google.

La familia Gemma 4 emplea arquitecturas densas y Mixture-of-Experts con ventanas de contexto de hasta 256K tokens, soporte multilingue de mas de 140 idiomas y capacidades multimodales (texto, imagen, video y audio segun la variante). El modelo 26B A4B es la variante MoE de tamano medio, pensada para GPUs de consumo y estaciones de trabajo, con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token (de ahi "A4B").

La relevancia de este checkpoint drafter es practica: permite desplegar Gemma 4 26B A4B con latencias mucho menores en produccion y en dispositivos, manteniendo exactamente la misma distribucion de salida que la generacion estandar. Este mirror concreto tiene un tamano de repo de 0,9 GB y 419.711.236 parametros en pesos completos, coherente con un drafter compacto acoplado al modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (sliding window local + atencion global), checkpoint drafter de Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 419.711.236 (pesos del drafter, segun metadatos del Hub); el modelo objetivo Gemma 4 26B A4B tiene ~26B totales |
| Parametros activos | ~4B en el modelo objetivo MoE (A4B); no disponible para el drafter |
| Longitud de contexto | Hasta 256K tokens en los modelos medios de la familia Gemma 4 (heredado del modelo objetivo) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 140 idiomas en la familia Gemma 4; lista concreta no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia especifica de Gemma 4) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El checkpoint es un drafter MTP: un modelo mas pequeno y rapido que extiende el modelo base para la decodificacion especulativa. En este esquema, el drafter predice varios tokens hacia delante y el modelo objetivo (Gemma 4 26B A4B) los verifica en paralelo, aceptando o rechazando cada token. El resultado es una aceleracion de hasta 3x en decodificacion garantizando exactamente la misma calidad que la generacion estandar, lo que lo hace idoneo para aplicaciones de baja latencia y ejecucion en dispositivo.

El modelo objetivo pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE. Emplea un mecanismo de atencion hibrido que intercala atencion local de ventana deslizante con atencion global completa, asegurando que la capa final sea siempre global. Para optimizar memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). La familia incorpora modos de razonamiento configurables, soporte nativo del rol system, function calling y capacidades multimodales. Los detalles concretos del dataset de entrenamiento del drafter (numero de tokens, composicion, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Aceleracion de decodificacion especulativa: predice varios tokens por delante para que el modelo objetivo los verifique en paralelo, con hasta 3x de speedup.
- Generacion de texto con calidad identica a la generacion estandar del modelo objetivo (sin degradacion por el uso del drafter).
- Razonamiento con modos de pensamiento configurables (heredado del modelo objetivo Gemma 4).
- Generacion de codigo y capacidades agenticas mejoradas en la familia Gemma 4.
- Soporte nativo de function calling y tool calling en el modelo objetivo.
- Soporte nativo del rol system para conversaciones estructuradas y controlables.
- Capacidades multimodales del modelo objetivo: texto e imagen en todas las variantes; audio en E2B, E4B y 12B; video en la familia.
- Soporte multilingue de mas de 140 idiomas en el modelo objetivo.
- Orientado a despliegue de baja latencia y en dispositivo.

## Casos de uso

- Inferencia de baja latencia en produccion: usar el drafter junto a Gemma 4 26B A4B en un pipeline de decodificacion especulativa para reducir el tiempo por token hasta 3x en servicios de generacion de texto interactivos.
- Asistentes en tiempo real: en aplicaciones de chat o voz donde la latencia percibida es critica, el drafter permite respuestas mas rapidas manteniendo la calidad del modelo grande.
- Despliegue en dispositivo y edge: al ser un checkpoint compacto (0,9 GB de repo), se puede empaquetar junto al modelo objetivo en portatiles y estaciones de trabajo con recursos limitados.
- Generacion de codigo en pipelines de CI/CD: acelera la generacion de parches y sugerencias en herramientas de desarrollo integradas, aprovechando el function calling del modelo objetivo.
- Agentes autonomos multi-paso: reduce el coste por paso en bucles de razonamiento y llamadas a herramientas, donde la latencia acumulada es un cuello de botella.
- Servicios multilingues de atencion al cliente: el modelo objetivo cubre mas de 140 idiomas y el drafter mantiene la velocidad en conversaciones multi-turno con contexto largo.
- Procesamiento de documentos con contexto largo: con ventanas de hasta 256K tokens en el modelo objetivo, el drafter acelera el resumen y la extraccion sobre documentos extensos.
- Evaluacion e investigacion: referencia para estudiar tecnicas de decodificacion especulativa y MTP sobre arquitecturas MoE hibridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica una aceleracion de decodificacion de hasta 3x con calidad identica a la generacion estandar; no se aportan cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia: el drafter ocupa aproximadamente 0,9 GB en precision original; la VRAM total depende del modelo objetivo Gemma 4 26B A4B y de su cuantizacion, cuyos valores no estan disponibles en la informacion proporcionada.
- GPU recomendadas: no disponible de forma especifica; la familia Gemma 4 esta pensada para GPUs de consumo y estaciones de trabajo (12B, 26B A4B, 31B) y para servidores en los tamanos mayores.
- Cabe en GPU de consumo: el drafter si (menos de 1 GB); el modelo objetivo MoE de ~26B requiere cuantizacion para GPUs de consumo, sin datos concretos disponibles.
- Opciones de despliegue: transformers (libreria declarada); el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no se confirman en la informacion disponible.
- Latencia y throughput estimados: hasta 3x de speedup en decodificacion frente a la generacion estandar; cifras absolutas no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B A4B it assistant (este checkpoint) | 419,7M (drafter) | Hasta 256K (modelo objetivo) | Drafter MTP para decodificacion especulativa | Apache 2.0 | Hugging Face (mirror de google/gemma-4-26B-A4B-it-assistant) |
| Gemma 4 26B A4B (modelo objetivo) | ~26B totales, ~4B activos | Hasta 256K | MoE multimodal | Apache 2.0 | Hugging Face (Google) |
| Gemma 4 31B Dense | 30,7B | 256K | Densa, texto e imagen | Apache 2.0 | Hugging Face (Google) |
| Gemma 4 12B Unified | 11,95B | 256K | Densa sin encoders, texto, imagen y audio | Apache 2.0 | Hugging Face (Google) |

No se dispone de comparativas de rendimiento frente a drafters de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint es un drafter MTP, no un modelo autonomo: requiere el modelo objetivo Gemma 4 26B A4B para funcionar y no debe usarse solo para generacion.
- Al ser un mirror no oficial, la trazabilidad y el soporte dependen del repositorio original de Google; conviene referenciar el repo de google/gemma-4-26B-A4B-it-assistant.
- Riesgo de alucinacion: inherente al modelo objetivo; el drafter no lo corrige ni lo agrava, ya que la verificacion garantiza la misma distribucion de salida.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan del modelo objetivo y de sus datos de entrenamiento.
- Limitaciones de contexto e idioma: la ventana de 256K y los mas de 140 idiomas corresponden al modelo objetivo; no se detallan limitaciones especificas del drafter.
- Restricciones de licencia: Apache 2.0 con enlace a la licencia especifica de Gemma 4; revisar los terminos adicionales de uso antes de un despliegue comercial.
- Caveat de produccion: el speedup real depende del hardware, del ratio de aceptacion de tokens del drafter y del runtime de decodificacion especulativa empleado; no se garantiza el 3x en todos los entornos.
- No se confirma compatibilidad con runtimes distintos de transformers en la informacion disponible.

## Enlaces

- Repositorio del mirror: https://huggingface.co/empiriolabsai/gemma-4-26B-A4B-it-assistant
- Repositorio original: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Documentacion de MTP: https://ai.google.dev/gemma/docs/mtp/mtp
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
