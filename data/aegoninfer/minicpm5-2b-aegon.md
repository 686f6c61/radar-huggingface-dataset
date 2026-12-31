# AegonInfer/MiniCPM5-2B-aegon

## Resumen

MiniCPM5-2B-aegon es un paquete cuantizado del modelo openbmb/MiniCPM5-2B distribuido en formato `.aegon` v1 por AegonInfer. Su proposito no es definir una nueva arquitectura, sino empaquetar los pesos oficiales BF16 del MiniCPM5-2B en un unico archivo de 1,42 GB listo para inferencia zero-copy en Android mediante el motor Aegon, que no requiere SDK propietario y funciona sobre Vulkan (GPU Adreno) y Hexagon v75 (NPU).

El modelo base es un decoder transformer denso de 2.000 millones de parametros aproximadamente, con 42 capas, atencion GQA de 16 cabezas Q y 2 KV, SwiGLU, tamano oculto de 2048 y vocabulario de 130.560 tokens. El empaquetado aplica cuantizacion simetrica de 4 bits en grupo de 32 (`Q4_G32`, 4,5 bits por peso) a todas las proyecciones lineales del tronco, manteniendo las normas RMS en FP32.

La relevancia practica reside en que demuestra inferencia de un LLM de 2B en un telefono de gama alta (Snapdragon 8 Gen 3) con entre 21 y 68 tokens/s en decodificacion segun backend y modo (plain o decodificacion especulativa n-gram) y un RSS pico entre 1,27 y 1,63 GB. Es un artefacto de despliegue, no un modelo nuevo: conviene evaluarlo como opcion de inferencia on-device, no como release de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, GQA + SwiGLU, 42 capas |
| Parametros totales | Aproximadamente 2.000 millones (modelo base MiniCPM5-2B; el dato exacto no esta disponible) |
| Parametros activos | No aplica (denso, no MoE) |
| Longitud de contexto | No disponible en la informacion; los benchmarks se midieron con `--max-ctx 2048` |
| Tipos de cuantizacion | `q4` (`Q4_G32`): 4 bits simetricos en grupo de 32, 4,5 bits/peso; normas RMS en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo unico `MiniCPM5-2B-S.aegon`, 1.419.352.320 bytes), tensores alineados a 128 bytes, config y tokenizer embebidos; origen: safetensors BF16 |

Datos adicionales de configuracion: 16 cabezas Q, 2 cabezas KV, tamano oculto 2048, tamano intermedio 6144, vocabulario 130.560. Checksums y metadatos en `manifest.json`; el archivo incluye la licencia Apache 2.0 en `LICENSE`.

## Arquitectura y entrenamiento

El modelo base es un transformer decoder denso de 42 capas con Grouped-Query Attention (16 cabezas de query y solo 2 de key/value, lo que reduce el estado KV y por tanto la huella de memoria en decodificacion), normalizacion RMS y MLP con activacion SwiGLU y dimension intermedia de 6144. El vocabulario es de 130.560 tokens. No es un modelo MoE ni hibrido a nivel de arquitectura: la etiqueta "hybrid" de este paquete se refiere al modo de ejecucion hibrido (prefill en Vulkan y decode en Hexagon), no a un esquema de mezcla de expertos o atencion selectiva.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras fases de alineamiento del modelo base. La unica transformacion realizada por AegonInfer es la cuantizacion y el empaquetado: las proyecciones lineales del tronco se guardan en formato Q4_G32 (nibbles de 4 bits empaquetados con escalas FP16 alineadas a 128 bytes por grupo de 32 elementos, pensadas para cargas directas con HVX, NEON y Vulkan) y cada tensor se alinea a 128 bytes para permitir `mmap` sin copias. No se incluye encoder de vision ni drafter DSpark; la decodificacion especulativa disponible es la n-gram incorporada en el motor.

## Capacidades

