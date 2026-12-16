# mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-i1-GGUF

## Resumen

MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher mediante el metodo imatrix (i1), del modelo ajustado luftboud/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft. Se trata de un ajuste fino mediante LoRA y SFT (supervised fine-tuning) con destilacion sobre Gemma 3 4B Instruct, orientado a matematicas escolares en ucraniano.

El modelo resuelve el problema de disponer de un asistente matematico educativo en ucraniano ejecutable en hardware modesto. Su relevancia radica en que combina un modelo base compacto (4B parametros) con cuantizaciones GGUF de baja huella de memoria (desde 1,2 GB en IQ1_S hasta 2,5 GB en Q4_K_S), lo que permite desplegarlo en equipos de consumo y entornos educativos sin GPU dedicada.

La ficha describe la version cuantizada; los detalles de entrenamiento y evaluacion del modelo original corresponden al repositorio base de luftboud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3 4B Instruct); detalles de capas no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, entre otras |
| Idiomas soportados | ucraniano (uk) declarado en la model card; resto no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (cuantizaciones imatrix i1); el modelo base esta en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 4B Instruct, un transformer denso de 4B parametros. Sobre el se aplico un ajuste fino supervisado (SFT) con LoRA y destilacion, segun las etiquetas de la model card (lora, sft, distillation), orientado a matematicas escolares en ucraniano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La version aqui descrita es una cuantizacion GGUF generada por mradermacher con el metodo imatrix (i1), que emplea una matriz de importancia para reducir el error de cuantizacion en pesos sensibles. El repositorio incluye el fichero imatrix para que el usuario pueda generar sus propias cuantizaciones. Al tratarse de un modelo de vision segun la model card del cuantizador, los ficheros mmproj (si existen) se distribuyen en el repositorio de cuantizaciones estaticas, no en este.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos de nivel escolar en ucraniano.
- Razonamiento matematico paso a paso (orientado a explicaciones educativas).
- Conversacion multi-turno (etiqueta conversational en el repo).
- Capacidad de vision heredada del modelo base Gemma 3 (los ficheros mmproj se distribuyen aparte).
- Soporte multilingue limitado: el ajuste esta orientado al ucraniano; el resto de idiomas depende del modelo base.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria matematica escolar en ucraniano: el modelo puede explicar paso a paso ejercicios de primaria y secundaria, aprovechando el ajuste SFT especifico en matematicas escolares.
- Despliegue en aulas sin GPU: las cuantizaciones Q4_K_S (2,5 GB) o IQ4_XS (2,4 GB) permiten ejecutar el modelo en portatiles con CPU y 8 GB de RAM mediante llama.cpp u Ollama.
- Generacion de ejercicios y problemas: el modelo puede producir enunciados y soluciones para profesores, con la ventaja de estar ajustado al curriculo escolar ucraniano.
- Correccion asistida de respuestas: integrado en una aplicacion educativa, puede revisar respuestas de alumnos y senalar errores de razonamiento.
- Chatbot de apoyo al estudio offline: al ser GGUF, puede empaquetarse en aplicaciones de escritorio o moviles sin conexion a internet.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de 20 variantes de cuantizacion, lo que permite medir el compromiso calidad/tamano en tareas matematicas concretas.
- Prototipado de asistentes educativos multilingues: como base para experimentar con adaptaciones a otros idiomas o niveles educativos mediante nuevos ajustes LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,2 GB (IQ1_S) y 2,5 GB (Q4_K_S) para los pesos; anadir overhead de contexto KV (no cuantificado en la informacion disponible).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4; el modelo cabe en RTX 3050, RTX 4060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (vLLM con soporte GGUF, TGI no soporta GGUF de forma nativa).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft (i1-GGUF) | 4B (base Gemma 3) | no disponible | Matematicas escolares en ucraniano | gemma | GGUF en HF |
| Gemma 3 4B Instruct (base) | 4B | no disponible | Proposito general, multimodal | gemma | HF, GGUF |
| Modelos matematicos 7B (p. ej. Qwen2.5-Math-7B) | 7B | no disponible | Matematicas generales | variable | HF |
| Modelos educativos en ucraniano de 4B | no disponible | no disponible | Educacion | variable | no disponible |

El modelo se diferencia de Gemma 3 4B Instruct por el ajuste especifico en matematicas escolares en ucraniano y por la disponibilidad de cuantizaciones imatrix de bajo tamano. Frente a modelos matematicos de 7B, ofrece menor huella de memoria a costa de capacidad general.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; hereda los sesgos del modelo base Gemma 3 y del dataset de ajuste (no documentado).
- Riesgo de alucinacion: presente, como en cualquier modelo de 4B; especialmente en problemas matematicos fuera del dominio escolar o en ucraniano informal.
- Limitaciones de contexto o idioma: el ajuste esta orientado al ucraniano; el rendimiento en castellano u otros idiomas no esta documentado. La longitud de contexto no esta disponible.
- Restricciones de licencia: licencia gemma (Gemma Terms of Use); el uso comercial esta sujeto a las condiciones de Google para Gemma, que deben revisarse antes de produccion.
- Cuantizaciones extremas (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality". Para produccion se recomienda Q4_K_S o superior.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para estimar VRAM.
- Los ficheros mmproj para vision no estan en este repositorio, sino en el de cuantizaciones estaticas.
- No hay informacion sobre tool calling, agentes ni modo thinking; no asumir su disponibilidad.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-GGUF
- Modelo base: https://huggingface.co/luftboud/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-i1-GGUF
