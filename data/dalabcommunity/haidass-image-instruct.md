# DALabCommunity/Haidass-Image-Instruct

## Resumen

Haidass-Image-Instruct 0.1.0 es un modelo de generacion de imagenes texto-a-imagen de 0,6B parametros que produce salidas de 512 × 512. Lo desarrolla DALabCommunity y deriva del checkpoint base Haidass-Image-Base-v1_0.6B_512px (checkpoint `60463`), sobre el que se ha realizado un post-entrenamiento en NPUs Huawei Ascend 910B. Integra en un unico modelo un backbone DiT con flow-matching, un LoRA de escritura para texto visible en ingles y una cabeza de conteo para seleccion de numero de objetos, todo ello emparejado con un codificador de texto Qwen3-0.6B congelado.

El modelo resulta relevante porque aborda dos puntos debiles clasicos de los generadores pequenos: la representacion de texto legible y el control del numero de objetos. Segun la model card, mejora el GenEval original de 0,600 a 0,859 y eleva la precision de palabra en CVTG-2K del 0,22 % al 45,08 %. Ademas, el enrutado entre rutas (escritura, conteo o generacion estandar) se selecciona de forma automatica a partir del prompt.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT con flow-matching (backbone generador) + LoRA de escritura + cabeza de conteo; codificador de texto Qwen3-0.6B congelado |
| Parametros totales | 0,6B (parametros del generador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El generador es un transformer de difusion (DiT) entrenado con flow-matching, con un tamano de 0,6B parametros y resolucion nativa de 512 × 512. Sobre el backbone base se anaden dos componentes: un LoRA de escritura orientado a texto visible en ingles y una cabeza de conteo que, en prompts de conteo, lee caracteristicas del paso 5 de muestreo para elegir entre 8 ruidos iniciales candidatos y completar el elegido hasta el paso 50. El codificador de texto es Qwen3-0.6B, mantenido congelado durante el post-entrenamiento.

El post-entrenamiento se ejecuto en NPUs Huawei Ascend 910B. La model card menciona el uso de BLIP3o-60K con 7.190 captions casi identicas a prompts de GenEval eliminadas antes del entrenamiento, y un esquema de mejora recursiva (recursive self-improvement) como etiqueta tecnica. No se detalla el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron RLHF o DPO; esos datos figuran como no disponibles. El enrutado entre ruta de escritura, ruta de conteo y generacion estandar se resuelve automaticamente a partir de cada prompt.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512 × 512 con backbone DiT y flow-matching.
- Escritura de texto visible en ingles sobre soportes estandar (sign, poster, reads, says, labeled, cover), con el texto entrecomillado en la misma frase que la palabra soporte.
- Conteo de objetos mediante cabeza dedicada: selecciona entre 8 candidatos de ruido y reporta una precision de conteo exacto del 67,00 % en clases no vistas.
- Enrutado automatico de rutas de inferencia (escritura, conteo o estandar) segun el prompt.
- Soporte bilingue de prompts en ingles y chino (en, zh).
- API de Python (`Generator`) y CLI (`inference.py`) con opciones para desactivar cabeza de conteo, LoRA de escritura o enrutado.
- Inferencia en CUDA, Ascend NPU y CPU mediante `--device auto`, y modo offline con copia local del codificador de texto.
- No se documenta soporte de tool calling, agentes ni vision de entrada.

## Casos de uso

- Generacion de carteles y rotulos con texto legible: el LoRA de escritura permite producir letreros, posters y etiquetas con texto en ingles entrecomillado, util para prototipos de diseno grafico y mockups de marca.
- Ilustracion editorial y de blog: genera escenas de paisajes, arquitectura, interiores, retratos, animales, productos y comida a 512 × 512, adecuado para imagenes de acompanamiento en articulos y documentacion.
- Control de composicion con conteo de objetos: la cabeza de conteo permite pedir un numero concreto de elementos (por ejemplo, tres manzanas rojas) y seleccionar el candidato que mejor cumple, util en catalogos de producto y escenas controladas.
- Generacion por lotes en pipelines de contenido: el modo batch con `cases.json` y el enrutado automatico permiten procesar colecciones de prompts heterogeneos sin configurar la ruta manualmente.
- Prototipado rapido en entornos sin GPU NVIDIA: el soporte de Ascend NPU y CPU con `--device auto` facilita pruebas en infraestructura Huawei o en maquinas sin CUDA.
- Experimentacion e investigacion en modelos pequenos: con 0,6B parametros y repo de 5,7 GB, sirve para estudiar tecnicas de post-entrenamiento, LoRA y cabezas auxiliares en generacion de imagen.
- Despliegue offline en entornos aislados: el modo `HF_HUB_OFFLINE` con copia local de Qwen3-0.6B permite ejecutar sin red, util en entornos con restricciones de conectividad.

## Benchmarks y rendimiento

| Benchmark | Base (checkpoint `60463`) | 0.1.0 |
|---|---:|---:|
| PixelGen-rephrased GenEval (2 lotes de semillas, 0-100) | 67,05 | 86,34 |
| Composicion en held-out (8 clases COCO no vistas, 0-100) | 59,00 | 87,94 |
| Conteo en held-out (8 clases no vistas, conteo exacto) | — | 67,00 % |
| GenEval original (semilla 42, 0-1) | 0,600 | 0,859 |
| DPG-Bench (0-100) | 83,98 | 84,28 |
| OneIG-Bench (EN) Overall (0-100) | 33,18 | 38,71 |
| OneIG-Bench (EN) Text (0-100) | 0,68 | 34,75 |
| MJHQ-30K FID menor es mejor (protocolo Sana) | 13,38 | 10,33 |
| CVTG-2K precision de palabra | 0,22 % | 45,08 % |

Medido sobre el modelo completo en inferencia por defecto (512 × 512, Euler 50 pasos, CFG 8.0, sin reescritura de prompt por LLM). En prompts de conteo se usan 8 ruidos iniciales, cada uno con 5 de los 50 pasos, y la cabeza de conteo elige un candidato; el resto de prompts usan un unico muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 5,7 GB en safetensors y el generador es de 0,6B parametros, ademas del codificador Qwen3-0.6B.
- GPU recomendadas: la model card menciona soporte CUDA y Ascend NPU; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano reducido del generador y del codificador sugiere que podria ejecutarse en GPU de consumo, pero no se aporta dato verificado.
- Opciones de despliegue: scripts propios `inference.py` y API `Generator` de Python, con dependencias en `requirements.txt`; libreria diffusers. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. La ruta de conteo consume 8 ruidos iniciales de 5 pasos mas un muestreo completo a 50 pasos, por lo que es mas costosa que la generacion estandar de un unico muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Modo de inferencia | BLIP3o-60K | GenEval | DPG-Bench |
|---|---:|---:|---|---|---:|---:|
| RG-T2I-L/16 (2026-10) | 912M | 512 × 512 | muestreo unico | Si (mezcla 120K) | 0,89 | 87,1 |
| MiniT2I-L/16 (2026-06) | 912M | 512 × 512 | muestreo unico | Si (mezcla 120K) | 0,883 | 85,9 |
| AMD Nitro-P (2026-11) | 679M | 512 × 512 | muestreo unico | Si (mezcla 120K) | 0,88 | 86,33 |
| UNIFIED-L (2026-11) | 554M | 256 × 256 | muestreo unico | Si | 0,878 | 84,8 |
| HiRAE-24 (2026-09) | 875M | 256 × 256 | muestreo unico | Si | 0,877 | 86,35 |
| JuZhou 1.0 (2026-06) | 385M | 1024 × 1024 | muestreo unico | No | 0,70 | — |
| NanoGen (FLUX.2-VAE, 2026-06) | 612M | 256 × 256 | muestreo unico | No | — | 84,1 |
| Haidass-Image-Instruct 0.1.0 (2026-11) | 0,6B | 512 × 512 | conteo 8 selecciones; resto muestreo unico | Si (7.190 casi duplicados eliminados) | 0,859 | 84,28 |

Comparativa limitada a modelos de 1B parametros o menos publicados a partir del 30 de mayo de 2026; los modelos externos usan generacion de muestreo unico sin reescritura de prompt. Haidass-Image-Instruct queda por debajo en GenEval de los modelos que se ajustaron con BLIP3o-60K (0,877-0,89) y en DPG-Bench por debajo de varios de ellos, aunque con un tamano de generador menor que la mayoria. La licencia de los modelos comparados no se detalla en la informacion disponible.

## Limitaciones y advertencias

- El texto escrito se limita al ingles; no se documenta soporte de escritura en chino pese a que el modelo acepta prompts en zh.
- El enrutado de escritura solo se activa con soportes estandar (sign, poster, reads, says, labeled, cover) y con el texto entrecomillado en la misma frase que la palabra soporte; los prompts de documento sin comillas no activan la ruta de escritura.
- Precision de texto desigual: 7,69 % en palabras con digitos o puntuacion frente a 49,59 % en palabras solo con letras (CVTG-2K).
- La model card menciona limitaciones en escenas complejas con texto (texto truncado en la informacion proporcionada).
- Riesgo de alucinacion visual y de conteo: la precision de conteo exacto es del 67,00 % en clases no vistas, por lo que no es fiable para recuentos estrictos.
- Licencia no disponible: no puede confirmarse el uso comercial; conviene contactar con DALabCommunity antes de un despliegue en produccion.
- Resolucion fija de 512 × 512; no se documenta soporte de otras resoluciones.
- La ruta de conteo multiplica el coste computacional (8 ruidos iniciales con 5 pasos mas un muestreo completo).
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Image-Instruct
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-Image-Base-v1_0.6B_512px
- Codificador de texto: https://huggingface.co/Qwen/Qwen3-0.6B
- Detalles tecnicos: DETAILS.md (referenciado en la model card, dentro del repositorio)
- README en chino: README_zh.md (referenciado en la model card, dentro del repositorio)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
