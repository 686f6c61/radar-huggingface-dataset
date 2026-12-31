# batteryphil/Nanbeige4.3-3B-PRIME-VAULT

## Resumen

Nanbeige4.3-3B-PRIME-VAULT es una cuantización de 4 bits (Schur-GPTQ `P4_G32`, 4,50 bpw) del modelo Nanbeige4.3-3B, publicada por el usuario batteryphil bajo licencia Apache 2.0. El modelo base es un transformer "looped" de 22 capas físicas que se ejecutan en dos pasadas recurrentes, lo que da 44 capas efectivas, con 3.000 millones de parámetros. El paquete añade un puente FastKAN de 2,17 millones de parámetros entre el bucle 0 y el 1, kernels HIP nativos para RDNA4, decodificación especulativa sin pérdidas `T=5`, caché KV con presupuesto O(1) ("VAULT") mediante descarga de segmentos de 64 tokens y recuperación por shingles, y un servidor compatible con la API de OpenAI.

La propuesta es reducir el peso en VRAM de 8,3 GB (BF16) a unos 2,75–3,21 GB residentes (3,14 GB de pico con 32K de contexto), manteniendo según el autor el 100% de paridad en MMLU-57 (40/57, 70,18%) respecto a BF16 y alcanzando 62,5 tok/s en decodificación con `T=1` y entre 73,1 y 115,3 tok/s con especulación en una AMD Radeon RX 9060 XT de 16 GB bajo ROCm 7.2. Es relevante para quien necesite desplegar un modelo de razonamiento y código de 3B en GPU de consumo, especialmente en el ecosistema AMD/ROCm, donde las opciones de cuantización y kernel optimizados son escasas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (22 capas fisicas x 2 bucles recurrentes = 44 capas efectivas), con GQA y SwiGLU |
| Parametros totales | 3B (modelo base Nanbeige4.3-3B); pesos cuantizados de 2,35 GB en 4,50 bpw |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (modo VAULT O(1) KV, pico de 3,14 GB); longitud nativa del modelo base: no disponible |
| Tipos de cuantizacion | 4 bits Schur-GPTQ `P4_G32` (4,50 bpw), con transformadas Hadamard V/O en GQA (`H_128`) y balanceo de canales SwiGLU; KV cache en INT8 disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`nanbeige43_3b_p4_gptq.safetensors`) + checkpoint PyTorch del puente FastKAN (`nanbeige43_kan_bridge.pt`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de bucle recurrente: 22 capas físicas que se aplican dos veces (bucle 0 y bucle 1), equivaliendo a 44 capas efectivas. La cuantización emplea dos hessianos independientes, uno por cada bucle, además de transformadas Hadamard sobre las proyecciones V/O del GQA y balanceo de canales en el bloque SwiGLU. Sobre ese esqueleto, la release incorpora un puente FastKAN de 2,17M parámetros (`rank=256`, `grid=8`, proyección residual inicializada a cero) que conecta la salida del bucle 0 con la entrada del bucle 1 y actúa como refuerzo para razonamiento y problemas matemáticos de varios pasos.

No se documenta en la información disponible la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO en el modelo base. Las innovaciones técnicas de esta release son de inferencia y cuantización: kernels HIP C++ nativos para `gfx1200` (embedding P4, RMSNorm, QKV+SwiGLU fusionados, RoPE+escritura KV, decode GQA Split-KV, argmax dentro del grafo y kernels `sudot4` para lotes y verificación de `T=M`), captura completa de HIP Graph para `T=1` y `T=5`, fusión de pesos QKV en carga sin VRAM extra, cuantización INT8 de la caché KV, decodificación especulativa lossless `T=5` mediante `PromptLookupSuffixDrafter` (sin VRAM adicional, `n=5..2` con enfriamiento adaptativo) y la caché VAULT con presupuesto O(1), descarga en segmentos de 64 tokens y recuperación por shingles. En CUDA se usan kernels Triton con respaldo en PyTorch.

## Capacidades

- Generación de texto conversacional en inglés y chino con soporte de modo pensamiento (`--think`, también alternable con `/think` y `/nothink` en modo interactivo).
- Razonamiento matemático de varios pasos, reforzado con el puente FastKAN en modo `--kan-mode on` o `auto`.
- Generación de código: 15/16 en HumanEval-16 con la variante PRIME-P4, y 8,38 de perplejidad en código con FastKAN activado.
- Tool calling / function calling: 5/5 en la prueba de llamadas a herramientas del autor.
- Contexto largo de hasta 32K mediante la caché VAULT con presupuesto O(1) y recuperación de shingles.
- Interfaz compatible con OpenAI (`/v1/chat/completions`, modelo `prime-vault/nanbeige4.3-3b`) mediante el script `run_nanbeige_prime.py --serve`.
- Decodificación especulativa lossless por búsqueda de sufijos de prompt, activada por defecto en ROCm P4 (`--spec-mode auto`).
- Compatibilidad con ROCm (kernels HIP RDNA4, AOTriton SDPA) y CUDA (Triton + fallback PyTorch).

## Casos de uso

- Chat conversacional local en GPU de consumo: el modelo queda en unos 2,75 GB residentes y admite modos pensamiento y no pensamiento, lo que permite ejecutar un asistente generalista en tarjetas de 8–16 GB sin necesidad de recursos en la nube.
- Atención al cliente o asistentes multi-turno con documentos largos: con la caché VAULT se procesan hasta 32K tokens con recuperación por shingles y un pico de solo 3,14 GB, suficiente para pegar manuales o historiales extensos en la ventana de contexto.
- Resolución asistida de problemas de matemáticas de varios pasos: con FastKAN activado alcanza 19/20 en GSM8K-20 (250,6 tokens de media, sin truncamientos), lo que lo hace adecuado para tutores o correctores paso a paso.
- Asistentes de programación y autocompletado: 15/16 en HumanEval-16 con 115,3 tok/s bajo especulación, cifras aptas para completado interactivo en IDE o generación de funciones cortas.
- Agentes con llamadas a herramientas: 5/5 en tool calling y servidor compatible con OpenAI, de modo que se puede conectar a frameworks tipo LangChain/OpenAI SDK sin adaptador propio.
- Clasificación, extracción y transformación de texto en español no cubierta: al soportar solo inglés y chino, su encaje real es en pipelines en esos dos idiomas; por ejemplo, resumen y extracción estructurada de documentación técnica en inglés o chino con salida JSON forzada mediante few-shot.
- Servidor de inferencia local en estaciones AMD/ROCm: los kernels HIP RDNA4 y el HIP Graph completo dan 62,5 tok/s en `T=1` y 259,7 tok/s agregados con lote `B=8`, útil para prototipos o servicios internos en hardware Radeon.

## Benchmarks y rendimiento

Resultados publicados por el autor en una AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2.

| Variante / runtime | VRAM residente / pico | Decode | Prefill 2K / 4K | WT2 PPL (32) | Code PPL | MMLU-57 | GSM8K-20 | HumanEval-16 | Traps (no-think / think) | Tool calls |
|---|---|---|---|---|---|---|---|---|---|---|
| HF BF16 Eager | 8.341 MB / no disponible | 11,5–11,6 tok/s | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FastRunner BF16 | 9.079 / 9.932 MB | 15,75 tok/s | 2.099 tok/s / no disponible | 77,69 | 8,63 | 70,18% (40/57) | 17/20 (no-think) | 16/16 | 7/10 / 9/10 | 5/5 |
| PRIME-P4 Eager Baseline | 2.749 / 4.106 MB | 28,05–29,03 tok/s | 756 / 401 tok/s | 87,55 | 9,46 | 70,18% (40/57) | 16/20 (no-think) | 15/16 (28,1 tok/s) | 8/10 / 10/10 | 5/5 |
| PRIME-P4 + HIP Graph + `T=5` Spec (auto) | 2.748 / 4.105 MB | 62,5 tok/s (`T=1`); 73,1–115,3 tok/s (spec) | 2.710 / 2.475 tok/s | 87,55 | 9,46 | 70,18% (40/57) | 15/20 (75,7 tok/s); 16/20 think (75,0 tok/s) | 15/16 (115,3 tok/s) | 9/10 / 10/10 | 5/5 |
| PRIME-P4 + FastKAN (0,75) + HIP Graph | 2.752 / 4.109 MB | 61,7 tok/s (`T=1`); 73,7 tok/s (spec) | no disponible | 73,00 | 8,38 | 66,67% (38/57) | 19/20 (250,6 tok medio, 0 trunc.) | 15/16 | 9/10 / 9/10 | 4/5 |

Otros datos aportados en el README: media de 73,08 tok/s en cinco cargas de trabajo reales con `spec_mode=auto` (68,30 tok/s en razonamiento matemático) y 259,7 tok/s agregados con lote de 8. El despliegue a través del servidor incluido (`run_nanbeige_prime.py`) es la vía de referencia para reproducir estas cifras.

## Requisitos de hardware

- VRAM estimada: 2,75–3,21 GB residentes en ROCm con los kernels HIP; 3,14 GB de pico con 32K de contexto mediante VAULT. Con el runtime eager de cuantización (sin HIP Graph) el residente es de 2,75 GB pero el pico sube a 4,11 GB. El modelo base BF16 requiere 8.341 MB en eager y 9.079 MB de residente en FastRunner.
- GPU recomendadas: AMD Radeon RX 9060 XT 16 GB (ROCm 7.2, arquitectura `gfx1200`) es la plataforma verificada; en NVIDIA se usa la ruta Triton más respaldo PyTorch, sin cifras publicadas de VRAM o rendimiento para esas tarjetas.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas de 8 GB o más bajo ROCm; para CUDA no hay datos específicos publicados.
- Opciones de despliegue: el runner propio `run_nanbeige_prime.py` (CLI, chat interactivo y servidor compatible con OpenAI en `http://127.0.0.1:8080/v1`), librería `transformers` con `trust_remote_code` por el código personalizado, y kernels `prime_quant/` (HIP RDNA4 y Triton). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 62,5 tok/s en `T=1`, 73,1–115,3 tok/s con especulación `T=5`, 259,7 tok/s agregados con lote de 8, prefill de 2.710 tok/s a 2K y 2.475 tok/s a 4K en la RX 9060 XT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-PRIME-VAULT (esta release) | 3B, 4,50 bpw | 32K con VAULT | MMLU-57 70,18%; HumanEval-16 15/16; GSM8K-20 15–19/20; 62,5 tok/s `T=1` en RX 9060 XT | Apache 2.0 | Hugging Face, 97 descargas, 1 like |
| Nanbeige/Nanbeige4.3-3B (BF16 original) | 3B | no disponible | MMLU-57 70,18%; HumanEval-16 16/16; GSM8K-20 17/20 (no-think); 15,75 tok/s en FastRunner BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de 3B de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de 3B de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye modelos comparables de otros fabricantes (Qwen, Llama, Gemma y similares) ni cifras de referencia cruzadas; la única comparación documentada es frente al propio Nanbeige4.3-3B en BF16.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay datos de rendimiento en castellano ni en otros idiomas.
- Todos los benchmarks provienen de una única GPU AMD (RX 9060 XT 16 GB, ROCm 7.2) y de conjuntos de prueba pequeños (MMLU-57, GSM8K-20, HumanEval-16), por lo que las cifras tienen alta varianza y no son comparables con evaluaciones estándar completas.
- El puente FastKAN mejora GSM8K (19/20) y la perplejidad (73,00 frente a 87,55) pero degrada MMLU-57 de 70,18% a 66,67% y tool calling de 5/5 a 4/5: hay que elegir modo según la tarea.
- La cuantización introduce degradación medible frente a BF16: perplejidad WT2 de 87,55 frente a 77,69, perplejidad de código de 9,46 frente a 8,63 y HumanEval-16 de 15/16 frente a 16/16.
- El paquete incluye código Python ejecutable y kernels nativos (`custom_code`, scripts de carga con auto-descarga desde el repositorio): conviene revisar `run_nanbeige_prime.py` y `prime_quant/` antes de ejecutarlo en producción.
- La ruta CUDA (Triton más respaldo PyTorch) no tiene cifras de rendimiento publicadas; el rendimiento verificado se limita a ROCm y arquitectura RDNA4.
- Es un modelo de 3B con riesgo de alucinación descrito en general para modelos de ese tamaño; la model card no documenta mitigaciones específicas ni sesgos analizados.
- El proyecto tiene una adopción muy baja (97 descargas, 1 like) y fue creado el 12 de diciembre de 2026, por lo que la validación por terceros es escasa.
- Licencia Apache 2.0 sin restricciones para uso comercial, pero se exige mantener los avisos de licencia y el archivo NOTICE del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/Nanbeige4.3-3B-PRIME-VAULT
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio PRIME-Quant: https://github.com/batteryphil/PRIME-Quant
- Licencia incluida en el repositorio: LICENSE
- Avisos de atribución: NOTICE
