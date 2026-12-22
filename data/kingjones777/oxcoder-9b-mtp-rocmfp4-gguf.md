# kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF

## Resumen

OxCoder-9B-MTP-ROCmFP4-GGUF es una cuantización en formato GGUF de 4 bits del modelo OrionLLM/OxCoder-9B, un modelo de código multimodal de 9.409.813.744 parámetros (en BF16) construido sobre una arquitectura híbrida densa de Qwen3.5. La publica el usuario kingjones777 y está optimizada específicamente para GPUs AMD con arquitectura gfx1151, es decir, el Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo), mediante los formatos ROCmFP4 y ROCmFPX.

El paquete añade dos elementos diferenciales respecto al modelo base: un cabezal de decodificación especulativa MTP (multi-token prediction) injertado en el propio archivo GGUF, que según el autor eleva la generación de 38,50 a 64,36 tok/s (1,67×), y un proyector de visión incluido para entrada de imagen y texto. La relevancia actual radica en que permite ejecutar un modelo de 9B con contexto de 262.144 tokens y capacidades de visión en hardware de consumo AMD con memoria unificada, un nicho con pocas alternativas maduras de cuantización de 4 bits nativa para ROCm.

El repositorio ocupa 17,3 GB e incluye tres variantes de cuantización de 4 bits (STRIX_LEAN, COHERENT y FAST) más el proyector de visión en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido (Qwen3.5): 32 capas, 24 de atención lineal Gated DeltaNet y 8 de atención completa (una cada 4 capas); hidden 4096, FFN 12288, 16 cabezales de atención y 4 KV |
| Parametros totales | 9.409.813.744 (en BF16, según la model card del autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (contexto cargado y medido: 131.072) |
| Tipos de cuantizacion | ROCmFP4 / ROCmFPX en tres variantes de 4 bits: STRIX_LEAN (ftype 106), COHERENT (ftype 102), FAST (ftype 103); proyector de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con cabezal MTP injertado en el archivo |

## Arquitectura y entrenamiento

El modelo base es un transformer denso híbrido de 32 capas que combina 24 capas de atención lineal Gated DeltaNet con 8 capas de atención completa, dispuestas de forma que cada cuarta capa es de atención completa. La dimensión oculta es de 4096, el FFN de 12288, con 16 cabezales de atención y 4 cabezales KV. El checkpoint base no contiene tensores `mtp.*`, aunque declara `mtp_num_hidden_layers: 1`; cada archivo de este repositorio incorpora un cabezal MTP injertado a partir del modelo base declarado, lo que habilita decodificación especulativa.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. La cuantización se realizó en formatos ROCmFP4/ROCmFPX, derivados del trabajo del equipo ROCmFPX sobre llama.cpp/ggml, y se midió en una configuración concreta: Ryzen AI Max+ 395, 128 GB, ROCm 7.2.4, `llama-server` parcheado, una petición a la vez y decodificación greedy.

## Capacidades

- Generación de texto y código, con rendimiento medido específicamente en prompts de código (94,0 tok/s de media en dos prompts de código).
- Razonamiento con modo de pensamiento configurable: desactivado por defecto en el comando de ejemplo, activable por petición con `chat_template_kwargs.enable_thinking`.
- Capacidad multimodal de imagen a texto: el repositorio incluye proyector de visión (`mmproj-OxCoder-9B-BF16.gguf`) y la prueba de visión figura como superada en las mediciones del autor.
- Soporte de tool calling / function calling: medido en 7/8 en llamadas obligatorias y 7/8 en modo automático.
- Decodificación especulativa mediante cabezal MTP injertado, con aceptación de borrador de 0,743 y hasta 3 tokens de borrador por paso.
- Caché de prompts: en la segunda vuelta se reutilizaron 6961 de 6986 tokens, si bien requiere el parche de servidor incluido en `recipe/patches/`.
- Contexto largo de hasta 262.144 tokens, con 131.072 cargados en las pruebas.

## Casos de uso

- Asistente de código en local sobre portátil o mini-PC AMD Strix Halo: el modelo alcanza 94 tok/s en generación de código con el cabezal MTP activo, lo que permite completado interactivo y refactorización sin depender de la nube.
- Revisión y explicación de código con contexto largo: con 131.072 tokens cargados y caché de prompts funcional, se pueden pasar repositorios o ficheros extensos en una sola conversación y mantener el contexto entre turnos reutilizando 6961 de 6986 tokens.
- Agentes de programación con tool calling: el soporte medido de 7/8 en llamadas a funciones lo hace apto para pipelines que invocan herramientas (ejecución de tests, lectura de ficheros, consultas a APIs) en bucles de varios pasos.
- Análisis de capturas y diagramas en flujos de desarrollo: el proyector de visión permite adjuntar imágenes (capturas de error, diagramas de arquitectura, mockups) junto a una consulta de código.
- Generación de documentación técnica a partir de código y diagramas: combinando entrada de imagen y contexto largo se pueden producir descripciones de arquitectura o manuales a partir de fuentes mixtas.
- Despliegue de servidor compatible con OpenAI en red local: el comando de ejemplo expone un endpoint en `127.0.0.1:8080` con nombre de modelo servido, integrable en Lemonade y en herramientas que hablen con la API de llama-server.
- Evaluación comparativa de cuantizaciones: las tres variantes (LEAN, COHERENT, FAST) con métricas de KLD, perplejidad y velocidad permiten elegir el equilibrio entre calidad y rendimiento en un mismo hardware.

## Benchmarks y rendimiento

Mediciones del autor en Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, Super Roc 0.20.0, una petición a la vez, contexto 131.072:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1844,0 |
| Prompt tok/s (p8k) | 1951,3 |
| Generación tok/s (p1k) | 58,68 |
| Generación tok/s (p8k) | 99,51 |
| Generación de código tok/s | 94,0 (media de 2 prompts) |
| Tool calls (obligatorio / automático) | 7/8 / 7/8 |
| Caché de prompt, turno 2 (tokens cacheados / prompt) | 6961 / 6986 |
| Visión | superada |
| Borrador | mtp |

Decodificación con MTP a n-max 3: 64,36 tok/s frente a 38,50 tok/s sin él (1,67×), con aceptación de borrador de 0,743.

Comparativa de las tres cuantizaciones (medido en MAX-1, ROCm 7.2.4, `-c 65536`, greedy, 256 tokens generados tras prompt de código de 7094-7102 tokens, mediana de 3):

| Archivo | ftype | Tamano | BPW | KLD vs BF16 | Top-1 igual | PPL (× BF16) | TG MTP ROCm0 | TG MTP Vulkan0 | PP ROCm0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| STRIX_LEAN | 106 | 5,03 GiB | 4,69 | 0,0879 ± 0,0034 | 89,29 % | 6,7713 ± 0,0829 (×1,0185) | 65,80 | 60,98 | 898 |
| COHERENT | 102 | 5,34 GiB | 4,97 | 0,0857 ± 0,0033 | 89,31 % | 6,6389 ± 0,0802 (×0,9986) | 57,40 | 60,53 | 803 |
| FAST | 103 | 4,85 GiB | 4,52 | 0,0890 ± 0,0033 | 88,94 % | 6,8166 ± 0,0835 (×1,0253) | 64,81 | 61,72 | 899 |
| Referencia BF16 | 32 | 17,14 GiB | 16,00 | 0 | 100 % | 6,6482 ± 0,0810 | — | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: entre 4,85 y 5,34 GiB para los pesos cuantizados de 4 bits según variante, más el proyector de visión BF16 y la caché KV para el contexto configurado.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), con 128 GB de memoria unificada en la configuración medida.
- Otras GPU AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build AMD Preview 1; no hay velocidades publicadas para esos chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor de inferencia para Strix Halo), llama.cpp con `llama-server` parcheado, Lemonade como cliente; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: carga en 2 s; prefill de 1844 a 1951 tok/s; generación de 58,68 a 99,51 tok/s según longitud de prompt; 65,80 tok/s en decodificación con MTP en ROCm0 para STRIX_LEAN.
- No se indica compatibilidad con GPU NVIDIA ni con consumer GPU de otras marcas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| OxCoder-9B-MTP-ROCmFP4 (este) | 9,41 B | 262.144 | GGUF, ROCmFP4/FPX 4 bits con MTP | Apache 2.0 | Optimizado para gfx1151; visión incluida |
| OrionLLM/OxCoder-9B | 9,41 B | 262.144 | BF16 (modelo base) | Apache 2.0 | Sin cabezal MTP; referencia de calidad |
| OxCoder-9B-MTP-ROCmFP4-imatrix | 9,41 B | 262.144 | GGUF, ROCmFP4 imatrix | Apache 2.0 | Mismas tres variantes construidas con matriz de importancia |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las velocidades publicadas corresponden exclusivamente a Strix Halo (gfx1151); para el resto de GPU AMD solo hay una build de vista previa sin métricas.
- La caché de prompts con MTP requiere el parche de servidor incluido en `recipe/patches/`; sin él, según el autor, una build de esta línea ROCmFPX no reutiliza nada mientras el cabezal está cargado.
- La cuantización introduce pérdida de calidad medible: KLD de 0,0857 a 0,0890 frente a BF16 y coincidencia de top-1 de entre el 88,94 % y el 89,31 %.
- La variante COHERENT tiene menor perplejidad relativa (×0,9986) pero también menor velocidad de prefill (803 tok/s frente a 898-899) y de decodificación en ROCm0 (57,40 tok/s).
- El recuento de parámetros figura como no verificado por la plataforma; el dato de 9.409.813.744 procede de la model card del autor.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe concreta.
- El modo de pensamiento está desactivado por defecto en el comando de ejemplo y debe habilitarse por petición.
- Los resultados de tool calling (7/8) indican que una de cada ocho llamadas no se completó correctamente en las pruebas del autor, lo que exige validación en producción.
- El repositorio no incluye benchmarks estándar de razonamiento o código; las métricas disponibles son de velocidad, perplejidad y divergencia KL.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros (ROCmFPX, llama.cpp/ggml con licencia MIT) deben respetarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/OrionLLM/OxCoder-9B
- Variante imatrix: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
