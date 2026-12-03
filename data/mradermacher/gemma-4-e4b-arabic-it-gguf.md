# mradermacher/Gemma-4-E4B-Arabic-It-GGUF

## Resumen

Gemma-4-E4B-Arabic-It es un ajuste fino del modelo base Gemma 4 (variante E4B) orientado a arabe estandar y dialecto saudi, desarrollado por el usuario noman-asif y publicado originalmente en formato transformers. La version aqui descrita es una cuantizacion estatica en GGUF realizada por mradermacher, un conocido cuantizador de la comunidad, que facilita la ejecucion local del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve el problema de la escasez de modelos abiertos con buen rendimiento en arabe conversacional y razonamiento en cadena (chain-of-thought), un ambito tradicionalmente dominado por modelos propietarios o por ajustes de menor calidad. Se entrena sobre un dataset de instrucciones de razonamiento en arabe (Arabic-Reasoning-Instruct-30k) y un dataset de preferencias DPO (Arabic-Preference-DPO-6k), lo que sugiere un pipeline de ajuste supervisado seguido de optimizacion de preferencias.

Con 7.518.069.290 parametros totales (arquitectura densa, no MoE) y licencia Apache 2.0, el modelo es relevante para desarrolladores que necesitan desplegar asistentes en arabe en entornos con recursos limitados, ya que las cuantizaciones GGUF van desde 4,5 GB (Q2_K) hasta 15,2 GB (f16). La ventana de contexto, el numero de tokens de entrenamiento y los detalles exactos de la arquitectura no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.518.069.290 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estaticas); variantes imatrix en repo i1-GGUF |
| Idiomas soportados | Arabe (incluye dialecto saudi) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original esta en formato transformers/safetensors |
| Tamano del repo | 75,3 GB |
| Modelo base | noman-asif/Gemma-4-E4B-Arabic-It |
| Libreria | transformers (modelo base); GGUF para llama.cpp |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un transformer denso de la familia Gemma 4 en su variante E4B, con 7.518.069.290 parametros totales. El ajuste fino se realizo mediante LoRA (etiqueta `lora` en la model card) sobre el modelo base Gemma 4, seguido de una fase de optimizacion de preferencias con DPO usando el dataset `noman-asif/Arabic-Preference-DPO-6k`. El ajuste supervisado de instrucciones se apoyo en `noman-asif/Arabic-Reasoning-Instruct-30k`, un conjunto orientado a razonamiento en cadena en arabe.

No se especifican en la informacion proporcionada el numero total de tokens de entrenamiento, la composicion exacta de los datasets, la longitud de contexto nativa ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del cuantizador es una plantilla estandar de mradermacher y no aporta detalles adicionales sobre el entrenamiento. Las cuantizaciones se generaron con `quantize_version: 2` y `output_tensor_quantised: 1`, con `skip_mmproj: 1`, lo que sugiere que no se incluyen pesos multimodales en el GGUF.

## Capacidades

- Generacion de texto conversacional en arabe estandar y dialecto saudi, con soporte secundario de ingles.
- Razonamiento en cadena (chain-of-thought) en arabe, entrenado explicitamente con un dataset de razonamiento.
- Ajuste por preferencias (DPO) para alinear respuestas con preferencias humanas en arabe.
- Conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints y despliegue en vLLM (etiqueta `endpoints_compatible`, `vllm`).
- Capacidades de codigo, matematicas o tool calling: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el cuantizador indica `skip_mmproj: 1`.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno en arabe estandar y dialecto saudi, adecuado para mercados del Golfo donde el dialecto local es habitual en soporte telefonico y chat.
- Asistente de razonamiento educativo: gracias a su entrenamiento en chain-of-thought en arabe, puede explicar paso a paso problemas de logica o matematicas a estudiantes arabohablantes.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (5,4 GB) y Q5_K_M (5,9 GB) permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM con llama.cpp u Ollama, sin depender de la nube.
- Prototipado rapido de aplicaciones en arabe: con licencia Apache 2.0 y formato GGUF, es sencillo integrarlo en pipelines de investigacion y demos sin coste de licencia.
- Generacion de contenido editorial en arabe: redaccion de borradores, resumenes y respuestas en arabe con un tono alineado mediante DPO.
- Traduccion asistida arabe-ingles: el soporte bilingue permite usarlo como base para tareas de traduccion o reformulacion entre ambos idiomas.
- Servicio de inferencia con vLLM: la etiqueta `endpoints_compatible` indica que puede servirse mediante APIs compatibles con OpenAI en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos + overhead de contexto):
  - Q2_K: ~4,5 GB de pesos; ~6-7 GB con contexto moderado.
  - Q4_K_M: ~5,4 GB de pesos; ~7-8 GB con contexto moderado.
  - Q5_K_M: ~5,9 GB de pesos; ~8-9 GB con contexto moderado.
  - Q8_0: ~8,1 GB de pesos; ~10-11 GB con contexto moderado.
  - f16: ~15,2 GB de pesos; requiere ~17-18 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4-Q8; A100 o H100 para f16 y despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o inferiores; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en transformers o con soporte GGUF), y servidores compatibles con endpoints OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E4B-Arabic-It (este) | 7,5 B | No disponible | Ar, en | Apache 2.0 | GGUF, safetensors |
| Gemma 4 E4B base | No disponible | No disponible | Multilingue | Gemma license (no confirmada en la informacion) | Safetensors |
| Otros ajustes arabes de 7B | No disponible | No disponible | Ar, en | Variable | Variable |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datasets especificos de arabe, puede reflejar sesgos de esos corpus.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el entrenamiento en chain-of-thought no elimina la posibilidad de razonamientos plausibles pero incorrectos.
- Limitaciones de idioma: el soporte se limita a arabe e ingles; el rendimiento en otros idiomas no esta garantizado.
- Contexto: la longitud de contexto no se especifica, por lo que no se puede garantizar el manejo de documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 original, ya que la licencia del ajuste no exime de las obligaciones de la licencia del modelo subyacente.
- Produccion: al ser una cuantizacion de la comunidad (mradermacher), no hay garantia de soporte oficial; las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la calidad.
- Capacidades multimodales: no incluidas en el GGUF (`skip_mmproj: 1`), por lo que no debe esperarse vision ni audio.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Gemma-4-E4B-Arabic-It-GGUF
- Modelo base original: https://huggingface.co/noman-asif/Gemma-4-E4B-Arabic-It
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Gemma-4-E4B-Arabic-It-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Gemma-4-E4B-Arabic-It-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/noman-asif/Arabic-Reasoning-Instruct-30k
- Dataset de preferencias DPO: https://huggingface.co/datasets/noman-asif/Arabic-Preference-DPO-6k
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
