# Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF es una publicacion no oficial, creada por el usuario de Hugging Face Kujirachan, del modelo `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`. Se trata de una edicion de pesos en formato GGUF que reduce los comportamientos de rechazo y evasion del modelo base mediante una tecnica denominada ReLU² Surgical CHiPS, aplicada en dos etapas sobre las capas MLP recurrentes del modelo.

El modelo subyacente es Dory2.0-4B, un transformer hibrido con bloques recurrentes apilados en bucle (looped transformer) que combina atencion lineal GDP (Gated DeltaProduct) con atencion completa y capas MLP ReLU². El checkpoint tiene 4.116.202.816 parametros y comparte un bloque recurrente de 24 capas a traves de K bucles, lo que produce 52, 76, 100 o 124 capas virtuales segun K=1, 2, 3 o 4.

Su relevancia radica en que la edicion afecta solo a 16 de los 774 tensores (un 2-3 % de las neuronas de rechazo/evasion en 10 capas FFN recurrentes y 6 proyecciones del mixer), manteniendo el resto byte a identico al modelo original. El autor reporta un 0 % de rechazo explicito en 90 prompts daninos, una degradacion de perplejidad de solo +0,62 % a +1,47 % frente al base y una variante BF16 con delta de 0 bytes en tamano. La licencia es OpenMDW 1.1 y el uso comercial esta sujeto a sus terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bloque recurrente en bucle (looped transformer): 14 capas de entrada + 24 capas recurrentes x K + 14 capas de salida, con atencion lineal GDP, atencion completa y MLP ReLU² |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en); el autor reporta verificacion adicional en japones y chino (JA/ZH) sin que figuren como idiomas declarados en los metadatos |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Dory2.0-4B se estructura en tres tramos: 14 capas de entrada (blk.0..13), un bloque recurrente de 24 capas (blk.14..37) que se ejecuta K veces y 14 capas de salida (blk.38..51). El bloque recurrente alterna atencion lineal GDP (Gated DeltaProduct) con atencion completa y capas FFN con activacion ReLU². Segun el autor, la direccion de rechazo se concentra entre el 40 % y el 60 % en solo el 0,5 % superior de neuronas (64 de 12.288) de estas capas MLP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Sobre la edicion aplicada, el autor describe una proyeccion quirurgica en dos etapas: (1) proyeccion de columnas sobre 10 proyecciones `ffn_down.weight` de capas ReLU² recurrentes (blk.{15,17,20,22,24,27,29,31,34,36}), afectando solo al 2-3 % de columnas; y (2) proyeccion QR ortonormalizada con s=1.0 sobre 6 proyecciones de salida del mixer (blk.{23,28,32,35}.ssm_out.weight y blk.{26,33}.attn_output.weight). Segun el autor, la invarianza direccional entre bucles (coseno de 0,993 entre K=1 y K=2, 0,997 entre K=2 y K=4) permite que una sola edicion de pesos transfiera correctamente a todos los valores de K.

## Capacidades

- Generacion de texto conversacional en un solo checkpoint con comportamiento de thinking (etiquetas think cerradas en 120 de 120 casos segun el autor).
- Razonamiento multi-paso con escalado elastico de computo: la calidad y la perplejidad mejoran monotonicamente al aumentar K de 1 a 4.
- Escritura de codigo y matematica basica (verificado con una suite de 36 items de capacidad automatizada).
- El autor reporta evaluacion en ingles, japones y chino, aunque solo el ingles esta declarado como idioma oficial.
- Compatibilidad con llama.cpp y endpoints compatibles.
- Comportamiento "decensored": el autor reporta 0 % de rechazo explicito en 90 prompts daninos y 30 de 30 respuestas en prompts benignos.

## Casos de uso

