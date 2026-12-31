# BH-Language-AI/lumi-vl-8b-cua-actions-v1

## Resumen

BH-Vision-2-8B-CURA (repo `BH-Language-AI/lumi-vl-8b-cua-actions-v1`) es un adaptador LoRA de 465 MB para computer-use, desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. Traduce una captura de pantalla de 2-4 MP junto con una intencion textual en una llamada de herramienta JSON estricta que un ejecutor puede correr directamente (`tap`, `click`, `type`, `scroll`). La denominacion interna "CURA" significa Computer-Use Reasoning + Actions.

El modelo es la evolucion de un modelo previo de grounding de Stage-2 (`BH-Language-AI/lumi-vl-8b-cua`) al que se anaden acciones extendidas: click con boton, escritura de texto y desplazamiento. En ScreenSpot-Pro (1.581 items, resolucion nativa) alcanza un 64,71 % de acierto (1.023/1.581), con un 76,05 % en texto y un 46,36 % en iconos. El adaptador mantiene la validez JSON al 100 % y no degrada de forma significativa el grounding respecto a su Stage-2 (diferencia de 1,18 puntos porcentuales, dentro de una desviacion estandar).

Es relevante porque demuestra un caso de uso concreto de IA multimodal para agentes de navegador y escritorio: grounding visual fiable con salida estructurada, aunque las acciones menos frecuentes (`type`, click derecho) estan claramente infrarrepresentadas en los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (encoder visual Qwen3.5-VL + LLM Qwen3.5-9B) con adaptador LoRA integrado |
| Parametros totales | No disponible (base Qwen3.5-9B; adaptador LoRA de ~465 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo contiene pesos LoRA sin cuantizar; no hay GGUF ni merged) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT sobre Qwen/Qwen3.5-9B) |

## Arquitectura y entrenamiento

El pipeline es dual: un encoder de vision (Qwen3.5-VL) procesa la captura de pantalla (2-4 MP) mientras que un LLM Qwen3.5-9B recibe la instruccion y el prompt; la salida del LLM es un JSON de accion con coordenadas en escala 0-1000 que un ejecutor interpreta en un bucle de retroalimentacion con nuevas capturas. Los pesos son un adaptador LoRA de rango 64 (r64) sobre Qwen3.5-9B, con learning rate 2e-6, 200 pasos de entrenamiento e inicializacion desde el adaptador Stage-2.

El entrenamiento se realizo en la supercomputadora LUMI-G (8 x MI250X) el 24 de noviembre de 2026 sobre 4.165 capturas recogidas ("harvested"). La distribucion de acciones es muy desbalanceada: 3.639 `tap`, 623 `click`, 355 `scroll` y solo 76 `type`. En inferencia el modelo se usa con thinking OFF, 4 MP de resolucion, salida JSON estricta y coordenadas 0-1000. No se documentan detalles de dataset, RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Grounding visual sobre interfaces graficas: localiza y devuelve coordenadas normalizadas (0-1000) dentro de un bounding box estricto (sin tolerancia).
- Acciones de computer-use: `tap`, `click` (con boton), `scroll` (direccion) y `type` (texto).
- Salida estructurada JSON estricta: 100 % de validez JSON en las mediciones publicadas.
- Bucle de agente multi-paso guiado por capturas de pantalla sucesivas.
- Capacidades multilingues: bosnio, croata, serbio e ingles.
- Interaccion multimodal image-text-to-text segun el pipeline declarado.
- Soporte de tool calling mediante el formato JSON de acciones.

## Casos de uso

- Automatizacion de escritorio y navegador: un agente recibe una captura de pantalla y una intencion del usuario, el modelo emite un JSON `tap`/`click` y el ejecutor lo aplica; el bucle se repite con una nueva captura. Es adecuado porque la salida es JSON estricto y determinista (decodificacion sin muestreo, thinking OFF).
- Pruebas de regresion de interfaces (smoke testing): recorrer flujos concretos de una aplicacion web o nativa ejecutando clics y scrolls guiados por pantalla, usando el modelo como controlador visual dentro de un pipeline de pruebas end-to-end.
- Migracion y teclado intermedio con `type`: rellenar campos de formulario y buscar terminos, aunque la rate actual de acierto es baja (0 % en las pruebas publicadas), por lo que se recomienda combinar con un OCR o motor de accesibilidad secundario.
- Asistentes de soporte remoto que guian al usuario: el modelo identifica el siguiente control visible (boton, enlace) con buena precision en texto (76,05 % en ScreenSpot-Pro) para sugerir el paso siguiente.
- Automatizacion de tareas abstractas sobre escritorio en los idiomas bosnio, croata, serbio e ingles: el modelo entiende instrucciones en esos cuatro idiomas para ejecutar clics y scrolls.
- Evaluacion de modelos de grounding visual: el repo incluye predicciones por item y scripts de evaluacion que sirven como referencia reproducible para comparar nuevos modelos de computer-use.

## Benchmarks y rendimiento

