# lm-kit/qwen3.6-35b-a3b-lmk

## Resumen

Qwen3.6 35B-A3B LMK es una distribucion en formato GGUF del modelo Qwen3.6 35B-A3B, publicada por el usuario lm-kit bajo licencia Apache 2.0. Se trata de un modelo de lenguaje conversacional de arquitectura Mixture of Experts (MoE) con 35.505.251.456 parametros totales, de los cuales aproximadamente 3.000 millones se activan por token (de ahi el sufijo A3B). El repositorio ocupa 116,7 GB y esta empaquetado en cuantizaciones GGUF orientadas a inferencia local y despliegue con llama.cpp y motores compatibles.

La relevancia de esta publicacion es limitada: la propia model card la marca como "legacy model", indicando que Qwen4 35B-A3B la sustituye en el catalogo de LM-Kit. Aun asi, las aplicaciones existentes pueden seguir cargandola bajo el alias `qwen3.6:35b-a3b`, lo que la convierte en una opcion de compatibilidad hacia atras para infraestructuras ya desplegadas.

Con solo 6 descargas y 0 likes en el momento de la consulta, se trata de una distribucion de nicho, probablemente interna o de transicion. La informacion publica disponible es muy escasa: no se detallan idiomas soportados, pipeline, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (inferido del sufijo A3B) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3.000 millones (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de lo inferible del nombre: un transformer con capas Mixture of Experts y aproximadamente 3.000 millones de parametros activos por token sobre un total de 35.505 millones. Esta relacion de activacion (en torno al 8,5 %) es tipica de los modelos MoE disenados para reducir el coste computacional de inferencia manteniendo una capacidad de representacion cercana a la de un modelo denso del mismo tamano total.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento extendido) en la model card publicada. Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y la compatibilidad con endpoints indican uso previsto en dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen, aunque no confirmadas explicitamente en la informacion disponible.
- Tool calling / function calling: no confirmado en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; no se listan idiomas en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Compatibilidad hacia atras en aplicaciones existentes: cualquier sistema que ya cargue el alias `qwen3.6:35b-a3b` puede seguir funcionando sin cambios, lo que facilita migraciones graduales hacia Qwen4 35B-A3B.
- Despliegue local en formato GGUF: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo con suficiente memoria, sin necesidad de GPU de datacenter.
- Prototipado de asistentes conversacionales: el tag `conversational` y la licencia Apache 2.0 permiten integrarlo en productos comerciales sin restricciones de licencia.
- Evaluacion comparativa de arquitecturas MoE: util como referencia para medir el rendimiento de un MoE de 35B totales y 3B activos frente a modelos densos de tamano similar.
- Entornos con restricciones de computo por token: la activacion parcial de parametros reduce el coste por inferencia frente a un denso de 35B, adecuado para servicios con alto volumen y presupuesto ajustado.
- Base para fine-tuning o adaptaciones: la licencia permisiva y el formato abierto permiten derivados, aunque el formato GGUF no es el ideal para reentrenamiento (requeriria los pesos originales).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion GGUF elegida. Para un modelo de 35,5B parametros, las cuantizaciones de 4 bits suelen requerir en torno a 20-22 GB; las de 8 bits, alrededor de 37-40 GB; en FP16, unos 71 GB. Estas cifras son estimaciones por tamano y no estan confirmadas en la model card.
- GPU recomendadas: A100 40/80 GB o H100 para cuantizaciones altas y FP16; RTX 4090 (24 GB) puede alojar cuantizaciones de 4 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones de 4 bits; en GPUs de 16 GB requeriria cuantizaciones mas agresivas o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.6 35B-A3B LMK | 35,5B | ~3B (inferido) | no disponible | Apache 2.0 | GGUF |
| Qwen4 35B-A3B LMK | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos MoE de ~30-40B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa documentada en la informacion proporcionada es Qwen4 35B-A3B LMK, que segun la model card sustituye a este modelo en el catalogo de LM-Kit. No se dispone de datos de rendimiento ni de especificaciones detalladas de esa alternativa para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo marcado como legacy: el autor recomienda Qwen4 35B-A3B como sustituto; el soporte y las actualizaciones de esta version pueden cesar.
- Informacion publica muy escasa: sin benchmarks, sin idiomas declarados y sin detalles de entrenamiento, la evaluacion previa a produccion debe hacerse por cuenta propia.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no esta especificada, lo que impide planificar cargas de contexto largo con garantias.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que los pesos subyacentes de Qwen3.6 originales mantienen la misma licencia.
- Formato GGUF: no apto para reentrenamiento directo; para fine-tuning seria necesario obtener los pesos en safetensors del modelo original.
- Baja traccion en la comunidad (6 descargas, 0 likes): menor probabilidad de soporte comunitario ante problemas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lm-kit/qwen3.6-35b-a3b-lmk
- Modelo sustituto Qwen4 35B-A3B LMK: https://huggingface.co/lm-kit/qwen4-35b-a3b-lmk
