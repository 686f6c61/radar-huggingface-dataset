# Lampadina17/Qwen4-35B-A3B-npu-hub-2bit-ov

## Resumen

Qwen4-35B-A3B-npu-hub-2bit-ov es una conversion no oficial del modelo Qwen4-35B-A3B (Qwen), una arquitectura de mezcla de expertos (MoE) de 35 000 millones de parametros totales y 3000 millones activos, cuantizada a 2 bits en sus capas de expertos y empaquetada para ejecutarse en la NPU integrada de los portatiles con procesador Intel Core Ultra. La publica el usuario Lampadina17 como contribucion comunitaria sin ninguna relacion con Qwen, Intel ni Unsloth.

El problema que resuelve es especifico: ejecutar un MoE de 35B en un portatil con 32 GB de RAM y NPU Intel, donde el grafo de OpenVINO corre en la CPU y el calculo de los expertos se delega a la NPU mediante una operacion personalizada llamada `NpuExperts`. Es relevante porque demuestra que un modelo de esa escala puede caber y funcionar en hardware de consumo no dedicado a GPU, a costa de una degradacion medible de calidad (divergencia KL de 0,45-0,54 frente al original).

No es un modelo estandar de OpenVINO: el formato de pesos `experts.pak` y la operacion custom impiden cargarlo con `optimum-intel`, OpenVINO GenAI u OpenVINO Model Server. Solo funciona con la aplicacion NPU-Hub del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) de Qwen4-35B-A3B, grafo OpenVINO con operacion custom `NpuExperts` |
| Parametros totales | 35B (según la nomenclatura base: 35B totales) |
| Parametros activos | 3B (según la nomenclatura base: A3B) |
| Longitud de contexto | Contexto probado hasta ~5500 tokens; soporta prompts mas largos si la memoria lo permite, no verificado |
| Tipos de cuantizacion | 2 bits en expertos; resto del grafo procedente de la variante int4 de OpenVINO |
| Idiomas soportados | No disponible (texto; se hereda del modelo base, no declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR + `experts.pak` (formato propietario de NPU-Hub) |

## Arquitectura y entrenamiento

El modelo original Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente. Esta conversion no introduce cambios de arquitectura ni fine-tuning: solo cuantiza y reempaqueta pesos.

El proceso de conversion consistio en cuantizar los expertos a 2 bits a partir de los pesos originales (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`) usando la matriz de importancia publicada en `unsloth/Qwen4-35B-A3B-GGUF`. El grafo, los embeddings y el tokenizador se tomaron de `OpenVINO/Qwen4-35B-A3B-int4-ov`, sustituyendo las capas de expertos por la operacion custom `NpuExperts`. Los expertos se almacenan en `experts.pak` y el repositorio incluye un `SHA256SUMS` con las sumas de comprobacion.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento y generacion de codigo heredados del modelo base (evaluados indirectamente con divergeticia KL sobre matematicas, codigo y texto general).
- Capacidades multilingues heredadas del base: no documentadas explicitamente en esta conversion.
- Sin soporte de vision: el componente de vision del modelo original no esta incluido.
- Tool calling: no probado (sin testear por el autor).
- Pensamiento de varios pasos y agentes: inherente al modelo base, no verificado en esta conversion.
- Modo de razonamiento o etiquetas think: no disponible en la model card.

## Casos de uso

- Asistente de chat local en portatil Intel Core Ultra: el modelo corre en CPU+NPU con 32 GB de RAM y ofrece chat via API OpenAI-compatible de NPU-Hub, util para entornos sin GPU dedicada.
- Prototipado de MoE en NPU: sirve como referencia para evaluar el rendimiento de un MoE de 35B con expertos a 2 bits en hardware integrado.
- Generacion de codigo asistida en el editor con NPU-Hub, integrando el servidor local via API OpenAI para autocompletado o explicaciones, siempre que el contexto necesario quepa en el limite probado (~5500 tokens).
- Automatizacion de tareas ligeras de procesamiento de texto en local (resumenes, reescritura) para usuarios con Core Ultra y 32 GB que no quieren depender de la nube.
- Evaluacion de cuantizacion 2-bit: comparar esta variante con las de 4-bit y mix24 del mismo autor para medir el compromiso entre memoria (10 GB vs 18 GB de `experts.pak`) y fidelidad del modelo (KL 0,54 vs 0,21).
- Uso en entornos Windows no soportado: no recomendado; el modelo solo se ha probado en Ubuntu 24.04 con Core Ultra 7 258V.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta divergeticia KL de probabilidades next-token frente al original en muestras pequenas de texto (no es una puntuacion de benchmark):

| Metrica | 2-bit ov | mix24-ov | 4-bit ov |
|---|---|---|---|
| KL matematicas | 0.54 | 0.25 | 0.21 |
| KL codigo | 0.52 | 0.18 | 0.13 |
| KL general | 0.45 | 0.20 | 0.06 |
| Tamano `experts.pak` | 10 GB | 14 GB | 18 GB |
| RAM libre para cargar | ~15 GB | ~19 GB | ~23 GB |

## Requisitos de hardware

- RAM libre estimada para cargar: aproximadamente 15 GB (con `experts.pak` de 10 GB).
- Hardware probado: Core Ultra 7 258V con 32 GB de RAM y Ubuntu 24.04.
- NPUs compatibles: otras NPUs y Windows no han sido probadas.
- VRAM: no aplica; el modelo usa NPU integrada y RAM del sistema, no GPU dedicada.
- Despliegue: exclusivamente NPU-Hub (rama `feat/index-local-models`, compilada con su worker de OpenVINO). No compatible con `optimum-intel`, OpenVINO GenAI ni OpenVINO Model Server.
- Rendimiento aproximado: 4-6 tokens/s generando y ~37 tokens/s leyendo prompt (en el hardware probado). La aplicacion reutiliza la conversacion, por lo que solo se procesa el texto nuevo.

## Comparativa con modelos similares

| Modelo | Expertos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-npu-hub-2bit-ov | 2 bits | ~5500 tokens probados | Apache 2.0 | Hugging Face + NPU-Hub |
| Qwen4-35B-A3B-npu-hub-mix24-ov | 2, 3 y 4 bits | ~5500 tokens probados | Apache 2.0 | Hugging Face + NPU-Hub |
| Qwen4-35B-A3B-npu-hub-4bit-ov | 4 bits | ~5500 tokens probados | Apache 2.0 | Hugging Face + NPU-Hub |
| Qwen/Qwen4-35B-A3B (original) | FP completo | no disponible | Apache 2.0 | Hugging Face |

Alternativas externas (p. ej. Qwen4 enGGUF con llama.cpp u otros MoE para CPU) no estan evaluadas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo OpenVINO estandar: el grafo llama a `NpuExperts` y los expertos estan en `experts.pak`; solo funciona con NPU-Hub.
- No soporta vision; el modulo visual del modelo base no esta incluido.
- Tool calling sin probar; no se garantiza su funcionamiento.
- Contexto probado hasta ~5500 tokens; prompts mas largos no verificados.
- Solo probado en Core Ultra 7 258V con Ubuntu 24.04; Windows y otras NPUs sin validar.
- Calidad degradada respecto al original: KL de 0,45-0,54 en 2-bit es notablemente peor que la variante 4-bit (0,06-0,21).
- Es una conversion no oficial y sin control de calidad por parte de Qwen, Intel ni Unsloth; los datos de rendimiento provienen solo del autor.
- Licencia Apache 2.0 con enlace al licencia del modelo base; uso comercial permitido siempre que se respete la licencia original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario muy limitados.
- Riesgo de alucinacion inherente al modelo base y acentuado por la cuantizacion a 2 bits, especialmente en codigo y matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/Lampadina17/Qwen4-35B-A3B-npu-hub-2bit-ov
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante int4 de OpenVINO: https://huggingface.co/OpenVINO/Qwen4-35B-A3B-int4-ov
- GGUF y matriz de importancia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio NPU-Hub: https://github.com/Lampadina17/NPU-Hub
- Rama con indexado local: https://github.com/Lampadina17/NPU-Hub/tree/feat/index-local-models
