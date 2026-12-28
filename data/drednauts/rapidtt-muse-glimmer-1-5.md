# Drednauts/rapidtt-muse-glimmer-1.5

## Resumen

RapidTT Muse Glimmer 1.5 30B es una conversión de los pesos del modelo Muse Glimmer 1.5 30B (y su modelo borrador asociado, Muse Glimmer 1.5 30B Assistant) al formato del motor de inferencia RapidTT, desarrollado por Drednauts para el acelerador Tenstorrent Blackhole. No se trata de un modelo nuevo: es una versión cuantizada y reorganizada de los pesos originales de Meta, publicada bajo licencia Apache 2.0.

El problema que resuelve es la ejecución del modelo de 30.000 millones de parámetros sobre hardware Tenstorrent Blackhole, que no es compatible con los formatos de pesos habituales (safetensors ni GGUF). Los ficheros solo pueden leerse con RapidTT, cuyo repositorio se publica en GitHub. La conversión aplica cuantización de bloques en coma flotante a 8 bits en las claves y valores de atención y a 4 bits en el resto de matrices, con un modelo borrador adicional para decodificación especulativa.

El proyecto está en fase alfa (RapidTT v0.1.0-alpha.1), con el formato sujeto a cambios sin aviso y mediciones realizadas en un único tipo de máquina. Es relevante ahora porque permite ejecutar un modelo de 30B en tarjetas Blackhole P150A con opciones de escalado de 1 a 4 tarjetas y de 1 a 2 hosts, con rendimientos medidos de entre 79 y 460 tokens por segundo por usuario.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse Glimmer 1.5 30B), con modelo borrador para decodificación especulativa |
| Parametros totales | 30.000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mide la lectura de entradas de 16k tokens) |
| Tipos de cuantizacion | 8 bits en claves y valores de atención; 4 bits en bloques en coma flotante para el resto de matrices; modelo borrador redondeado al más cercano; embeddings y normas en BF16 o FP32; codificador de imagen a 8 bits con algunas matrices a 5 bits efectivos |
| Idiomas soportados | no disponibles (los textos de calibración incluyen japonés, inglés, chino y otros) |
| Licencia | Apache 2.0, con la política de uso de Meta incluida sin cambios |
| Formato de pesos | Formato propietario de RapidTT (solo legible por RapidTT); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Meta Muse Glimmer 1.5 30B, un transformer de 30.000 millones de parámetros acompañado de un modelo borrador (Muse Glimmer 1.5 30B Assistant) que actúa como draft model para decodificación especulativa. No se dispone de información sobre la composición del dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

La conversión a formato RapidTT aplica cuantización diferenciada: las claves y valores de la atención se mantienen en 8 bits y el resto de matrices se cuantizan a 4 bits en formato de bloques en coma flotante. Las matrices de 4 bits se redondean a partir del conjunto de 8 bits ajustándose a los segundos momentos de sus entradas. Las matrices del modelo borrador se redondean al valor más cercano, y los embeddings y las normas se conservan en BF16 o FP32.

La calibración se realizó con 192.276 tokens de textos que cubren agentes y herramientas, conversaciones (japonés, inglés, chino y otros idiomas), matemáticas, razonamiento, código y documentos largos. El codificador de imagen (vision-5/) se cuantiza a 8 bits, con algunas matrices redondeadas a 5 bits efectivos usando seis imágenes identificadas por su SHA-256 en index.json. El proceso también reordena los pesos para adaptarlos al hardware Blackhole.

Se ofrecen dos niveles de cuantización: standard (21,5 GB por host, KL 0,0191, primera elección coincidente del 93,8 %) y high (36,0 GB por host, KL 0,0011, primera elección coincidente del 98,8 %), medidos frente a las respuestas de los pesos oficiales.

## Capacidades

- Generación de texto, razonamiento, matemáticas y código, inferidas de la composición de los textos de calibración.
- Capacidad multimodal: el repositorio incluye un codificador de imagen (vision-5/) que indica soporte de entrada de imágenes.
- Conversación multiturno, según los datos de calibración de tipo chat.
- Uso de agentes y herramientas (tool calling), según la composición de los textos de calibración de agentes y herramientas.
- Decodificación especulativa mediante el modelo borrador Muse Glimmer 1.5 30B Assistant.
- Soporte multilingüe: los textos de calibración incluyen japonés, inglés, chino y otros idiomas.
- Procesamiento de documentos largos, según la composición de los textos de calibración.

## Casos de uso

- Servicio de generación de texto multiusuario sobre Blackhole: con 1 host y 2 tarjetas en nivel standard, el servidor RapidTT atiende a ocho usuarios simultáneos con 931 tokens por segundo agregados. Adecuado para despliegues en centros de datos con este hardware.
- Procesamiento de documentos largos: la lectura de una entrada de 16k tokens alcanza 5.964 tokens por segundo con una tarjeta y 22.164 tokens por segundo con dos hosts y dos tarjetas cada uno, lo que permite resumir o analizar documentos extensos.
- Agentes con herramientas: los datos de calibración cubren agentes y tool calling, por lo que el modelo puede integrarse en flujos de automatización que requieran invocar herramientas.
- Desarrollo asistido de código: con modelo borrador para decodificación especulativa y calibración en código, puede usarse para generación de código interactiva en entornos con hardware Tenstorrent.
- Investigación en cuantización de bloques: el nivel high conserva el 98,8 % de coincidencias en primera elección frente a los pesos oficiales, útil para experimentos que requieran máxima fidelidad aunque la velocidad sea aproximadamente la mitad.
- Evaluación de rendimiento de RapidTT: las tablas de velocidad publicadas permiten comparar configuraciones de 1 a 4 tarjetas y de 1 a 2 hosts para planificar capacidad.

