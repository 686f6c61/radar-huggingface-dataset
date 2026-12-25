# Jpluethe/LLaDA-8B-Instruct-Snapdragon-X2-HTP

## Resumen
LLaDA-8B-Instruct-Snapdragon-X2-HTP es un paquete de pesos reempaquetados para ejecutar el modelo de difusion de lenguaje LLaDA-8B-Instruct sobre la NPU Hexagon v81 de los SoC Snapdragon X2. Lo publica el desarrollador Jpluethe y no implica reentrenamiento: se trata de una conversion de pesos derivada del GGUF Q4_K_M de diffuse-cpp, a su vez basado en GSAI-ML/LLaDA-8B-Instruct. El paquete contiene 225 matrices preparadas para la NPU en un formato propio que los cargadores GGUF estandar no pueden abrir.

La relevancia es practica: permite ejecutar un modelo de 8.000 millones de parametros con decodificacion por difusion en un portatil ARM64 Windows-on-ARM/Linux con memoria compartida, sin GPU dedicada, mediante un runner hibrido especifico. El repositorio ocupa 9,8 GB e incluye dos variantes de proyeccion: una recomendada de 4.890.845.184 bytes con pesos alineados a 4 KiB y una variante "Mixed" de 4.920.205.312 bytes que recuantiza a Q8_0 las matrices de query y key de las capas 0 y 31.

El uso requiere descargar ademas el GGUF Q4_K_M original para embeddings, normalizacion y metadatos, y compilar el runtime concreto (commit fijado) en un Snapdragon X2 Elite Extreme con 48 GB de memoria compartida, el unico entorno probado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para lenguaje (LLaDA), pesos reempaquetados para NPU Hexagon v81 |
| Parametros totales | 8.000 millones (modelo base LLaDA-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF base) y Q8_0 en matrices query/key de capas 0 y 31 en la variante Mixed |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (pesos derivados; modelo original MIT) |
| Formato de pesos | Formato propietario .v81 para Hexagon HTP (225 matrices) mas GGUF Q4_K_M auxiliar |

## Arquitectura y entrenamiento
El modelo subyacente es LLaDA-8B-Instruct, un transformer de difusion enmascarada para generacion de texto: en lugar de decodificar token a token de forma autorregresiva, reconstruye secuencias enmascaradas en pasos iterativos. Este repositorio no entrena ni ajusta el modelo; solo transforma los pesos del GGUF Q4_K_M en 225 matrices empaquetadas en mosaicos (tiling) con alineacion de 4 KiB para el layout v81 de la NPU Hexagon. La variante Mixed realiza ademas una recuantizacion a Q8_0 de las matrices query y key de las capas 0 y 31 antes del empaquetado.

No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion disponible; corresponde al modelo original de GSAI-ML. El autor advierte explicitamente de que la recuantizacion no puede recuperar informacion perdida en la cuantizacion original Q4_K_M.

