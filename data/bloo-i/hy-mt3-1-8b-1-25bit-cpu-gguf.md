# bloo-i/Hy-MT3-1.8B-1.25bit-CPU-GGUF

## Resumen

Hy-MT3-1.8B-1.25bit-CPU-GGUF es una cuantización ternaria de 1,25 bits del modelo de traducción Hy-MT3-1.8B de Tencent (AngelSlim), redistribuida por el usuario bloo-i con un reordenamiento de bits orientado a acelerar la inferencia en CPU ARM. El modelo original es un transformer de 1.791 millones de parámetros especializado en traducción automática, con soporte para once idiomas (inglés, coreano, chino, japonés, vietnamita, español, francés, alemán, portugués, ruso y árabe).

La relevancia de esta variante radica en que comprime el modelo a 462 MB y consigue velocidades de generación de 154,8 tok/s en un Apple M3 Pro con solo CPU, frente a los 70,4 tok/s de la versión ternaria original y los 61,0 tok/s de la cuantización Q4_K_M oficial, manteniendo una calidad de traducción equivalente (COMET 83,73). El precio a pagar es que requiere un fork modificado de llama.cpp con kernels específicos y un procesador ARM de 64 bits con extensiones `i8mm` y `dotprod`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Hy-MT3-1.8B); pesos ternarios en formato STQ1_0 con reordenamiento x16 |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en la configuración de evaluación; no se especifica el máximo del modelo base |
| Tipos de cuantizacion | Ternaria de 1,25 bits (STQ1_0X16 para atención y feed-forward, Q6_KS para embeddings); el modelo base dispone de Q4_K_M en GGUF oficial |
| Idiomas soportados | en, ko, zh, ja, vi, es, fr, de, pt, ru, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 461.860.960 bytes) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-1.8B es un transformer de 1.791 millones de parámetros orientado a traducción automática. La versión cuantizada procede de AngelSlim (Tencent), que aplicó una cuantización ternaria de aproximadamente 1,31 bits por peso con embeddings en Q6_K; el nombre de metadatos `1.25bit_sft_qat_mt_only_qdq` sugiere un proceso de quantization-aware training (QAT), aunque los datos de entrenamiento y calibración no están confirmados en la documentación disponible.

La aportación de esta ficha concreta es puramente de diseño de almacenamiento y kernels: un script (`docs/stq-fast/to_x16.py`) reordena los bits de los 224 tensores ternarios en bloques de 16 filas intercaladas (`STQ1_0X16`), sin recuantizar ni reentrenar ningún peso. El fork de llama.cpp lee el prompt con instrucciones `i8mm` y genera tokens mediante búsquedas en tabla; para la capa de salida escanea primero los bits superiores y recalcula exactamente las filas cercanas al máximo. La verificación del kernel confirmó que los 93.388.800 valores de salida de los 224 tensores ternarios son idénticos bit a bit respecto al kernel STQ1_0 original.

## Capacidades

- Traducción automática entre once idiomas (inglés como origen en la evaluación, hacia coreano, chino, japonés, vietnamita, español, francés, alemán, portugués, ruso y árabe).
- Generación de texto conversacional mediante plantilla de chat con etiquetas especiales (`<｜hy_begin▁of▁sentence｜>`, `<｜hy_User｜>`, `<｜hy_Assistant｜>`).
- Instrucciones en lenguaje natural para controlar el idioma de destino y el formato de salida (solo la traducción, sin explicaciones).
- Inferencia en CPU ARM de 64 bits con extensiones `i8mm` y `dotprod` (Apple M2/A15 o posteriores).
- Servidor HTTP compatible con la API de llama.cpp (`llama-server`, endpoint `/completion`).
- No dispone de soporte GPU (Metal desactivado, `-ngl 0` obligatorio).
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Traducción en dispositivos Apple Silicon sin GPU: el modelo cabe en 462 MB y alcanza 154,8 tok/s de generación en un M3 Pro con 4 hilos, lo que permite traducir párrafos en ~1,15 s de media sin depender de la nube ni de aceleración Metal.
- Aplicaciones de escritorio y móviles con requisitos de privacidad: al ejecutarse íntegramente en CPU con un pico de 590 MB de RSS, es adecuado para traducir contenido sensible localmente en portátiles ARM sin enviar texto a servidores externos.
- Servicios de traducción de bajo coste en servidores ARM (Graviton, Ampere): el consumo de memoria de 122 MB de footprint permite desplegar múltiples instancias por nodo con `llama-server` y atender peticiones secuenciales con latencia predecible.
- Traducción por lotes de documentación técnica: con 411,2 tok/s de procesamiento de prompt, se pueden preprocesar grandes volúmenes de párrafos en inglés hacia los diez idiomas soportados usando decodificación greedy (`temperature 0`, `top_k 1`) para resultados deterministas.
- Integración en pipelines de localización de software: el endpoint HTTP compatible con llama.cpp facilita conectar el modelo a herramientas de gestión de traducciones, sustituyendo APIs comerciales en flujos internos con licencia Apache 2.0.
- Evaluación e investigación en cuantización extrema: sirve como referencia reproducible para estudiar el impacto de pesos ternarios de 1,25 bits en calidad de traducción (COMET 83,73 frente a 83,66 del Q4_K_M oficial) con kernels optimizados para ARM.

## Benchmarks y rendimiento

