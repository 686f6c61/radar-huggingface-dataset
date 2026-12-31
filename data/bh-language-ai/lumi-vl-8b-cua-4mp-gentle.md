# BH-Language-AI/lumi-vl-8b-cua-4mp-gentle

## Resumen

`lumi-vl-8b-cua-4mp-gentle` es un adaptador LoRA experimental para el modelo multimodal Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI y orientado a tareas de computer use (CUA) y gui grounding sobre capturas de pantalla de alta resolucion (hasta 4 MP). No es un modelo completo: el repositorio contiene unicamente los pesos del adaptador PEFT (0,5 GB), por lo que requiere cargar el modelo base Qwen3.5-9B (9,41 B parametros, 32 capas, hidden 4096, contexto de 262k, bf16 de aproximadamente 18,8 GB).

El adaptador se entrena como continuacion de la cadena de etapas previas del proyecto (base 2,5 % -> Stage-1 39 % -> Stage-2 a 2 MP 51,25 % -> Stage-2 a 4 MP 64,5 %). Esta etapa concreta, denominada "gentle", corresponde a 150 pasos a un learning rate de 3e-6 y sirve para demostrar que la degradacion observada en etapas anteriores provenia de un lr demasiado alto y no de los datos: a 3e-6 la metrica se mantiene identica a Stage-2.

Segun la model card, el modelo esta marcado como experimental, no recomendado para produccion y superado por `BH-Language-AI/lumi-vl-8b-cua-merged`; se conserva unicamente para reproducibilidad. El dato principal declarado por el autor es un 64,5 % (258/400) en ScreenSpot-Pro a 4 MP, con una re-medicion independiente posterior de 64,71 % (1.023/1.581) sobre el test completo en resolucion nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B, transformer multimodal (texto + vision) |
| Parametros totales | 9,41 B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en este repo (solo pesos del adaptador); el release merged usa el formato del base |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (adaptador sobre base Apache-2.0) |
| Formato de pesos | safetensors / PEFT (sin GGUF, sin modelo merged) |

## Arquitectura y entrenamiento

El adaptador es un LoRA sobre Qwen/Qwen3.5-9B, un transformer multimodal de 9,41 B parametros con 32 capas, dimension oculta de 4096 y ventana de contexto de 262k tokens. El modelo base procesa imagenes y texto (`pipeline_tag: image-text-to-text`), lo que permite introducir capturas de pantalla junto con instrucciones en lenguaje natural y obtener respuestas de enlazado (grounding) espacial.

El entrenamiento corresponde a la etapa 6 de una cadena documentada: base (2,5 %) -> Stage-1 (39 %) -> Stage-2 a 2 MP (51,25 %) -> Stage-2 a 4 MP (64,5 %). Esta variante "gentle" se ejecuta con 150 pasos a lr 3e-6 sobre el mismo dato, y el resultado no varia respecto a Stage-2, lo que el autor interpreta como evidencia de que la degradacion previa se debia al learning rate y no a la calidad de los datos. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplico RLHF o DPO. La model card tambien menciona un cambio de tokenizer con fecha 2026-12-05 y la existencia de espejos automaticos en GitCode/AtomGit y CSDN cuyas tarjetas no se actualizan.

## Capacidades

- Enlazado de elementos de interfaz (gui grounding): localizar un elemento objetivo sobre una captura de pantalla devolviendo una coordenada que debe caer dentro del bounding box, sin tolerancia.
- Computer use (CUA): interpretacion de pantallas de escritorio y generacion de acciones orientadas al control de la interfaz.
- Procesamiento multimodal de alta resolucion: configurado para capturas de hasta 4 MP, con resultados reportados tanto en resolucion nativa como a 4 MP.
- Razonamiento sobre instrucciones en lenguaje natural combinadas con imagen, incluida la gestion de tareas de comprobacion de estado de interfaz.
- Capacidad de texto heredada del modelo base Qwen3.5-9B (generacion, razonamiento), no evaluada de forma especifica en esta model card.
- Soporte de tool calling y de agentes multi-paso: no documentado para este adaptador en la informacion disponible.
- Capacidades adicionales (modo thinking, audio, vision mas alla de capturas): no documentadas.

## Casos de uso

