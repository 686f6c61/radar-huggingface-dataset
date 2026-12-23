# gizai/Inkling-2-Mini-Gizlang-Q4

## Resumen

Inkling-2-Mini-Gizlang-Q4 es un paquete multimodal cuantizado en formato Vok de 4 bits (codebook `cb4`, tamano de grupo 128) del modelo `thinkingmachines/Inkling-2-Mini`, una arquitectura MoE con transformer en bucle (*looped transformer*) de 26.400 millones de parametros totales y 3.400 millones de parametros activos, con 48 visitas de capa y un codificador de vision ViT de 23 capas. El paquete lo publica el usuario `gizai` e incluye el borrador especulativo `incoai/Inkling-2-Mini-DFlash2` (DFlash-2, decodificacion especulativa por bloques).

El modelo base resuelve tareas de generacion de texto y comprension de imagen y texto (*image-text-to-text*) con soporte multilingue (ingles, chino, coreano, japones), razonamiento configurable (`reasoning_effort`), tool calling y agentes. La cuantizacion reduce el checkpoint original mixto NVFP4/MXFP8/BF16 de aproximadamente 20,2 GB a 15,54 GB (un 23% menos), manteniendo, segun las comprobaciones internas del autor, 62/67 aciertos en un examen de texto multidominio frente a los 62/67 del checkpoint NVFP4 original.

Su relevancia actual radica en que permite ejecutar un MoE multimodal de 26,4B en una GPU de consumo de 24 GB (RTX 4090 verificada) con 174-237 tok/s en decodificacion de un solo flujo gracias al borrador DFlash-2, aunque con una dependencia fuerte del runtime propietario `vok` (>= 0.4.6) y sin compatibilidad directa con `transformers`, `vLLM`, `SGLang` ni `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer en bucle (looped transformer), 48 visitas de capa; codificador de vision ViT de 23 capas |
| Parametros totales | 26,4B (modelo base); 13.716.787.584 parametros de pesos completos segun metadatos del Hub para este repo |
| Parametros activos | 3,4B |
| Longitud de contexto | 65.536 tokens con `--context 65536` (32.768 en configuracion ROCm y 16.384 en configuracion de 16 GB) |
| Tipos de cuantizacion | Vok 4-bit codebook (`cb4`, group size 128); etiqueta del Hub: 8-bit |
| Idiomas soportados | Ingles, chino, coreano, japones, multilingue |
| Licencia | Apache-2.0 (pesos, borrador, toolchain y `@vok/llm`) |
| Formato de pesos | Safetensors con layout Vok (`quant_method: gizstack` en `config.json`; `vok convert` escribe `vok`) |

Datos adicionales del paquete: tamano de descarga 15,54 GB (14,48 GiB), desglosado en 14,48 GB de modelo, 636,6 MB de ViT, 420,6 MB de DFlash-2 y 11,01 MB de tokenizer y configuraciones. Tamano del repo en el Hub: 15,5 GB. Runtime minimo: `vok >= 0.4.6`. Rama `cb4` (principal) identica en pesos.

## Arquitectura y entrenamiento

El modelo base es un MoE con transformer en bucle: en lugar de apilar capas distintas, reutiliza un bloque de capas y lo recorre 48 veces (*layer visits*), lo que separa profundidad efectiva de numero de parametros. Solo 3,4B de los 26,4B parametros estan activos por token, lo que explica que un checkpoint de 15,54 GB en 4 bits pueda ejecutarse en 24 GB de VRAM. La parte multimodal anade un ViT de 23 capas (`visual.safetensors`, cargado bajo demanda; se puede desactivar con `--no-vision`).

Sobre el entrenamiento del modelo base no se han publicado en la informacion disponible detalles de numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacada en este paquete es la decodificacion especulativa con DFlash-2, un borrador por bloques de 8 tokens que se activa por defecto (`--draft block`) y que el autor recomienda desactivar (`--drafts 0`) con concurrencia >= 8. La cuantizacion usa un esquema de codebook de 4 bits con tamano de grupo 128, con verificacion de que la calidad se mantiene respecto al checkpoint NVFP4 original. El paquete expone ademas endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`), Anthropic nativo (`/v1/messages`, con `vok connect claude` para Claude Code) y MCP (`/mcp`).

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo configurable (`reasoning_effort`, por ejemplo `medium`).
- Comprension de imagen y texto (pipeline `image-text-to-text`, ViT de 23 capas).
- Generacion de codigo y resolucion de problemas matematicos; el autor reporta 6,11 tokens aceptados por bloque de 8 en Python y 4,54 en matematicas con DFlash-2.
- Soporte de tool calling / function calling y de agentes con razonamiento multi-paso.
- Compatibilidad con MCP (`/mcp`) para integracion con servidores de herramientas.
- Capacidades multilingues en ingles, chino, coreano y japones (el coreano es el idioma con menor tasa de aceptacion especulativa: 1,96 tokens por bloque).
- Modo de vision activable o desactivable (`--no-vision` para texto solo).
- API compatible con OpenAI y con Anthropic, mas endpoints de gestion de VRAM (`/v1/sleep`, `/v1/wake` en Linux CUDA; `/api/models/unload` en cualquier sistema).
- No se mencionan capacidades de audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: con 174-237 tok/s en RTX 4090 y soporte de tool calling, el modelo puede integrarse en un IDE o en un pipeline de CI/CD para revision de codigo, generacion de tests y correccion de errores sin enviar codigo a un servicio externo.
- Atencion al cliente multilingue: la ventana de 65.536 tokens y el soporte de chino, coreano y japones permiten conversaciones multi-turno con historial largo y clientes de Asia oriental en un unico despliegue.
- Analisis de documentos e imagenes: el ViT integrado permite extraer informacion de capturas, formularios o graficos y responder preguntas sobre ellos mediante la API compatible con OpenAI.
- Agentes autonomos con herramientas: los endpoints MCP y el razonamiento multi-paso con `reasoning_effort` configurable lo hacen adecuado para agentes que encadenan llamadas a APIs y verifican resultados intermedios.
- Despliegue en hardware de consumo o mini-PC: verificado en RTX 4090 (24 GB) y en Strix Halo con 32+ GiB de memoria unificada a 47,7 tok/s, lo que habilita prototipos y demos sin GPU de datacenter.
- Procesamiento por lotes de alto rendimiento: con `--slots 8` y `--drafts 0` el autor reporta 62 tok/s por peticion y 348-496 tok/s agregados, util para clasificacion, resumen o extraccion masiva.
- Razonamiento matematico asistido: el modelo resuelve ecuaciones y problemas de varios pasos (ejemplo de la model card: resolver `3x + 7 = 28` y calcular `x^2 + 1`), con mayor tasa de aceptacion especulativa en prompts matematicos.

