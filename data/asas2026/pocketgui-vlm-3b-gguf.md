# asas2026/PocketGUI-VLM-3B-GGUF

## Resumen

PocketGUI-VLM-3B-GGUF es un ajuste fino multimodal orientado a la automatizacion de interfaces graficas (GUI grounding) en dispositivos Android, desarrollado por el usuario asas2026 sobre la base de Qwen2.5-VL-3B-Instruct. El modelo resuelve el problema de localizar y accionar controles de interfaz a partir de una captura de pantalla y una instruccion en lenguaje natural, devolviendo coordenadas normalizadas en el rango [0, 1000] junto con un JSON de accion. Su relevancia radica en que esta empaquetado en formato GGUF mixto para ejecutarse integramente en el dispositivo (on-device) con llama.cpp, sin necesidad de root y sin enviar capturas a la nube.

La arquitectura subyacente es la de Qwen2.5-VL: un transformer multimodal con un codificador visual y un proyector multimodal que alimentan un backbone de lenguaje de 3.000 millones de parametros. El ajuste fino se realizo en dos etapas sobre el subconjunto `mobile_domain` del dataset OS-Atlas, con QLoRA SFT seguido de GRPO.

El modelo esta pensado para prototipado de agentes de telefono y automatizacion local con garantias de privacidad. Su contexto efectivo de trabajo es reducido (2048-4096 tokens en los ejemplos de despliegue) y el soporte de idiomas declarado se limita a chino e ingles, lo que condiciona su uso en castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL: codificador visual + proyector multimodal + backbone de lenguaje) |
| Parametros totales | 3B (backbone de lenguaje); el codificador visual y el proyector se distribuyen en un archivo separado `mmproj-f16.gguf` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048-4096 tokens en los ejemplos de despliegue (no se especifica el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M (4 bits) para el backbone; FP16 para el proyector multimodal (`mmproj-f16.gguf`) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`pocketgui-3b-q4_k_m.gguf` 1,80 GiB; `mmproj-f16.gguf` 1,25 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal que procesa la imagen de pantalla mediante un codificador visual, la proyecta al espacio del modelo de lenguaje y genera la respuesta autoregressivamente. El ajuste fino se realizo con `ms-swift` en dos etapas: primero un QLoRA SFT de 2 epocas con `lora_rank=16`, `lora_alpha=32` y `MAX_PIXELS=301056` (aproximadamente 384 tokens visuales), y despues un entrenamiento GRPO de 750 pasos. El dataset empleado es el subconjunto `mobile_domain` de `OS-Copilot/OS-Atlas-data` (tareas `widget_captioning` y `ricosca`), limpiado y dividido con agrupacion a nivel de imagen para evitar solapamiento de capturas: 4.000 muestras de SFT, 1.500 de GRPO y 400 de evaluacion.

La innovacion principal es el formato de salida estructurado en dos bloques: un bloque de razonamiento con etiquetas think seguido de un bloque `<answer>` con JSON estricto de accion y coordenadas normalizadas enteras en [0, 1000]. El empaquetado GGUF mixto separa el backbone cuantizado a 4 bits del proyector visual en FP16, decision orientada a preservar la precision de regresion de coordenadas dentro del presupuesto de RAM movil.

## Capacidades

- Localizacion de elementos de interfaz (GUI grounding) a partir de capturas de pantalla y una instruccion textual.
- Generacion de acciones estructuradas en JSON con coordenadas normalizadas (`{"action": "click", "point": [x, y]}`).
- Razonamiento breve previo a la accion mediante etiquetas think.
- Comprension de capturas de pantalla de Android (widgets, texto en pantalla, disposicion de elementos).
- Soporte de instrucciones en chino e ingles.
- Ejecucion on-device con llama.cpp (`llama-mtmd-cli` y `llama-server`).
- Integracion con `uiautomator` para ajuste del punto al centro del bounding box (segun el repositorio del autor).
- No se declara soporte de tool calling generico, agentes multi-paso ni audio.

## Casos de uso

- Automatizacion de pruebas de UI en Android: el modelo localiza controles por descripcion textual sobre capturas reales y devuelve coordenadas, lo que permite generar scripts de interaccion sin selectores fragiles.
- Prototipado de asistentes de accesibilidad: un usuario describe verbalmente el control que quiere pulsar y el modelo devuelve el punto de la pantalla, ejecutandose localmente para no exponer contenido sensible.
- Agentes de telefono con privacidad estricta: al correr integramente en el dispositivo (pico de RSS de ~2,41 GB en un Snapdragon 8 Gen 2), las capturas no salen del terminal, lo que lo hace adecuado para entornos con requisitos de confidencialidad.
- Investigacion en GUI grounding: sirve como linea base reproducible sobre OS-Atlas Mobile con division a nivel de imagen para comparar tecnicas de SFT y RL.
- Automatizacion de tareas repetitivas en apps concretas: dada una instruccion como "pulsa el boton de ajustes", el modelo devuelve la accion JSON que un script de `uiautomator` puede ejecutar.
- Despliegue embebido sin conectividad: con llama.cpp y cuantizacion Q4_K_M, puede integrarse en aplicaciones Android `arm64-v8a` que necesiten comprension de pantalla sin backend remoto.

## Benchmarks y rendimiento

Evaluacion aislada de 400 muestras sobre OS-Atlas Mobile (division a nivel de imagen):

| Etapa | JSON valido (%) | Precision de accion (%) | Point-in-BBox (%) | Latencia media (L4, ms) |
|---|---|---|---|---|
| Base (zero-shot, etiqueta estricta) | 0,0 | 0,0 | 0,0 | 1313,3 |
| + QLoRA SFT | 100,0 | 100,0 | 71,50 | 2193,9 |
| + GRPO (750 pasos) | 100,0 | 100,0 | 71,25 | 2211,0 |

Perfilado en Xiaomi 13 (Snapdragon 8 Gen 2, solo CPU, `arm64-v8a`):

| Metrica | Valor |
|---|---|
| Pico de RSS | ~2,41 GB |
| Carga en frio (`llama-mtmd-cli`) | ~9,8-12,2 s |
| Codificacion visual (`mtmd batch`, `-t 4`, en frio) | 26,35-30,46 s (hasta 66,65 s por throttling termico en la tercera ejecucion consecutiva) |

El autor indica que la reevaluacion completa con linea base nativa de Qwen2.5-VL, evaluacion del GGUF cuantizado y pruebas pareadas de McNemar esta en curso en la rama `t1-eval-fix` del repositorio.

## Requisitos de hardware

- VRAM/RAM estimada: ~3,05 GiB de pesos en total (1,80 GiB Q4_K_M + 1,25 GiB FP16 del proyector); pico de RSS medido de ~2,41 GB en movil.
- GPU recomendadas: no se especifican; el perfilado publicado es solo CPU. La descarga a GPU Vulkan esta en la hoja de ruta.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090) usando llama.cpp con offload; no se publican cifras de rendimiento en GPU.
- Despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`); compilacion cruzada para Android `arm64-v8a` con NDK r27c y `-march=armv8.2-a+dotprod`.
- Latencia: ~26-30 s por codificacion visual en frio en Snapdragon 8 Gen 2; ~2,2 s de latencia media por muestra en una L4 (GPU de datacenter) segun la tabla de evaluacion.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketGUI-VLM-3B-GGUF | 3B | 2048-4096 en ejemplos | GUI grounding movil on-device | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible en la informacion | VLM generalista | Apache-2.0 | Hugging Face |
| Otros modelos de GUI grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo esta declarado para investigacion y prototipado de automatizacion local; no se documenta su validacion en produccion.
- Soporte de idiomas limitado a chino e ingles; el rendimiento en castellano no esta verificado y los prompts de entrenamiento estan en zh/en.
- El modelo base zero-shot obtiene 0,0 % de JSON valido con etiqueta estricta, lo que indica una fuerte dependencia del formato de prompt exacto de entrenamiento.
- Point-in-BBox de ~71 %: aproximadamente tres de cada diez localizaciones caen fuera del bounding box correcto, insuficiente para automatizacion sin supervision.
- GRPO no mejoro el SFT en la evaluacion publicada (71,25 % frente a 71,50 %), y la reevaluacion completa esta pendiente.
- Latencia alta en movil: la codificacion visual en frio supera los 26 s y el throttling termico puede triplicarla.
- Riesgo de inyeccion de prompt desde el contenido de la pantalla: el autor advierte de tratar el texto en pantalla como datos no confiables, nunca como instrucciones.
- Debe exigirse confirmacion explicita del usuario en operaciones sensibles (pagos, transferencias, borrados, desinstalaciones, mensajeria, ajustes de seguridad).
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero sin garantias del autor.
- No se documentan sesgos especificos ni evaluaciones de alucinacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asas2026/PocketGUI-VLM-3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio GitHub del autor: https://github.com/KBber/PocketGUI-VLM
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset OS-Atlas: `OS-Copilot/OS-Atlas-data` (referenciado en la model card)
