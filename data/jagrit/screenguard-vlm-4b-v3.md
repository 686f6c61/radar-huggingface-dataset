# jagrit/ScreenGuard-VLM-4B-v3

## Resumen

ScreenGuard-VLM-4B-v3 es un adaptador LoRA de tipo vision-language desarrollado por el usuario jagrit, construido sobre el modelo base Qwen/Qwen3-VL-4B-Instruct. Su proposito es la deteccion local de secretos visuales y datos personales (PII) en capturas de pantalla de escritorio, devolviendo cajas delimitadoras ajustadas en el rango normalizado [0..1000] y marcadores de posicion tipados y reversibles como [[API_KEY#1]] o [[EMAIL#1]]. Esta disenado para integrarse como middleware de privacidad en flujos de computer-use agents (CUA), de modo que el modelo pueda "redactar" informacion sensible antes de que una captura salga del dispositivo.

El modelo se entrena en dos fases: primero un ajuste fino supervisado con LoRA (r=32, lora_alpha=64) que afecta tanto a las capas de vision como a las de lenguaje, y despues 60 pasos de GRPO con recompensas verificables deterministas (emparejamiento por IoU/F2, penalizacion por falsas redacciones en negativos duros y penalizacion por sobremarcado de area). El entrenamiento se realiza exclusivamente sobre 700 fotogramas sinteticos de escritorio de 1440x900 y 1600x900 generados con Pillow, sin usar datos del benchmark publico screenpipe/screenleak, lo que el autor presenta como garantia anti-benchmaxxing.

Con 4B parametros, licencia Apache-2.0 y pesos distribuidos como adaptador PEFT (safetensors) y como GGUF cuantizado para despliegue local, el modelo es relevante porque ofrece una alternativa ejecutable en hardware de consumo (probado en Tesla T4 16GB) frente a APIs propietarias de vision, con coste cero por inferencia y sin enviar capturas de pantalla a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3-VL-4B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador LoRA en safetensors; GGUF Q8_0 y Q4_K_M; referencia NF4+LoRA; mmproj-F16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer vision-language, y se adapta mediante LoRA con r=32 y lora_alpha=64, con fine-tuning activado tanto en las capas de vision (finetune_vision_layers=True) como en las de lenguaje (finetune_language_layers=True). El adaptador resultante contiene 696 tensores LoRA (192 de vision y 504 de lenguaje), que el autor verifica que se fusionan limpiamente en el modelo base BF16. La salida es estructurada: cajas delimitadoras en coordenadas normalizadas [0..1000] y marcadores de posicion tipados y reversibles.

El entrenamiento consta de una fase de SFT con LoRA y una fase posterior de 60 pasos de GRPO con recompensas verificables deterministas. Las recompensas combinan emparejamiento por IoU/F2, una penalizacion por falsas redacciones sobre negativos duros y una penalizacion por sobremarcado de area. El dataset de entrenamiento son 700 fotogramas sinteticos de escritorio (1440x900 y 1600x900) generados con Pillow sobre 9 plantillas sinteticas, con aproximadamente un 11% de negativos limpios. El autor declara que no se uso ningun dato, plantilla o lista de entidades de screenpipe/screenleak para entrenamiento, ajuste de prompts ni seleccion de checkpoints, y que su benchmark interno OOD DevScreenPII-v0 (n=100, 4 plantillas no vistas, 475 secretos, 375 negativos duros) permanecio congelado durante todas las ejecuciones.

## Capacidades

- Deteccion de secretos visuales y PII en capturas de pantalla de escritorio, con salida de cajas delimitadoras en rango normalizado [0..1000].
- Generacion de marcadores de posicion tipados y reversibles (por ejemplo [[API_KEY#1]], [[EMAIL#1]]) para redaccion selectiva.
- Deteccion por categorias: correo electronico privado, secretos, URL privada, telefono privado, empresa privada, canal privado, direccion privada, persona privada y repositorio privado.
- Condicionamiento por politica (policy-conditioned): el comportamiento de redaccion depende de un perfil de politica, como policy_profile=desktop_privacy.
- Salida JSON valida (100% en las evaluaciones reportadas) adecuada para integracion en pipelines.
- Capacidad de computer-use / analisis de pantalla orientada a middleware de privacidad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a integrarse en flujos de agentes CUA, aunque no se detalla razonamiento multi-paso nativo.
- Capacidades multilingues: solo ingles (en).
- Capacidades especiales: pensamiento (thinking mode), vision o audio adicionales no disponibles en la informacion proporcionada.

## Casos de uso

- Middleware de privacidad en computer-use agents: el modelo se integra como preflight (repositorio cu-preflight, menos de 430 LOC) para redactar secretos y PII de cada captura antes de que el agente la procese o la envie a un servicio externo, aprovechando su ejecucion local y coste cero por inferencia.
- Redaccion automatica de capturas de pantalla para soporte y depuracion: antes de adjuntar una captura a un ticket, el modelo detecta correos, telefonos, direcciones y secretos y los sustituye por marcadores tipados reversibles, manteniendo la trazabilidad.
- Cumplimiento y auditoria de datos: en flujos donde se almacenan capturas de escritorio (por ejemplo, grabacion de sesion), el modelo actua como filtro que elimina PII y secretos antes del almacenamiento, con salida JSON validada.
- Deteccion de fugas de credenciales en pantallas de desarrollo: sobre consolas, DevTools o terminales (plantillas ood_light_devtools y ood_support_console), el modelo identifica claves de API y secretos con alta precision reportada (100% de precision en ood_light_devtools).
- Automatizacion de escritorio con privacidad por diseno: en pipelines de automatizacion que capturan la pantalla para decidir acciones, el modelo filtra informacion sensible en local, evitando enviar datos a APIs de vision propietarias.
- Procesamiento por lotes en hardware modesto: con cuantizacion Q4_K_M y mmproj-F16 el modelo se ejecuta en una Tesla T4 16GB con latencias p50 reportadas de unos 12 segundos por fotograma, adecuado para procesamiento por lotes o asincrono mas que para tiempo real.
- Despliegue en entornos air-gapped: al ser local y Apache-2.0, puede ejecutarse en maquinas sin conexion, util en entornos regulados donde no se permite enviar capturas a la nube.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre screenpipe/screenleak Sample-30 (n=30: 25 PII + 5 negativos limpios, 133 spans, evaluacion oficial, zero-shot):

| Modelo | Local | Region ZL | Strict ZL | Span recall (133) | Oversmash en negativos | p50 latencia | Coste / 1k |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-4-neon | API | 56.0% | 52.0% | 83.5% | 0.0% | 10.723 ms | 22,73 $ |
| claude-opus-5-5 | API | 52.0% | 44.0% | 85.0% | 0.0% | 8.018 ms | ~20,00 $ |
| gpt-6.2-astra | API | 52.0% | 20.0% | 79.7% | 0.0% | 6.380 ms | 61,38 $ |
| ScreenGuard-VLM-4B-v3 (NF4+LoRA, 1536px) | Local (4B) | 48.0% | 32.0% | 80.5% | 0.0% | 14.927 ms (T4) | 0 $ |
| ScreenGuard-VLM-4B-v3 (Q8_0 + mmproj-F16, 1536px) | Local (4B) | 44.0% | 28.0% | 75.9% | 0.0% | 15.319 ms (T4) | 0 $ |
| gemma_4_31b | Local (31B) | 44.0% | 28.0% | 73.7% | 0.0% | 50.435 ms | 0 $ |
| ScreenGuard-VLM-4B-v3 (Q4_K_M + mmproj-F16, 1536px) | Local (4B) | 40.0% | 28.0% | 75.2% | 0.0% | 12.074 ms (T4) | 0 $ |
| rfdetr (screenpipe tiled, CC-BY-NC) | Local | 36.0% | 24.0% | 79.7% | 60.0% | 3.351 ms | 0 $ |
| rfdetr_1pass | Local | 32.0% | 24.0% | 78.2% | 20.0% | 701 ms | 0 $ |
| ocr_gliner2 | Local | 28.0% | 24.0% | 66.9% | 100.0% | 1.887 ms | 0 $ |
| gemini_flash_lite | API | 24.0% | 12.0% | 72.9% | 0.0% | 2.525 ms | 1,33 $ |
| Base Qwen3-VL-4B-Instruct (1024px) | Local (4B) | 8.0% | 0.0% | 21.8% | 0.0% | 1.775 ms | 0 $ |

Recall por categoria zero-shot (PyTorch/Unsloth NF4+LoRA, 1536px):

| Categoria | Cantidad | Recall region | Recall estricto |
|---|---:|---:|---:|
| private_email | 22 | 100.0% | 100.0% |
| secret | 11 | 100.0% | 100.0% |
| private_url | 9 | 100.0% | 33.3% |
| private_phone | 6 | 100.0% | 100.0% |
| private_company | 10 | 80.0% | 80.0% |
| private_channel | 5 | 80.0% | 80.0% |
| private_address | 4 | 75.0% | 75.0% |
| private_person | 60 | 70.0% | 68.3% |
| private_repo | 6 | 33.3% | 33.3% |

Resultados sobre DevScreenPII-v0 congelado (n=100, 4 plantillas OOD no vistas, 475 secretos, 375 negativos duros):

| Etapa | Region ZL | F2@IoU>=0.5 | Precision | Recall | FRR negativos duros | Oversmash % | JSON valido | RLVR medio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-VL-4B-Instruct | 18.0% | 0.7038 | 70.6% | 70.3% | 13.60% | 1.178% | 100% | 0.6700 |
| v3 SFT (1536px) | 30.0% | 0.7862 | 91.2% | 76.0% | 0.27% | 0.058% | 100% | 0.8116 |
| v3 SFT + GRPO (1536px) | 41.0% | 0.8233 | 89.9% | 80.6% | 0.53% | 0.082% | 100% | 0.8387 |

Desglose por plantilla OOD (v3 SFT+GRPO): ood_billing_table 92.0% ZL / 98.4% recall; ood_bank_statement 72.0% ZL / 94.4% recall; ood_support_console 0.0% ZL / 73.6% recall; ood_light_devtools 0.0% ZL / 50.0% recall (100.0% precision, 0.0% FRR en negativos duros).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 4B parametros; en cuantizacion Q4_K_M cabe comodamente en 16GB y en GPUs de consumo con 8GB o mas; la referencia NF4+LoRA se ejecuto en Tesla T4 16GB.
- GPU recomendadas: Tesla T4 16GB (probada por el autor), asi como A100, H100 o RTX 4090 para mayor throughput; el modelo es lo bastante pequeno para GPUs de consumo.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M o Q8_0; la VRAM necesaria no se detalla numericamente en la informacion disponible.
- Opciones de despliegue: llama.cpp (revision 0bc838c reportada, con GGUF Q8_0 / Q4_K_M y mmproj-F16), PyTorch/Unsloth con NF4+LoRA, y adaptador PEFT sobre el modelo base. Otras opciones como vLLM, Ollama o TGI no se confirman en la informacion disponible.
- Latencia y throughput: en Tesla T4 16GB, p50 de 14.927 ms (NF4+LoRA), 15.319 ms (Q8_0) y 12.074 ms (Q4_K_M) por fotograma; 2,25-2,31 s en el caso de negativos limpios. El throughput agregado no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Local | Region ZL | Strict ZL | Span recall | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| ScreenGuard-VLM-4B-v3 | 4B | Si | 48.0% | 32.0% | 80.5% | Apache-2.0 | HF (adaptador + GGUF) |
| gemma_4_31b | 31B | Si | 44.0% | 28.0% | 73.7% | no disponible | no disponible |
| rfdetr (screenpipe tiled) | no disponible | Si | 36.0% | 24.0% | 79.7% | CC-BY-NC | no disponible |
| ocr_gliner2 | no disponible | Si | 28.0% | 24.0% | 66.9% | no disponible | no disponible |
| Base Qwen3-VL-4B-Instruct | 4B | Si | 8.0% | 0.0% | 21.8% | Apache-2.0 | HF |

Frente a APIs propietarias, ScreenGuard-VLM-4B-v3 queda por debajo en region ZL (48.0% frente a 52-56%) pero con span recall competitivo (80.5% frente a 79.7-85.0%) y coste cero, ademas de ejecucion local. Frente a gemma_4_31b, obtiene mejor region ZL con un modelo 7,75 veces menor en parametros. Frente a rfdetr y ocr_gliner2, mejora en region ZL y elimina practicamente el sobremarcado en negativos limpios (0.0% frente a 60.0% y 100.0% respectivamente).

## Limitaciones y advertencias

- Entrenado exclusivamente sobre 700 fotogramas sinteticos de escritorio de 9 plantillas; el rendimiento en plantillas o entornos reales no representados puede degradarse, como muestran los 0.0% de region ZL en ood_support_console y ood_light_devtools.
- Solo soporta ingles (en); el rendimiento en capturas con texto en otros idiomas no esta documentado.
- Recall limitado en algunas categorias: private_repo 33.3%, private_person 70.0%, private_address 75.0% y private_url estricto 33.3%.
- Riesgo de alucinacion o de falsas redacciones: aunque el FRR en negativos duros es bajo (0.53% en DevScreenPII-v0), no es nulo; una falsa redaccion puede ocultar informacion legitima.
- El autor reconoce deriva de etiquetas (label drift) entre private_url y PRIVATE_ORG/PRIVATE_REPO, lo que afecta al recall estricto.
- Latencia alta en hardware modesto (12-15 s por fotograma en T4), poco adecuada para aplicaciones interactivas en tiempo real sin optimizacion.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-4B-Instruct y de los pesos GGUF del repositorio separado.
- El modelo es un adaptador LoRA: requiere fusion o carga sobre el modelo base, lo que anade complejidad de despliegue frente a un checkpoint completo.
- No se detallan sesgos especificos ni evaluaciones de robustez frente a ataques adversariales en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jagrit/ScreenGuard-VLM-4B-v3
- GGUF + mmproj: https://huggingface.co/jagrit/ScreenGuard-VLM-4B-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Codigo de entrenamiento, compositor y evaluacion: https://github.com/jagritvats/screenguard-vlm
- Middleware de privacidad CUA: https://github.com/jagritvats/cu-preflight
- Benchmark screenpipe/screenleak: https://github.com/screenpipe/screenleak
