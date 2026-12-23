# gizai/Qwen3.5-9B-Gizlang-Q4

## Resumen

Qwen3.5-9B-Gizlang-Q4 es una cuantización de 4 bits en formato codebook de Qwen/Qwen3.5-9B, un modelo multimodal (visión y texto) de la familia Qwen 3.5 con arquitectura híbrida de 24 capas Gated DeltaNet y 8 capas de atención completa. Lo distribuye el usuario gizai bajo el formato propietario Vok (etiqueta `gizstack`), que reduce el checkpoint original en BF16 de unos 19 GB a 7,43 GB, permitiendo ejecutar pesos y una caché KV de 4 bits con más de 120.000 posiciones dentro de una GPU de consumo de 8 GB.

La relevancia del paquete radica en la combinación de tres elementos: cuantización Hadamard 4-bit codebook (`cb4`) en las capas lineales con cabeza LM de 6 bits, una cabeza nativa de Multi-Token Prediction (MTP) que actúa como borrador de decodificación especulativa, y soporte multimodal mediante una torre de visión (`visual.safetensors`, 912 MB) cargada bajo demanda. El modelo base tiene 9B de parámetros nominales, aunque los metadatos del Hub reportan 5.425.826.960 parámetros en pesos completos.

El punto crítico es la compatibilidad: el formato Vok no es cargable directamente por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`; requiere el runtime `vok >= 0.4.6` (Apache-2.0). Esto limita su adopción fuera del ecosistema Vok, pero ofrece un caso de uso claro para despliegue local en hardware modesto con API compatible con OpenAI, Anthropic y MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas Gated DeltaNet + 8 capas de atención completa + 1 capa MTP (Multi-Token Prediction) + torre de visión, bajo `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 5.425.826.960 (metadatos del Hub); 6.510.158.272 bytes en `model.safetensors` + 912.053.704 bytes en `visual.safetensors` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en perfil de 8 GB VRAM; 131.072 tokens en perfil de 12–24 GB VRAM; 32.768 tokens en ROCm/Metal |
| Tipos de cuantizacion | Hadamard 4-bit codebook (`cb4`) en capas lineales, cabeza LM de 6 bits, KV cache de 4 bits o 8 bits |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 (pesos, toolchain y `@vok/llm`) |
| Formato de pesos | safetensors con layout Vok (`quant_method: gizstack` en `config.json`); no cargable por transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida que combina 24 capas Gated DeltaNet (una forma de atención lineal con estado recurrente) con 8 capas de atención softmax completa. Esta mezcla busca reducir el coste de atención en contextos largos manteniendo capacidad de recuperación precisa en las capas de atención completa. Adicionalmente incorpora una cabeza nativa de Multi-Token Prediction (MTP) que actúa como borrador de decodificación especulativa, habilitada por defecto y desactivable con `--drafts 0`.

El paquete Gizlang-Q4 aplica cuantización Hadamard 4-bit codebook a las capas lineales y 6 bits a la cabeza LM, logrando una reducción de aproximadamente 2,6× respecto al BF16 original. No se han publicado datos sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se ha publicado divergencia KL, perplejidad ni delta de MMLU frente al BF16 de referencia. El runtime ofrece un modo `--exact` para acumulación en FP32.

La torre de visión se distribuye en un archivo separado (`visual.safetensors`) que se carga bajo demanda; con `--no-vision` el modelo opera solo en modo texto.

## Capacidades

