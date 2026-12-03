# magnitudedev/Ergo-GGUF

## Resumen

Ergo es un modelo de lenguaje de gran escala desarrollado por Amazon (bajo el identificador Amazon-FMR) y distribuido en formato GGUF por el equipo de Magnitude. Se trata de un modelo con arquitectura Mixture of Experts (MoE) de aproximadamente 1,1 billones de parametros totales, orientado a generacion de texto y conversacion, con capacidades de razonamiento multi-paso mediante un mecanismo de borrador especulativo denominado DSpark.

Esta ficha concreta corresponde a la cuantizacion GGUF publicada por magnitudedev, que preserva los expertos enrutados en MXFP4 tal como los libero Amazon y almacena las proyecciones 2D no enrutadas y los embeddings en MXFP8 con tensores de escala separados. Esta decision de formato implica que los ficheros no son compatibles con llama.cpp, sino que requieren el runtime de Magnitude, que aplica las escalas durante la lectura.

El modelo es relevante por su tamano (categoria de billon de parametros), su naturaleza MoE y la existencia de un drafter especulativo separado que puede acelerar la decodificacion. La licencia es propietaria (Amazon Ergo Open Weight License), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; incluye drafter especulativo DSpark |
| Parametros totales | 1.106.268.159.744 (aprox. 1,1 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 / F8_E4M3 (proyecciones 2D y embeddings), BF16 y F32 (resto), BF16 (drafter DSpark) |
| Idiomas soportados | en (ingles) |
| Licencia | Amazon Ergo Open Weight License (other) |
| Formato de pesos | GGUF (13 shards para el modelo de texto + 1 fichero BF16 para el drafter) |

## Arquitectura y entrenamiento

La informacion disponible describe Ergo como un modelo MoE en el que los expertos enrutados se distribuyen en precision MXFP4 y el resto de componentes (proyecciones 2D no enrutadas, embeddings) se almacenan en MXFP8 con escalas UE8M0 por bloques de 32 elementos. El repositorio incluye ademas un componente DSpark, descrito como drafter especulativo en BF16, lo que sugiere un esquema de decodificacion especulativa para reducir la latencia de generacion. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El modelo base es Amazon-FMR/Ergo (commit 5700ec7) y el drafter deriva de Amazon-FMR/Ergo-dspark (commit dd6ea89). La cuantizacion GGUF de Magnitude no modifica los pesos de los expertos enrutados respecto al checkpoint original; solo reinterpreta las proyecciones y embeddings en un formato de coma flotante de 8 bits con escalas separadas, lo que reduce el tamano total del repositorio a unos 606 GB (599,8 GB para el modelo de texto en 13 shards y 6,48 GB para el drafter).

## Capacidades

- Generacion de texto conversacional en ingles, con etiqueta `conversational` en el repositorio.
- Razonamiento multi-paso, apoyado por el drafter especulativo DSpark para acelerar la decodificacion.
- Arquitectura MoE de gran escala, lo que en teoria permite un rendimiento alto con un coste de computo por token inferior al de un modelo denso del mismo tamano.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Asistencia conversacional de dominio general en ingles: el modelo puede mantener dialogos multi-turno; su naturaleza MoE y el drafter especulativo permiten servir conversaciones con latencia reducida en comparacion con un denso equivalente.
- Generacion de texto a gran escala en pipelines de contenido: adecuado para tareas de redaccion, resumen y reescritura donde se prioriza la calidad del texto en ingles y se dispone de infraestructura de GPU de alta gama.
- Razonamiento analitico y respuesta a preguntas complejas: el esquema de decodificacion especulativa con DSpark resulta util en cargas donde la latencia de generacion es critica.
- Prototipado de agentes conversacionales: la etiqueta `endpoints_compatible` facilita integrarlo en plataformas de inferencia con API compatible con endpoints estandar.
- Investigacion sobre cuantizacion MoE: el formato GGUF con MXFP4 en expertos y MXFP8 con escalas separadas sirve como caso de estudio para estudiar el impacto de la cuantizacion mixta en modelos de billon de parametros.
- Evaluacion comparativa de modelos de gran escala: util como referencia en experimentos que comparen modelos MoE de tamano similar bajo licencias propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de texto ocupa 599,8 GB en disco en su formato GGUF; se requiere un pool de memoria agregada de al menos ese orden para cargarlo completo, mas el drafter DSpark (6,48 GB).
- GPU recomendadas: no se especifican en la informacion; por el volumen de pesos, se necesitan multiples aceleradores de alta gama (clase H100/A100) o nodos multi-GPU.
- Compatibilidad con GPU de consumo: no cabe en una GPU consumer individual; se requeriria un cluster o un esquema de offloading muy agresivo.
- Opciones de despliegue: el formato no es compatible con llama.cpp; requiere el runtime de Magnitude, que interpreta los tensores de escala MXFP8 separados. No se confirma compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (MoE de billon de parametros) con datos de rendimiento, contexto o licencia que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia propietaria: la Amazon Ergo Open Weight License condiciona el uso comercial; es necesario revisar sus terminos antes de desplegar en produccion.
- Compatibilidad de runtime: los ficheros GGUF no cargan en llama.cpp por el uso de tensores de escala separados; quedan ligados al runtime de Magnitude.
- Requisitos de infraestructura: el tamano de 599,8 GB implica costes de almacenamiento y de GPU muy elevados.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada, pero es esperable en modelos generativos de este tipo; se recomienda validacion en produccion.
- Sesgos conocidos: no disponibles.
- Parametros activos y longitud de contexto no declarados: dificulta estimar el coste real por token y el diseno de aplicaciones con contexto largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/magnitudedev/Ergo-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Commit del modelo base: https://huggingface.co/Amazon-FMR/Ergo/tree/5700ec7df58ec686f71aff5705e640c03aa530f9
- Drafter DSpark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Commit del drafter: https://huggingface.co/Amazon-FMR/Ergo-dspark/tree/dd6ea892381880c614a3b6167efb37ebd6dc781f
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Sitio del runtime: https://magnitude.dev
