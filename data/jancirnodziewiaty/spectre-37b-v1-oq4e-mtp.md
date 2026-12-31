# jancirnodziewiaty/Spectre-37B-v1-oQ4e-mtp

## Resumen

Spectre-37B-v1-oQ4e-mtp es una version cuantizada en precision mixta del modelo TheDrummer/Spectre-37B-v1, publicada por el usuario jancirnodziewiaty. La cuantizacion se ha realizado con oQ (oMLX v0.8.5.dev1), una herramienta de cuantizacion de precision mixta orientada a ejecucion en Apple Silicon mediante MLX. El checkpoint combina pesos en 4, 5 y 6 bits, con un promedio efectivo de 5,110 bits por peso, e incluye un cabezal MTP (multi-token prediction) extraido de TheDrummer/Artemis-31B-v1.2-MTP.

El modelo base es un Gemma 4 de 37.600 millones de parametros logicos con componente de vision (0.570B parametros) y un cabezal MTP de 0.470B, lo que lo convierte en un modelo multimodal con decodificacion especulativa incorporada. El checkpoint ocupa 24.016 GB en disco (22.367 GiB de almacenamiento de tensores), lo que reduce el pie de memoria respecto al modelo en BF16 y permite ejecutarlo en equipos con memoria unificada de 32 GB o superior.

Su relevancia radica en ser una de las pocas cuantizaciones MTP disponibles para este modelo, lo que habilita decodificacion especulativa con borrador integrado en MLX. La ficha se basa exclusivamente en los metadatos y la model card disponibles; no hay informacion publicada sobre benchmarks, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4) con cabezal MTP; arquitectura exacta no disponible |
| Parametros totales | 37.600B (36.561B lenguaje, 0.570B vision, 0.470B cabezal MTP) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: affine 4-bit grupo 64 (69,63%), affine 5-bit grupo 64 (26,05%), affine 6-bit grupo 64 (1,55%), BF16 (2,77%); media efectiva 5,110 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

La model card no documenta datos de entrenamiento del modelo base: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Lo que si se detalla es la arquitectura de la cuantizacion: un esquema de precision mixta con grupos de 64 elementos donde la mayoria de las capas del modelo de lenguaje se almacenan en 4 bits (26.183B parametros logicos, 13.716 GiB), mientras que 9.793B se mantienen en 5 bits y una fraccion pequena (0.584B) en 6 bits. Los tensores criticos (1.041B, un 2,77%) se conservan en BF16 sin cuantizar.

