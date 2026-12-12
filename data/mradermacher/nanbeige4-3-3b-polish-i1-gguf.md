# mradermacher/Nanbeige4.3-3B-Polish-i1-GGUF

## Resumen

Nanbeige4.3-3B-Polish-i1-GGUF es una cuantizacion en formato GGUF del modelo Nanbeige4.3-3B-Polish, publicada por el usuario mradermacher. Se trata de una conversion de pesos a cuantizaciones de baja precision (desde IQ1_S hasta Q6_K) generadas con el metodo i1 (imatrix) de llama.cpp, pensadas para facilitar la inferencia en hardware modesto mediante llama.cpp u Ollama. El modelo base es una adaptacion al polaco del modelo Nanbeige4.3-3B, desarrollada por el usuario shefowl.

La relevancia de esta publicacion es practica: ofrece un abanico amplio de cuantizaciones (mas de veinte variantes, incluyendo Q2_K, Q4_K_M, Q5_K_M, Q6_K e IQ4_XS) para un modelo de aproximadamente 3.000 millones de parametros, lo que permite desplegarlo en GPUs de consumo. La model card es minima y no documenta arquitectura, datos de entrenamiento ni evaluaciones.

La informacion disponible es muy limitada: no se declaran licencia, idiomas ni pipeline, y el repositorio aparece practicamente vacio (0,0 GB) en el momento de la consulta. El dato de parametros reportado por la plataforma (1.421.266) no es coherente con el nombre del modelo (3B) y probablemente corresponde a un recuento parcial o erroneo, por lo que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B; arquitectura no documentada en la informacion) |
| Parametros totales | aproximadamente 3.000 millones segun el nombre del modelo; la plataforma reporta 1.421.266 (dato no fiable) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | no disponible (el nombre indica adaptacion al polaco) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Nanbeige4.3-3B en la documentacion proporcionada. Por el nombre y el tamano, se trata de un transformer de aproximadamente 3.000 millones de parametros, pero no se confirma ni la familia arquitectonica ni detalles de atencion, normalizacion o tokenizador.

Respecto al entrenamiento, la model card no incluye datos sobre volumen de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni el proceso de adaptacion al polaco llevado a cabo por shefowl. La unica informacion tecnica disponible es el proceso de cuantizacion: las variantes se han generado con cuantizacion ponderada e imatrix (etiqueta i1), lo que suele mejorar la calidad en cuantizaciones de baja precision respecto a las cuantizaciones estandar de llama.cpp.

## Capacidades

- Generacion de texto en el idioma del modelo base, con adaptacion declarada al polaco segun el nombre del repositorio.
- Razonamiento y generacion de codigo: capacidades propias del modelo base, no documentadas en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el nombre sugiere especializacion en polaco.
- Modo thinking, vision o audio: no disponible.
- Despliegue local en CPU/GPU mediante llama.cpp, Ollama u otros runners compatibles con GGUF.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM o en CPU, adecuado para prototipos y pruebas offline.
- Procesamiento de texto en polaco: el modelo base esta adaptado a este idioma, por lo que puede emplearse en tareas de redaccion, resumen o clasificacion de textos en polaco, siempre que se valide la calidad empiricamente.
- Generacion de texto asistida en entornos con recursos limitados: las variantes Q2_K e IQ2 permiten desplegar el modelo en dispositivos con muy poca memoria, a costa de perdida de calidad.
- Educacion e investigacion: util para estudiar el efecto de distintas cuantizaciones (de IQ1 a Q6_K) sobre la calidad de salida en un mismo modelo.
- Integracion en pipelines de llama.cpp: el formato GGUF permite incorporar el modelo a aplicaciones de escritorio o servidores ligeros sin infraestructura de GPU dedicada.
- Experimentacion con adaptaciones linguisticas: sirve como punto de partida para evaluar la calidad de un modelo de 3B ajustado a un idioma concreto frente a modelos multilingues de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, para un modelo de 3B en GGUF):
  - Q2_K / IQ2: en torno a 1,5-2 GB.
  - Q4_K_M / IQ4_XS: en torno a 2-2,5 GB.
  - Q5_K_M: en torno a 2,5-3 GB.
  - Q6_K: en torno a 3-3,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, GTX 1660) para cuantizaciones medias; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 4-8 GB de VRAM; las cuantizaciones mas bajas pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runner compatible con GGUF; no se indica soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Polish (i1 GGUF) | ~3B | no disponible | no disponible | GGUF | Hugging Face (este repo) |
| Qwen2.5-3B | 3B | 32K (segun documentacion publica del modelo base) | Apache 2.0 (segun documentacion publica) | safetensors, GGUF | Hugging Face |
| Llama 3.2 3B | 3B | 128K (segun documentacion publica) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |

La comparativa con Qwen2.5-3B y Llama 3.2 3B se ofrece como referencia de categoria (modelos de ~3B); los datos de esos modelos provienen de su documentacion publica y no de la informacion proporcionada para este repositorio. No se dispone de datos de rendimiento del modelo Nanbeige4.3-3B-Polish para comparar calidad.

## Limitaciones y advertencias

- La model card no documenta licencia, por lo que el uso comercial no puede verificarse; es imprescindible consultar la licencia del modelo base (shefowl/Nanbeige4.3-3B-Polish) antes de cualquier despliegue en produccion.
- El repositorio aparece con 0,0 GB y 0 descargas en el momento de la consulta, lo que sugiere que los pesos pueden no estar subidos o que la publicacion es reciente; verificar la integridad de los archivos antes de usarlos.
- El recuento de parametros reportado por la plataforma (1.421.266) es incoherente con el nombre del modelo (3B); no debe usarse como referencia.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad y pueden producir salidas incoherentes; para uso real se recomienda Q4_K_M o superior.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma; se desconoce el comportamiento fuera del polaco.
- Al ser una adaptacion linguistica de un modelo de 3B, es previsible un rendimiento inferior en tareas complejas de razonamiento o codigo frente a modelos mayores; no hay datos que lo confirmen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Polish-i1-GGUF
- Modelo base referenciado en la model card: https://huggingface.co/shefowl/Nanbeige4.3-3B-Polish
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
