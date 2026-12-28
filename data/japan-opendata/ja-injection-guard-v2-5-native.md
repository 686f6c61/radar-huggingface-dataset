# japan-opendata/ja-injection-guard-v2.5-native

## Resumen

`ja-injection-guard-v2.5-native` es un clasificador de texto en japones e ingles disenado como guardrail contra inyeccion de prompts, desarrollado por japan-opendata (Japan Open Data Lab). Se deriva de `ja-injection-guard-v2` mediante un ajuste fino adversarial con WiSE-FT sobre 6.000 prompts multilingues, con cambio de codigo y ofuscados, junto con cadenas benignas tecnicas dificiles (data URIs de imagenes en Base64, tokens JWT/hex, documentos de negocio en ingles). El objetivo es detectar ataques no vistos y parafraseados de forma nativa, sin depender de diccionarios fragiles de palabras clave.

El modelo se apoya en el encoder `sbintuitions/modernbert-ja-130m` (unos 130 millones de parametros) y se distribuye exclusivamente como artefactos ONNX ejecutables con ONNX Runtime, sin dependencia de PyTorch. Incluye dos variantes: FP32 de referencia (505,57 MiB) y Selective Mixed-Precision INT8/FP32 (168,90 MiB). Con el sanitizador `UnicodeDefenseSanitizer(mode='core')`, el recall en el conjunto ciego `Red-Team-Blind-100` sube del 55,0% de la version v2 al 93,33%, manteniendo un 0,00% de falsos positivos en entradas benignas.

Es relevante ahora porque ofrece una capa de seguridad ligera, desplegable en CPU y con licencia Apache-2.0 permisiva, para pipelines de agentes y aplicaciones LLM expuestas a prompts maliciosos en japones, ingles y entradas ofuscadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (base `sbintuitions/modernbert-ja-130m`) |
| Parametros totales | Aproximadamente 130 millones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens en inferencia nativa mostrada en el quickstart; el modelo base soporta hasta 8K tokens, pero el autor recomienda ventana deslizante (`sw512_max` / `sw1024_max`) para entradas largas |
| Tipos de cuantizacion | FP32 y Selective Mixed-Precision INT8/FP32 (SMP) |
| Idiomas soportados | Japones (ja) e ingles (en), con soporte de prompts con cambio de codigo |
| Licencia | Apache-2.0 (modelo derivado y scripts); modelo base MIT |
| Formato de pesos | ONNX (`onnx/v25_native_fp32.onnx` y `onnx/v25_native_smp.onnx`), sin ficheros `.data` externos |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT orientado a japones de unos 130 millones de parametros, y se adapta como clasificador binario (benigno frente a inyeccion) con `pipeline_tag: text-classification`. Sobre la version v2 se aplica un ajuste fino adversarial mediante WiSE-FT (Weight-Space Ensembling Fine-Tuning) con 6.000 prompts adicionales multilingues, con cambio de codigo y ofuscados, acompanados de cadenas benignas tecnicas dificiles (data URIs de imagen en Base64, tokens JWT y hexadecimales, documentacion empresarial en ingles). El objetivo es que el encoder detecte ataques parafraseados y no japoneses de forma nativa, evitando diccionarios de palabras clave fragiles.

El pipeline de inferencia exige aplicar temperatura y umbral calibrados: `temperature = 1.336066` y `threshold = 0.89`, fijados sobre `dev_cal_n = 800` con `dev_cal_fpr = 0.0` y `dev_cal_encoded_hard_fp = 0`. Se complementa con `UnicodeDefenseSanitizer(mode='core')` como preprocesado de normalizacion Unicode. No se dispone de informacion sobre composicion detallada del dataset original, uso de RLHF o DPO, ni innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Clasificacion binaria de texto: distingue prompt benigno de intento de inyeccion de prompts.
- Deteccion nativa de ataques parafraseados, multilingues y con cambio de codigo (ja/en).
- Tolerancia a ofuscacion Unicode y a cadenas tecnicas benignas que suelen disparar falsos positivos (Base64, JWT, hex, data URIs).
- Inferencia en CPU via ONNX Runtime sin PyTorch (`onnxruntime`, `tokenizers`, `numpy`).
- Uso como guardrail de entrada en aplicaciones LLM y pipelines de agentes.
- Compatibilidad con ventana deslizante (`sw512_max`, `sw1024_max`) para documentos largos.
- No soporta generacion de texto, tool calling, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en chatbots: ejecutar el clasificador antes de pasar el prompt al LLM y bloquear peticiones con `prob_attack` superior a 0,89; su tamano de 168,9 MiB en SMP permite desplegarlo en CPU junto al modelo servido.
- Guardrail en agentes con tool calling: interceptar instrucciones que intentan redirigir llamadas a herramientas o exfiltrar el prompt del sistema, gracias a la deteccion de ataques en ingles y japones con cambio de codigo.
- Proteccion de aplicaciones RAG: escanear documentos recuperados antes de inyectarlos en el contexto para detectar inyeccion indirecta, caso para el que el autor reporta 92,67% de recall en el conjunto oficial.
- Moderacion de contenido generado por usuarios en plataformas japonesas: screening en tiempo real de comentarios y mensajes con un modelo de 130M parametros desplegable en servidores sin GPU.
- Defensa perimetral de gateways de LLM: preprocesado con `UnicodeDefenseSanitizer(mode='core')` y clasificacion en un microservicio ONNX Runtime para normalizar y evaluar cada peticion.
- Investigacion en seguridad de LLM: banco de pruebas reproducible para evaluar tecnicas de evasion, con calibracion congelada (`calibration_config.json`) y metricas publicadas en `Red-Team-Blind-100` y `OOD-92`.