El checkpoint incorpora dos componentes adicionales: una torre de vision de 0.570B parametros (1.061 GiB) y un cabezal MTP de 0.470B parametros (0.875 GiB) tomado de TheDrummer/Artemis-31B-v1.2-MTP. La funcion del cabezal MTP en MLX es servir de modelo borrador para decodificacion especulativa: predice varios tokens por paso y el modelo principal los verifica en paralelo, lo que puede reducir la latencia en generacion autoregresiva. El desglose completo de almacenamiento es de 21.938 GB para el modelo de lenguaje, 1.139 GB para vision y 0.939 GB para el cabezal MTP.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 37.600B parametros logicos, derivado de Spectre-37B-v1 (basado en Gemma 4).
- Capacidad multimodal: incluye una torre de vision de 0.570B parametros, aunque la model card no detalla tareas concretas (descripcion de imagenes, VQA, OCR).
- Decodificacion especulativa nativa mediante el cabezal MTP incluido (TheDrummer/Artemis-31B-v1.2-MTP), con un modelo borrador del propio checkpoint.
- Ejecucion optimizada para Apple Silicon mediante MLX.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido ("thinking"): no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint ocupa 22,367 GiB de tensores, por lo que puede cargarse en un Mac Studio o MacBook Pro con 32 GB o mas de memoria unificada usando MLX, sin depender de GPU Nvidia.
- Prototipado de aplicaciones con decodificacion especulativa: el cabezal MTP incluido permite medir y experimentar con decodificacion especulativa en MLX sin configurar un modelo borrador externo.
- Razonamiento y generacion de texto en entornos sin conexion: al ser un modelo de 37.600B parametros logicos en un unico checkpoint local, es adecuado para tareas de escritura asistida, resumenes y analisis de documentos ejecutadas en local por privacidad.
- Discusion o analisis visual de imagenes: la torre de vision de 0.570B parametros permite, si el pipeline MLX expone esa capacidad, procesar entradas visuales junto con texto en aplicaciones de catalogacion o descripcion.
- Evaluacion de tecnicas de cuantizacion: el reparto documentado de bits (4/5/6/BF16) hace de este checkpoint una referencia para estudiar la perdida de calidad frente al modelo base en BF16 en tareas de razonamiento o codigo.
- Servicio de generacion en un mini-cluster Apple Silicon: desplegable con el stack MLX o oMLX, con 22,367 GiB por instancia, para servir a un numero reducido de usuarios concurrentes con requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento de tensores: 22,367 GiB (24,016 GB en disco con ficheros auxiliares). El repo completo ocupa 24,0 GB.
- Memoria para inferencia: al menos 24 GB de memoria unificada o VRAM para cargar los pesos sin cuantizar mas; con 32 GB de memoria unificada queda margen para contexto y activaciones.
- GPU/plataforma recomendada: Apple Silicon (MLX). GPU Nvidia (A100, H100, RTX 4090) no es el objetivo declarado del checkpoint y requeriria conversion de formato.
- Compatibilidad con GPU de consumo: probable en Apple Silicon de 32 GB o superior (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max); en GPU Nvidia de consumo no hay soporte directo documentado para el formato MLX.
- Opciones de despliegue: MLX y oMLX (oMLX v0.8.5.dev1 o superior); vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spectre-37B-v1-oQ4e-mtp | 37.600B logicos (5,110 bits/peso) | no disponible | MLX safetensors | no disponible | Incluye torre de vision y cabezal MTP; 22,367 GiB |
| TheDrummer/Spectre-37B-v1 | 37B (BF16 aprox.) | no disponible | safetensors | no disponible | Modelo base sin cuantizar; mayor pie de memoria |
| TheDrummer/Artemis-31B-v1.2-MTP | 31B | no disponible | safetensors | no disponible | Origen del cabezal MTP; modelo distinto al base |

## Limitaciones y advertencias

- No hay informacion sobre la licencia del modelo base ni del checkpoint; no puede asumirse uso comercial sin verificarlo en TheDrummer/Spectre-37B-v1.
- El recuento de parametros no esta verificado, segun la propia metadata de Hugging Face.
- No se documentan idiomas soportados, benchmarks ni comportamiento bajo cuantizacion frente al modelo en BF16; la precision mixta (minimo 4 bits en el 69,63% de los pesos) puede degradar tareas sensibles como matematicas o codigo.
- La cuantizacion MLX esta orientada a Apple Silicon; su uso en gpu servers Nvidia requiere conversion y no esta respaldado por la model card.
- El modelo incluye vision, pero la model card no detalla las tareas visuales soportadas ni las dependencias del pipeline MLX para procesar imagenes.
- Aviso de seguridad habitual en modelos generativos: riesgo de alucinacion en dominios especializados y posible respuesta a prompts adversarios; no hay filtros ni evaluaciones de seguridad documentadas.
- Riesgo de sesgos: sin datos de entrenamiento ni evaluaciones publicadas no se puede caracterizar el sesgo del modelo.
- Volumen de descargas muy bajo (34) y fecha reciente (noviembre de 2026); no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jancirnodziewiaty/Spectre-37B-v1-oQ4e-mtp
- Modelo base: https://huggingface.co/TheDrummer/Spectre-37B-v1
- Cabezal MTP / modelo borrador: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
