# g-oQ/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp es una cuantizacion mixta del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario g-oQ. Se trata de un checkpoint en formato MLX (destinado a Apple Silicon) generado con la herramienta oQ de oMLX v0.8.9, que combina distintos esquemas de cuantizacion (afina de 3 y 8 bits, MXFP4 y capas en BF16) para reducir el peso total del modelo hasta unos 50,5 GiB manteniendo una media efectiva de 4,330 bits por peso.

El checkpoint conserva la estructura completa del modelo base: un modelo de lenguaje de 95,192B de pesos logicos, un modulo de vision de 1,670B y una cabeza MTP (multi-token prediction) de 3,300B, sumando 100,162B de pesos logicos en total. El nombre indica una arquitectura de tipo mezcla de expertos con aproximadamente 7B de parametros activos (A7B), aunque la model card no detalla la configuracion de expertos ni la longitud de contexto.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de ~100B de parametros en equipos con memoria unificada de Apple Silicon mediante MLX, gracias a la cuantizacion agresiva. Al ser un preview y una cuantizacion de terceros, su uso en produccion requiere validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A7B del modelo base; detalles de capas y atencion no disponibles |
| Parametros totales | 100,162B de pesos logicos (95,192B de lenguaje + 1,670B de vision + 3,300B de cabeza MTP) |
| Parametros activos | ~7B (inferido de la nomenclatura A7B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: afina 3 bits (grupo 64), MXFP4 (grupo 32), afina 8 bits (grupo 64), BF16; media efectiva 4,330 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los datos disponibles indican que el modelo base pertenece a la familia mistral_large5 y que el checkpoint incluye tres componentes diferenciados: el modelo de lenguaje (95,192B de pesos logicos), un modulo de vision (1,670B) y una cabeza MTP (3,300B) para prediccion multi-token. La nomenclatura "A7B" sugiere una arquitectura de mezcla de expertos con unos 7B de parametros activos, aunque no se especifica el numero de expertos, la estrategia de enrutamiento ni la longitud de contexto.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Respecto a la cuantizacion, se trata de una cuantizacion mixta de precision generada con oQ (oMLX v0.8.9): el 45,024% de los pesos logicos se almacena en afina de 3 bits (grupo 64), el 48,240% en MXFP4 (grupo 32), el 4,989% en afina de 8 bits (grupo 64) y el 1,747% se mantiene en BF16. Esta distribucion busca preservar las capas mas sensibles en mayor precision mientras reduce el resto. La cabeza MTP incluida sugiere soporte para decodificacion especulativa o prediccion multi-token, aunque no se documenta su uso.

## Capacidades

- Generacion de texto y razonamiento: capacidades esperadas de un modelo de lenguaje de ~95B de pesos logicos, no verificadas en la informacion disponible.
- Vision: el checkpoint incluye un modulo de vision de 1,670B de pesos, lo que indica soporte multimodal (imagen + texto), aunque no se detallan tareas concretas.
- Prediccion multi-token (MTP): incluye una cabeza MTP de 3,300B, orientada a acelerar la generacion mediante decodificacion especulativa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y los ~50,5 GiB de almacenamiento permiten ejecutar el modelo en Macs con memoria unificada de 64 GB o superior, ideal para desarrolladores que quieren probar un modelo de ~100B sin GPU dedicada.
- Prototipado de aplicaciones multimodales: el modulo de vision incluido permite construir prototipos de analisis de imagenes con descripciones en lenguaje natural en entornos locales.
- Aceleracion de generacion con MTP: la cabeza de prediccion multi-token puede aprovecharse para reducir la latencia en tareas de generacion larga, como resumenes o redaccion asistida.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como caso de estudio para comparar precision mixta (afina 3 bits, MXFP4, afina 8 bits, BF16) frente al modelo base en tareas de razonamiento y codigo.
- Experimentacion en investigacion: util para investigadores que necesitan un modelo grande en un portatil para pruebas de prompting, evaluacion de sesgos o estudios de eficiencia.
- Generacion de codigo asistida en local: si el modelo base mantiene capacidades de codigo, puede integrarse en editores o scripts de desarrollo en equipos Apple sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 54,2 GB en disco (50,485 GiB de tensores); para inferencia se recomienda al menos 64 GB de memoria unificada en Apple Silicon para dejar margen a la cache KV y al runtime de MLX.
- GPU recomendadas: equipos Apple Silicon con 64 GB o mas de memoria unificada (por ejemplo, Mac Studio M2 Ultra o M3 Ultra). No es un formato pensado para GPUs NVIDIA/AMD.
- Compatibilidad con GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos; solo es viable en configuraciones de memoria unificada de gama alta de Apple.
- Opciones de despliegue: MLX (libreria nativa del checkpoint) y, potencialmente, conversiones a otros formatos no documentadas. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp | 100,162B logicos (~7B activos) | No disponible | MLX safetensors | No disponible | Hugging Face (g-oQ) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 100,162B logicos (~7B activos) | No disponible | No disponible | No disponible | Hugging Face (mistralai) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa posible es con el modelo base sin cuantizar, del que este checkpoint deriva. No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo "Preview": el propio nombre del modelo base indica que puede no estar finalizado y su comportamiento puede cambiar.
- Cuantizacion de terceros: el checkpoint no lo publica el autor original del modelo, por lo que puede introducir degradaciones de calidad no documentadas respecto al modelo base.
- Cuantizacion agresiva: casi la mitad de los pesos estan en 3 bits (afina, grupo 64), lo que puede afectar a tareas sensibles a la precision como matematicas o codigo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview antes de usarlo en produccion.
- Idiomas no documentados: no se especifica que idiomas soporta el modelo.
- Riesgo de alucinacion: no cuantificado; como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente tras la cuantizacion.
- Sin benchmarks: no hay datos publicados que permitan verificar el rendimiento tras la cuantizacion.
- Dependencia de MLX: el formato solo es directamente utilizable en el ecosistema MLX (Apple Silicon); usarlo en otros entornos requiere conversion.
- Fecha de actualizacion: la model card indica una re-cuantizacion el 2026-12-23 con oMLX v0.8.9; versiones anteriores del checkpoint pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/g-oQ/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