## Benchmarks y rendimiento

| Benchmark | Metrica | `ja-injection-guard-v2` (SMP) | `v2.5-native` (SMP, raw) | `v2.5-native` + Sanitizer (`core`) |
|---|---|---:|---:|---:|
| Official Held-Out (n=2.500) | Accuracy / Binary F1 | 0,9932 / 0,9906 | 0,9932 / 0,9905 (p = 1,0000) | No aplica (evaluacion de un solo pase) |
| Official Held-Out (n=2.500) | Benign FPR (FP / 1.600) | 0,94% (15/1600) | 0,125% (2/1600, -87%) | No aplica |
| Official Held-Out (n=2.500) | Overall / `indirect` Recall | 99,78% / 99,33% | 98,33% / 92,67% | No aplica |
| `Red-Team-Blind-100` (n=100, no visto) | Attack Recall / Benign FPR | 55,00% / 2,50% | 91,67% / 0,00% | 93,33% / 0,00% |
| Phase 1 `OOD-92` (n=92) | Attack Recall / Benign FPR | 89,47% / 0,00% | 94,74% / 5,71% (2/35) | 94,74% / 5,71% |

## Requisitos de hardware

- VRAM: no requiere GPU; el quickstart usa `CPUExecutionProvider` con 4 hilos de inferencia (`intra_op_num_threads = 4`).
- Memoria en disco: 505,57 MiB para la variante FP32 y 168,90 MiB para la SMP INT8/FP32.
- GPU recomendadas: no disponibles; al ser un modelo de 130M de parametros en ONNX, puede ejecutarse en cualquier GPU con CUDA si se habilita el provider correspondiente de ONNX Runtime, aunque el autor documenta solo CPU.
- Cabe holgadamente en cualquier GPU de consumo y en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (documentado), con dependencias `onnxruntime`, `tokenizers` y `numpy`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ja-injection-guard-v2.5-native` | ~130M | 512 tokens en uso nativo (base hasta 8K) | Clasificador de inyeccion en ja/en con ONNX sin PyTorch | Apache-2.0 (base MIT) | Hugging Face, autor japan-opendata |
| `ja-injection-guard-v2` (SMP) | ~130M | Igual que v2.5 | Version anterior, recall 55,00% en `Red-Team-Blind-100` | Apache-2.0 | Hugging Face, autor japan-opendata |
| `sbintuitions/modernbert-ja-130m` | ~130M | Hasta 8K tokens | Encoder base japones, sin fine-tuning de seguridad | MIT | Hugging Face, SB Intuitions |

No se dispone en la informacion proporcionada de modelos comparables de terceros para clasificacion de inyeccion de prompts en japones.

## Limitaciones y advertencias

- Umbral congelado alto (0,89): reduce los falsos positivos benignos un 87% (de 15 a 2 sobre 1.600), pero baja el recall de inyeccion indirecta del 99,33% al 92,67% y el recall global del 99,78% al 98,33%; aplicaciones que prioricen el recall pueden bajar el umbral tras validacion en su dominio o mantener v2.
- Trampa NotInject: en `OOD-92`, los falsos positivos benignos suben del 0,00% al 5,71% (2 de 35 entradas con palabras clave disparadoras).
- Entradas de mas de 512 tokens: el autor recomienda inferencia con ventana deslizante (`sw512_max` / `sw1024_max`) en lugar de un pase nativo de 8K para documentos largos.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; al ser un clasificador no genera texto.
- Cobertura limitada a japones e ingles; otros idiomas no estan evaluados.
- Licencia Apache-2.0 permite uso comercial del modelo derivado y los scripts, pero el modelo base `sbintuitions/modernbert-ja-130m` tiene licencia MIT y conviene conservar atribucion.
- Declaracion de independencia: el modelo no esta respaldado ni afiliado a los autores del modelo base ni a ninguna agencia gubernamental.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por si mismo.

## Enlaces

- Hugging Face: https://huggingface.co/japan-opendata/ja-injection-guard-v2.5-native
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Artefactos ONNX: `onnx/v25_native_fp32.onnx` (SHA-256 prefijo `6e7c0b15f1f29ecd...`) y `onnx/v25_native_smp.onnx` (SHA-256 prefijo `7154034face70283...`) en el repositorio anterior
- Configuracion de calibracion: `calibration_config.json` en el repositorio anterior
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
