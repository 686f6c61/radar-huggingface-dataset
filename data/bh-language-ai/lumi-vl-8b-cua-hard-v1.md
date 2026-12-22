# BH-Language-AI/lumi-vl-8b-cua-hard-v1

## Resumen

`lumi-vl-8b-cua-hard-v1` es un adaptador LoRA publicado por BH-Language-AI sobre el modelo multimodal Qwen/Qwen3.5-9B, orientado a computer-use agents (CUA) y, en concreto, a la localizacion de elementos de interfaz grafica (GUI grounding) a partir de una instruccion en lenguaje natural y una captura de pantalla. El adaptador se entrena sobre un subconjunto "hard-icon" minado de GroundCUA, centrado en iconos pequenos, barras de herramientas densas e interfaces de tipo CAD, audio o IDE, donde los modelos generalistas suelen fallar.

La propuesta es incremental: no es un modelo nuevo, sino un ajuste fino con LoRA (r=64, alpha=128) que parte del adaptador `BH-Language-AI/lumi-vl-8b-cua` y anade 780.394 filas de entrenamiento con aumentacion por recorte. El resultado declarado por el autor es una mejora de +3,86 puntos porcentuales en ScreenSpot-Pro completo (71,16 % frente a 67,30 %) y de +6,13 pp en el subconjunto de iconos, siempre que se use la politica de zoom en dos pasadas (zoom=pred). El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque el grounding de iconos pequenos es el cuello de botella real de los agentes que operan escritorios y aplicaciones de escritorio, y porque el adaptador se publica con predicciones por item y el script de evaluacion, lo que permite reproducir la comparativa en lugar de fiarse solo de la cifra agregada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-9B (modelo base vision-language, transformer multimodal) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,5 GB en el repo; el modelo base no se detalla) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea BF16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |
| Modelo base | Qwen/Qwen3.5-9B |
| Configuracion LoRA | r=64, alpha=128, dropout 0.05 |
| Modulos objetivo | `.*(q_proj\|k_proj\|v_proj\|o_proj\|gate_proj\|up_proj\|down_proj)$` |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-9B, un modelo multimodal de la familia Qwen3.5 que procesa imagen y texto. El ajuste se aplica con LoRA de rango 64 y alpha 128 sobre las proyecciones de atencion y de las capas feed-forward (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), inicializado a partir del adaptador previo `BH-Language-AI/lumi-vl-8b-cua`. El entrenamiento se realizo en LUMI MI250X (8 GCD por nodo, solo particiones GPU), en BF16, con learning rate 1e-6, batch efectivo de 8 y 480 pasos.

Los datos proceden de un minado "hard-icon" de GroundCUA: 385.785 elementos pequenos unicos (lado menor del bbox <= 32 px o area <= 0,0005 x W x H) duplicados, mas 8.824 filas de replay normal, hasta un total de 780.394 filas sobre 75 aplicaciones. Las capturas son de 2 MP y se aplica aumentacion por recorte con probabilidad 0,5, recortando entre el 15 % y el 35 % alrededor del objetivo y reescalando al tamano original. La innovacion tecnica destacable no esta en la arquitectura sino en el protocolo de inferencia: la politica zoom=pred ejecuta una primera prediccion, recorta el 50 % alrededor del punto predicho, reescala al tamano original y ejecuta una segunda prediccion, mapeando la coordenada final como `x = (x0 + x2 * cw) / W`. Las coordenadas se normalizan en el rango 0-1000.

## Capacidades

- Localizacion de elementos de interfaz grafica (GUI grounding) a partir de una instruccion textual y una captura de pantalla, con salida en coordenadas normalizadas 0-1000.
- Grounding de iconos pequenos y de barras de herramientas densas, incluyendo interfaces de CAD, audio e IDE.
- Soporte de tool calling mediante el esquema oficial de ScreenSpot-Pro: llamada a la funcion `computer_use` con accion `left_click` y coordenada, dentro de etiquetas tool_call.
- Operacion en modo de dos pasadas (zoom=pred) para refinar la prediccion en elementos pequenos.
- Capacidad multimodal imagen-texto heredada del modelo base Qwen/Qwen3.5-9B.
- Generacion con decodificacion greedy en el protocolo de evaluacion publicado.
- Capacidades multilingues limitadas a los idiomas declarados en la model card: bosnio, croata, serbio e ingles.
- No se documentan capacidades de agente multi-paso, planificacion autonoma ni vision general fuera del ambito de grounding de UI.