- Generacion de texto en ingles y otros idiomas: la model card no detalla el conjunto de lenguas, por lo que el soporte multilingue concreto no esta disponible.
- Modelo exclusivamente de texto: no hay encoder de vision, audio ni modalidades adicionales.
- Inferencia completamente offline en dispositivo, sin SDK propietario del fabricante, sobre GPU Adreno (Vulkan 1.3) y NPU Hexagon v75.
- Tres backends seleccionables: Vulkan (prefill y decode en GPU), Hexagon (todo en NPU) e hibrido (prefill en Vulkan y decode en Hexagon).
- Decodificacion especulativa n-gram integrada en el motor, que en tareas de recuperacion tipo needle eleva el rendimiento de 29,7 a 67,8 tokens/s en Vulkan.
- Arranque zero-copy por `mmap`, con config y tokenizer embebidos en el archivo, y verificacion de integridad mediante SHA-256 al descargar.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso agentico; no disponible.

## Casos de uso

- Asistentes conversacionales offline en aplicaciones Android: el modelo corre integramente en el telefono (RSS pico de 1,27 a 1,63 GB segun backend), lo que permite asistentes de privacidad sin trafico de red ni coste de API por token.
- Autocompletado y redaccion local en editores de notas: con decodificacion de 30 tokens/s en prosa en Vulkan, se pueden generar continuaciones de una frase o un parrafo en menos de un segundo con la opcion UDP de n-gram.
- Extraccion de datos de documentos y formularios en el dispositivo: el modo needle alcanza 67,8 tokens/s en Vulkan con decodificacion especulativa y un prefill de 249 tokens/s, adecuado para respuestas cortas sobre textos pegados por el usuario siempre que el contexto quepa en el limite configurado (los benchmarks usan 2048).
- Clasificacion y etiquetado de reseñas o mensajes ya generados en el propio telefono, sin mover datos sensibles a la nube.
- Filtrado y preprocesado previo en aplicaciones de subtitulado o dictado: el modelo servira como paso de postprocesado de transcripto local, no como ASR.
- Prototipado de aplicaciones on-device por parte de desarrolladores: el CLI `aegon-cli` permite comparar el mismo peso en los backends vulkan, hexagon y hybrid sin recompilar, lo que facilita elegir perfil segun consumo energetico y memoria disponible.
- Demostraciones de inferencia cuantizada a 4 bits en dispositivos moviles: el paquete sirve de referencia reproducible (con bytes exactos y SHA-256 publicado) para objetos de investigacion sobre memoria y latencia en decodificacion.

## Benchmarks y rendimiento

Medidos en Samsung Galaxy S24 Ultra (SM-S928U1, Snapdragon 8 Gen 3, Adreno 750 Vulkan 1.3 y Hexagon v75), con `--temp 0`, `--max-ctx 2048` y 160 tokens nuevos. Las columnas Prose, Needle y Needle_long indican decode en tokens/s en modo normal / con decodificacion especulativa n-gram.