## Benchmarks y rendimiento

| Configuracion (hosts × tarjetas) | Nivel | 1 persona (tok/s) | 8 personas (tok/s) | Lectura de 16k tokens (tok/s) |
|---|---|---:|---:|---:|
| 1 × 1 | standard | 79 | 465 | 5.964 |
| 1 × 2 | standard | 187 | 931 | 11.672 |
| 1 × 2 | high | 88 | 508 | 6.040 |
| 2 × 2 | standard | 460 | 1.660 | 22.164 |
| 2 × 2 | high | 208 | 979 | 11.776 |

| Nivel | GB (1 host) | GB (2 hosts) | KL | Primera elección coincidente |
|---|---:|---:|---:|---:|
| standard | 21,5 | 21,5 / 21,5 | 0,0191 | 93,8 % |
| high | 36,0 | 36,0 / 36,0 | 0,0011 | 98,8 % |

Las mediciones se realizaron el 2026-12-26 sobre tarjetas Blackhole P150A en equipos con Ryzen 5 7600X y 128 GB de RAM, dos tarjetas por equipo (PCIe Gen5 x16 y Gen4 x4) y dos equipos conectados por enlaces de 800 Gb/s. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 21,5 GB descargados por host para el nivel standard (1 o 2 hosts) y 36,0 GB por host para el nivel high.
- GPU recomendadas: tarjetas Tenstorrent Blackhole P150A. No se indica compatibilidad con GPU Nvidia, AMD u otro hardware.
- Configuración de tarjetas: standard admite 1, 2 o 4 tarjetas; high requiere 2 o 4 tarjetas.
- Hosts: el repositorio ocupa 55,5 GB en total, incluyendo ambos niveles.
- Entorno de pruebas: PC con Ryzen 5 7600X y 128 GB de RAM, dos tarjetas por equipo, enlaces de 800 Gb/s entre hosts.
- Motor de inferencia: exclusivamente RapidTT (v0.1.0-alpha.1 o posterior), distribuido en https://github.com/Drednauts-Engineering/RapidTT. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Instalación: bin/rapidtt get muse-glimmer-1.5:standard --cards 2 (o --cards 4 --host 0/1 en dos hosts) y bin/rapidtt serve muse-glimmer-1.5.
- Latencia y throughput: entre 79 y 460 tokens por segundo por persona según configuración, y hasta 22.164 tokens por segundo en lectura de 16k tokens con dos hosts y dos tarjetas cada uno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| RapidTT Muse Glimmer 1.5 30B | 30.000 M | no disponible | Propietario RapidTT | Apache 2.0 | Tenstorrent Blackhole P150A |
| Muse Glimmer 1.5 30B (original) | 30.000 M | no disponible | Safetensors | Apache 2.0 | GPU convencional (no confirmado) |
| Muse Glimmer 1.5 30B Assistant | no disponible | no disponible | Safetensors | Apache 2.0 | Modelo borrador para decodificación especulativa |

No se dispone de modelos comparables de la misma categoría (formato propietario para Tenstorrent) en la información proporcionada.

## Limitaciones y advertencias

- Versión alfa: RapidTT está en v0.1.0-alpha.1 y el formato de los ficheros puede cambiar sin aviso, obligando a descargar de nuevo los pesos.
- Exclusividad de motor: los pesos solo son legibles por RapidTT; no pueden usarse con vLLM, llama.cpp, Ollama ni otros motores.
- Hardware restringido: solo se ha probado en un tipo de máquina con tarjetas Blackhole P150A; no hay mediciones en otros equipos.
- Uso comercial condicionado: la licencia es Apache 2.0, pero se incluye sin cambios la política de uso de Meta (USAGE_POLICY.md), que prohíbe determinados usos.
- Pesos modificados: los ficheros están cuantizados y reorganizados respecto a los originales, con pérdida de fidelidad medible (KL 0,0191 en standard y 0,0011 en high).
- Textos de calibración no publicados: los 192.276 tokens usados incluyen registros de conversaciones que no se han hecho públicos, lo que limita la reproducibilidad de la cuantización.
- Nivel standard recomendado: el nivel high es más fiel pero aproximadamente la mitad de rápido.
- Idiomas y contexto: no se han publicado listas explícitas de idiomas soportados ni la longitud máxima de contexto.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación ni benchmarks estándar para este modelo.
- Sesgos: no se han publicado análisis de sesgos.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta; sin pipeline declarado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Drednauts/rapidtt-muse-glimmer-1.5
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor RapidTT (GitHub): https://github.com/Drednauts-Engineering/RapidTT
- Licencia Apache 2.0 del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Política de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