## Casos de uso

- Automatizacion de escritorio en agentes CUA: el adaptador recibe una instruccion como "klikni na Save" junto a una captura y devuelve la coordenada del boton, lo que permite cerrar el bucle de clic en agentes que operan aplicaciones de escritorio sin API.
- Grounding de iconos en barras de herramientas densas: al haberse entrenado especificamente con elementos de lado menor o igual a 32 px, es adecuado para localizar iconos sin etiqueta textual en suites de oficina, IDEs o herramientas de edicion.
- Automatizacion de pruebas de interfaz (UI testing): integrado en un pipeline de CI/CD, permite generar clics sobre elementos identificados por descripcion en lugar de por selector DOM, util en aplicaciones nativas o de escritorio.
- Asistentes de accesibilidad: traducir una orden verbal a una accion de clic concreta sobre la pantalla, usando el modo zoom=pred para elementos pequenos donde la precision importa.
- Soporte remoto y guiado paso a paso: dado un manual o una pregunta del usuario, localizar el control relevante en la interfaz y devolver su posicion para resaltarlo o ejecutar el clic.
- Automatizacion de flujos en aplicaciones CAD o de audio: el minado de datos incluye explicitamente interfaces CAD, audio e IDE, por lo que el adaptador esta calibrado para controles pequenos y densos propios de estas herramientas.
- Extraccion de coordenadas para postprocesado: al devolver JSON con accion y coordenada normalizada, puede alimentar un orquestador que decida entre clic directo, zoom adicional o escalado a un modelo mayor.

## Benchmarks y rendimiento

Evaluacion interna del autor sobre ScreenSpot-Pro completo (1.581 items: 977 de texto y 604 de icono), con el mismo manifiesto, mismo reparto de shards, decodificacion greedy y puntuacion point-in-bbox inclusiva.

Modo zoom=pred (dos pasadas):

| Modelo | Overall | Texto | Icono |
|---|---:|---:|---:|
| lumi-vl-8b-cua-hard-v1 (prompt oficial de tool call) | 1125/1581 = 71,16 % | 786/977 = 80,45 % | 339/604 = 56,13 % |
| lumi-vl-8b-cua base (prompt nativo tap-JSON) | 1064/1581 = 67,30 % | 762/977 = 77,99 % | 302/604 = 50,00 % |
| Delta | +3,86 pp | +2,46 pp | +6,13 pp |

Modo sin zoom (una sola pasada):

| Modelo | Overall | Texto | Icono |
|---|---:|---:|---:|
| hard adapter (prompt oficial, nozoom) | 1017/1581 = 64,33 % | 738/977 = 75,54 % | 279/604 = 46,19 % |
| base tap (nozoom) | 1023/1581 = 64,71 % | 742/977 = 75,95 % | 281/604 = 46,52 % |

