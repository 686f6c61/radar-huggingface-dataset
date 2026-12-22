# ahmedihamdy/Qwen4-35B-A3B-Unsloth-4bit-vision-DFLASH2

## Resumen

`ahmedihamdy/Qwen4-35B-A3B-Unsloth-4bit-vision-DFLASH2` es un paquete comunitario para Apple Silicon que combina tres piezas: el modelo base Qwen4-35B-A3B (MoE de 35B parametros totales y 3B activos, con torre de vision y ventana de contexto de 1M tokens), la cuantizacion MLX 4-bit dinamica de Unsloth y un drafter especulativo DFlash2 de Red Hat AI. El resultado es un artefacto listo para ejecutar inferencia multimodal (image-text-to-text) en Macs con memoria unificada, manteniendo las 40 capas residentes en RAM y delegando la tabla n-gram de 10,73 GB a SSD.

Su relevancia practica es que resuelve el problema de degradacion de los MoE cuantizados de forma uniforme a 4-bit: en lugar de comprimir todos los pesos por igual, aplica precision mixta (8-bit en `lm_head`, proyecciones de atencion y expertos compartidos; 5-bit en `switch_mlp.down_proj`; 4-bit en `gate_proj`/`up_proj`) y anade decodificacion especulativa verificada por el modelo objetivo. Segun las mediciones del autor en un Apple M5 Pro de 48 GB, alcanza 89,8 tok/s en codigo de 5K tokens y 91,7 tok/s en codigo corto con muestreo real (T=1,0, top_p=0,95, top_k=20).

Se trata de un bundle no oficial: no es un lanzamiento de Qwen, Unsloth ni Red Hat AI, sino un empaquetado de sus trabajos bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision BF16 integrada |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado en la ficha) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | 4-bit, 5-bit y 8-bit con `group_size=64` (cuantizacion dinamica mixta de Unsloth); drafter en 4-bit group-64 affine |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx); `model-vision.safetensors` en BF16 (0,83 GB) |

Detalles adicionales de cuantizacion: 8-bit en `lm_head`, proyecciones de atencion y expertos compartidos; 5-bit en `switch_mlp.down_proj` de las 40 capas; 4-bit en `gate_proj`/`up_proj` enrutados y en la tabla n-gram de 128 shards (10,73 GB, leida de SSD bajo demanda).

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Qwen con 35B parametros totales y 3B activos, 40 capas y una ventana de contexto de 1M tokens, acompanado de un codificador de vision en BF16 de 333 tensores (0,83 GB). Sobre ese base, Unsloth aplica una cuantizacion MLX de precision mixta que preserva byte a byte los pesos objetivo en las capas mas sensibles, evitando los bucles repetitivos en cadenas de razonamiento largas que produce la cuantizacion uniforme a 4-bit en MoE.

La segunda innovacion es la decodificacion especulativa DFlash2 de Red Hat AI: un drafter de 5 capas, `head_dim=256`, 16 cabezas Q y 2 KV, con taps `hc_mix` en las capas `[0, 3, 28, 35, 39]` y `sliding_window=2048`, entrenado para `Qwen/Qwen4-35B-A3B` con vLLM Speculators. Sus capas lineales estan pre-empaquetadas de 0,82 GB en BF16 a 0,40 GB en 4-bit group-64 affine, con resultado bit a bit identico a la cuantizacion en tiempo de carga. La verificacion es sin perdida: cada token comprometido se valida por el modelo objetivo de 35B en una sola pasada Metal con los parametros de muestreo solicitados. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en cadenas largas, con etiquetas think segun la model card.
- Generacion de codigo, con mediciones especificas en cargas de codigo de 5K tokens y codigo corto.
- Vision: pipeline image-text-to-text con torre de vision BF16 incluida de serie.
- Contexto largo de hasta 1M tokens.
- Decodificacion especulativa con arbol de borradores (draft-tree) mediante DFlash2.
- Multilingue limitado a ingles y chino.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Asistente de codigo local en Mac: el paquete esta optimizado para Apple Silicon y sostiene ~90 tok/s en prompts de codigo de 5K tokens con T=1,0, lo que permite un flujo de autocompletado y refactorizacion interactivo sin salir del equipo.
- Analisis de documentos largos con imagenes: la combinacion de contexto de 1M tokens y torre de vision permite procesar informes, capturas o diagramas junto a texto extenso en una sola pasada.
- Revision de codigo en repositorios grandes: el contexto de 1M tokens admite cargar varios ficheros y el historial de cambios en una misma ventana para detectar inconsistencias entre modulos.
- Prototipado multimodal privado: al ejecutarse en local con pesos abiertos Apache 2.0, es adecuado para equipos que no pueden enviar imagenes o codigo propietario a APIs externas.
- Chat conversacional bilingue ingles-chino: los dos idiomas soportados cubren atencion y documentacion tecnica en equipos mixtos.
- Evaluacion de tecnicas de decodificacion especulativa: el bundle sirve como referencia reproducible para comparar drafters DFlash2 frente a otras alternativas bajo el mismo muestreo.
- Despliegue con API local: la model card enlaza una API local de Astronomical, lo que permite exponer el modelo a herramientas propias en el Mac.

