# mrsirg97-rgb/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GGUF es una conversión a formato GGUF v3 de los pesos del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario mrsirg97-rgb. Se trata de un modelo de arquitectura MoE (Mezcla de Expertos) con 422,1 mil millones de parámetros totales y 24,1 mil millones activos por token, diseñado para ejecutarse con el runtime libosmos (v0.32.1 o superior), no con llama.cpp ni Ollama.

La relevancia de esta ficha radica en que el paquete no es una simple cuantización: incluye perfiles de residencia de expertos (osmos-picks.bin) calibrados para maximizar el rendimiento en memoria limitada, overlays opcionales de cuantización para capas densas (Q5_K y Q8_0) y un proyector de visión Pixtral de 30 capas. El modelo soporta un contexto nativo de 1 millón de tokens y está orientado a despliegue en hardware AMD Strix Halo con 128 GB de memoria unificada.

El autor no ha publicado información sobre el pipeline, los idiomas soportados ni el número de descargas (0 descargas y 0 likes en el momento de la consulta), lo que indica que se trata de una publicación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), `general.architecture = "mistral5"`, 52 bloques, 512 expertos enrutados x 12 activos |
| Parametros totales | 422,1 mil millones |
| Parametros activos | 24,1 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M nativo); pool KV paginado compartido de 8,86 GiB |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (atención y compartidos), BF16 (GDP, densas, latentes, lm_head); overlays opcionales Q5_K/Q5_KR y Q8_0 para capas densas |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", pertenece a Mistral AI) |
| Formato de pesos | GGUF v3 (8 ficheros de 237,36 GiB en total), más overlays y proyector de visión en GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE de tipo transformer con 52 bloques, 512 expertos enrutados y 12 expertos activos por token. La conversión GGUF preserva los pesos originales sin pérdida: los expertos enrutados se mantienen en MXFP4 (206,4 GiB), las capas de atención y compartidas en MXFP8, y las capas GDP, densas, latentes y lm_head en BF16. El tokenizador es Tekken v15 con un vocabulario de 262.144 tokens. Incluye además un drafter MTP (Multi-Token Prediction) integrado para decodificación especulativa, y un proyector de visión Pixtral de 30 capas en BF16 (3,16 GiB).

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica principal de esta publicación es el sistema de residencia de expertos: el fichero osmos-picks.bin contiene un perfil de frecuencias de activación (37 x 512 contadores uint64) calibrado sobre 15.600 prompts y 256 tokens de decodificación con rondas MTP de 3 pasos. Con un 43% de residencia en VRAM se cubre el 86,7% de las selecciones de expertos del tronco y el 96,7% de las selecciones del drafter MTP. Los overlays de cuantización de capas densas reducen el uso de VRAM (18,26 GiB con Q5_K, 13,05 GiB con Q8_0) a cambio de una divergencia KL mínima (0,0160 y 0,0041 respectivamente frente a BF16 sin pérdida).

## Capacidades

- Generación de texto y razonamiento con contexto nativo de 1 millón de tokens.
- Capacidades de visión mediante el proyector Pixtral 30L (opción `--vision`).
- Decodificación especulativa con drafter MTP integrado, con determinismo de 0 ULP y 0 diferencias de tokens entre generación simple y con draft.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el contexto de 1M y el MTP lo hacen viable.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.
- Cuantización selectiva de capas densas con overlays Q5_K y Q8_0 sin tocar los expertos enrutados.

## Casos de uso

- Sesiones de programación de larga duración: el benchmark del autor muestra sesiones de coding de 5.980 tokens de prefill con TTFT de 182 tok/s y decodificación de 10,7 tok/s (drafted) en Strix Halo 128 GB con overlay Q5_K. Adecuado para asistentes de código que mantienen contexto extenso.
- Análisis de documentos extensos: el contexto nativo de 1.048.576 tokens permite procesar libros completos, bases de código o expedientes legales sin truncamiento.
- Atención al cliente multi-turno: la ventana de 1M tokens y el pool KV paginado de 8,86 GiB permiten mantener historiales muy largos con coste de memoria controlado.
- Procesamiento de imagen y texto combinados: el proyector Pixtral 30L habilita tareas de visión como descripción de capturas, extracción de información de documentos escaneados o análisis de diagramas.
- Despliegue en hardware de memoria unificada: el perfil osmos-picks.bin está calibrado específicamente para AMD Strix Halo de 128 GB, lo que permite ejecutar un modelo de 422B en un equipo de escritorio con 40,9 GiB de RAM mínima (overlay Q5_K, contexto 1M).
- Investigación sobre cuantización y residencia de expertos: el paquete incluye métricas KLD, dPPL y tasas de acierto que sirven como referencia reproducible para estudiar el compromiso entre precisión y memoria en MoE.
- Generación de código en pipelines con contexto masivo: la decodificación especulativa MTP y el determinismo 0-ULP facilitan la integración en flujos reproducibles de CI/CD.