## Benchmarks y rendimiento

Mediciones empiricas del autor en Vok (`temperature=0`, `reasoning_effort=medium`):

| Medicion | Resultado | Notas |
|---|---:|---|
| Paso de decodificacion de 1 fila (sin borrador) | 6,63 ms (150 tok/s) | Autoregresivo puro (`--drafts 0`) |
| Decodificacion de un flujo con DFlash-2 (mediana de 8 prompts) | 174 tok/s | Prompts de codigo y matematicas: 200-237 tok/s |
| Tokens aceptados por bloque de 8 con DFlash-2 | Matematicas 4,54 · Python 6,11 · Prosa en ingles 2,50 · Coreano 1,96 | Greedy, `effort=medium` |
| Prefill (needle al 50% de profundidad) | 4K: 1.235 · 8K: 2.250 · 16K: 3.088 · 32K: 2.843 · 64K: 2.342 tok/s | Recuperacion exacta verificada a 8K, 16K y 32K |
| 8 flujos concurrentes (`--slots 8`, sin borrador / con DFlash-2) | 62 tok/s por peticion (348-496 agregado) / 53 tok/s por peticion | Usar `--drafts 0` en lotes multiusuario intensivos |

AMD Radeon 8060S (Strix Halo `gfx1151`, ROCm 7.2.1):

| Medicion | NVFP4 original | Vok CB4 sin borrador | Vok CB4 + DFlash-2 |
|---|---:|---:|---:|
| Decodificacion de un flujo (media de 4 prompts) | 29,8 tok/s | 37,6-40,7 tok/s | 47,7 tok/s (+60% frente a NVFP4) |
| Prefill (1.024 tokens) | no disponible | 862-882 tok/s | 862-882 tok/s |
| TTFT con cache multi-turno (249/262 en cache) | no disponible | no disponible | 196 ms |

Comprobacion interna de calidad (`temperature=0`, `reasoning_effort=medium`):