## Capacidades
- Generacion de texto mediante decodificacion por difusion con bloques iterativos (block decoding), experimental segun el autor.
- Instrucciones conversacionales heredadas de LLaDA-8B-Instruct.
- Ejecucion en NPU Hexagon v81 mediante runner hibrido ARM64 (CPU mas HTP).
- Integracion en flujos locales con CLI (`./chat --layout htp` o `--layout mixed`).
- Verificacion de integridad con SHA256SUMS incluido en el repositorio.
- Soporte de tool calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en portatiles Snapdragon X2: ejecutar un modelo de 8.000 millones de parametros en CPU y NPU sin GPU dedicada, usando memoria compartida de hasta 48 GB.
- Prototipado de generacion por difusion: estudiar el comportamiento de la decodificacion en bloques de LLaDA en hardware ARM64 de consumo.
- Documentacion y asistencia local con requisitos de privacidad: el paquete no depende de servicios en la nube y el modelo base es instructivo.
- Evaluacion comparativa de cuantizaciones: contrastar el pack recomendado con la variante Mixed para medir el efecto de recuantizar query/key en las capas 0 y 31.
- Integracion en pipelines CI para ARM64: descargar el pack, verificar el SHA256 y ejecutar el runner fijado a un commit concreto.
- Experimentacion con block decoding: aplicar los chequeos rapidos de calidad descritos por el autor antes de usar decodificacion experimental.
- Desarrollo de herramientas para el formato v81: reutilizar el convertidor y el layout del runner para empaquetar otros modelos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Entorno probado: Snapdragon X2 Elite Extreme con 48 GB de memoria compartida, en Linux ARM64 con el runner hibrido del autor.
- VRAM: no aplica; el modelo reside en memoria compartida y en memoria de la NPU Hexagon v81.
- Tamano en disco: 9,8 GB de repositorio; el pack recomendado ocupa 4.890.845.184 bytes y el Mixed 4.920.205.312 bytes, ademas del GGUF Q4_K_M con embeddings, normalizacion y metadatos.
- GPU: no requiere A100, H100 ni RTX; no es una carga CUDA.
- Consumer GPU: no es un caso de uso; la ejecucion se plantea en NPU Hexagon v81.
- Despliegue: runner especifico `snapdragon-x2-llada-diffusion` con commit fijado (b82fd02 para el formato) y convertidor compatible; vLLM, llama.cpp, Ollama y TGI no cargan estos ficheros directamente.
- Latencia y throughput: no disponibles; el autor remite a FAST.md para limites de calidad y chequeos rapidos.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Plataforma | Licencia | Estado |
|---|---|---|---|---|---|
| LLaDA-8B-Instruct-Snapdragon-X2-HTP (este) | 8.000 M | .v81 mas GGUF auxiliar | NPU Hexagon v81, ARM64 Linux | Apache 2.0 | Publicado, 0 descargas |
| diffuse-cpp/LLaDA-8B-Instruct-GGUF | 8.000 M | GGUF Q4_K_M | CPU/GPU con cargadores GGUF | Apache 2.0 (repo base) | Publicado |
| GSAI-ML/LLaDA-8B-Instruct | 8.000 M | safetensors | GPU estandar | MIT | Publicado |
| Otros 8B instructivos (p. ej. Llama 3-8B) | 8.000 M | GGUF, safetensors | CPU/GPU | variable | Fuera de este analisis |

La alternativa practica para negocio es el GGUF original o el checkpoint de GSAI-ML, con mayor portabilidad; este repositorio solo aporta valor si el objetivo es ejecutar en NPU HTP.

## Limitaciones y advertencias
- Formato propietario: los cargadores GGUF estandar no pueden abrir los ficheros; dependen del layout v81 del runtime fijado.
- Requiere el GGUF Q4_K_M original como dependencia auxiliar, no es autosuficiente.
- Recuantizacion irreversible: la variante Mixed no recupera calidad perdida frente al Q4_K_M original.
- Calidad degradada por cuantizacion Q4_K_M heredada del GGUF base.
- Pruebas limitadas a un unico equipo (Snapdragon X2 Elite Extreme con 48 GB); no hay garantia de funcionamiento en otros SoC o versiones de firmware.
- Block decoding marcado como experimental por el autor; recomienda revisar FAST.md antes de usarlo.
- Sin datos de benchmarks, idiomas, sesgos o alucinacion propios en la informacion proporcionada.
- Licencia apache-2.0 en este repo frente a MIT del modelo original; revisar obligaciones combinadas en uso comercial.
- Repositorio reciente y sin descargas ni likes: ausencia de validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/Jpluethe/LLaDA-8B-Instruct-Snapdragon-X2-HTP
- Modelo base GGUF: https://huggingface.co/diffuse-cpp/LLaDA-8B-Instruct-GGUF
- Checkpoint original: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Runner ARM64 Linux: https://github.com/JLuethe/snapdragon-x2-llada-diffusion
- Instrucciones de compilacion y conversion: https://github.com/JLuethe/snapdragon-x2-llada-diffusion/blob/main/RESIDENT.md#build-and-convert
- Convertidor (commit b82fd02): https://github.com/JLuethe/snapdragon-x2-llada-diffusion/tree/b82fd02/x2
- Chequeos rapidos y limites de calidad: https://github.com/JLuethe/snapdragon-x2-llada-diffusion/blob/main/FAST.md
