# 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2

## Resumen

Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2 es un retrofit del modelo multimodal Muse-Glimmer-1.5-30B-INT4 de Meta Superintelligence Labs, publicado por Altena Works (usuario 4ltena en Hugging Face). Sobre un backbone denso de transformer causal de unos 29,6B parámetros con encoder visual ViT-G/14, añade la arquitectura de memoria jerárquica Noesis-Halo v2, que sustituye el crecimiento ilimitado de la caché KV por un estado de tamano fijo.

El problema que resuelve es el coste de memoria en contextos largos: con 13 capas globales NoPE, la caché KV en BF16 a 1M de tokens ocuparía unos 13,0 GiB; Noesis-Halo v2 la comprime a 101,20 MiB fijos en GPU (132x de compresion) con 0 B de crecimiento entre 4K, 64K y 1M+ tokens. Los pesos del backbone INT4 permanecen bit-idénticos al modelo base (verificado por SHA-256), de modo que el retrofit solo añade un adaptador de 2,1M parámetros (8,21 MiB).

Es relevante porque demuestra inferencia hibrida fuera de nucleo en una unica GPU de consumo de 16 GB (RTX 5070 Ti, pico de 12,528 GiB con 34 de 52 capas empaquetadas en GPU), sin volcar a disco (0 B de spill), con soporte multilingue (ingles y japones) y licencia MIT para las adiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso + encoder de percepcion ViT-G/14; 52 capas (39 locales SWA-2048 + 13 globales NoPE en las capas 3, 7, ..., 51); GQA 32Q/2KV, d_h = 128, d_model = 6656 |
| Parametros totales | ~29,6B (backbone) + 2.146.305 (adaptador de topic gist) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como cifra oficial; se reporta funcionamiento estable de 4K a 64K y 1M+ con memoria fija (0 B de crecimiento) |
| Tipos de cuantizacion | INT4 fraccional nativo (group_size = 256, escalas/ceros FP16); Q4_1 en la variante GGUF |
| Idiomas soportados | en, ja, multilingue |
| Licencia | MIT para las adiciones Noesis-Halo y el paquete derivado; pesos base bajo Apache-2.0 y USAGE_POLICY.md |
| Formato de pesos | safetensors (4 shards, ~14,4 GB de repo); GGUF Q4_1 en repositorio aparte |

## Arquitectura y entrenamiento

El backbone es un transformer causal denso con un patron hibrido de atencion: 39 capas usan atencion local con ventana deslizante de 2048 tokens y 13 capas globales sin positional encoding (NoPE) situadas en las capas 3, 7, ..., 51, con atencion agrupada de 32 cabezas de consulta y 2 de clave/valor. La cuantizacion es INT4 fraccional nativa con group_size = 256, resultado de un proceso de quantization-aware training (QAT). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

El retrofit Noesis-Halo v2 añade una memoria jerarquica de coste O(1) estricto sin modificar los pesos del backbone: un escritorio GPU fijo de 101,20 MiB (97,56 MiB de KV mas 3,63 MiB de mascara compartida) con estructura [Sink(4) | Recall(512) | RecentRing(1024)] aplicada a las 13 capas globales, y un banco en RAM de 301,46 MiB con 2.048 bloques (R/M/L/D), un diccionario de 16.384 claves y 256 episodios, sin crecimiento ni volcado a disco. Incluye cuantizacion jerarquica asimetrica (claves INT8 por canal, valores INT8 por token), engrosamiento de RoPE en FP32 alineado por fase, preservacion exacta de multiplicidad con +log(m_r) tras softcap y un encoder de topic gist (noesis_halo.safetensors, 2.146.305 parametros, d_gist = 256) entrenado solo con texto general (WikiText-2 y texto web/tecnico), sin datos de dialogos ni benchmarks de QA. Respecto a v1 añade abstencion por intercambio contrafactual en lenguaje natural, proteccion de codigo reemplazado, durabilidad temporal de dialogos multiturno de mas de 100 MiB y mejor recuerdo entre sesiones.

## Capacidades

- Generacion de texto y razonamiento conversacional multiturno.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el encoder ViT-G/14.
- Memoria de contexto largo con coste constante: 4K, 64K y 1M+ tokens sin crecimiento de KV.
- Recuerdo entre sesiones y durabilidad temporal de dialogos de mas de 100 MiB (mejora de v2).
- Abstencion por intercambio contrafactual en lenguaje natural y proteccion frente a codigo obsoleto.
- Multilingue: ingles, japones y cobertura multilingue general declarada.
- Soporte de endpoints compatibles segun las etiquetas del repositorio.
- No se menciona soporte de tool calling, function calling, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Asistencia sobre documentos extensos: el modelo puede procesar manuales o expedientes de cientos de miles de tokens manteniendo la cache KV en 101,20 MiB en GPU, lo que permite consultas sobre el documento completo en una GPU de consumo.
- Analisis de imagenes con contexto largo: al combinar el encoder ViT-G/14 con memoria fija, sirve para revisar capturas, diagramas o paginas escaneadas junto a un historial extenso de conversacion.
- Agentes conversacionales de larga duracion: la durabilidad temporal de dialogos de mas de 100 MiB y el recuerdo entre sesiones (256 episodios en el banco de RAM) permiten mantener estado de usuario sin reiniciar la sesion.
- Atencion al cliente bilingue en ingles y japones: la cobertura de ambos idiomas y el historial multiturno encajan con soporte tecnico que requiere recordar interacciones previas.
- Edicion de codigo con proteccion de versiones: la abstencion contrafactual y la proteccion de codigo reemplazado de v2 reducen el riesgo de que el modelo revierta a fragmentos obsoletos en tareas de refactorizacion.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: la inferencia hibrida fuera de nucleo verificada en una RTX 5070 Ti permite ejecutar un modelo de 30B en hardware de consumo sin volcado a disco.
- Prototipado de investigacion sobre memorias externas para LLM: el paquete 0-bit sobre el backbone y la verificacion SHA-256 hacen de este checkpoint una base reproducible para comparar esquemas de memoria jerarquica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe tecnico del repositorio Altena-Works/Noesis-Halo (docs/technical_report.md, en japones) para los benchmarks completos de v2 entre modelos de 0.5B y 30B; los datos concretos de dichos benchmarks no figuran en la informacion proporcionada.