| Backend | Prose (plain / spec) | Needle (plain / spec) | Needle_long (plain / spec) | Prefill needle (tok/s) | RSS pico |
|---|---|---|---|---|---|
| Vulkan | 30,1 / 31,7 | 29,7 / 67,8 | 28,3 / 52,1 | 249 | 1,63 GB |
| Hexagon | 29,7 / 31,4 | 26,7 / 49,0 | 21,0 / 36,6 | 85 | 1,27 GB |
| Hibrido | 29,9 / 31,6 | 26,9 / 49,8 | 22,8 / 36,3 | 239 | 1,51 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Memoria: el archivo pesa 1,42 GB y el RSS pico medido es de 1,63 GB en Vulkan, 1,51 GB en hibrido y 1,27 GB en Hexagon. Conviene reservar al menos 1,7 GB libres (Vulkan) o 1,3 GB (Hexagon) para trabajar con holgura.
- GPU hibridas: la unica configuracion verificada es Snapdragon 8 Gen 3 (Adreno 750 con Vulkan 1.3 + Hexagon v75, en S24 Ultra). No hay datos publicados para otros Snapdragon, GPUs de PC ni modelos de Apple.
- NPU: requiere Hexagon v75 o superior con las extensiones HVX usadas por los escalas FP16 alineadas a 128 bytes.
- No hay informacion sobre requisitos de VRAM en GPUs de escritorio ni sobre si cabe en GPUs consumer per se; el despliegue objetivo es movil.
- Opciones de despliegue: Aegon Bench para Android (descarga con verificacion SHA-256) y `aegon-cli` en linea de comandos con `--backend vulkan|hexagon|hybrid`. No hay disponibles conversiones a GGUF, llama.cpp, vLLM, TGI u Ollama.
- Latencia y rendimiento: entre 21 y 30 tokens/s en decodificacion sin especulacion y hasta 67,8 tokens/s con n-gram en tareas de recuperacion; prefill de 249 tokens/s en Vulkan, 239 en hibrido y 85 en Hexagon.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas frente a otros modelos de la misma categoria en la informacion proporcionada. Como referencia de formato, este paquete es comparable a las distribuciones cuantizadas de modelos de 2B en GGUF o MLC, pero no hay datos numericos de rendimiento ni de calidad de salida para establecer la comparacion.

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento on-device |
|---|---|---|---|---|---|
| MiniCPM5-2B-aegon (q4) | Aprox. 2B | No disponible (benchmarks a 2048) | `.aegon` v1 | Apache 2.0 | 21 - 67,8 tok/s en Snapdragon 8 Gen 3 |
| openbmb/MiniCPM5-2B | Aprox. 2B | No disponible | safetensors BF16 | Apache 2.0 | No disponible |
| ArrayList de alternativas de 2B en GGUF | No disponible | No disponible | GGUF | No disponible | No disponible |

## Limitaciones y advertencias

- Es un artefacto de cuantizacion a 4 bits: no se publican evaluaciones de calidad que comparen las salidas del paquete q4 con las del modelo base BF16, por lo que la degradacion por cuantizacion es desconocida.
- Alcance de plataforma muy restringido: solo validado en Snapdragon 8 Gen 3 y con el motor Aegon. Fuera de Android o de esa familia de SoC no hay garantia de funcionamiento ni de formato.
- Requiere un runtime especifico (`library_name: aegon`); no es utilizable directamente con llama.cpp, vLLM, Transformers o TGI sin herramientas de conversion que no se documentan.
- Modelo solo texto: no soporta vision, audio ni fuerzas de tool calling segun la documentacion disponible.
- La longitud de contexto maxima real no se especifica; los benchmarks usan 2048 tokens, por lo que se debe validar antes de asumir ventanas mayores.
- Riesgo estandar de alucinacion de un modelo denso de 2B, sin datos de evaluacion de fiabilidad publicados.
- No se documentan sesgos demograficos ni linguisticos, y no hay lista de idiomas verificada.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene comprobar la atribucion al modelo base (openbmb/MiniCPM5-2B, revision `d51d4c66ed6602a87bb6db31e61f0517e04cac22`) y conservar la copia de `LICENSE` incluida.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en desembre de 2026: es un artefacto sin adopcion publica, por lo que la estabilidad del formato `.aegon` v1 como estandar no esta garantizada.
- La decodificacion especulativa DSpark no esta activada y su aportacion en prosa libre en el telefono es negativa segun la propia documentacion, de modo que el modo `spec` solo conviene en tareas tipo needle.

## Enlaces

- Repositorio del paquete: https://huggingface.co/AegonInfer/MiniCPM5-2B-aegon
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Motor Aegon y aplicacion Aegon Bench: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Another URL for the CLI section mentions: https://huggingface.co/AegonInfer/MiniCPM5-2B-S-aegon (enlace citado en la model card; parece un identificador distinto del repositorio principal)