- Generación de texto y razonamiento en contextos largos (hasta 131.072 tokens en configuraciones de 12–24 GB VRAM).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con torre de visión cargable bajo demanda.
- Decodificación especulativa nativa mediante cabeza MTP, con control de aceptación de tokens dependiente del fine-tune.
- Soporte multilingüe: inglés, chino, coreano, japonés y cobertura multilingüe general.
- API compatible con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`), Anthropic (`/v1/messages`, con `vok connect claude`) y MCP (`/mcp`).
- Endpoints de gestión de VRAM: `POST /v1/sleep` y `/v1/wake` en Linux CUDA, `/api/models/unload` en cualquier sistema operativo.
- Endpoint local `/monitor` para supervisión.
- Restricción conocida: las opciones de modelado de logits (`response_format`, penalizaciones, `logit_bias`, `logprobs`) se ejecutan sin borradores especulativos.

## Casos de uso

- Despliegue local en GPU de 8 GB: el paquete cabe en una RTX 4060, 3060 Ti o 4070M con `--slots 4 --context 65536 --kv 4 --rows 512`, dejando unos 1,4 GB de VRAM libre para el compositor de escritorio. Adecuado para asistentes personales o prototipos sin coste de nube.
- Atención al cliente multi-turno: con 65.536 tokens de contexto en 8 GB o 131.072 en 12–24 GB, el modelo puede mantener conversaciones largas con historial extenso; la API compatible con OpenAI facilita integrarlo en backends existentes sin reescribir clientes.
- Procesamiento de documentos con imágenes: al ser un modelo visión-texto, puede extraer información de capturas, formularios o diagramas y responder preguntas sobre ellos; la torre de visión se carga solo cuando se necesita.
- Integración con agentes vía MCP: el endpoint `/mcp` permite conectar herramientas externas y ejecutar flujos multi-paso; la API compatible con Anthropic facilita el uso desde Claude Code con `vok connect claude`.
- Generación de código asistida en local: el soporte de tool calling y la API compatible con OpenAI permiten integrarlo en editores o pipelines de CI/CD que consuman un endpoint local, con la ventaja de no enviar código a servicios externos.
- Servicio multiusuario en estación de trabajo: con 12–24 GB de VRAM se pueden configurar `--slots 16 --context 131072 --kv 8`, ofreciendo concurrencia y caché KV de 8 bits para equipos pequeños.
- Evaluación de cuantización: el paquete sirve como banco de pruebas para medir el impacto de `cb4` frente a BF16 en tareas concretas, ejecutando `vokbench run --url http://127.0.0.1:8000 --suite full --concs 1,2,4`.

## Benchmarks y rendimiento

El autor indica explícitamente que no se han publicado ejecuciones end-to-end de throughput para Qwen3.5-9B-Vok-Q4. Las cifras siguientes provienen de un modelo de referencia con formas de tensor idénticas (`vok-sh/Ornith-1.5-9B-Vok-Q4`), por lo que son orientativas para dimensionar hardware, no mediciones directas:

| Hardware (referencia con formas idénticas, no medido en Qwen3.5-9B) | Configuración | Decode sin borrador (`--drafts 0`) | Prefill 1K | Capacidad KV en VRAM |
|---|---|---:|---:|---:|
| NVIDIA RTX 4060 Laptop 8 GB (`sm_89`) | `--slots 4 --context 65536 --kv 4` | 51 tok/s | 1.532 tok/s | 118K–122,5K posiciones (1,47 GB VRAM libre) |
| AMD Radeon 8060S (Strix Halo `gfx1151`) | `--slots 4 --context 32768 --kv 4` | ~48 tok/s | 886–895 tok/s | Contexto UMA completo |

La velocidad efectiva con decodificación especulativa MTP depende de la tasa de aceptación de tokens del propio Qwen3.5-9B y no puede extrapolarse desde otro fine-tune sin medirla.

## Requisitos de hardware