## Benchmarks y rendimiento

Las unicas metricas publicadas son de velocidad de decodificacion en Apple M5 Pro (48 GB), con muestreo T=1,0, top_p=0,95, top_k=20 y prompts de codigo identicos (5.121 tokens de prompt en la carga de 5K):

| Carga de trabajo (Apple M5 Pro, 48 GB) | oQ4e + Inco AI DFlash2 | Unsloth 4-bit + RedHatAI DFlash2 (este paquete) | Tokens conservados medios (k/r) | Diferencia |
|---|---:|---:|---:|---:|
| Codigo largo 5K (T=1,0) | 81,8 tok/s (2,23 k/r) | 89,8 tok/s | 2,54 k/r | +9,8% |
| Codigo corto (T=1,0) | 93,5 tok/s (2,29 k/r) | 91,7 tok/s | 2,20 k/r | -1,9% (paridad) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria activa medida: ~21,4-23,5 GB de memoria unificada con las 40 capas residentes en RAM, mas 10,73 GB de tabla n-gram en SSD.
- Hardware de referencia: Apple M5 Pro con 48 GB de memoria unificada.
- El formato es MLX, por lo que la ejecucion esta orientada a Apple Silicon; no se documenta despliegue en GPU NVIDIA.
- Opciones de despliegue: Astronomical (aplicacion para macOS enlazada en la model card) y el ecosistema MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Throughput medido: 89,8 tok/s en codigo 5K y 91,7 tok/s en codigo corto; el autor menciona 123 tok/s en un prompt estructurado de cache LRU en Python.
- La velocidad real depende del ancho de banda de memoria del Mac y de si los expertos en frio se leen de SSD bajo limites de memoria mas ajustados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B Unsloth 4-bit + DFlash2) | 35B totales / 3B activos | 1M | 89,8 tok/s en codigo 5K (M5 Pro, 48 GB) | Apache 2.0 | Hugging Face, formato MLX |
| oQ4e + Inco AI DFlash2 | No disponible | No disponible | 81,8 tok/s en codigo 5K; 93,5 tok/s en codigo corto | No disponible | No disponible |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | No disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos | 1M | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Paquete comunitario no oficial: no cuenta con el respaldo de Qwen, Unsloth ni Red Hat AI; la calidad y el mantenimiento dependen del autor del bundle.
- Solo soporta ingles y chino; no hay cobertura documentada de espanol.
- El recuento de parametros de 35B/3B procede del nombre del modelo y no esta verificado en la ficha.
- No hay benchmarks de calidad publicados, por lo que el impacto de la cuantizacion mixta en tareas de razonamiento no esta cuantificado de forma independiente.
- Dependencia de Apple Silicon y MLX: no es directamente desplegable en GPUs NVIDIA con los formatos habituales.
- La tabla n-gram de 10,73 GB se lee de SSD bajo demanda; con memoria unificada ajustada, los expertos en frio pueden degradar la latencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma especifica en la informacion disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones de los componentes de terceros (Unsloth, Red Hat AI) antes de produccion.
- El rendimiento medido corresponde a un unico equipo (M5 Pro, 48 GB) y a un conjunto reducido de cargas de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedihamdy/Qwen4-35B-A3B-Unsloth-4bit-vision-DFLASH2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit
- Drafter DFlash2: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-speculator.dflash2
- Astronomical: https://getastronomical.com/
- Repositorio Astronomical: https://github.com/aosama/astronomical
- Releases de macOS: https://github.com/aosama/astronomical/releases/latest
- Documentacion de la API local: https://getastronomical.com/local-api.html
- Discord de Astronomical: https://discord.gg/E8a5qmhRhr
