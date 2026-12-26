# dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 es un ajuste fino (finetune) en espanol de la familia Qwen4-35B-A3B, un modelo MoE de ~35 mil millones de parametros totales con unos 3 mil millones activos por token. Lo desarrolla el usuario dongfangshuo a partir de tres modelos base: `Qwen/Qwen4-35B-A3B`, `Gryphe/Qwen4-35B-A3B-StyleTune` y `OpenUncensored/Qwen4-35B-A3B-Uncensored`. El objetivo es la escritura creativa en chino simplificado sin filtros (novela adulta, roleplay y partidas de rol), manteniendo la capacidad multimodal de entrada imagen-texto del modelo original.

El modelo se distribuye como pesos fusionados en BF16 (33 shards, ~106 GiB) mas un LoRA independiente (`lora/`, ~0.49 GiB), con versiones cuantizadas GGUF de 3 a 8 bits y NVFP4 publicadas en un repositorio separado. Su relevancia es acotada pero clara: ofrece un modelo de 35B activable con ~2.3 GiB de nucleo residente y despliegue en 8 GB de VRAM mediante carga en streaming de expertos, algo relevante para quien quiera ejecutar un MoE grande en hardware de consumo. La fecha de creacion es 2026-12-23 y el repo suma 76 descargas y 0 likes en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos y modulo de vision |
| Parametros totales | 35B (segun la nomenclatura del ID y las etiquetas del repo) |
| Parametros activos | 3B (A3B en la nomenclatura del modelo) |
| Longitud de contexto | Contexto nativo no disponible; el autor recomienda operar entre 32K y 64K, con maximo prudente de 256K |
| Tipos de cuantizacion | BF16 (repo principal), GGUF Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix) y NVFP4 |
| Idiomas soportados | Chino simplificado (etiqueta `zh`); el autor advierte de regresion en ingles creativo |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado), LoRA independiente y GGUF (incluido `mmproj-BF16.gguf` para vision) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre `Qwen4-35B-A3B`, un MoE con 35B de parametros totales y 3B activos, que segun la model card incorpora tablas PLE (parametric lookup embedding) referenciadas como responsables de aproximadamente la mitad del tamano del archivo cuantizado. La rama de vision se conserva en forma de `mmproj-BF16.gguf` (~0.84 GiB), ya que el pipeline declarado es `image-text-to-text`. El autor menciona soporte de `mtp` (multi-token prediction) como opcion de decodificacion acelerada en Strata, aunque no detalla la arquitectura interna.

El entrenamiento consistio en una fusion de LoRA en dos etapas y un posterior merge a BF16: se parte de los tres modelos base citados y el ajuste se dirige exclusivamente a chino simplificado para novela adulta, roleplay y partidas de rol, con las etiquetas `uncensored`, `creative-writing` y `not-for-all-audiences`. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. El autor describe el modelo como menos propenso a iniciar contenido explicito que 27B y Flash-Next, y senala que el modulo de razonamiento debe mantenerse activo en su nivel bajo, sin poder desactivarse.

## Capacidades

