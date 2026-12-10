# kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4

## Resumen

ERNIE-5.5-Flash-Preview-WHT128-HLUT4 es una cuantizacion de 4 bits del modelo Baidu ERNIE-5.5-Flash-Preview, publicada por el usuario kapitoshkina-ai bajo licencia Apache 2.0. Se trata de una variante derivada en BF16 y posteriormente comprimida mediante una combinacion de transformada de Walsh-Hadamard de 128 puntos (WHT128) y cuantizacion Lloyd-Max de 4 bits (HLUT4), empaquetada en un formato propietario denominado `bespokeontology-hlut4`. El modelo base es un Mixture-of-Experts (MoE) de la familia ERNIE 5.5 Flash, orientado a generacion de texto en ingles y chino.

La relevancia de esta ficha radica en su caracter inusual: no es un modelo original, sino una redistribucion cuantizada con un aparato de ingenieria muy extenso documentado en la model card (kernels para AMD gfx906, Tenstorrent Blackhole, TPU v6e-8 y NVIDIA Blackwell, junto con decenas de referencias a normas ISO, IEC y NIST). El repositorio ocupa 181,7 GB, lo que sugiere pesos sin comprimir empaquetados junto a artefactos de auditoria. La model card no proporciona especificaciones tecnicas del modelo base (parametros, contexto, datos de entrenamiento), por lo que muchos campos de esta ficha deben marcarse como no disponibles.

