# ahrazzle/SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw

## Resumen

SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw es una cuantizacion de 4,5 bits por peso del modelo de instrucciones multimodal google/gemma-4-E4B-it, publicada por el usuario ahrazzle bajo la etiqueta de investigacion Moissanite Labs. No es un modelo nuevo: es un checkpoint derivado que reempaqueta los pesos originales para reducir el consumo de memoria. Concretamente, las 342 capas lineales del modelo de lenguaje (3.945.267.200 pesos) se almacenan en una reticula de Gosset E8 con paridad par, mientras que embeddings, normalizaciones y las torres de vision y audio permanecen en 16 bits.

El resultado es un checkpoint de 10,76 GiB frente a los 16,04 GiB del original (1,49 veces mas pequeno en total, y 3,55 veces menor en las capas de lenguaje: 2,07 GiB frente a 7,35 GiB). Cargado con el runtime Triton incluido, ocupa 9,540 GiB asignados y 10,165 GiB de pico, lo que permite ejecutarlo en una GPU de 12 GiB. El precio es una perdida de calidad moderada (MMLU 32,50 % frente a 35,83 %) y una velocidad de generacion inferior en la medicion del autor (7,945 tok/s empaquetado frente a 20,580 tok/s desempaquetado en una H200).

La relevancia actual es de caracter tecnico: el checkpoint documenta cuatro mecanismos de cuantizacion (amortiguacion Wishart, guarda de escalado por canal con error realizado, respaldo estatico de bajo rango y empaquetado E8 directo en registros) que resuelven fallos de factorizacion de Cholesky en capas de baja anchura de Gemma 4, un problema que hace colapsar los metodos ingenuos de cuantizacion hessiana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration) con torres de vision y audio; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 6.887.229.258 (metadatos del Hub); 3.945.267.200 en las 342 proyecciones lineales cuantizadas del modelo de lenguaje |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4.5044 bpw en reticula E8 (formato SQ4_E8Y: 144 bytes por 256 pesos = 4,5000 bpw de carga util mas escalas inversas de columna en FP16); embeddings, normas, vision y audio en 16 bits |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, un modelo de instrucciones con entrada de texto e imagen (pipeline image-text-to-text) que incluye torres de vision y audio. Sobre esos pesos no se ha realizado ningun entrenamiento adicional: la publicacion es una pasada unica de cuantizacion post-entrenamiento. El checkpoint resultante tiene 342 proyecciones lineales cuantizadas repartidas en 42 capas de lenguaje, y conserva en 16 bits los embeddings, las normalizaciones y las torres de vision y audio.

La innovacion tecnica reside en el proceso de cuantizacion, que fusiona cuatro mecanismos en una sola pasada. Primero, amortiguacion Wishart ridge: el escalado de columnas usa la covarianza amortiguada H_col + 0,015·h̄·I y el error feedback usa H_a = H + 0,15·h̄·I en precision Gram FP64, eliminando actualizaciones singulares del Hessiano. Segundo, guarda de escalado por canal con error realizado en orden no conmutativo: el escalado por canal D_α se aplica estrictamente antes de la rotacion Hadamard de bloque 8, (W·D_α)·H_8, eligiendo el mejor MSE de salida E8 real entre α ∈ {0,0; 0,25; 0,375; 0,5} mas un respaldo diadico potencia de 2 (253 capas eligieron α = 0,5; 85 eligieron α = 0,375; 2 eligieron α = 0,25; 2 eligieron diadico α = 0,5). Tercero, respaldo estatico de bajo rango: cuando el rango efectivo de la matriz Gram de activaciones cae por debajo de 32, el error feedback de Cholesky con superbloques de 256 se sustituye por proyeccion E8 estatica precondicionada (228 capas GPTQ ordenadas por activacion, 114 capas estaticas con guarda de bajo rango, 0 fallos de Cholesky; 114 de las 342 proyecciones tienen rango efectivo inferior a 32, con mediana de 99,13 y minimo de 1,00). Cuarto, empaquetado E8 directo en registros: cada superbloque de 256 pesos ocupa 144 bytes (escala de superbloque FP32, 8 subescalas uint8, mascara de coset de 32 bits y 128 bytes de nibbles de 4 bits con paridad par); la verificacion offline de los 493.158.400 bloques E8 da 0 violaciones de paridad y una diferencia maxima de ida y vuelta de escala FP16 de 0,00390625.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (el autor recomienda usar la plantilla del modelo al construir los prompts).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text); la model card menciona torres de vision y audio, aunque la lista de capacidades queda truncada en la informacion disponible.
- Razonamiento y conocimiento general evaluados con MMLU (32,50 % en esta cuantizacion frente a 35,83 % del modelo de 16 bits).
- Modelado de lenguaje evaluado con perplejidad en WikiText-2 y C4.
- Inferencia en GPU mediante el runtime Triton incluido; inferencia en CPU compilando la biblioteca C incluida.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado en los metadatos.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo de 12 GiB: el checkpoint empaquetado ocupa 9,540 GiB asignados y 10,165 GiB de pico con el runtime Triton, por lo que un modelo multimodal de 6,89 mil millones de parametros puede ejecutarse en tarjetas donde la version de 16 bits (16,04 GiB) no cabe. Es el caso de uso principal declarado por el autor.
- Investigacion sobre cuantizacion en reticulas: el checkpoint sirve como referencia reproducible para comparar metodos de cuantizacion hessiana en modelos con capas de baja anchura, ya que documenta el fallo de 18 factorizaciones de Cholesky sin amortiguacion y su eliminacion con la guarda de bajo rango.
- Evaluacion de la relacion memoria-calidad: permite medir el coste real de bajar de 16,04 GiB a 10,76 GiB con datos concretos de perplejidad (WikiText-2 66,9615 frente a 68,8386; C4 59,8317 frente a 62,5761) y de MMLU (32,50 % frente a 35,83 %).
- Reproducibilidad de checkpoints de investigacion: al estar preservado como iteracion de investigacion, sirve para replicar experimentos de cuantizacion con una verificacion offline de paridad sobre 493.158.400 bloques E8.
- Prototipado de pipelines multimodal de imagen y texto en entornos con memoria limitada, aceptando la perdida de calidad y la velocidad reducida del runtime empaquetado.
- Inferencia en CPU para pruebas y validacion: el autor indica que se puede compilar la biblioteca C incluida para ejecutar el modelo sin GPU, util en entornos de CI o de desarrollo sin acelerador.
- Analisis de rendimiento de kernels Triton: la comparacion entre la ruta empaquetada (7,945 tok/s) y la desempaquetada de 16 bits (20,580 tok/s) en H200 permite estudiar el coste de los kernels fusionados de desempaquetado E8.

