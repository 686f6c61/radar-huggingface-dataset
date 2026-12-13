# egavrin/HexPiston-Qwen4-35B-A3B

## Resumen

HexPiston-Qwen4-35B-A3B es un modelo borrador (draft model) de decodificación especulativa, empaquetado en formato binario propietario `QXDFL2` para su uso con el runtime HexPiston sobre el DSP Qualcomm Hexagon v81 en dispositivos Android. No es un modelo de lenguaje autónomo: se trata de la componente "draft" de un esquema de speculative decoding que acompaña a un modelo objetivo, el cual aporta el tokenizador, los embeddings, la proyección de vocabulario y la decisión greedy final. Lo desarrolla egavrin como parte del proyecto HexPiston.

El modelo deriva del checkpoint RadixArk/Qwen4-35B-A3B-Dflash2 (revisión 162f0a5), un modelo Qwen4 de 35B parámetros totales con 3B activos (MoE) según la nomenclatura A3B, del que se ha extraído y cuantizado únicamente el cabezal de cinco capas del draft. El paquete ocupa 420.172.928 bytes (unos 0,4 GB) y contiene las cinco capas del borrador, la proyección de características y dos tablas de selectores, todo en códigos matriciales de 8 bits con signo y una escala FP16 por cada 32 valores. No se ha realizado entrenamiento adicional durante la conversión.