Evaluación sobre WMT24++ (dominio de voz, inglés hacia 10 idiomas, 111 párrafos por idioma, 1.110 en total), decodificación greedy con `repeat_penalty` 1.05, contexto 1024, máximo 512 tokens nuevos, en MacBook Pro con Apple M3 Pro (36 GB RAM), solo CPU, 4 hilos, una petición a la vez. COMET con `Unbabel/wmt22-comet-da` (×100) y chrF promediado.

| Metrica | Este modelo | 1.25-bit original | Q4_K_M oficial |
|---|---|---|---|
| Tamano de archivo | 462 MB | 462 MB | 1.348 MB |
| COMET | 83,73 | 83,73 | 83,66 |
| chrF | 53,92 | 53,89 | 52,92 |
| Tiempo por parrafo (media) | 1,152 s | 2,641 s | 2,736 s |
| Tiempo por parrafo (mediana) | 1,085 s | 2,548 s | 2,613 s |
| Velocidad de prompt | 411,2 tok/s | 159,0 tok/s | 242,4 tok/s |
| Velocidad de generacion | 154,8 tok/s | 70,4 tok/s | 61,0 tok/s |
| RAM pico (RSS) | 590 MB | 650 MB | 2.515 MB |
| Footprint de memoria pico | 122 MB | 182 MB | 1.210 MB |
| Salidas con repeticiones | 6 | 6 | 7 |
| Salidas con caracteres rotos | 0 | 0 | 0 |

La diferencia de COMET frente al archivo ternario original es de −0,0019 (83,7252 frente a 83,7271) con un intervalo de confianza del 95% que no se detalla completamente en la información disponible.

## Requisitos de hardware

- CPU ARM de 64 bits con extensiones `i8mm` y `dotprod` obligatorias (Apple M2, A15 o posteriores); no existe fallback para otras CPU y el programa aborta con error.
- Sin soporte GPU: Metal debe desactivarse (`-DGGML_METAL=OFF`) y ejecutar con `-ngl 0`.
- VRAM: no aplica (inferencia solo CPU). Memoria RAM pico medida: 590 MB de RSS y 122 MB de footprint en el escenario de evaluación.
- No cabe en GPU consumer porque no hay backend GPU implementado en este fork.
- Despliegue: exclusivamente mediante el fork modificado de llama.cpp (rama `stq-cpu-fast`, basado en el commit `e3473aa5c01f53482aaa1bb5174e26673faf2ccf` con el port del kernel STQ1_0 del PR #22836), compilando el objetivo `llama-server`. El archivo no abre en llama.cpp oficial.
- Configuración de referencia: `-t 4 -c 1024 -np 1 -fa on --cache-ram 0`.
- Rendimiento medido en M3 Pro (4 hilos): 411,2 tok/s de prompt y 154,8 tok/s de generación; 1,15 s de media por párrafo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COMET (WMT24++) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-1.25bit-CPU-GGUF (este) | 1,79 B | 1024 en evaluacion | 83,73 | Apache 2.0 | GGUF, requiere fork de llama.cpp |
| Hy-MT3-1.8B-1.25bit-GGUF (AngelSlim) | 1,79 B | 1024 en evaluacion | 83,73 | Apache 2.0 | GGUF, llama.cpp con kernel STQ1_0 |
| Hy-MT3-1.8B-Q4_K_M (Tencent) | 1,79 B | 1024 en evaluacion | 83,66 | Apache 2.0 | GGUF oficial, llama.cpp estándar |

La ventaja de esta variante es exclusivamente de velocidad y memoria en CPU ARM: 2,2 veces más rápida en generación que el ternario original y 2,5 veces más que el Q4_K_M, con 4 veces menos RAM pico que este último. A cambio, pierde portabilidad (solo ARM con `i8mm`/`dotprod`) y compatibilidad con llama.cpp oficial.

## Limitaciones y advertencias

- El archivo no funciona en llama.cpp oficial: requiere un fork no publicado todavía (el README contiene marcadores TODO para la URL del repositorio y el commit).
- Solo funciona en CPU ARM de 64 bits con `i8mm` y `dotprod`; no hay fallback para x86, RISC-V ni GPUs.
- Sin soporte Metal ni CUDA, lo que descarta su uso en estaciones con GPU.
- La evaluación se limita a inglés como idioma origen hacia diez destinos en el dominio de voz de WMT24++; no se han publicado resultados para otros pares de idiomas ni dominios.
- Se observaron 6 salidas con repeticiones en las 1.110 traducciones evaluadas, por lo que conviene aplicar `repeat_penalty` y revisar la salida en producción.
- Los datos de entrenamiento y calibración de la cuantización original no están confirmados; el proceso de QAT es una inferencia a partir del nombre de metadatos.
- El modelo base está especializado en traducción; no se documentan capacidades de razonamiento general, código o tool calling.
- Riesgo de alucinación y sesgos no evaluados en la documentación disponible; al ser un modelo de traducción, los errores se manifiestan como omisiones o alteraciones de sentido.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork no publicado condiciona la viabilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bloo-i/Hy-MT3-1.8B-1.25bit-CPU-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Cuantización ternaria original (AngelSlim): https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit-GGUF
- GGUF oficial de Tencent: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
- Dataset de evaluación WMT24++: https://huggingface.co/datasets/google/wmt24pp
- Metrica COMET: https://huggingface.co/Unbabel/wmt22-comet-da
- PR del kernel STQ1_0 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/22836
- Articulos referenciados en tags: arxiv:2611.27673 y arxiv:2502.12404
