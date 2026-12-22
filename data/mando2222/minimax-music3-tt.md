# mando2222/minimax-music3-tt

## Resumen

MiniMax-Music3-tt es un port del modelo de generacion de musica MiniMaxAI/MiniMax-Music3 (texto —letra y descripcion— a audio) para hardware Tenstorrent Blackhole, concretamente para configuraciones de una o dos tarjetas p150a. El paquete, publicado por el usuario mando2222, se distribuye como "thin bundle" v6 de tt-model-manager: incluye la rueda ttnn==0.80.0 en su propio entorno virtual y el codigo Python del modelo, sin arbol tt-metal ni imagen de contenedor.

El modelo base combina un LLM Qwen3-8B que genera codigos semanticos por fotograma, un decodificador de profundidad de 7 codebooks residuales, un DiT de flow-matching de 30 pasos con CFG 1.7 y un vocoder estilo DAC. El port mantiene la precision del original (85,2% de coincidencia con la referencia en una tarjeta y 86,4% en dos) y reduce el tiempo de generacion de una cancion de 30 s de 103,0 s (contenedor original en una tarjeta) a 41,8 s en el bundle actual con dos tarjetas.

Es relevante porque demuestra que un modelo generativo de audio de gran tamano puede ejecutarse en aceleradores Tenstorrent con paralelismo tensorial, cache de pasos del DiT y bucles de decodificacion residentes en dispositivo, con una API compatible con la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM Qwen3-8B + decodificador de profundidad + DiT de flow-matching (30 pasos) + vocoder estilo DAC |
| Parametros totales | no disponible (el LLM es Qwen3-8B; el total del pipeline no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (LLM y atencion); HiFi2/HiFi4 en MLPs del DiT; bf16 en vocoder de referencia |
| Idiomas soportados | no disponible |
| Licencia | minimax-music3-community-license |
| Formato de pesos | bundle tt-model-manager v6 (ttnn==0.80.0); pesos no especificados en safetensors/GGUF |

## Arquitectura y entrenamiento

El pipeline de inferencia encadena cuatro etapas. El LLM Qwen3-8B genera un codigo semantico por fotograma con par CFG, en bfp8 y con paralelismo tensorial sobre una malla 1x2 (tt_transformers, decodificacion trazada). El decodificador de profundidad produce 7 codebooks residuales por fotograma, tambien con paralelismo tensorial (8 cabezas y mitad del MLP por chip). El DiT de flow-matching ejecuta 30 pasos de denoise con CFG 1.7 en modo CFG-paralelo: la fila guiada en el chip 0 y la no guiada en el chip 1, en un solo pase batch-2 por paso. El vocoder DAC-style corre en ttnn en ambos chips, un flujo estereo por chip, a ~0,33 s por ventana de 8 s.

El port introduce optimizaciones propias: atencion sobre una vista de longitud real (padding a multiplos de 32 en lugar de 128, SDPA plano, 0,34 frente a 0,48 ms por llamada), cache de pasos del DiT (en 16 de los 30 pasos solo se ejecutan el primer y el ultimo bloque y se extrapola el residual de los otros 34 con amortiguamiento de primer orden en el timestep), bucle por fotograma residente en dispositivo y denoise residente en las tarjetas. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de musica a partir de letra (etiquetada como `[Verse]` en el ejemplo) y descripcion de estilo/instrucciones (por ejemplo, "synth-pop, 120 BPM").
- Control de duracion del audio mediante el parametro `audio_duration` (ejemplo de 30 s).
- Parametros de muestreo expuestos en la API: `guidance_scale`, `lm_cfg_scale` y `top_k`, ademas de CFG, top-50 y Gumbel-max internos.
- API compatible con la del modelo original: `/v1/audio/speech` sincrono y `/v1/music/jobs` asincrono.
- Ejecucion en dos perfiles: `p150x2` (dos tarjetas, por defecto) y `p150` (una tarjeta).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Generacion de canciones completas a partir de letra y estilo: el endpoint `/v1/audio/speech` acepta la letra en `input` y el estilo en `instructions`, y devuelve un WAV; con dos tarjetas p150a una cancion de 30 s tarda 41,8 s en caliente.
- Produccion musical asistida por lotes: el endpoint asincrono `/v1/music/jobs` permite encolar varias peticiones con distintas semillas y estilos sin bloquear al cliente.
- Prototipado de bandas sonoras para videojuego o cortometraje: con `audio_duration` ajustable y control de BPM en las instrucciones, se pueden generar fragmentos de 8 a 30 s para iterar rapidamente.
- Evaluacion de hardware Tenstorrent en pipelines de audio generativo: el bundle sirve como referencia reproducible con perfiles de una y dos tarjetas y metricas de RTF publicadas (1,39 en dos tarjetas, 3,47 en el contenedor original de una).
- Servicio interno de generacion musical bajo demanda: el servidor `tt-model serve` expone una API HTTP local en el puerto 20000 compatible con el formato del modelo original, integrable detras de un proxy.
- Investigacion sobre aceleracion de DiT y decodificacion autorregresiva: las variables `MUSIC3_DIT_SDPA`, `MUSIC3_DIT_CACHE`, `MUSIC3_LLM_OPT` y `MUSIC3_DIT_PAD_TO` permiten comparar el muestreador exacto con variantes aproximadas y medir el impacto en SNR y distancia log-espectral.

## Benchmarks y rendimiento

Rendimiento de generacion de una cancion de 30 s en caliente (nodo con 2x p150a):

| Build | Total | RTF | LLM | Depth | Denoise | Vocoder |
|---|---|---|---|---|---|---|
| Contenedor original, 1 chip | 103,0 s | 3,47 | 37,2 ms/f | 39,9 ms/f | 42,4 s | 30 s en host (oculto) |
| Contenedor de dos tarjetas (tt-metal 0.65) | 66,5 s | 2,21 | 24,4 ms/f | 40,0 ms/f | 15,4 s | 2,3 s |
| ttnn 0.80, decodificador de profundidad replicado | 62,5 s | 2,08 | 24,3 ms/f | 35,7 ms/f | 14,8 s | 2,3 s |
| ttnn 0.80, decodificador de profundidad con paralelismo tensorial | 53,8 s | 1,79 | 24,1 ms/f | 24,4 ms/f | 14,7 s | 2,3 s |
| + condicion y tablas del DiT en dispositivo | 53,0 s | 1,77 | 24,1 ms/f | 24,4 ms/f | 13,9 s | 2,3 s |
| + bucle por fotograma en dispositivo, denoise residente | 49,5 s | 1,65 | 45,0 ms/f (bucle LLM + depth) | | 13,3 s | 2,3 s |
| + atencion del DiT sobre vista de longitud real | 48,1 s | 1,60 | 44,0 ms/f (bucle LLM + depth) | | 11,8 s | 2,4 s |
| Bundle actual (+ cache de pasos del DiT) | 41,8 s | 1,39 | 44,0 ms/f (bucle LLM + depth) | | 5,7 s | 2,3 s |

Metricas de precision y calidad:

| Metrica | Valor |
|---|---|
| Coincidencia del LLM con la referencia (teacher-forced, 1 chip) | 85,2% de fotogramas (KL 0,041) |
| Coincidencia del LLM con la referencia (teacher-forced, 2 chips) | 86,4% de fotogramas (KL 0,043) |
| Coincidencia del LLM del port con el LLM de un chip | 93,4% de fotogramas (PCC de logits 0,9997) |
| SNR del vocoder en dispositivo frente a vocoder bf16 en host | 36 dB sobre una cancion completa |
| SNR del cache de pasos frente al muestreador exacto | 22-24 dB (distancia log-espectral 3,2-3,5 dB) |
| SNR de HiFi4 frente al muestreador exacto | 19-21 dB (distancia log-espectral 3,0-3,3 dB) |
| Perfil `p150` (1 tarjeta, cancion de 30 s) | 64,8 s; bucle LLM + depth 69,5 ms/f; denoise 8,3 s |
| Perfil `p150x2` (2 tarjetas, cancion de 30 s) | 41,8 s; bucle LLM + depth 44 ms/f; denoise 5,7 s |

## Requisitos de hardware

- Hardware objetivo: tarjetas Tenstorrent Blackhole p150a, en configuracion de una o dos unidades (perfiles `p150` y `p150x2`).
- No se indica VRAM ni memoria de dispositivo necesaria; el despliegue no usa GPU convencionales (A100, H100, RTX 4090) segun la informacion disponible.
- Software: ttnn==0.80.0 en un entorno virtual propio, sin arbol tt-metal ni contenedor.
- Despliegue mediante tt-model-manager (`tt-model pull` y `tt-model serve`), que expone la API en localhost:20000.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el modelo no se distribuye en formatos GGUF ni safetensors en este repositorio.
- Throughput y latencia: RTF 1,39 en dos tarjetas y 3,47 en el contenedor original de una; el bucle LLM + depth tarda 44 ms/fotograma en dos tarjetas y 69,5 ms/fotograma en una; el vocoder tarda ~0,33 s por ventana de 8 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-Music3-tt (este port) | LLM Qwen3-8B + DiT + vocoder | no disponible | 41,8 s por cancion de 30 s en 2x p150a (RTF 1,39) | minimax-music3-community-license | bundle tt-model-manager v6 para Blackhole |
| MiniMaxAI/MiniMax-Music3 (original) | mismo pipeline | no disponible | 103,0 s en 1 chip en el contenedor original (RTF 3,47) | minimax-music3-community-license | Hugging Face, modelo base |
| jashansinghTT/minimax-music3-blackhole | mismo pipeline | no disponible | 66,5 s en 2 tarjetas con tt-metal 0.65 (RTF 2,21) | no disponible | contenedor, commit 5a789cd8 |

No se dispone de datos de otros modelos comparables (por ejemplo, generadores de musica en GPU) en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es minimax-music3-community-license, no una licencia abierta estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- Las canciones generadas con la misma semilla difieren del build original porque el redondeo bfp8 desplaza la ruta de muestreo.
- El cache de pasos del DiT introduce una aproximacion (22-24 dB de SNR frente al muestreador exacto); para maxima fidelidad hay que usar `MUSIC3_DIT_CACHE=off`.
- Las variantes de rendimiento del LLM (`MUSIC3_LLM_OPT=performance`) y la atencion en bfp8 (`attn8`) se descartaron por quedar por debajo del umbral de precision del port (77,5% y 85,2% de coincidencia frente al 90% exigido).
- El port solo esta validado en hardware Tenstorrent Blackhole p150a; no hay informacion sobre otros aceleradores.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y el modelo no incluye datos de benchmarks propios del modelo base (MMLU, HumanEval, GSM8K, etc.).

## Enlaces

- Repositorio del port: https://huggingface.co/mando2222/minimax-music3-tt
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3/blob/main/LICENSE
- Port de referencia en dos tarjetas: https://huggingface.co/jashansinghTT/minimax-music3-blackhole
- Trabajo relacionado de DiT en Tenstorrent: https://huggingface.co/tenstorrent/tt-flux-klein