En el subconjunto de 604 iconos aislado, el adaptador hard obtiene 339/604 = 56,13 % frente a 307/604 = 50,83 % del base tap (+5,30 pp). El autor advierte de que la comparativa no es homogenea en formato de prompt: el adaptador hard se entrena y evalua con el prompt oficial de tool call de ScreenSpot-Pro, mientras que el base se evalua con su prompt nativo tap-JSON. La mejora se observa solo con zoom=pred; en una sola pasada el adaptador queda ligeramente por debajo del base (64,33 % frente a 64,71 %). Se trata de una evaluacion interna, no de un resultado de leaderboard de terceros. El modelo insignia de 27B de la misma familia (v39) declara 72,74 % sin zoom y 78,56 % con zoom, con 63,9 % en iconos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El ejemplo de uso carga el modelo base en BF16 con `device_map={"": 0}`; para un modelo de 9B en BF16 el orden de magnitud habitual es de unos 18-20 GB de VRAM, pero el autor no publica la cifra.
- GPU recomendadas: no disponible. El adaptador se entreno en LUMI MI250X (8 GCD por nodo, solo particiones GPU), lo que indica que el entrenamiento se hizo en aceleradores de datacenter AMD.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el ejemplo oficial asume BF16 en una unica GPU.
- Opciones de despliegue: el ejemplo publicado usa `transformers` (`AutoProcessor`, `AutoModelForImageTextToText`) junto con `peft` (`PeftModel.from_pretrained`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Resolucion de imagen: el ejemplo fija `proc.image_processor.max_pixels = 99999999` para trabajar a resolucion nativa (2 MP en entrenamiento, hasta 2-4K en inferencia).
- Latencia y throughput: no disponibles. El modo zoom=pred duplica el coste de inferencia al ejecutar dos pasadas.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | ScreenSpot-Pro overall (zoom) | Icono (zoom) | Licencia |
|---|---|---|---|---|---|---|
| lumi-vl-8b-cua-hard-v1 | Qwen/Qwen3.5-9B + LoRA | No disponible | No disponible | 71,16 % | 56,13 % | Apache 2.0 |
| lumi-vl-8b-cua (base tap) | Qwen/Qwen3.5-9B + LoRA | No disponible | No disponible | 67,30 % | 50,00 % | No disponible en la informacion |
| cua flagship 27B (v39) | No disponible | 27B (segun el nombre) | No disponible | 78,56 % | 63,9 % | No disponible en la informacion |

La comparativa se limita a los modelos de la misma familia publicados por el autor, porque la informacion disponible no incluye resultados de terceros bajo el mismo protocolo. La diferencia principal entre el adaptador hard y el base tap es el subconjunto de entrenamiento (iconos pequenos) y el formato de prompt; frente al flagship de 27B, el adaptador de 9B queda por debajo en ambas metricas (71,16 % frente a 78,56 % overall con zoom).

## Limitaciones y advertencias

- La mejora es exclusiva del modo zoom=pred: en una sola pasada (nozoom) el adaptador hard rinde ligeramente peor que el base (64,33 % frente a 64,71 % overall).
- Diferencia de protocolo de prompt en la evaluacion: el adaptador hard usa el prompt oficial de tool call y el base usa su prompt nativo tap-JSON. La cifra de mejora no es directamente comparable sin tener en cuenta esta asimetria.
- Evaluacion interna del autor, no verificada por un leaderboard de terceros.
- El adaptador esta especializado en grounding de UI; no se documentan capacidades generales de vision, razonamiento o generacion de texto fuera de ese ambito.
- Idiomas declarados limitados a bosnio, croata, serbio e ingles; no hay soporte declarado de espanol.
- Riesgo de alucinacion de coordenadas: el propio prompt del sistema instruye a adivinar el elemento mas probable cuando no hay certeza, lo que puede producir clics erroneos en produccion.
- Restricciones de licencia: Apache 2.0 en el adaptador; el uso comercial depende tambien de la licencia del modelo base Qwen/Qwen3.5-9B, que no se detalla en la informacion disponible.
- El adaptador requiere cargar el modelo base completo y aplicar PEFT; no es un modelo autonomo.
- No se publican datos de latencia, throughput ni requisitos minimos de VRAM, lo que dificulta planificar despliegues en produccion.
- El repositorio tiene 12 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-hard-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador previo de la familia: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Modelo insignia de 27B de la familia: https://huggingface.co/BH-Language-AI/cua
- Evidencia de evaluacion incluida en el repo: `eval/summary.json`, `eval/hard_full_pred/part_pred_{0..3}.jsonl`, `eval/base_tap_full_pred/part_pred_{0..3}.jsonl` y `eval_official.py` (rutas dentro del repositorio de Hugging Face).
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, demos ni repositorios externos adicionales.
