# GuilhermeCBR/Muse-Glimmer-1.5-30B-FITQ-5.55bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-5.55bpw es una cuantización comunitaria, creada por el usuario GuilhermeCBR, del modelo base meta-models/Muse-Glimmer-1.5-30B (familia Muse Glimmer 1.5, atribuida a Meta). No es un lanzamiento oficial de Meta ni cuenta con su respaldo. Utiliza el formato propietario FITQ con cuantización trellis, con una tasa media de 5,55 bits por peso, y está optimizada para ejecutar el modelo completo con contexto largo en una única GPU de 24 GB (target declarado: RTX 3090, arquitectura Ampere).

El problema que resuelve es el de servir un modelo de 30B parámetros con una ventana de contexto de 1.048.576 tokens compartida por hasta cuatro conversaciones simultáneas en hardware de consumo, manteniendo todos los pesos de las capas en memoria de vídeo y dejando unos 4,7 GiB en RAM del sistema (tabla de vocabulario, tablas del drafter y puntos guardados de las conversaciones). El pipeline declarado es image-text-to-text, por lo que el modelo base gestiona texto e imagen.

Su relevancia actual es doble: por un lado, demuestra una asignación no uniforme de bits por capa basada en medición de sensibilidad y velocidad en la tarjeta; por otro, publica métricas de fidelidad frente a BF16 (KL, coincidencia de token más probable y perplejidad) que permiten evaluar la pérdida de calidad de forma cuantitativa en lugar de cualitativa. El repo ocupa 28,4 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse Glimmer 1.5 30B; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible (el nombre indica 30B; los metadatos del Hub declaran 2.772.159.744 elementos de pesos tras la cuantización) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (compartidos por hasta cuatro conversaciones) |
| Tipos de cuantizacion | FITQ con cuantización trellis, 5,55 bpw de media; contexto en fp4 o int8 (modos `--kv-mode fp4 --window-kv int8` y `--kv-mode int8`); activaciones en 8 bits |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | Apache-2.0 (con `USAGE_POLICY.md` de Meta aplicable según el autor) |
| Formato de pesos | GGUF (tag `gguf`) con librería FITQ; también se publican variantes W6 y W8 para vLLM |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base: no se especifica si es un transformer denso, MoE o híbrido, ni se indican capas, dimensiones o mecanismo de atención. Sí se sabe que el pipeline es image-text-to-text, lo que implica soporte multimodal de entrada, y que el contexto alcanza 1.048.576 tokens con almacenamiento de KV comprimido (fp4 o int8 según configuración).

En cuanto al entrenamiento, no hay datos sobre número de tokens ni método de alineación (RLHF/DPO). Los datasets asociados en los metadatos son HuggingFaceFW/fineweb-2 y wikimedia/wikipedia. La innovación técnica destacada de esta build es la asignación de bits no uniforme: cada parte de cada capa se midió por su sensibilidad a la cuantización y por su velocidad en la RTX 3090, de modo que el archivo concentra los bits donde más importan. Además se menciona un drafter DFlash-2 para decodificación especulativa cargado en la misma GPU, y un mecanismo de pesos elásticos (`--elastic-weights`) para alternar entre builds con ambos archivos en disco. La build ocupa 17,2 GiB de VRAM en el peor momento, con 198 MiB libres, y el archivo pesa 21,49 GiB.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 1.048.576 tokens.
- Entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generación de texto largo orientado a sesiones de agente de código (medido en cuatro sesiones cortadas a 61.440 tokens).
- Multilingüe: inglés y portugués de Brasil.
- Compartición de una única ventana de contexto entre hasta cuatro conversaciones simultáneas.
- Decodificación especulativa mediante drafter DFlash-2 en la misma tarjeta.
- Soporte para vLLM mediante las variantes W8 y W6 del mismo autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: cuatro conversaciones concurrentes comparten una ventana de 1.048.576 tokens, lo que permite mantener historiales de sesión muy extensos sin reentrenar ni truncar contexto.
- Agente de código de sesión larga: el autor midió sesiones de agente de 61.440 tokens con fidelidad del 99,42 % de token más probable frente a BF16, por lo que es adecuado para asistentes que editan repositorios extensos en una sola pasada.
- Análisis de documentos extensos: resúmenes y preguntas sobre corpus de cientos de miles de tokens en una única RTX 3090, ajustando `--kv-mode` (fp4 para el máximo contexto, int8 para mayor fidelidad con 573.440 tokens).
- Despliegue local en investigación: evaluación de un modelo de 30B multimodal en hardware Ampere de 24 GB sin infraestructura de centro de datos.
- Procesamiento en portugués de Brasil: casos de análisis de textos en portugués con el idioma medido específicamente en las métricas del autor (coincidencia de token del 96,5 % servido, 97,2 % con contexto en precisión completa).
- Transcripción y descripción de imágenes para flujos de accesibilidad: entra por el pipeline image-text-to-text y puede combinarse con contexto largo para narrar documentos o series de imágenes dentro de un mismo historial.
- Comparación de calidad de cuantizaciones: utilizable como referencia ligera frente a BF16 para proyectos que necesitan decidir entre 5,55 y 6,35 bpw con contexto en fp4 o int8.

## Benchmarks y rendimiento

No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada. El autor sí publica métricas de fidelidad frente a BF16 sobre 48 secuencias retenidas de 4.096 tokens, posición por posición:

| Métrica (frente a BF16) | Este build (5,55 bpw) | FITQ 5,5 bpw público | FITQ 4,5 bpw público | W8 vLLM |
|---|---:|---:|---:|---:|
| Tamaño de archivo | 21,49 GiB | 20,42 GiB | 17,49 GiB | 29,39 GiB |
| Mismo token superior, contexto en fp32 (asistente / texto / PT-BR) | 98,02 % / 97,37 % / 97,16 % | 97,71 % / 96,71 % / 96,41 % | 96,76 % / 94,86 % / 94,52 % | 98,93 % / 98,68 % / 98,50 % |
| Mismo token superior, contexto servido (`--kv-mode fp4`) | 97,58 % / 96,78 % / 96,51 % | 97,40 % / 96,26 % / 95,96 % | 96,45 % / 94,61 % / 94,21 % | n/a |
| KL, contexto en fp32 | 0,0162 / 0,0082 / 0,0139 | 0,0219 / 0,0119 / 0,0206 | 0,0357 / 0,0241 / 0,0360 | 0,0083 / 0,0041 / 0,0079 |
| KL, contexto servido | 0,0255 / 0,0136 / 0,0232 | 0,0280 / 0,0146 / 0,0249 | 0,0416 / 0,0260 / 0,0395 | n/a |
| Perplejidad (cambio %) | +0,1 (ns) / +0,3 / +0,2 (ns) | +0,2 (ns) / +0,1 (ns) / -0,1 (ns) | +0,3 (ns) / +1,0 / +1,0 | +0,1 (ns) / +0,0 (ns) / +0,0 (ns) |

En sesiones de agente de código, el texto generado coincide en token superior con BF16 el 99,42 % de las veces servido (99,59 % con contexto en 8 bits), frente al 99,55 % de los pesos originales con el mismo contexto 4 bits. En la parte no repetitiva, este build obtiene 98,79 % (99,16 % con contexto de 8 bits) frente al 99,09 % de los pesos originales.

## Requisitos de hardware

- VRAM: 17,2 GiB de los 24 GB de una RTX 3090, con 198 MiB libres en el peor momento, y unos 4,7 GiB adicionales en RAM del sistema.
- GPU recomendadas: una RTX 3090 (Ampere, 24 GB). El autor sugiere que en dos tarjetas de 24 GB la build de 6,35 bpw puede mantener el pool completo de 1M en 8 bits. No se dan requisitos para A100, H100 o 4090.
- Cabe en GPU de consumo: sí, en una tarjeta de 24 GB; no se indica compatibilidad con tarjetas de 16 GB o inferiores.
- Opciones de despliegue: motor FITQ propio (librería `fitq`); variantes W6 y W8 del mismo autor para vLLM; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se menciona que la asignación de bits se eligió midiendo la velocidad de cada formato en la tarjeta.
- Compromiso contexto/fidelidad: `--kv-mode fp4 --window-kv int8` da 1.048.576 tokens; `--kv-mode int8` da 573.440 tokens con mejor fidelidad (97,6 % de token superior frente a BF16).

## Comparativa con modelos similares

| Modelo | Tamaño de archivo | Contexto | Fidelidad (mismo token superior, asistente) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este build (FITQ 5,55 bpw) | 21,49 GiB | 1.048.576 (fp4) / 573.440 (int8) | 98,02 % (fp32) / 97,58 % (servido) | Apache-2.0 | Hugging Face, 0 descargas |
| FITQ 6,35 bpw (mismo autor) | 23,86 GiB | 196.608 en 8 bits | 98,39 % | Apache-2.0 | Hugging Face |
| FITQ 5,5 bpw público (karwin7664) | 20,42 GiB | No disponible | 97,71 % | Apache-2.0 | Hugging Face |
| FITQ 4,5 bpw público (karwin7664) | 17,49 GiB | No disponible | 96,76 % | Apache-2.0 | Hugging Face |
| W8 vLLM (mismo autor) | 29,39 GiB | No disponible | 98,93 % | Apache-2.0 | Hugging Face |
| BF16 original (Meta) | 55,46 GiB | No disponible | referencias (100 %) | Apache-2.0 | Hugging Face / Meta |

No se comparan alternativas de otros fabricantes porque la información proporcionada solo incluye builds derivadas del mismo modelo base.

## Limitaciones y advertencias

- Build comunitaria no oficial: no está publicada, respaldada ni afiliada a Meta, según advierte el propio autor.
- Model card truncada en la información disponible: el apartado de métricas y las secciones posteriores quedan cortadas, por lo que pueden faltar advertencias del autor.
- Idiomas limitados a inglés y portugués; la fidelidad en portugués es ligeramente inferior a la del asistente en inglés.
- La cuantización introduce divergencia frente a BF16: KL de 0,0162 (asistente) con contexto en fp32, y de 0,0255 servido con fp4; el modo fp4 añade error sobre el propio modelo.
- Contexto máximo (1.048.576) exige fp4 y sacrifica fidelidad; si no se necesita superar 573.440 tokens, el autor recomienda contexto en 8 bits.
- Riesgo de alucinación: no se evalúa en la información proporcionada; la perplejidad apenas cambia (+0,3 % en texto con contexto en fp32), pero no hay evaluación factual.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 en los pesos, pero el autor indica que se aplica además la política de uso de Meta (`USAGE_POLICY.md`); conviene revisarla antes de uso comercial.
- Sin soporte documentado de tool calling, agentes multi-paso explícitos ni despliegue en vLLM sin usar las variantes W6/W8.
- Hardware objetivo muy concreto (RTX 3090, Ampere, 24 GB); no hay datos de rendimiento en otros aceleradores.
- Cero descargas y cero likes en el momento de la consulta: la build no tiene validación de comunidad.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-FITQ-5.55bpw
- Modelo base: meta-models/Muse-Glimmer-1.5-30B
- Build FITQ 6,35 bpw: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-FITQ-6.35bpw
- Variante W8 para vLLM: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8
- Build FITQ 5,5 bpw pública: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-5.5bpw
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2 y https://huggingface.co/datasets/wikimedia/wikipedia