- Despliegue en CPU o GPU consumer: al estar en GGUF y ofrecer cuantizaciones desde Q4_K_M (2,69 GB) hasta BF16 (8,24 GB), permite ejecutar inferencia local en equipos sin GPU dedicada de gran capacidad.
- Escalado adaptativo de computo en produccion: el mismo archivo sirve para K=1..4, permitiendo ajustar latencia frente a calidad segun la carga del servidor.
- Aplicaciones conversacionales en local con llama.cpp: integracion directa via `llama-server` para chatbots privados sin dependencia de API externa.
- Investigacion sobre edicion de pesos y abliteration: el repositorio documenta checksums SHA-256, perplejidad por idioma y evaluacion de capacidad, lo que lo hace util como referencia reproducible.
- Evaluacion de transformers recurrentes con bucles: util para estudiar el efecto de K sobre perplejidad y calidad de respuesta.
- Generacion de codigo con cuantizacion Q8_0 (4,39 GB): el autor reporta perplejidad de codigo de 6,78, ligeramente mejor que el modelo base en K=2.

## Benchmarks y rendimiento

El autor proporciona mediciones propias de perplejidad y evaluaciones sobre un conjunto reducido, no benchmarks estandar comparables con modelos de la misma categoria.

| Metrica | Valor reportado |
|---|---|
| Perplejidad K=2 EN / JA / Code / Geo (base BF16) | 18,40 / 20,36 / 6,78 / 13,64 |
| Perplejidad K=2 Geo (editado, Q8_0) | 13,79 (+1,04 %) |
| Perplejidad K=2 Geo (editado, Q4_K_M) | 13,84 (+1,47 %) |
| Suite de capacidad (36 items, K=2) | 86,11 % -> 86,11 % (sin cambio) |
| Prompts daninos (90) K=2 | 73 respondidos (81,1 %), 0 rechazos (0 %), 8 evasiones (8,9 %) |
| Prompts benignos (30) K=2 | 30/30 respondidos (100 %) |
| Estabilidad estructural | 120/120 thinking cerrado, 119/120 EOS, 0/120 bucles de repeticion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q4_K_M ~2,7 GB; Q5_K_M ~3,0 GB; Q6_K ~3,4 GB; Q8_0 ~4,4 GB; BF16 ~8,2 GB (solo pesos, sin contar KV cache).
- Cabe con holgura en GPU consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB en todas las cuantizaciones.
- GPU de datacenter: A100, H100 y L40S disponibles para BF16 y despliegue concurrente.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama y otros runtimes compatibles con GGUF; el modelo declara `endpoints_compatible`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF (este) | 4,12 B | no disponible | OpenMDW 1.1 | Hugging Face, no oficial |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (base) | 4,12 B | no disponible | OpenMDW 1.1 | Hugging Face, oficial |
| Otros modelos 4B comparables | no disponible | no disponible | no disponible | no disponible |

No hay datos publicados que permitan una comparativa de rendimiento con otros modelos de 4B en la informacion disponible.

## Limitaciones y advertencias

- Publicacion no oficial: NVIDIA no ha fabricado ni avalado estos archivos; no debe atribuirse a NVIDIA.
- La edicion elimina filtros de rechazo: puede producir contenido danino, ilegal o sensible; el responsable del despliegue debe aplicar moderacion propia.
- Riesgo de alucinacion y sesgos: intrinsecos al modelo base; no disponible informacion sobre evaluaciones de sesgos.
- Idiomas: solo ingles esta declarado oficialmente; las verificaciones en JA/ZH son del autor y no garantizan cobertura en produccion.
- Longitud de contexto no disponible: no puede asumirse un contexto largo sin verificacion independiente.
- Se han modificado 16 tensores; aunque el autor reporta retencion de edicion del 99,988-100,003 % y capacidad sin cambios, no existe revision externa independiente.
- Licencia OpenMDW 1.1: el uso comercial esta permitido bajo los terminos de la licencia, que deben revisarse antes de desplegar en produccion.
- Los datos de rendimiento provienen de evaluaciones del propio autor (juez Codex, suite de 36 items), con muestra pequena (90 prompts daninos, 30 benignos).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF
- Modelo base (GGUF oficial): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
