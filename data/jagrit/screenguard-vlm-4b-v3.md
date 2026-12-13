# jagrit/ScreenGuard-VLM-4B-v3

## Resumen

ScreenGuard-VLM-4B-v3 es un adaptador LoRA de tipo vision-language desarrollado por el usuario jagrit, construido sobre el modelo base Qwen/Qwen3-VL-4B-Instruct. Su propósito es especializado y concreto: detectar secretos y datos de identificación personal (PII) en capturas de pantalla de escritorio, devolviendo cajas delimitadoras en coordenadas normalizadas [0..1000] en formato JSON y etiquetando cada fragmento con un marcador de posición tipado (por ejemplo, `[[API_KEY#1]]` o `[[EMAIL#1]]`) para que herramientas posteriores puedan redactar y restaurar valores de forma local.

El modelo resuelve un problema de privacidad en el contexto de agentes de uso de ordenador (computer-use agents): cuando un agente captura la pantalla para razonar sobre ella, puede filtrar secretos visibles (claves de API, correos, teléfonos, direcciones) hacia servicios remotos. ScreenGuard actúa como un preflight local que identifica y permite redactar esos datos antes de que la imagen salga del dispositivo. Con 4B parámetros y licencia Apache 2.0, es desplegable en hardware de consumo.

La relevancia actual del modelo reside en su enfoque de entrenamiento: SFT con LoRA sobre visión y lenguaje seguido de 60 pasos de GRPO con recompensas deterministas (IoU/F2 en cajas, penalización por falsa redacción en negativos duros y penalización por sobredimensionado de área). Se distribuye como adaptador PEFT (0,3 GB) y también en formato GGUF con un mmproj ajustado, lo que permite inferencia local con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (base Qwen3-VL-4B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 4B (modelo base); adaptador LoRA de 0,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (BitsAndBytes), Q8_0, Q4_K_M (GGUF); mmproj-F16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer vision-language de 4B parámetros. Sobre él se aplica un LoRA con r=32 y lora_alpha=64, con `finetune_vision_layers=True` y `finetune_language_layers=True`, es decir, se ajustan tanto las capas visuales como las de lenguaje. El adaptador resultante contiene 696 tensores (192 de visión y 504 de lenguaje), que se fusionan en BF16 sobre el modelo base para el despliegue.

El entrenamiento se realizó exclusivamente sobre 700 capturas de pantalla sintéticas de 1440x900 y 1600x900 generadas con Pillow, distribuidas en 9 plantillas, con aproximadamente un 11% de negativos limpios. No se usaron imágenes, anotaciones, plantillas ni listas de entidades de screenpipe/screenleak para entrenamiento, ajuste de prompt ni selección de checkpoint. Tras el SFT se aplicaron 60 pasos de GRPO con recompensas deterministas: coincidencia de cajas por IoU/F2, penalización por falsa redacción en negativos duros y penalización por sobredimensionado de área. El conjunto de evaluación interno (DevScreenPII-v0, n=100, 4 plantillas no vistas, 475 secretos y 375 negativos duros) permaneció congelado durante todas las ejecuciones.

## Capacidades

- Detección de PII y secretos en capturas de pantalla: correos, claves de API, teléfonos, direcciones, personas, empresas, canales, URLs y repositorios.
- Salida estructurada en JSON con cajas delimitadoras en coordenadas normalizadas [0..1000].
- Etiquetado con marcadores de posición tipados (`[[API_KEY#1]]`, `[[EMAIL#1]]`) para redacción y restauración local.
- Aceptación de un perfil de política (por ejemplo, `desktop_privacy`) que condiciona la detección.
- Capacidad de operar como paso previo (preflight) en pipelines de agentes de uso de ordenador.
- Capacidad de rechazo en imágenes limpias (negativos duros), con 0% de sobredimensionado en el conjunto de negativos limpios evaluado.
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de tool calling, razonamiento multi-paso general ni modo thinking en la información disponible.

## Casos de uso

- Preflight de privacidad en agentes de uso de ordenador: antes de enviar una captura a un modelo remoto, ScreenGuard detecta y etiqueta secretos visibles para que el middleware (cu-preflight) los redacte localmente, evitando fugas de claves y datos personales.
- Redacción automática de capturas para soporte técnico: en herramientas de captura y compartición de pantalla, el modelo identifica correos, teléfonos y direcciones y devuelve marcadores que permiten sustituirlos por valores ficticios antes de almacenar o enviar la imagen.
- Auditoría de fugas en grabaciones de pantalla: procesado por lotes de capturas para localizar secretos expuestos (claves de API en terminales, correos en clientes de correo) y generar informes con coordenadas para revisión humana.
- Protección en entornos de desarrollo: integración en pipelines que capturan la pantalla del desarrollador para documentación o depuración, redactando claves de API y URLs privadas antes de que la imagen salga del equipo.
- Middleware para herramientas de computer-use en producción: el modelo actúa como filtro local de bajo coste (0 $ por 1k inferencias) que reduce el riesgo de enviar PII a APIs de terceros, con latencias de 12-15 s en T4 y opción de cuantización Q4_K_M.
- Cumplimiento de privacidad en estaciones de trabajo compartidas: despliegue local con llama.cpp sobre GPU de consumo para monitorizar capturas y alertar sobre secretos visibles en pantalla antes de compartir escritorio o grabar sesiones.

## Benchmarks y rendimiento

Resultados zero-shot sobre screenpipe/screenleak Sample-30 (n=30: 25 imágenes con PII y 5 negativos limpios, 133 spans, scorer oficial):

| Modelo | Local | Region ZL | Strict ZL | Span Recall (133) | Oversmash en negativos limpios | p50 latencia | Coste / 1k |
|---|---|---:|---:|---:|---:|---:|---:|
| gemini-4-neon | API | 56,0% | 52,0% | 83,5% | 0,0% | 10.723 ms | 22,73 $ |
| claude-opus-5-5 | API | 52,0% | 44,0% | 85,0% | 0,0% | 8.018 ms | ~20,00 $ |
| gpt-6.2-astra | API | 52,0% | 20,0% | 79,7% | 0,0% | 6.380 ms | 61,38 $ |
| ScreenGuard-VLM-4B-v3 (NF4+LoRA, 1536px) | Local (4B) | 48,0% (12/25) | 32,0% (8/25) | 80,5% (107/133) | 0,0% (0/5) | 14.927 ms (T4) | 0 $ |
| ScreenGuard-VLM-4B-v3 (Q8_0 + mmproj-F16, 1536px) | Local (4B) | 44,0% (11/25) | 28,0% (7/25) | 75,9% (101/133) | 0,0% (0/5) | 15.319 ms (T4; 2,31 s en limpio) | 0 $ |
| gemma_4_31b | Local (31B) | 44,0% | 28,0% | 73,7% | 0,0% | 50.435 ms | 0 $ |
| ScreenGuard-VLM-4B-v3 (Q4_K_M + mmproj-F16, 1536px) | Local (4B) | 40,0% (10/25) | 28,0% (7/25) | 75,2% (100/133) | 0,0% (0/5) | 12.074 ms (T4; 2,25 s en limpio) | 0 $ |
| rfdetr (screenpipe tiled, CC-BY-NC) | Local | 36,0% | 24,0% | 79,7% | 60,0% | 3.351 ms | 0 $ |
| rfdetr_1pass | Local | 32,0% | 24,0% | 78,2% | 20,0% | 701 ms | 0 $ |
| ocr_gliner2 | Local | 28,0% | 24,0% | 66,9% | 100,0% | 1.887 ms | 0 $ |
| gemini_flash_lite | API | 24,0% | 12,0% | 72,9% | 0,0% | 2.525 ms | 1,33 $ |
| Base Qwen3-VL-4B-Instruct (1024px) | Local (4B) | 8,0% | 0,0% | 21,8% | 0,0% | 1.775 ms | 0 $ |

Recall por categoría zero-shot en Sample-30 (PyTorch/Unsloth NF4+LoRA, 1536px):

| Categoría | Cantidad | Region Recall | Strict Recall |
|---|---:|---:|---:|
| private_email | 22 | 100,0% (22/22) | 100,0% (22/22) |
| secret | 11 | 100,0% (11/11) | 100,0% (11/11) |
| private_url | 9 | 100,0% (9/9) | 33,3% (3/9) |
| private_phone | 6 | 100,0% (6/6) | 100,0% (6/6) |
| private_company | 10 | 80,0% (8/10) | 80,0% (8/10) |
| private_channel | 5 | 80,0% (4/5) | 80,0% (4/5) |
| private_address | 4 | 75,0% (3/4) | 75,0% (3/4) |
| private_person | 60 | 70,0% (42/60) | 68,3% (41/60) |
| private_repo | 6 | 33,3% (2/6) | 33,3% (2/6) |

Resultados sobre DevScreenPII-v0 congelado (n=100, 4 plantillas no vistas):

| Etapa | Region ZL | F2@IoU>=0,5 | Precision | Recall | FRR en negativos duros | Oversmash % | JSON válido | RLVR medio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-VL-4B-Instruct | 18,0% | 0,7038 | 70,6% | 70,3% | 13,60% | 1,178% | 100% | 0,6700 |
| v3 SFT (1536px) | 30,0% | 0,7862 | 91,2% | 76,0% | 0,27% | 0,058% | 100% | 0,8116 |
| v3 SFT + GRPO (1536px) | 41,0% | 0,8233 | 89,9% | 80,6% | 0,53% (2/375) | 0,082% | 100% | 0,8387 |

Desglose por plantilla OOD (v3 SFT+GRPO): `ood_billing_table` 92,0% ZL / 98,4% recall; `ood_bank_statement` 72,0% ZL / 94,4% recall; `ood_support_console` 0,0% ZL / 73,6% recall; `ood_light_devtools` 0,0% ZL / 50,0% recall (100,0% precision, 0,0% FRR en negativos duros).

## Requisitos de hardware

- VRAM estimada: el modelo base es de 4B parámetros; en NF4 (BitsAndBytes) requiere aproximadamente 4-6 GB, en Q8_0 alrededor de 5-6 GB y en Q4_K_M en torno a 3-4 GB, más el mmproj-F16.
- GPU recomendadas: Tesla T4 (16 GB) validada en los benchmarks; también cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM usando cuantización Q4_K_M o Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server`) con pesos GGUF y mmproj-F16; PyTorch/Unsloth con BitsAndBytes NF4 y LoRA; vLLM y TGI no se documentan en la información disponible.
- Latencia y throughput: p50 de 14.927 ms en T4 con NF4+LoRA a 1536px; 15.319 ms con Q8_0; 12.074 ms con Q4_K_M; en imágenes limpias, 2,25-2,31 s. El modelo base sin ajustar tarda 1.775 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Region ZL (Sample-30) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| ScreenGuard-VLM-4B-v3 | 4B | no disponible | 48,0% (NF4) / 44,0% (Q8_0) | Apache 2.0 | Local, PEFT y GGUF |
| gemma_4_31b | 31B | no disponible | 44,0% | no disponible | Local |
| Base Qwen3-VL-4B-Instruct | 4B | no disponible | 8,0% | Apache 2.0 | Local |
| rfdetr (screenpipe tiled) | no disponible | no disponible | 36,0% | CC-BY-NC | Local |
| ocr_gliner2 | no disponible | no disponible | 28,0% | no disponible | Local |

## Limitaciones y advertencias

- Entrenado exclusivamente con capturas sintéticas (700 imágenes, 9 plantillas); el rendimiento en capturas reales puede degradarse, como muestra el 0,0% de Region ZL en las plantillas OOD `ood_support_console` y `ood_light_devtools`.
- Sesgo hacia las plantillas sintéticas de entrenamiento; la generalización a interfaces reales no está garantizada.
- Deriva de etiquetas en `private_url` (Strict Recall del 33,3% frente a PRIVATE_ORG/PRIVATE_REPO) y bajo recall en `private_repo` (33,3%) y `private_person` (70,0%).
- Riesgo de alucinación en la localización de cajas: aunque el JSON es válido en el 100% de los casos evaluados, las coordenadas pueden ser imprecisas en layouts no vistos.
- Idiomas soportados limitados al inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene sus propios términos que deben revisarse.
- Latencia elevada en T4 (12-15 s por imagen a 1536px), lo que puede ser limitante en pipelines en tiempo real.
- El modelo es un adaptador LoRA; requiere fusionarse con el modelo base o cargarse junto a él, lo que añade complejidad de despliegue.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/jagrit/ScreenGuard-VLM-4B-v3
- Hugging Face (GGUF + mmproj): https://huggingface.co/jagrit/ScreenGuard-VLM-4B-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de código (entrenamiento, compositor, evaluación): https://github.com/jagritvats/screenguard-vlm
- Middleware CUA: https://github.com/jagritvats/cu-preflight
- Dataset de evaluación screenpipe/screenleak: https://github.com/screenpipe/screenleak