- VRAM mínima: 8 GB (unos 4,4 GB de capas lineales residentes más caché KV de 4 bits para 118K–122,5K posiciones).
- VRAM recomendada: 12–24 GB o más para caché KV de 8 bits y mayor concurrencia (`--slots 16 --context 131072 --kv 8`).
- GPU de consumo compatibles: RTX 4060, RTX 3060 Ti, RTX 4070M (8 GB) con `--kv 4 --rows 512`; GPUs de 12–24 GB sin restricción de filas.
- Aceleradores profesionales: no se han publicado cifras específicas para A100, H100 ni RTX 4090 en la información disponible.
- Plataformas verificadas o en preview: Linux CUDA (x86-64, ARM64) y ROCm/HIP; Apple Silicon (Metal) e Intel macOS con preset de memoria unificada; Windows x64 con PowerShell.
- Runtime obligatorio: `vok >= 0.4.6` (Apache-2.0). Instalación vía `curl -fsSL https://vok.sh/install | sh -s -- --profile ai` en Linux/macOS y script PowerShell en Windows. Archivos offline verificados con SHA-256 en GitHub Releases y vok.sh/packages.
- Despliegue: `vok serve vok-sh/Qwen3.5-9B-Vok-Q4 --port 8000 ...`; `vok pull` para descarga previa; `vok chat` para CLI interactiva.
- No compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI en el formato actual.
- Throughput orientativo: 51 tok/s de decode sin borrador y 1.532 tok/s de prefill en RTX 4060 Laptop (cifras de referencia con formas idénticas, no mediciones directas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Runtime / formato |
|---|---|---|---|---|---|
| Qwen3.5-9B-Gizlang-Q4 (este) | 5.425.826.960 en pesos; 9B nominales | 65.536–131.072 tokens según VRAM | Visión + texto | Apache-2.0 | Vok (`gizstack`), `vok >= 0.4.6` |
| Qwen/Qwen3.5-9B (BF16 original) | ~19 GB en BF16 | no disponible en la información | Visión + texto | Apache-2.0 | safetensors estándar, transformers/vLLM/SGLang |
| vok-sh/Ornith-1.5-9B-Vok-Q4 | Mismas formas de tensor (24 DeltaNet + 8 Attention + 1 MTP) | 65.536–131.072 tokens | Visión + texto | no disponible en la información | Vok (`gizstack`) |

## Limitaciones y advertencias

- No cargable por `transformers`, `vLLM`, `SGLang`, `llama.cpp`, Ollama ni TGI; requiere el runtime Vok, lo que limita la portabilidad y la integración en stacks estándar.
- No se ha publicado divergencia KL, perplejidad ni delta de MMLU frente al BF16 original; el impacto de la cuantización `cb4` en calidad no está cuantificado.
- Las cifras de rendimiento publicadas provienen de un modelo de referencia con formas idénticas, no de mediciones directas sobre este checkpoint.
- En GPU de 8 GB compartida con compositor de escritorio, hay que usar `--kv 4 --rows 512` para conservar unos 1,4 GB de VRAM libre; de lo contrario puede haber fallos de asignación.
- Las opciones de modelado de logits (`response_format`, penalizaciones, `logit_bias`, `logprobs`) desactivan la decodificación especulativa, reduciendo el throughput.
- La torre de visión se carga bajo demanda; con `--no-vision` se pierde la capacidad multimodal.
- El modelo base no documenta en la información disponible el dataset de entrenamiento, número de tokens ni fases de alineación (RLHF/DPO), por lo que no se pueden evaluar sesgos conocidos ni riesgos de alucinación específicos.
- Los idiomas declarados son en, zh, ko, ja y multilingüe; no se declara soporte explícito de español, por lo que la calidad en castellano no está garantizada.
- Aunque la licencia es Apache-2.0, el uso comercial está sujeto a las condiciones del runtime Vok y a la licencia del modelo base Qwen3.5-9B, que no se detalla en la información disponible.
- El formato `gizstack`/Vok es propietario del ecosistema vok-sh; la continuidad del proyecto y la compatibilidad futura del formato no están garantizadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.5-9B-Gizlang-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Rama `cb4`: https://huggingface.co/vok-sh/Qwen3.5-9B-Vok-Q4/tree/cb4
- Documentación del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalador Vok: https://vok.sh/install
- Paquetes Vok: https://vok.sh/packages
- GitHub Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- Modelo de referencia con formas idénticas: https://huggingface.co/vok-sh/Ornith-1.5-9B-Vok-Q4
- GizAI (sitio del autor): https://www.giz.ai/ai-video-generator/
- GIZAI.COM: https://www.gizai.com/