- Generacion de texto en chino simplificado, con foco en ficcion adulta y roleplay de multiples turnos.
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`), con soporte de vision via `mmproj`.
- Escritura de longitud larga: el autor situa la zona optima en 4000 caracteres por respuesta, con 8000-12000 caracteres estables y hasta cerca de 20000 con esquema detallado.
- Conversacion diaria y "dirty talk", donde el autor considera que el modelo supera a versiones anteriores.
- Roleplay tipo "taberna" con fichas de personaje y multiples personajes en escena, incluidos paneles de estado complejos.
- Respuesta a preguntas generales en ingles, generacion de codigo y traduccion ingles-chino (nivel similar al modelo base, sin mejora).
- Modo de razonamiento (etiquetas think) obligatorio, en nivel bajo y con presupuesto de 1024 tokens; no se puede desactivar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Escritura de novela adulta en chino: el modelo mantiene coherencia en respuestas de 4000-12000 caracteres con parametros de repeticion contenidos, lo que permite generar capitulos completos sin reinicios de estilo.
- Roleplay de multiples turnos en aplicaciones tipo taberna: con ficha de personaje explicita y contexto dentro de los 64K estables, sostiene personajes multiples y minimiza la perdida de detalles.
- Generacion de contenido de "dirty talk" en chat conversacional: es el caso donde el autor reporta la mayor mejora frente a versiones previas, con temperatura recomendada de 0.72.
- Generacion de esquemas de partida de rol y narracion interactiva en chino: aceptable para escribir fichas y ambientacion, aunque el autor desaconseja ejecutar partidas completas.
- Descripcion de imagenes y seguimiento conversacional multimodal: usando `mmproj-BF16.gguf` en Strata o llama.cpp, se puede pasar una imagen y continuar la conversacion textual sobre su contenido.
- Despliegue en hardware de consumo mediante streaming de expertos: con Q4_K_M (41.3 GiB) y el motor Strata se ejecuta con 8 GB de VRAM y 16 GB de RAM, ya que la parte no PLE ocupa 21.0 GiB y el nucleo residente solo 2.3 GiB.
- Inferencia en servidor con vLLM y NVFP4: la version NVFP4 (67.4 GB) esta planteada para GPU RTX 50 y vLLM, util cuando se dispone de hardware Blackwell.
- Traduccion ingles-chino y generacion de codigo como uso secundario: el modelo conserva estas capacidades del base, con temperatura sugerida de 0.0 a 0.4, aunque sin mejora respecto al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- BF16 completo: 33 shards, ~106 GiB en disco/VRAM; requiere varias GPU (vLLM o Transformers) o bien para reentrenamiento.
- Q3_K_M-imatrix: 37.1 GiB. Referencia del autor: minimo 8 GB de VRAM + 16 GB de RAM, con parte no PLE de unos 16.8 GiB.
- Q4_K_M-imatrix: 41.3 GiB, opcion recomendada. La parte no PLE ocupa 21.0 GiB y ~20.3 GiB son tablas PLE en memoria o disco.
- Q5_K_M: 44.6 GiB, con 24 GB+ de VRAM y 64 GB de RAM.
- Q6_K: 48.1 GiB, con 32 GB+ de VRAM y 64 GB de RAM.
- Q8_0: 55.9 GiB, requiere 48-64 GB+ de VRAM o memoria unificada.
- NVFP4: 67.4 GB (6+1 shards), orientado a RTX 50 y vLLM.
- Vision: anade `mmproj-BF16.gguf` de 0.84 GiB; debe ejecutarse con `--vision cpi` o `--vision gpu` segun configuracion.
- Configuracion fluida recomendada: 12-24 GB de VRAM con 32-64 GB de RAM; a plena velocidad, 32 GB de VRAM o Mac con 64 GB+ de memoria unificada.
- Motores de despliegue: Strata (v0.2.26+, NVIDIA, AMD y Apple Silicon; Intel Arc no soportado), llama.cpp/llama-server, vLLM (para NVFP4) y Transformers. No se menciona Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que con 16 GB de RAM la carga es lenta y que 32-64 GB de RAM mejora notablemente el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 | 35B totales / 3B activos | 32K-64K recomendado, hasta 256K con cautela | Sin benchmarks; el autor lo situa por debajo de Flash-Next NSFW en prosa y por encima en chat y dirty talk | apache-2.0 | HF: repo principal y variante GGUF |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B / 3B activos | No disponible | Base estilizada, sin benchmarks publicados en la ficha | No disponible | HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B activos | No disponible | Base sin censura en ingles, sin benchmarks publicados en la ficha | No disponible | HF |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | No disponible | Base multimodal, sin benchmarks en la informacion proporcionada | No disponible | HF |

## Limitaciones y advertencias

- Solo apto para creacion en chino simplificado: el autor advierte de deriva en ingles creativo, aparicion de caracteres chinos mezclados, repeticiones y cortes prematuros.
- El modulo de razonamiento no puede desactivarse y ha de mantenerse en nivel bajo con 1024 tokens; presupuestos mayores generan fragmentacion de frases.
- La penalizacion de repeticion no debe superar 1.05 (recomendado 1.03); valores superiores producen perdida de puntuacion, alteracion de nombres y texto incoherente.
- Degradacion en contextos largos: por encima de 64K el estilo se mantiene pero aparecen errores en datos concretos (numeros, contrasenas); el limite de seguridad es 256K.
- Rendimiento inferior a Flash-Next NSFW en generacion explicita y a 27B en iniciativa para contenido adulto, segun el propio autor.
- No recomendado para partidas de rol completas; solo para fichas y ambientacion.
- Contenido para adultos: requiere controles de acceso y moderacion en cualquier despliegue publico.
- Licencia apache-2.0 declarada, pero el modelo base y los modelos derivados usados deben verificar sus propias condiciones antes de uso comercial.
- Recuento de parametros no verificado segun la informacion de Hugging Face; el tamano de pesos y la VRAM estimada deben tratarse como referencias del autor, no como datos confirmados.
- No se han publicado benchmarks; las recomendaciones de parametros provienen de la experiencia del autor y no de evaluaciones sistematicas.
- Vision sin validar en la ficha: el `mmproj` se distribuye por separado y el comportamiento real sobre imagenes no esta documentado.

## Enlaces

- Repositorio principal: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1
- LoRA independiente: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1/tree/main/lora
- Repositorio GGUF y NVFP4: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF
- Modelo base StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa en ingles: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Motor Strata: https://github.com/Niko1221/Strata/releases/latest
