# aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF

## Resumen

Ternberry-Qwen4-35B-A3B-Ternary-GGUF es una cuantizacion ternaria (formato PTQ1_S de PrismML, sobre una base rotada de Hadamard) de un modelo MoE Qwen4 de 35B de parametros totales y 3B activos, distribuida por el usuario aidevgen. El repositorio ocupa 17,3 GB y su proposito principal es ejecutar un modelo MoE de gran tamano en CPU (o en GPU de gama media), sacrificando algo de fidelidad frente al modelo base a cambio de reducir el peso en disco y en memoria.

El modelo no es ejecutable con llama.cpp estandar ni con ik_llama.cpp: requiere el motor propietario aidevgen engine v1.2.2 o superior (recomendado v1.2.4), que anade soporte para el tipo de cuantizacion ternaria y la transformacion de activaciones asociada. Incluye incorporado un cabezal de decodificacion especulativa MTP (bloque `blk.40`, Q4_K), por lo que no necesita descargar un drafter externo.

Su relevancia actual reside en que demuestra una via practica de inferencia local de modelos MoE grandes con cuantizacion de muy baja precision (ternaria) apoyada en aceleracion por decodificacion especulativa y kernels optimizados, con velocidades medidas de 24,6-28,7 tok/s en CPU (Ryzen 9 5900X) y 68-70 tok/s en una RTX 3060 de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos) Qwen4, con cabezal MTP de decodificacion especulativa; expertos enuritados en cuantizacion ternaria PTQ1_S sobre base rotada de Hadamard |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun la denominacion A3B del modelo) |
| Longitud de contexto | 8192 tokens en la configuracion de ejemplo del autor (`-c 8192`); no se documenta la longitud maxima nativa |
| Tipos de cuantizacion | Ternaria PTQ1_S (expertos enrutados) + Q4_K (cabezal MTP incorporado); GGUF con `imatrix` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (repo de 17,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia Qwen4, con 56.376.690.560 parametros almacenados en los metadatos del Hub y una denominacion comercial de 35B-A3B (35B totales, 3B activos). La innovacion tecnica clave es la cuantizacion ternaria de los expertos enrutados en formato PTQ1_S de PrismML dentro de una base rotada de Hadamard; el motor aidevgen detecta esta metadata y activa automaticamente la ruta ternaria y la transformacion de activaciones. Se aplica tambien `imatrix` para calibrar la cuantizacion.

Incluye un cabezal de decodificacion especulativa MTP incorporado en la parte 1 del repositorio (bloque `blk.40`, cuantizacion Q4_K), procedente de una version actualizada de Unsloth del cabezal MTP de Qwen4 con fecha 2026-12-07. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion figura como no disponible. La perdida de calidad introducida por la cuantizacion se cuantifica como una divergencia KL de 0,586 frente al modelo base, notablemente superior a la del modelo Durian de la misma familia (0,201).

## Capacidades

- Generacion de texto conversacional en ingles (`conversational`, `text-generation`).
- Razonamiento y respuesta multi-turno mediante el servidor compatible con OpenAI del motor aidevgen (`--jinja`, `--cors-origins`).
- Decodificacion especulativa con cabezal MTP integrado (`--spec-type draft-mtp`, hasta 3 tokens de borrador).
- Inferencia en CPU, GPU NVIDIA o modo hibrido (`--where cpu`, `gpu`, `hybrid`).
- Ejecucion con memoria insuficiente: el modelo no necesita residir completamente en RAM; el tamano de memoria determina la velocidad, no la viabilidad.
- Ajuste de perfiles de calidad/velocidad (`--dld-profile exact_fast`, `balanced`) y controles de muestreo especulativo (`--spec-draft-p-min`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo sin GPU: gracias al motor aidevgen y a la cuantizacion ternaria, el modelo se sirve con unos 13,5 GB de RAM solo del modelo y 24,6-28,7 tok/s en un Ryzen 9 5900X.
- Despliegue en PC con GPU de gama media: en una RTX 3060 de 12 GB alcanza 68-70 tok/s, lo que permite atender peticiones interactivas a traves del endpoint HTTP local (`llama-server.exe --port 8080`).
- Prototipado de aplicaciones de chat en entornos aislados: el servidor expone una API compatible con OpenAI y con CORS configurado para `localhost`, adecuado para integrarse con frontales web en desarrollo.
- Evaluacion de la precision de decodificacion especulativa: el cabezal MTP integrado y los parametros `--spec-draft-n-min/max` y `--spec-draft-p-min` permiten medir el impacto del borrador en latencia y fidelidad.
- Investigacion sobre cuantizacion ternaria en MoE: el repositorio publica la divergencia KL (0,586) frente al base, util como referencia para estudios comparativos de PTQ1_S y base rotada de Hadamard frente a otras tecnicas.
- Ejecucion en maquinas con menos RAM que el peso del modelo: al leer parte de los pesos desde disco, el modelo sigue siendo operativo, lo que facilita pruebas en portatiles con 16 GB o incluso menos.
- Inferencia hibrida CPU+GPU en servidores pequenos: el parametro `--where hybrid` reparte la carga y permite aprovechar VRAM parcial junto con RAM del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente metricas propias de calidad y velocidad:

| Metrica | Valor |
|---|---|
| Divergencia KL frente al modelo base | 0,586 |
| Divergencia KL del modelo Durian (referencia de la familia) | 0,201 |
| Velocidad CPU (Ryzen 9 5900X, 64 GB RAM), comando rapido sin `exact_fast` | 24,6-24,8 tok/s |
| Velocidad CPU con `--dld-profile balanced` | 26,7-28,7 tok/s |
| Velocidad GPU (RTX 3060 12 GB), v1.2.3 y comando GPU | 68-70 tok/s |
| Tamano de descarga | 17,3 GB |
| RAM maxima en CPU, solo modelo | ~13,5 GB |
| RAM maxima en CPU, total con Windows en ejecucion | ~17-17,6 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica un calculo equivalente al de un modelo denso; el repo pesa 17,3 GB y puede ejecutarse integramente en CPU. En GPU, el autor valida una RTX 3060 de 12 GB con rendimiento de 68-70 tok/s, lo que sugiere reparto entre VRAM y memoria del sistema en GPU de gama media.
- GPU recomendadas: RTX 3060 12 GB como minimo verificado; no se publican mediciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, con 12 GB de VRAM verificados (RTX 3060). No se confirma el comportamiento en tarjetas con menos VRAM.
- RAM necesaria en CPU: aproximadamente 13,5 GB solo del modelo y 17-17,6 GB del total del sistema con Windows; con menos memoria sigue funcionando leyendo parte del peso desde disco.
- Opciones de despliegue: exclusivamente aidevgen engine v1.2.2 o superior (recomendado v1.2.4), con `llama-server.exe` del propio motor. No hay motor de respaldo: llama.cpp estandar, ik_llama.cpp y aplicaciones construidas sobre ellos no reconocen el tipo de cuantizacion ternaria. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput estimados: 24,6-28,7 tok/s en CPU (Ryzen 9 5900X) y 68-70 tok/s en RTX 3060 12 GB; el autor advierte de que otras maquinas daran resultados distintos.
- Nota de version: las versiones desde v1.2.3 son mas rapidas en tarjetas NVIDIA que v1.2.2 segun las pruebas del autor, y la primera descarga del modelo funciona en Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternberry-Qwen4-35B-A3B-Ternary | 56,4B totales / 3B activos | 8192 en la configuracion de ejemplo | KL 0,586 (el menor de la familia) | aidevgen-community-license-1.0 | GGUF, solo aidevgen engine >= 1.2.2 |
| Durian (familia Qwen4-35B-A3B de aidevgen) | misma base Qwen4-35B-A3B | no disponible | KL 0,201 | no disponible | GGUF + motor aidevgen |
| Mango (familia Qwen4-35B-A3B de aidevgen) | misma base Qwen4-35B-A3B | no disponible | no disponible | no disponible | GGUF + motor aidevgen |
| Kiwi (familia Qwen4-35B-A3B de aidevgen) | misma base Qwen4-35B-A3B | no disponible | no disponible | no disponible | GGUF + motor aidevgen |
| Modelo base DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF | no disponible | no disponible | referencia previa a la cuantizacion de este build | no disponible | GGUF |

El rasgo que diferencia a Ternberry dentro de su familia es el tamano (17,3 GB, el archivo mas pequeno de la familia) a cambio de una divergencia KL mas alta. A diferencia de Durian, Mango y Kiwi, Ternberry lleva su cabezal MTP ya incluido y no requiere el paso de descarga del drafter ni `--mtp-override`.

## Limitaciones y advertencias

- Solo habla ingles segun los metadatos (`language: en`); no se declara soporte multilingue.
- La calidad medida frente al modelo base es inferior a la de otros builds de la misma familia: KL 0,586 frente a 0,201 de Durian, lo que implica mayor deriva en las respuestas.
- Dependencia total del motor aidevgen: llama.cpp estandar, ik_llama.cpp y aplicaciones derivadas no pueden cargar el archivo; no existe motor alternativo.
- Requiere una version concreta del motor (v1.2.2 como minimo, v1.2.4 recomendada por ser mas rapida en NVIDIA y por corregir la primera descarga en Linux y el proceso de carga).
- Riesgo de alucinacion: como cualquier modelo conversacional de ese tamano, con una cuantizacion mas agresiva; no se han publicado evaluaciones de fidelidad factual.
- Contexto limitado a 8192 tokens en los comandos de ejemplo; no se documenta una ventana nativa mayor, lo que restringe casos de conversacion muy larga.
- Licencia propietaria comunitaria `aidevgen-community-license-1.0`: las condiciones de uso comercial no aparecen detalladas en la model card; es imprescindible revisar el archivo LICENSE antes de un uso en produccion.
- Las velocidades reportadas proceden de un unico equipo de pruebas y el autor advierte explicitamente de que otras maquinas daran cifras distintas.
- En sistemas con 16 GB de RAM no cabe la carga completa con el sistema operativo en marcha; con menos memoria el modelo depende de lectura desde disco.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento, por lo que no deben asumirse en produccion.
- El repositorio procede de una cuenta de terceros sobre un modelo base tambien de terceros, sin trazabilidad publicada de los datos de entrenamiento ni de las evaluaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Modelo base: https://huggingface.co/DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF
- Motor aidevgen (ultima release): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