| Comprobacion | NVFP4 original | Vok CB4 |
|---|---:|---:|
| Examen de texto multidominio (67 tareas: razonamiento, codigo, herramientas, formato, multilingue, conocimiento) | 62/67 | 62/67 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM recomendada: 24 GB. Verificado en RTX 4090 (24 GB, `sm_89`) y en Strix Halo con 32+ GiB de memoria unificada.
- Configuracion minima: 16 GB en NVIDIA en modo headless o de vista previa con `--kv 4 --reserve 0`; el autor advierte de que puede producir OOM si un compositor de escritorio comparte la GPU.
- GPU recomendadas: RTX 4090 o RTX 5090 (24 GB+) para el perfil completo; Radeon 8060S (Strix Halo) con ROCm para memoria unificada.
- Cabe en GPU de consumo: si, en RTX 4090/5090 con 24 GB; en 16 GB solo con cuantizacion de KV a 4 bits y reserva cero.
- Opciones de despliegue: exclusivamente el runtime `vok` (>= 0.4.6) con `vok serve`, `vok chat` y `vok pull`. No es cargable directamente en `transformers`, `vLLM`, `SGLang` ni `llama.cpp` segun la model card.
- Latencia y throughput: 174 tok/s de mediana en un flujo y 200-237 tok/s en codigo y matematicas en RTX 4090; 47,7 tok/s en Strix Halo; TTFT con cache de 196 ms en Strix Halo; prefill de hasta 3.088 tok/s a 16K en RTX 4090.
- Herramienta de evaluacion: `vokbench run --url http://127.0.0.1:8000 --suite full --concs 1,4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / runtime |
|---|---|---|---|---|
| Inkling-2-Mini-Gizlang-Q4 (este) | 26,4B totales / 3,4B activos, 4-bit codebook | 65.536 tokens | Apache-2.0 | Solo runtime `vok`; 15,54 GB |
| `incoai/Inkling-2-Mini-DFlash2` | Mismo modelo base con borrador DFlash-2 | No disponible en la informacion | No disponible en la informacion | Checkpoint de referencia del que deriva este paquete |
| `thinkingmachines/Inkling-2-Mini` (NVFP4/MXFP8/BF16 original) | 26,4B totales / 3,4B activos | No disponible en la informacion | No disponible en la informacion | Checkpoint original de ~20,2 GB; 29,8 tok/s en Strix Halo frente a 47,7 tok/s de este paquete |
| `vok-sh/Inkling-2-Mini-Vok-Q4` | Mismo modelo base en formato Vok | No disponible en la informacion | Apache-2.0 | Runtime `vok`; pesos identicos a la rama `cb4` de este repo |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes de tamano o categoria equivalentes.

## Limitaciones y advertencias

- Dependencia total del runtime `vok`: los pesos no se cargan en `transformers`, `vLLM`, `SGLang` ni `llama.cpp`. Esto limita la portabilidad y obliga a instalar el toolchain de `vok` (>= 0.4.6).
- La cuantizacion de 4 bits con codebook puede degradar tareas fuera de las 67 comprobadas internamente; la equivalencia 62/67 frente a 62/67 solo cubre ese conjunto.
- La decodificacion especulativa con DFlash-2 reduce el rendimiento con concurrencia alta (53 tok/s por peticion frente a 62 tok/s sin borrador en 8 flujos); el autor recomienda `--drafts 0` en lotes multiusuario.
- La configuracion de 16 GB con `--reserve 0` puede provocar OOM si otro proceso usa la GPU.
- El coreano presenta la tasa de aceptacion especulativa mas baja (1,96 tokens por bloque), lo que sugiere menor eficiencia en ese idioma.
- El alcance multilingue se limita a ingles, chino, coreano y japones; no se declara soporte de espanol.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base `thinkingmachines/Inkling-2-Mini` y del borrador `incoai/Inkling-2-Mini-DFlash2`, cuya licencia no consta en la informacion disponible.
- El repo tiene 181 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es escasa.
- Las cifras de rendimiento proceden de conjuntos internos del autor (8 prompts en RTX 4090, 4 prompts en Strix Halo) y no de benchmarks estandar reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Inkling-2-Mini-Gizlang-Q4
- Rama `cb4`: https://huggingface.co/vok-sh/Inkling-2-Mini-Vok-Q4/tree/cb4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash-2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Documentacion del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalacion de `vok`: https://vok.sh/install
- Paquetes de `vok`: https://vok.sh/packages
- Releases de `vok`: https://github.com/vok-sh/vok/releases/latest
- GizAI (sitio del autor): https://www.giz.ai/
- GIZAI.COM: https://www.gizai.com/