## Benchmarks y rendimiento

Datos publicados por el autor en AMD Strix Halo 128 GB (`gfx1151`, libosmos v0.32.1), contexto de 1M tokens, 108 GiB auto-fit:

| Variante | KLD vs BF16 | RAM mínima (1M ctx) | Residencia @ 108 GiB | Sesión coding (drafted / plain) | TTFT 5.980 tok | Decode 2K S=1/2/4 drafted | Decode 2K S=1/2/4 plain |
|---|---:|---:|---:|---:|---:|---:|---:|
| Lossless + Q5_K (Q5_KR) | 0,0160 (dPPL -0,006) | 40,9 GiB | 42,4% (86,7% hit) | 10,7 / 9,4 tok/s (177,1 s) | 182,0 tok/s (32,9 s) | 9,6 / 11,0 / 11,6 tok/s | 8,6 / 11,3 / 12,7 tok/s |
| Lossless + Q8_0 overlay | 0,0041 (dPPL -0,001) | 45,9 GiB | 39,8% (84,4% hit) | 10,1 / 8,1 tok/s (198,0 s) | 150,9 tok/s* | 9,0 / 10,2 / 11,3 tok/s | 7,7 / 10,1 / 12,5 tok/s |
| Lossless | 0,0000 | 58,9 GiB | 33,2% (78,4% hit) | 7,4 / 5,5 tok/s (237,9 s) | 136,8 tok/s* | 6,1 / 7,4 / 7,6 tok/s | 5,1 / 7,2 / 8,1 tok/s |

*Las sesiones de coding con Q8_0 y Lossless se midieron antes de añadir la lectura anticipada de routers en prefill (`hip_m5_ahead.c`), que elevó el TTFT de `--q5k-dense` de 145,9 a 182,0 tok/s (+24,8%). La KLD se midió sobre 512 tokens con el vocabulario completo de 262.144 tokens de Tekken v15 frente a logits de referencia BF16 sin pérdida.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia con contexto de 1M tokens: 40,9 GiB (overlay Q5_K), 45,9 GiB (overlay Q8_0) y 58,9 GiB (sin pérdida).
- GPU recomendadas: AMD Strix Halo de 128 GB (gfx1151) es el hardware de referencia del autor. No hay datos para NVIDIA A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos publicados para RTX 4090 u otras GPU de consumo; el modelo requiere 237,36 GiB en disco y decenas de GiB de memoria para el contexto de 1M.
- Opciones de despliegue: exclusivamente libosmos v0.32.1 o superior (comando `osmos_install.py nemochonk-flash`). No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: TTFT de 182,0 tok/s (5.980 tokens, overlay Q5_K), decodificación de 8,6 a 12,7 tok/s en contexto de 2K según configuración S=1/2/4, y 10,7 tok/s en sesión de coding con drafted.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview sería el único punto de comparación directo, pero no se han publicado sus especificaciones ni benchmarks en la información disponible.

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-GGUF | 422,1B / 24,1B | 1M | mistral-5-ecosystem-open-weight-license | GGUF vía libosmos |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B (según ficha) | 1M (según ficha) | mistral-5-ecosystem-open-weight-license | Pesos originales en Hugging Face |
| Alternativas de misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; los benchmarks publicados miden divergencia de logits (KLD) frente a BF16, no calidad factual.
- Limitaciones de contexto o idioma: el contexto de 1M es nativo, pero los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y pertenece a Mistral AI; es necesario revisar el fichero LICENSE.md antes de cualquier uso comercial.
- Dependencia de runtime: el paquete solo funciona con libosmos v0.32.1 o superior; no es portable a llama.cpp, Ollama, vLLM ni TGI.
- Hardware de referencia limitado: los benchmarks se han medido únicamente en AMD Strix Halo 128 GB; no hay datos para GPU NVIDIA.
- Los overlays Q5_K y Q8_0 introducen divergencia numérica (KLD 0,0160 y 0,0041) frente a BF16 sin pérdida; para aplicaciones sensibles a la precisión debe usarse la variante sin pérdida.
- Publicación con 0 descargas y 0 likes: no hay validación comunitaria independiente de los resultados.
- El perfil osmos-picks.bin está calibrado para un hardware y una carga concretos; su eficacia puede degradarse en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/mrsirg97-rgb/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio libosmos: https://github.com/mrsirg97-rgb/libosmos
- Script de conversión: https://github.com/mrsirg97-rgb/libosmos/blob/main/tools/convert/m5_gguf.py
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