- Automatizacion de escritorio (computer use): el adaptador sirve para localizar el elemento objetivo de una captura y producir una accion de clic, aunque el propio autor lo marca como experimental y no apto para produccion.
- Agentes de navegacion guiada por vista: localizacion de botones o campos de formulario en pantallas de alta resolucion (4 MP), escenario para el que se evalua en ScreenSpot-Pro.
- Pipeline de grounding con verificacion: combinado con el evaluador y las predicciones por item publicados por el autor, permite reproducir resultados y auditar el rendimiento de cada prediccion.
- Investigacion sobre estabilidad de LoRA: como ejemplo reproducible de que un lr de 3e-6 no degrada la metrica del modelo respecto a una etapa anterior, util para calibrar experimentos de fine-tuning multimodal.
- Control de calidad de interfaces: comprobacion automatica de si una pantalla de aplicacion muestra un estado esperado, combinando la etapa base del modelo de la cadena con el adaptador de grounding.
- Reproduccion academica de resultados: el repo existe unicamente para reproducibilidad de etapas previas, por lo que es adecuado como referencia para comparar con el release merged.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado | Notas |
|---|---|---|---|
| ScreenSpot-Pro (400 muestras) | 4 MP | 64,5 % (258/400) | Declarado en la model card |
| ScreenSpot-Pro (400 muestras) | 4 MP, re-medicion independiente | 64,25 % (257/400) | Diferencia de 1 item respecto a la card |
| ScreenSpot-Pro completo (1.581 items) | Resolucion nativa, re-medicion independiente | 64,71 % (1.023/1.581) | Text 76,05 % (743/977); icon 46,36 % (280/604) |
| ScreenSpot-Pro (cadena completa de etapas) | Base -> Stage-1 -> Stage-2 @2MP -> Stage-2 @4MP | 2,5 % -> 39 % -> 51,25 % -> 64,5 % | Progresion declarada por el autor |

Regla de evaluacion indicada por el autor: el punto predicho debe caer dentro del bounding box, sin tolerancia. El 85,71 % (1.355/1.581) publicado en la documentacion del proyecto corresponde a una cascada de tres modelos (27B + Indeed-UI-32B + KV-Ground-8B) y no a este adaptador. Los ficheros de prediccion por item estan referenciados en `BH-Language-AI/gama-cascade-sspro`.

## Requisitos de hardware

- VRAM para inferencia del modelo base en bf16: aproximadamente 18,8 GB, mas el overhead de procesar imagenes de hasta 4 MP.
- Al ser un adaptador LoRA, el adaptador en si ocupa 0,5 GB; la carga completa requiere el modelo base Qwen3.5-9B.
- GPU recomendadas en precision bf16: A100 40/80 GB, H100 o GPUs con al menos 24 GB si se aplica cuantizacion.
- GPUs de consumo: no cabe en tarjetas de 16 GB en bf16; con cuantizacion no disponible en este repo, la viabilidad en RTX 4090 (24 GB) es ajustada y no esta documentada.
- Opciones de despliegue: la model card muestra un uso con `transformers` y `peft` (`AutoModelForCausalLM` + `AutoTokenizer`, `device_map="auto"`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y no hay GGUF en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado ScreenSpot-Pro | Licencia | Estado |
|---|---|---|---|---|---|
| `lumi-vl-8b-cua-4mp-gentle` (este) | 9,41 B base + LoRA | 262k | 64,5 % (400 @4MP) / 64,71 % (1.581 nativo) | Apache-2.0 | Experimental, solo reproducibilidad |
| `lumi-vl-8b-cua-merged` | 9,41 B base + LoRA fundido | 262k | No disponible en la informacion proporcionada | Apache-2.0 | Release recomendado por el autor |
| `lumi-vl-8b-cua` (Stage-2) | 9,41 B base + LoRA | 262k | 64,5 % (400 @4MP) | Apache-2.0 | Produccion segun el autor |
| `gama-cascade-sspro` (cascada de tres modelos) | 27B + Indeed-UI-32B + KV-Ground-8B | No disponible | 85,71 % (1.581) | No disponible | Sistema de referencia del autor |

## Limitaciones y advertencias

- Estado experimental: el autor indica explicitamente que no se recomienda para produccion y que el release vigente es `lumi-vl-8b-cua-merged`.
- No es un modelo completo: sin cargar Qwen/Qwen3.5-9B y PEFT no se puede ejecutar; el repositorio no incluye merged ni GGUF.
- La cifra de 64,5 % declarada en la card difiere en 1 item de la re-medicion independiente (64,25 %, 257/400).
- La cifra de 85,71 % de ScreenSpot-Pro pertenece a una cascada de tres modelos, no a este adaptador; no debe atribuirsele.
- Rendimiento bajo en elementos tipo icono: 46,36 % (280/604) frente a 76,05 % en texto, en la re-medicion sobre el test completo.
- La evaluacion se hace sin tolerancia: la coordenada debe caer dentro del bounding box, lo que penaliza errores de pocos pixeles.
- Idiomas soportados no documentados.
- Sesgos conocidos y riesgo de alucinacion: no documentados; como modelo multimodal de grounding, las predicciones fuera de interfaz no estan garantizadas.
- Licencia Apache-2.0 heredada del modelo base Qwen3.5-9B; no se indican restricciones adicionales en la informacion disponible.
- Los espejos en GitCode, CSDN y similares pueden estar desactualizados; la unica version oficial esta en Hugging Face.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-4mp-gentle
- Release merged recomendado: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Version Stage-2 de produccion: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada GAMA-Cascade y predicciones: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones por item (nativo 1.581): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones por item (4 MP, 400): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del benchmark `cua`: https://github.com/gamai-io/cua
- DOI Benchmark CUA: https://doi.org/10.5281/zenodo.24732632
- DOI Evidencia de acciones firmadas `gama-mandate`: https://doi.org/10.5281/zenodo.24732646
