# BH-Language-AI/lumi-vl-8b-cua-base4mp

## Resumen

lumi-vl-8b-cua-base4mp es un adaptador LoRA experimental para tareas de computer-use agent (CUA) y GUI grounding, desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. Su funcion es localizar elementos de interfaz (botones, iconos, campos de texto) en capturas de pantalla de alta resolucion y devolver coordenadas utilizables por un agente que opera el ordenador. El repo contiene unicamente el adaptador PEFT (0,5 GB) y no los pesos completos del modelo base.

El modelo se entrena en un regimen de "Stage-7", partiendo directamente del base con 1800 pasos a 4 MP de resolucion. En el benchmark ScreenSpot-Pro obtiene un 61,75 % (247/400 muestras a 4 MP), por debajo del 64,5 % de la Stage-2 que el autor recomienda para produccion. La model card lo marca explicitamente como experimental y "no recomendado para produccion", conservado solo por reproducibilidad.

Su relevancia radica en que documenta de forma transparente la cadena de entrenamiento completo (base 2,5 % -> Stage-1 39 % -> Stage-2 @2MP 51,25 % -> Stage-2 @4MP 64,5 %) y publica predicciones por item con un scorer reproducible, algo poco habitual en modelos de grounding GUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto) sobre Qwen/Qwen3.5-9B; adaptador LoRA (PEFT) |
| Parametros totales | 9,41 B en el modelo base; el adaptador LoRA ocupa 0,5 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens (segun la model card del base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el repo solo contiene el adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen/Qwen3.5-9B en bf16 (~18,8 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-9B, un transformer multimodal de 9,41 B de parametros, 32 capas y dimension oculta 4096, con ventana de contexto de 262k tokens. El adaptador se entrena con PEFT y se distribuye en formato safetensors; para inferencia hay que combinar el adaptador con el base en bf16.

El entrenamiento corresponde a la "Stage-7" de la linea CUA del autor: se parte del modelo base y se ejecutan 1800 pasos a 4 MP de resolucion. La tendencia reportada es de 58,3 % a 600 pasos a 61,75 % a 1800 pasos (~+0,3 puntos cada 100 pasos), y el autor estima que harian falta ~3000+ pasos para igualar el 64,5 % de la Stage-2. La cadena completa de entrenamiento documentada es: base 2,5 % -> Stage-1 39 % -> Stage-2 @2MP 51,25 % -> Stage-2 @4MP 64,5 %. No se detallan en la informacion disponible la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla del grounding a alta resolucion (4 MP).

## Capacidades

- GUI grounding: localizacion de elementos de interfaz (texto e iconos) en capturas de pantalla, devolviendo coordenadas dentro del bounding box sin tolerancia.
- Computer-use agent (CUA): soporte para agentes que interpretan pantallas y ejecutan acciones sobre ellas.
- Razonamiento multimodal: el base Qwen3.5-9B aporta vision + texto; el adaptador especializa en grounding.
- Generacion de texto y chat multi-turno mediante plantilla de chat del tokenizer.
- Capacidades multilingues: no disponibles (idiomas no declarados en el repo).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking y capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio (RPA con agentes): un agente captura la pantalla, llama al modelo para localizar el boton o campo objetivo y ejecuta el clic. Adecuado por su entrenamiento especifico en grounding GUI a 4 MP, aunque el autor lo desaconseja para produccion.
- Testing de interfaces graficas: localizar elementos por descripcion textual en capturas de apps de escritorio (Excel, Blender, AutoCAD, macOS, Windows) para generar pruebas end-to-end.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural a coordenadas de pantalla para usuarios con dificultades motoras.
- Investigacion en grounding GUI: reproducir resultados de ScreenSpot-Pro con predicciones por item y scorer publicados (repositorio cua del autor).
- Entrenamiento incremental: servir como punto de partida (Stage-7) para continuar el entrenamiento hacia el rendimiento de Stage-2 (~3000+ pasos adicionales).
- Evaluacion comparativa de pipelines CUA: integrarse en cascadas junto a modelos de mayor tamano (el autor publica GAMA-Cascade, 85,71 % en ScreenSpot-Pro, como sistema separado).

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ScreenSpot-Pro (400 muestras) | 61,75 % (247/400) | 4 MP, regla estricta: punto dentro del bbox sin tolerancia |
| ScreenSpot-Pro (400 muestras, medicion independiente) | 64,25 % (257/400) | 4 MP, run independiente del autor; la card reporta 64,5 % (258/400), diferencia de 1 item |
| ScreenSpot-Pro completo (1.581 items) | 64,71 % (1.023/1.581) | resolucion nativa; text 76,05 % (743/977), icon 46,36 % (280/604) — medicion independiente del 7.12.2026 |
| ScreenSpot-Pro por aplicacion (400 muestras, 4 MP) | davinci 20/35; eviews 38/40; android 38/59; macos 35/59; autocad 14/29; windows 35/66; excel 7/10; blender 33/60 | 4 MP |

Nota: la cifra de 85,71 % (1.355/1.581) corresponde a la cascada de tres modelos GAMA-Cascade (27B + Indeed-UI-32B + KV-Ground-8B), no a este modelo.

## Requisitos de hardware

- VRAM estimada: el base Qwen3.5-9B en bf16 ocupa ~18,8 GB; con el adaptador LoRA cargado se suma una cantidad marginal (<1 GB). En cuantizacion de 8 bits o 4 bits del base (no distribuida en este repo) podria bajar a ~10 GB o ~6 GB respectivamente, pero no hay datos oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) cabe en bf16 con margen ajustado.
- Consumer GPU: si cabe en RTX 4090 en bf16; en GPUs de 16 GB requeriria cuantizar el base, no disponible en el repo.
- Opciones de despliegue: transformers + PEFT (uso mostrado en la model card con `AutoModelForCausalLM` y `device_map="auto"`). vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador; al ser un adaptador LoRA sobre un base multimodal, el soporte depende de la integracion del base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (400, 4 MP) | Licencia | Estado |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-base4mp (este) | 9,41 B + LoRA | 262k | 61,75 % | Apache-2.0 | Experimental, no recomendado para produccion |
| lumi-vl-8b-cua (Stage-2) | 9,41 B + LoRA | 262k | 64,5 % | Apache-2.0 | Produccion segun el autor |
| lumi-vl-8b-cua-merged | 9,41 B (fusionado) | 262k | no disponible | Apache-2.0 | Sucesor del snapshot experimental |
| GAMA-Cascade (cascada de 3 modelos) | 27B + 32B + 8B | no disponible | 85,71 % (1.581 items) | no disponible | Sistema publicado aparte |

## Limitaciones y advertencias

- Modelo experimental: la propia model card indica "not recommended for production"; usar Stage-2 (`BH-Language-AI/lumi-vl-8b-cua`) para produccion.
- Snapshot superado por `BH-Language-AI/lumi-vl-8b-cua-merged`; se conserva solo por reproducibilidad.
- Requiere el base Qwen/Qwen3.5-9B (~18,8 GB en bf16); el repo de 0,5 GB no es autosuficiente.
- Rendimiento inferior en iconos (46,36 %) frente a texto (76,05 %) en ScreenSpot-Pro completo.
- Regla de evaluacion estricta (punto dentro del bbox sin tolerancia), lo que puede infravalorar el uso real frente a metricas con tolerancia.
- Riesgo de alucinacion de coordenadas fuera de pantalla o en elementos inexistentes: no se documentan mecanismos de abstenccion.
- Los espejos (GitCode, CSDN) pueden no estar actualizados; la version oficial es la de Hugging Face.
- Sesgos conocidos, idiomas soportados y restricciones adicionales de licencia: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-base4mp
- Sucesor fusionado: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Modelo Stage-2 (produccion): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada GAMA-Cascade: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones ScreenSpot-Pro nativo: https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones 4 MP: https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Repositorio cua: https://github.com/gamai-io/cua
- DOI benchmark CUA: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