Su relevancia es muy específica: permite acelerar la generación de tokens del modelo Qwen4-35B-A3B en hardware móvil Qualcomm mediante decodificación especulativa, siempre que se disponga del pack del modelo objetivo y de los binarios de Android y cDSP compatibles. No es utilizable fuera de ese ecosistema: ni Transformers ni un cargador GGUF estándar pueden leer el formato `.qxdf`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Draft de decodificación especulativa sobre Qwen4 MoE (5 capas, atención deslizante de 2048 tokens, selector de rango 256 sobre 16 candidatos) |
| Parámetros totales | no disponible (el modelo base es 35B; el paquete draft ocupa 420.172.928 bytes) |
| Parámetros activos | no disponible (el modelo base se denomina A3B, 3B activos) |
| Longitud de contexto | ventana de atención deslizante de 2.048 tokens en el draft; contexto del modelo objetivo no disponible |
| Tipos de cuantización | Q8 (códigos matriciales de 8 bits con signo, escala FP16 por cada 32 valores; normalización y convolución base en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.qxdf` (QXDFL2 versión 1), binario propietario de HexPiston; no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El draft sigue un esquema de decodificación especulativa con bloque causal de ocho posiciones en el checkpoint original. Consume características ocultas de cinco capas del modelo objetivo, aplica una ventana de atención deslizante de 2.048 tokens y utiliza un selector de rango 256 sobre 16 candidatos para proponer tokens. La implementación inicial en Hexagon v81 puede emplear un prefijo más corto para ajustarse a los kernels enteros del objetivo. Cada propuesta es verificada por el modelo objetivo antes de su emisión, de modo que la corrección de la salida depende del objetivo y no del draft.

El proceso de conversión repaqueta los 81 tensores BF16 del checkpoint fuente: cuantiza a códigos de 8 bits con signo con una escala FP16 por cada 32 valores, tesela las matrices de proyección en 32 canales de salida, divide la proyección de características por capa del objetivo y mantiene en FP32 los vectores de normalización y de convolución base. Los dos codebooks de los selectores usan bloques cuantizados en orden de filas. No hubo entrenamiento adicional, RLHF ni DPO en esta conversión; los datos de entrenamiento originales del checkpoint RadixArk no se detallan en la información disponible.

## Capacidades

- Generación de tokens como borrador especulativo: propone secuencias de tokens que el modelo objetivo verifica antes de emitirlas.
- Aceleración de inferencia en dispositivo: pensado para ejecución sobre Qualcomm Hexagon v81 con binarios Android y cDSP compatibles con DFlash2.
- Aprovechamiento de características ocultas de cinco capas del objetivo mediante proyección de características dedicada.
- Selección entre 16 candidatos mediante selector de rango 256 y tablas de codebooks cuantizadas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso por sí mismo: esas capacidades residen en el modelo objetivo.
- Capacidades multilingües: no disponible (dependen del tokenizador y del objetivo).
- No dispone de modo thinking, visión ni audio propios.

## Casos de uso

- Aceleración de inferencia en móvil Android: integrado en HexPiston sobre Hexagon v81, el draft propone tokens que el objetivo Qwen4-35B-A3B verifica, reduciendo el número de pasos de decodificación del objetivo en dispositivos con DSP Qualcomm.
- Despliegue de asistentes locales en smartphone: combinado con el pack v5 del objetivo y el tokenizador instalado, permite ejecutar generación de texto en el dispositivo sin conexión, siempre que el hardware sea compatible.
- Investigación en decodificación especulativa: sirve como caso de estudio de un draft de cinco capas con ventana deslizante de 2.048 tokens y selector de 16 candidatos sobre hardware DSP.
- Evaluación de aceptación de drafts: permite medir la tasa de aceptación de propuestas en función del prompt, la cuantización del objetivo y la ruta numérica, tal como advierte el autor.
- Reproducibilidad de pipelines de cuantización: el conversor `pack-dflash.py` y los digests SHA256 permiten reconstruir el paquete desde los pesos upstream y verificar la integridad del binario.
- Pruebas de integración de runtime: útil para validar la cadena `qx-run` + `QX_DFLASH_PACK` + biblioteca DSP en entornos de CI de Android.
- Benchmarking de latencia en dispositivo: permite comparar rutas numéricas y cuantizaciones del objetivo midiendo el impacto del draft, aunque esta release no publica cifras de throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que esta release no realiza ninguna afirmación sobre throughput en dispositivo y que la aceptación de propuestas depende del prompt, la cuantización del objetivo y la ruta numérica.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el paquete draft ocupa 420.172.928 bytes (unos 0,4 GB) y se ejecuta en el DSP, no en GPU.
- Hardware objetivo: Qualcomm Hexagon v81 con binarios Android y cDSP que soporten DFlash2; se requiere además el pack v5 del modelo objetivo construido con `qx-pack` y el tokenizador `tiktoken.model`.
- GPU recomendadas: no aplica; el formato `.qxdf` no es cargable por vLLM, llama.cpp, Ollama ni TGI.
- ¿Cabe en GPU consumer? No es el caso de uso; el modelo no está pensado para GPU.
- Opciones de despliegue: runtime HexPiston (`qx-run`) con `ADSP_LIBRARY_PATH` y `QX_DFLASH_PACK` configurados; conversión offline con `pack-dflash.py` (Python 3 + NumPy).
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HexPiston-Qwen4-35B-A3B (este) | Draft de decodificación especulativa para Hexagon v81 | no disponible (paquete de 0,4 GB; base 35B/A3B) | ventana deslizante de 2.048 tokens en el draft | `.qxdf` (QXDFL2 v1) | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Modelo base del que deriva | 35B totales, 3B activos (según nomenclatura) | no disponible | safetensors (BF16, 81 tensores) | Apache 2.0 | Hugging Face (revisión 162f0a5) |
| Drafts de decodificación especulativa estándar (p. ej. EAGLE, Medusa) | Drafts para GPU | no disponible | no disponible | safetensors / GGUF | variable | ecosistema GPU |

La comparación con drafts convencionales es limitada: este paquete está atado a un runtime y un DSP concretos, por lo que no es intercambiable con soluciones de speculative decoding para GPU.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo, su tokenizador y el pack v5 construido con `qx-pack`; sin ellos no genera nada útil.
- Formato propietario: `QXDFL2` versión 1 solo lo lee HexPiston con binarios Android y cDSP que soporten DFlash2; Transformers y GGUF no pueden cargarlo.
- Dependencia de hardware: exige Qualcomm Hexagon v81; no funciona en GPU ni en CPU convencionales.
- Sin garantías de rendimiento: el autor no reclama throughput y advierte que la aceptación de propuestas varía con el prompt, la cuantización del objetivo y la ruta numérica.
- Prefijo reducido: la implementación inicial en v81 puede usar un prefijo más corto que el bloque causal de ocho posiciones del checkpoint original, lo que puede afectar a la aceptación.
- Sesgos y alucinaciones: no disponibles para el draft; los sesgos del sistema final dependen del modelo objetivo Qwen4-35B-A3B y de sus datos de entrenamiento, no documentados aquí.
- Idiomas: no disponibles; dependen del tokenizador y del objetivo.
- Licencia Apache 2.0 permisiva para uso comercial, pero la viabilidad comercial está condicionada por la disponibilidad de binarios cDSP compatibles y por los términos del modelo objetivo.
- Madurez: 0 descargas y 1 like en el momento de la consulta; proyecto de autor individual, sin validación comunitaria amplia.
- Repositorio de solo 0,4 GB: no contiene los pesos completos del modelo base, solo el paquete draft y utilidades.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/egavrin/HexPiston-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Revisión concreta del base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Repositorio HexPiston: https://github.com/egavrin/HexPiston
- Manifiesto de entrada fijado: https://github.com/egavrin/HexPiston/blob/master/weights/manifest.json
- Conversor en el repositorio: carpeta `tools/` de HexPiston (ruta indicada en la model card)