## Requisitos de hardware

- Repo de pesos: ~14,4 GB en safetensors (backbone INT4 fraccional en 4 shards) mas 8,21 MiB del adaptador noesis_halo.safetensors.
- VRAM verificada: inferencia hibrida fuera de nucleo con pico de 12,528 GiB en una unica RTX 5070 Ti de 16 GB, con 34 de 52 capas empaquetadas en GPU.
- Memoria de trabajo fija: 101,20 MiB de escritorio GPU (97,56 MiB de KV) y 301,46 MiB de banco en RAM, con 0 B de crecimiento y 0 B de volcado a disco.
- GPU de consumo: cabe en tarjetas de 16 GB como la RTX 5070 Ti citada; para tarjetas de 12 GB o menos no hay datos verificados en la informacion disponible.
- GPU de centro de datos: no disponible; no se reportan pruebas en A100, H100 u otras.
- Opciones de despliegue: transformers (libreria declarada), variante GGUF Q4_1 del repositorio 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF y motor opcional llama.cpp-noesis (C++17 / CUDA / GGUF). El detalle de compatibilidad con vLLM, Ollama o TGI no esta disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2 | ~29,6B + 2,1M adaptador | 4K a 1M+ con memoria fija | 101,20 MiB KV GPU + 301,46 MiB RAM | MIT (adiciones) / Apache-2.0 (base) | Hugging Face, 122 descargas |
| Muse-Glimmer-1.5-30B-INT4 (base) | ~29,6B | no disponible | 13,0 GiB KV en BF16 a 1M en 13 capas globales | Apache-2.0 + USAGE_POLICY | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-INT4-noesis-halo (v1) | ~29,6B + adaptador | no disponible | no disponible | MIT (adiciones) | Hugging Face (4ltena) |
| Otras alternativas de 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

Rendimiento: no se dispone de cifras comparativas de benchmarks en la informacion proporcionada. La ventaja documentada frente al base es unicamente de memoria: 132x de compresion de la cache KV global y 0 B de crecimiento con la longitud.

## Limitaciones y advertencias

- Sesgos: no se reportan evaluaciones de sesgo en la informacion disponible; el adaptador de topic gist se entreno solo con texto general (WikiText-2 y texto web/tecnico), sin datos de dialogos.
- Alucinacion: no hay datos de evaluación de tasas de alucinacion; la memoria comprimida y cuantizada (claves INT8 por canal, valores INT8 por token) introduce perdida de informacion en el recuerdo a largo plazo que el autor describe como "boundaries conocidos" en su informe.
- Contexto e idioma: la longitud de contexto oficial no esta publicada; la cobertura de idiomas declarada se limita a ingles, japones y "multilingue" sin lista de idiomas verificada, por lo que el rendimiento en castellano no esta acreditado.
- Licencia: las adiciones Noesis-Halo y el paquete derivado son MIT, pero los pesos base siguen bajo Apache-2.0 sujetos a USAGE_POLICY.md; hay que revisar ese documento antes de uso comercial.
- Produccion: el proyecto es un retrofit de terceros (Altena Works) con 122 descargas y 0 likes, no una version oficial de Meta; el motor llama.cpp-noesis es opcional y la integracion con servidores de inferencia estandar no esta documentada.
- Hardware: el rendimiento verificado es con inferencia hibrida fuera de nucleo en una RTX 5070 Ti de 16 GB; no hay datos de latencia ni throughput para dimensionar despliegues de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Version GGUF Q4_1: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF
- Version anterior v1: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo
- Implementacion y runtime Noesis-Halo: https://github.com/Altena-Works/Noesis-Halo
- Informe tecnico: https://github.com/Altena-Works/Noesis-Halo/blob/main/docs/technical_report.md
- Motor de inferencia llama.cpp-noesis: https://github.com/Altena-Works/llama.cpp-noesis
- Verificacion de integridad 0-bit: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/noesis_halo_verification.json
- Licencia MIT: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/LICENSE
- Licencia Apache-2.0 del base: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/LICENSE-APACHE-2.0
- Politica de uso: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2/blob/main/USAGE_POLICY.md
