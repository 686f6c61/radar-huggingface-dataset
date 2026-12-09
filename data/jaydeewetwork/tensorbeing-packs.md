# JaydeeWetwork/tensorbeing-packs

## Resumen

Tensor Being pack mirror es un repositorio de Hugging Face que actua como espejo de un pack de modelo alojado por el proyecto Tensor Being. No se trata de un modelo entrenado de forma original, sino de una conversion de Qwen2.5-1.5B-Instruct al formato propietario NTSE .nq2 U4, empaquetado en 25 fragmentos (shards) mas un manifiesto y una tabla de tokenizador. El autor del repositorio es JaydeeWetwork y el proyecto canonico reside en GitHub (wetwaferworks/TensorBeing-Web).

El proposito del repositorio es puramente tecnico: GitHub Releases no envia la cabecera `Access-Control-Allow-Origin` en los bytes de sus assets, lo que impide que una pagina web lea los fragmentos del pack. Hugging Face si envia cabeceras CORS en las descargas, de modo que el sitio tensorpets.com carga el pack desde este espejo. Cada archivo se verifica mediante SHA-256 en el cargador antes de su uso.

La relevancia de esta ficha es limitada desde el punto de vista de evaluacion de modelos: el modelo subyacente es Qwen2.5-1.5B-Instruct, cuyas capacidades y licencia se rigen por su propia model card. Este repositorio solo aporta el empaquetado en formato .nq2 U4 y el manifiesto de integridad, con un tamano total ensamblado de 796.049.688 bytes (aproximadamente 0,8 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct subyacente); empaquetado en formato NTSE .nq2 U4 |
| Parametros totales | 1.500 millones (modelo subyacente Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (corresponde a la del modelo Qwen2.5-1.5B-Instruct original) |
| Tipos de cuantizacion | U4 (formato .nq2 del proyecto Tensor Being); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | no disponible en este repositorio; se remite a la model card de Qwen/Qwen2.5-1.5B-Instruct |
| Formato de pesos | .nq2s (25 shards) mas manifiesto JSON y tokenizador .qwt1; no safetensors ni GGUF |
| Tamano del repositorio | 0,8 GB |
| Bytes ensamblados | 796.049.688 |
| Identificador de generacion del pack | 5ffe91cf6e137a3d |
| Hash del tokenizador (SHA-256) | 1af4fd6101d914bc1344eef98d1bcd0436418f9eae5bec919d36d6db0186bdbc |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de forma original. El contenido es una conversion de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros, al formato NTSE .nq2 U4 definido por el proyecto Tensor Being (wetwaferworks/TensorBeing-Web). El pack se compone de un manifiesto (`5ffe91cf6e137a3d.manifest.json`) y 25 fragmentos (`5ffe91cf6e137a3d-s0000.nq2s` a `5ffe91cf6e137a3d-s0024.nq2s`), acompanados de una tabla de tokenizador QWT1 (`tokenizer-qwen2.5.qwt1`) especifica para el tokenizador de Qwen2.5.

No se dispone de informacion sobre el proceso de entrenamiento, la composicion del dataset, el numero de tokens utilizados ni las tecnicas de alineacion (RLHF, DPO) aplicadas al modelo subyacente en esta informacion. Toda esa informacion corresponde a la model card original de Qwen2.5-1.5B-Instruct, que no se incluye en el repositorio espejo. La unica innovacion tecnica documentada es el propio formato de empaquetado y el mecanismo de verificacion de integridad por SHA-256 en el cargador, disenado para permitir la carga del pack desde un navegador web.

## Capacidades

- Generacion de texto: hereda las capacidades del modelo Qwen2.5-1.5B-Instruct subyacente.
- Razonamiento y comprension de lenguaje natural: limitado por el tamano de 1.500 millones de parametros del modelo original.
- Generacion de codigo: no documentado en este repositorio; depende del modelo subyacente.
- Matematicas: no documentado en este repositorio; depende del modelo subyacente.
- Vision: no disponible (el modelo subyacente es solo texto).
- Tool calling / function calling: no documentado en este repositorio.
- Soporte de agentes y razonamiento multi-paso: no documentado en este repositorio.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.
- Carga en navegador: el pack esta disenado para ser cargado por el motor del proyecto Tensor Being desde una pagina web, con verificacion SHA-256 de cada archivo antes de su uso.

## Casos de uso

- Demostraciones web de inferencia en navegador: el pack permite que tensorpets.com cargue el modelo desde un espejo con cabeceras CORS, de modo que el motor Tensor Being puede ejecutar inferencia de Qwen2.5-1.5B-Instruct directamente en el navegador del usuario sin necesidad de backend.
- Distribucion de modelos en entornos con restricciones CORS: cualquier proyecto que necesite servir pesos a una pagina web puede replicar el patron de espejo en Hugging Face para evitar los problemas de cabeceras de GitHub Releases.
- Verificacion de integridad de artefactos: el manifiesto y los hashes SHA-256 permiten auditar que los fragmentos descargados no han sido alterados, un caso de uso relevante en pipelines de distribucion de modelos.
- Prototipado de asistentes conversacionales ligeros: al estar basado en Qwen2.5-1.5B-Instruct, puede emplearse para experimentar con chatbots de baja latencia en entornos con recursos limitados.
- Educacion y experimentacion con formatos de cuantizacion: el formato .nq2 U4 sirve como ejemplo practico de empaquetado y cuantizacion de modelos para investigadores interesados en formatos alternativos a GGUF o safetensors.
- Integracion en el ecosistema Tensor Being: desarrolladores que trabajen con el motor wetwaferworks/TensorBeing-Web pueden usar este repositorio como fuente canonica de carga del pack en produccion web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el formato .nq2 U4; el pack ensamblado ocupa 796.049.688 bytes (aproximadamente 0,8 GB), lo que sugiere un requisito de memoria en ese orden para la carga completa.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el formato esta disenado para ejecucion en navegador, lo que sugiere que puede funcionar en hardware de consumo, pero no se documentan requisitos concretos.
- Opciones de despliegue: motor Tensor Being (wetwaferworks/TensorBeing-Web); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tensor Being pack mirror (Qwen2.5-1.5B-Instruct en .nq2 U4) | 1.500 M | no disponible | .nq2s | no disponible (remite a Qwen2.5-1.5B-Instruct) | Hugging Face (este repo) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | no disponible en esta informacion | safetensors | segun model card original de Qwen | Hugging Face |
| Otros modelos de ~1.5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original del que deriva el pack, ya que no se dispone de datos de rendimiento ni de contexto para establecer comparaciones con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no es un modelo original: es un espejo de un pack convertido de Qwen2.5-1.5B-Instruct; las capacidades reales dependen del modelo subyacente.
- La licencia no esta indicada en este repositorio; el uso comercial queda sujeto a los terminos de Qwen/Qwen2.5-1.5B-Instruct, que deben consultarse en su model card.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion proporcionada.
- El formato .nq2 U4 es propietario del proyecto Tensor Being y no es compatible con herramientas estandar como vLLM, llama.cpp u Ollama.
- El pack esta pensado para carga en navegador mediante el motor Tensor Being; no se garantiza su uso fuera de ese ecosistema.
- La fecha de creacion del repositorio (2026-12-09) y la ausencia de descargas o likes indican que se trata de un artefacto reciente y sin validacion comunitaria.
- El contenido del repositorio se limita a un unico pack (generacion 5ffe91cf6e137a3d); no hay versiones alternativas ni cuantizaciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JaydeeWetwork/tensorbeing-packs
- Proyecto Tensor Being (GitHub): wetwaferworks/TensorBeing-Web
- Sitio del proyecto: tensorpets.com
- Modelo subyacente: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