| Prueba | Stage-2 baseline | actions-v1 | Delta |
|---|---|---|---|
| ScreenSpot-Pro (593 de 4.743, 26 apps) | 67,28 % | 66,10 % | -1,18 pp (< 1 SE) |
| ScreenSpot-Pro completo (4.743 items, thinking ON) | 67,05 % | no disponible | no disponible |
| ScreenSpot-Pro completo (1.581 items, resolucion nativa) | no disponible | 64,71 % (1.023/1.581) | no disponible |
| ScreenSpot-Pro texto (977 items) | no disponible | 76,05 % (743/977) | no disponible |
| ScreenSpot-Pro icono (604 items) | no disponible | 46,36 % (280/604) | no disponible |
| ScreenSpot-Pro 400 items @ 4 MP | no disponible | 64,25 % (257/400) | no disponible |
| Validez JSON | 100 % | 100 % | 0 |
| Scroll (eval propia, 14 muestras) | no disponible | 100 % (14/14) | nueva |
| Tap con prompt de accion | no disponible | 16,7 % como `tap` (resto como `click`, equivalente semantico) | no disponible |
| Click (posicion) / boton | no disponible | posicion aceptable, boton casi nunca emitido | debil |
| Type | no disponible | 0 % | debil |

La medicion completa de ScreenSpot-Pro nativo (rev `210e78d38442`, 1.581 items) se realizo el 7 de diciembre de 2026 y se publica en el repo `gama-cascade-sspro`. Los ficheros per-item estan disponibles en ese mismo repositorio.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa ~465 MB; el modelo base Qwen3.5-9B en bf16 requiere aproximadamente 18 GB de VRAM, por lo que se recomienda GPU con 24 GB o mas para una inferencia comoda sin cuantizacion agresiva (no hay numeros oficiales publicados).
- GPU recomendadas: A100, H100, MI250X (el modelo se entreno en esta ultima), RTX 4090 para cuantizacion 4-bit u 8-bit con llama.cpp (si se genera GGUF forwarded) o vLLM.
- Cabe en GPU consumer: si, en RTX 3090/4090 con cuantizacion, aunque el repo no publica GGUF (solo LoRA safetensors), por lo que es necesario fusionar el adaptador con el modelo base antes de cuantizar.
- Opciones de despliegue: transformers + PEFT (patron mostrado en la model card), vLLM o TGI si se fusiona el adaptador; Ollama/llama.cpp requieren generar un GGUF a partir del merged.
- Latencia y throughput: no disponibles. La medicion publicada usa thinking OFF, 4 MP y `max_new_tokens=64`, lo que implica una generacion corta y predecible.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Grounding (`ScreenSpot-Pro`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-8B-CURA | Qwen3.5-9B (LoRA r64) | no disponible | 64,71 % (1.581 items, nativo) / 66,10 % (593 items, 4 MP) | Apache 2.0 | Adaptador PEFT en HF |
| BH-Vision-2-8B-CURA Stage-2 (`lumi-vl-8b-cua`) | Qwen3.5-9B | no disponible | 67,28 % | Apache 2.0 | Publicado |
| BH-Vision-2-27B-CURA (`bh-vision-2-27b-cua`) | no disponible | no disponible | no disponible | Apache 2.0 | Publicado |

## Limitaciones y advertencias

- Solo se publica el adaptador LoRA (safetensors, ~465 MB); no hay modelo fusionado ni GGUF. Para desplegar es imprescindible el modelo base Qwen/Qwen3.5-9B y fusionar los pesos.
- Los pesos estan sesgados hacia las acciones mayoritarias: 3.639 `tap` frente a 76 `type` y 86 clics derechos. Actualmente `type` obtiene 0 % y `click` a menudo omite el campo `button`, por lo que no deben usarse en produccion sin mitigacion (el autor indica que se necesitarian ~10x mas datos).
- El grounding del adaptador de acciones rinde 1,18 pp por debajo del baseline Stage-2 (según el autor, dentro del ruido), asi que conviene usar el adaptador Stage-2 para solo-grounding y este para acciones.
- No hay `tokenizer` público en este repo; segun la model card, los mirrors (GitCode, CSDN, etc.) pueden estar desactualizados, y hay una correccion del tokenizer del 5 de diciembre de 2026 que podria no reflejarse fuera de Hugging Face.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivarse de Qwen/Qwen3.5-9B hay que respetar tambien las condiciones del modelo base.
- Riesgo de alucinacion en coordenadas si la captura no contiene la UI esperada; el modelo no verifica que la accion haya tenido exito, es responsabilidad del ejecutor.
- Cobertura linguistica limitada a bosnio, croata, serbio e ingles; no se documenta soporte para espanol.
- El autor reconoce el uso de mirrors no oficiales; la unica version actualizada esta en Hugging Face.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-actions-v1
- Repo del modelo previo Stage-2: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Coleccion BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Modelo hermano 27B: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cua
- Predicciones ScreenSpot-Pro nativo (1.581 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones ScreenSpot-Pro 4 MP (400 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de evaluacion: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro (rev `210e78d38442`)