## Benchmarks y rendimiento

| Metrica | Este checkpoint (4,5 bpw) | google/gemma-4-E4B-it (16 bits) |
|---|---|---|
| Perplejidad WikiText-2 | 66,9615 | 68,8386 |
| Perplejidad C4 | 59,8317 | 62,5761 |
| MMLU | 32,50 % (39/120) | 35,83 % |
| Velocidad de generacion en H200 | 7,945 tok/s (Triton empaquetado) | 20,580 tok/s (desempaquetado) |
| Tamano del checkpoint | 10,76 GiB | 16,04 GiB |
| Memoria GPU empaquetada | 9,540 GiB asignados, 10,165 GiB de pico | no disponible |

Datos de referencia del autor sobre metodos ingenuos sobre el mismo modelo base, incluidos como contexto del problema que resuelve la cuantizacion: sin amortiguacion hessiana (a = 0) se producen 18 fallos de Cholesky y la perplejidad C4 fuera de dominio sube de 224,35 a 253,72; la cuantizacion escalar de 4 bits round-to-nearest degrada WikiText-2 de 115,68 a 175,58 y MMLU de 35,83 % a 24,17 %.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,540 GiB asignados y 10,165 GiB de pico con el runtime Triton empaquetado; cabe en una GPU de 12 GiB.
- GPU recomendadas: el autor midio velocidad en una NVIDIA H200; no se indican otras GPU recomendadas en la informacion disponible.
- GPU de consumo: si, cabe en tarjetas de 12 GiB o superiores segun la medicion de memoria del autor; no se detallan modelos concretos.
- Opciones de despliegue: runtime Triton incluido con el checkpoint para GPU; biblioteca C incluida compilable para inferencia en CPU; libreria transformers; el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados, aunque no se detalla el procedimiento.
- Latencia y throughput: 7,945 tok/s en H200 con el kernel Triton fusionado empaquetado, frente a 20,580 tok/s con la ruta desempaquetada de 16 bits. El autor advierte explicitamente de que el runtime empaquetado compra memoria, no velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | MMLU | Licencia |
|---|---|---|---|---|---|
| SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw | 6.887.229.258 | no disponible | 10,76 GiB | 32,50 % | apache-2.0 |
| google/gemma-4-E4B-it (16 bits) | no disponible en la informacion | no disponible | 16,04 GiB | 35,83 % | no disponible en la informacion |
| Cuantizacion escalar 4 bits round-to-nearest del mismo base | no disponible | no disponible | no disponible | 24,17 % | no disponible |
| Cuantizacion hessiana sin amortiguacion (a = 0) del mismo base | no disponible | no disponible | no disponible | no disponible (perplejidad C4 253,72) | no disponible |

No se han proporcionado comparaciones con modelos de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Perdida de calidad medible: MMLU baja de 35,83 % a 32,50 % (3,33 puntos porcentuales) respecto al modelo de 16 bits.
- El runtime empaquetado con kernel Triton fusionado es mas lento que la ruta de 16 bits desempaquetada (7,945 frente a 20,580 tok/s en H200); la ganancia es de memoria, no de velocidad.
- Es una iteracion de investigacion preservada para reproducibilidad, no un lanzamiento de consumo principal del autor; puede estar superada o ser distinta de sus publicaciones principales.
- Hereda todas las limitaciones del modelo base google/gemma-4-E4B-it.
- Solo ingles declarado en los metadatos; no hay soporte multilingue documentado.
- La informacion disponible esta truncada en la seccion de desglose de huella (embeddings, normas, vision y audio), por lo que no se detallan los tamanos de las torres multimodales.
- No se documentan sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El uso en produccion requiere comprobar la calidad en el dominio concreto, dado el descenso de MMLU y la ausencia de datos de contexto maximo y de capacidades de tool calling.
- Los datos de velocidad proceden de una unica medicion en H200; no hay datos de latencia en otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia: LICENSE (referenciado en la model card del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
