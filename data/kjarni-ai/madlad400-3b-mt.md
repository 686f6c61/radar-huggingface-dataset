# kjarni-ai/madlad400-3b-mt

## Resumen

`kjarni-ai/madlad400-3b-mt` es un reempaquetado del modelo de traduccion automatica MADLAD-400 3B desarrollado originalmente por Google, publicado por kjarni-ai para su uso dentro del runtime nativo Kjarni. El modelo resuelve traduccion entre aproximadamente 400 idiomas con un unico modelo de 2.940.374.016 parametros, evitando la necesidad de mantener un modelo dedicado por par de idiomas como ocurre con las familias Opus-MT. Kjarni lo selecciona por defecto para aquellos pares linguisticos que no tienen un modelo Opus-MT dedicado.

La relevancia de este repositorio no esta en el modelo en si, sino en el empaquetado: los pesos se almacenan en bfloat16 (5,9 GB en lugar de los 11,8 GB en float32 del original), con el tokenizer, el config y la generation config originales de Google. Segun la model card, en un conjunto de frases de prueba en varios sistemas de escritura, transformers produce las mismas traducciones con estos pesos que con los originales en float32.

El modelo se distribuye bajo licencia Apache 2.0, la misma del modelo base, y puede ejecutarse en CPU o en GPU con unos 8 GB de memoria libre. No es un modelo afinado ni una nueva arquitectura: todo el merito del entrenamiento y la evaluacion corresponde a Kudugunta et al. (Google).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder), segun los tags del repositorio y el modelo base |
| Parametros totales | 2.940.374.016 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en bfloat16) |
| Idiomas soportados | Multilingue, aproximadamente 400 idiomas segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5, un transformer encoder-decoder con mecanismo de atencion estandar, heredada de `google/madlad400-3b-mt`. La model card de este repositorio no aporta detalles adicionales sobre el entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. Toda esa informacion corresponde a la publicacion original de MADLAD-400 (Kudugunta et al., 2023), cuyo paper se cita en el repositorio.

La unica innovacion tecnica documentada en este repositorio es el reempaquetado: conversion de los pesos de float32 a bfloat16 con redondeo al mas cercano, lo que reduce el tamano de 11,8 GB a 5,9 GB sin cambios apreciables en las traducciones segun las pruebas del autor del reempaquetado. El mecanismo de control de idioma destino utiliza los tokens especiales `<2xx>` de MADLAD, que Kjarni inserta automaticamente antes del texto a traducir a partir de codigos de idioma (`is`, `de`, `zh`, `sr_Latn`) o nombres (`Icelandic`).

## Capacidades

- Traduccion automatica entre aproximadamente 400 idiomas con un unico modelo.
- Control de idioma destino mediante tokens `<2xx>` gestionados por el runtime Kjarni.
- Se invoca desde linea de comandos (`kjarni translate`) y desde librerias en Python, Rust, C#, C++ y Go.
- Funciona sin runtime de Python, sin servidor y sin servicio en la nube cuando se usa el binario nativo de Kjarni.
- Ejecucion en CPU o en GPU con aproximadamente 8 GB de memoria libre.
- No se documentan capacidades de generacion general de texto, codigo, tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica a idiomas de baja representacion: para pares sin modelo Opus-MT dedicado, Kjarni selecciona este modelo automaticamente, y su cobertura de unos 400 idiomas cubre lenguas como el islandes (`is`) que no suelen tener modelos dedicados.
- Localizacion de interfaces y cadenas de aplicaciones: al ejecutarse como libreria nativa en C++, C#, Rust, Go o Python, puede integrarse directamente en el codigo de la aplicacion sin desplegar un servicio HTTP adicional.
- Traduccion en entornos sin conexion o con requisitos de privacidad: al no necesitar servidor ni nube, encaja en despliegues on-premise o en dispositivos donde los datos no pueden salir del entorno, siempre que haya unos 8 GB de memoria en GPU o CPU suficiente.
- Traduccion por lotes en pipelines de datos: la ejecucion desde linea de comandos (`kjarni translate -q -m madlad400-3b --src en --dst is -i "..."`) permite procesar ficheros de texto de forma automatizada en scripts de CI o de procesamiento de corpus.
- Traduccion de contenido multilingue en foros y comunidades: un unico modelo cubre todos los pares de idiomas, lo que simplifica el mantenimiento frente a mantener docenas de modelos Opus-MT especificos por par.
- Prototipado rapido de funcionalidades de traduccion: el modelo se descarga en el primer uso y se invoca con unas pocas lineas en cualquiera de los lenguajes soportados por Kjarni, lo que reduce el tiempo de integracion en pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explicitamente a la model card original de `google/madlad400-3b-mt` para consultar los benchmarks y las limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB de memoria libre en GPU segun la model card; el modelo pesa 5,9 GB en bfloat16.
- GPU recomendadas: no disponible en la informacion proporcionada. Cualquier GPU con al menos 8 GB de memoria libre deberia ser suficiente segun el requisito declarado.
- Ejecucion en CPU: soportada explicitamente por la model card, aunque no se indica el rendimiento.
- Opciones de despliegue: runtime nativo Kjarni (version 0.9.6 o posterior) mediante CLI, Python (`pip install kjarni`), Rust (`cargo add kjarni`), C# (`dotnet add package Kjarni`), C++23 (libreria `lkjarni_ffi` de los releases de GitHub) y Go (`github.com/kjarni-ai/kjarni-go`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kjarni-ai/madlad400-3b-mt | 2.940.374.016 | ~400 | safetensors (bfloat16, 5,9 GB) | Apache 2.0 | Reempaquetado para Kjarni; pesos en bfloat16 |
| google/madlad400-3b-mt | 2.940.374.016 | ~400 | safetensors (float32, 11,8 GB) | Apache 2.0 | Modelo original de Google; mismo rendimiento segun las pruebas del reempaquetado |
| Modelos Opus-MT | No disponible | Por par de idiomas | No disponible | No disponible | Mencionados en la model card como alternativa para pares con modelo dedicado; Kjarni usa MADLAD cuando no existe modelo Opus-MT |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en este repositorio; la model card remite a la del modelo original de Google.
- Riesgo de alucinacion: no se documenta de forma especifica; al ser un modelo de traduccion, los errores se manifiestan como traducciones incorrectas u omisiones, pero no hay evaluacion publicada en esta informacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible en la informacion proporcionada. La calidad por idioma no se detalla; la model card solo indica cobertura de aproximadamente 400 idiomas.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales conocidas para uso comercial segun la informacion disponible.
- Caveats para produccion: el modelo requiere Kjarni 0.9.6 o posterior; este repositorio no es un modelo nuevo sino un reempaquetado, y Kjarni no esta afiliado ni respaldado por Google. El requisito de unos 8 GB de memoria en GPU limita su despliegue en tarjetas de gama baja.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/madlad400-3b-mt
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Web de Kjarni: https://kjarni.ai
- Instalacion de Kjarni: https://kjarni.ai/install.sh
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go: https://github.com/kjarni-ai/kjarni-go
- Paper MADLAD-400: https://arxiv.org/abs/2309.04662
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