El modelo declara soporte de contexto de hasta 1 millon de tokens ("1m-context", "1m-prefill" en los tags) y decodificacion especulativa, pero estos datos provienen unicamente de etiquetas y afirmaciones de la model card del cuantizador, no de documentacion verificable del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) segun tags `moe`, `ernie5_5_moe`; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE, pero sin cifra publicada) |
| Longitud de contexto | 1.000.000 tokens declarados en tags (`1m-context`, `1m-prefill`); no verificado en documentacion del modelo base |
| Tipos de cuantizacion | 4 bits (WHT128 + HLUT4, Lloyd-Max); pesos derivados de BF16 |
| Idiomas soportados | ingles (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | propietario `bespokeontology-hlut4` (libreria `bespokeontology-hlut4`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base ERNIE-5.5-Flash-Preview es, segun las etiquetas, una arquitectura Mixture-of-Experts de Baidu. La model card del cuantizador no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se especifica el numero de expertos, el tamano de las capas ni la dimension oculta.

La innovacion tecnica documentada corresponde a la cuantizacion, no al entrenamiento: los pesos BF16 se transforman mediante una Walsh-Hadamard de 128 puntos antes de aplicar una cuantizacion escalar Lloyd-Max de 4 bits (HLUT4). El autor afirma una divergencia KL de 0,012301 nats respecto al modelo BF16, aunque no se aporta metodologia de medicion. Tambien se mencionan decodificacion especulativa con arbol de dos ramas (M=8), atencion Flash-MLA dispersa sin scratch, fusion de key-shards en 4 vias y un presupuesto de SRAM L1 especifico para Tenstorrent Blackhole P150A. Todo ello corresponde a la implementacion de inferencia, no al modelo en si.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y respuesta a instrucciones (heredado del modelo base, no documentado en detalle).
- Contexto largo declarado de hasta 1 millon de tokens (segun tags, sin verificacion).
- Decodificacion especulativa para acelerar la generacion (implementacion del cuantizador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.
- Inferencia en multiples backends de hardware: AMD gfx906 (ROCm/HIP), Tenstorrent Blackhole P150A, Google TPU v6e-8 (Pallas) y NVIDIA Blackwell (SM120/SM121a), segun la model card.

## Casos de uso

- Despliegue en hardware AMD Instinct MI50 (gfx906): el autor proporciona kernels HIP en C++17 para ejecutar el modelo cuantizado en GPUs AMD antiguas, lo que permite reutilizar aceleradores fuera de soporte oficial en entornos de investigacion.
- Inferencia en Tenstorrent Blackhole P150A: la cuantizacion esta optimizada para el presupuesto de SRAM L1 de este acelerador, adecuada para laboratorios que trabajan con hardware no convencional.
- Procesamiento de documentos largos en chino e ingles: el contexto declarado de 1M tokens permitiria analisis de corpus extensos, aunque la cifra no esta verificada.
- Investigacion sobre cuantizacion de bajo bit: el repositorio sirve como referencia reproducible para estudiar el efecto de WHT128 + Lloyd-Max 4 bits frente a BF16.
- Auditoria de conformidad regulatoria: la model card incluye un `iso-audit-pack/` con mapeos a ISO/IEC 27001, 42001, IEC 62304 y NIST FIPS 205, util para equipos que necesitan documentacion de trazabilidad (aunque el propio modelo no esta certificado).
- Entornos con requisito de zero-egress: el autor declara un perfil de ejecucion sin salida de red, relevante para despliegues en instalaciones aisladas.
- Generacion de texto asistida en produccion bilingue: uso como modelo de texto general en ingles y chino, siempre que se valide la calidad de la cuantizacion de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada por el autor es una divergencia KL de 0,012301 nats respecto a los pesos BF16, sin detalle del conjunto de evaluacion ni del procedimiento.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 181,7 GB, lo que corresponde a los pesos empaquetados; la inferencia en 4 bits requiere un espacio no especificado, pero previsiblemente decenas de GB.
- GPU compatibles segun el autor: AMD Instinct MI50 (gfx906), Tenstorrent Blackhole P150A, Google Cloud TPU v6e-8 y NVIDIA Blackwell SM120/SM121a (RTX PRO 6000, DGX Spark).
- GPU de consumo: no se documenta soporte para RTX 4090 u otras GPUs consumer; el formato propietario no es compatible con llama.cpp ni Ollama.
- Opciones de despliegue: exclusivamente los runtimes C++17 del autor (repositorios `bespokeontology/ernie55-flash-preview-wht128-hlut4`, `-tpu` y `-cuda-spark`). No hay soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-WHT128-HLUT4 | no disponible | 1M declarado | Apache 2.0 | bespokeontology-hlut4 | Hugging Face (este repo) |
| baidu/ERNIE-5.5-Flash-Preview (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas MoE de 4 bits (p. ej. variantes GGUF de modelos abiertos) | variable | variable | variable | GGUF | amplia |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria; la informacion proporcionada no incluye parametros, benchmarks ni contexto del modelo base.

## Limitaciones y advertencias

- La model card no documenta parametros, contexto real, datos de entrenamiento ni evaluaciones del modelo base; la mayor parte de las especificaciones son afirmaciones del cuantizador sin verificacion independiente.
- El formato `bespokeontology-hlut4` es propietario y solo funciona con los runtimes del autor; no es compatible con el ecosistema estandar (transformers, llama.cpp, vLLM).
- La cuantizacion de 4 bits introduce perdida de calidad; la KLD declarada (0,012301 nats) no va acompanada de metodologia reproducible.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser un modelo bilingue en y zh, el rendimiento en castellano es incierto.
- Idioma: solo se declaran ingles y chino; el uso en castellano no esta soportado oficialmente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento regulatorio pese a las multiples referencias normativas de la model card.
- Las afirmaciones de conformidad (ISO, IEC, NIST, legislacion de California) son documentacion aportada por el autor; no constituyen certificaciones del modelo ni del repositorio.
- El repositorio es muy grande (181,7 GB) y su descarga e integracion requieren infraestructura especifica.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Runtime AMD gfx906 / Tenstorrent: https://github.com/bespokeontology/ernie55-flash-preview-wht128-hlut4
- Runtime Google Cloud TPU: https://github.com/bespokeontology/ernie55-flash-preview-tpu
- Runtime NVIDIA Blackwell: https://github.com/bespokeontology/ernie55-flash-preview-cuda-spark
