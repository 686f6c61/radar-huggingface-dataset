# 1bit-MONSTER/minicpm-v-4-loom

## Resumen

MiniCPM-V-4 (Q6_K) para AMD Loom es un paquete de despliegue del checkpoint cuantizado en GGUF del modelo multimodal MiniCPM-V-4 de OpenBMB, empaquetado por el usuario 1bit-MONSTER para el runtime Loom sobre GPUs AMD (en concreto, Ryzen AI Max+ 395, arquitectura "Strix Halo", gfx1151). El paquete no modifica el GGUF original: reproduce byte a byte `ggml-model-Q6_K.gguf` del repositorio oficial `OpenBMB/MiniCPM-V-4-gguf`, y le anade los ficheros `.loom` y un `model.json` necesarios para servirlo con `loom-serve`.

La relevancia de esta publicacion es practica: documenta una "escalera" de cuantizaciones medida con `llama-perplexity --kl-divergence` frente a una referencia BF16 convertida desde el tower de lenguaje, y elige la cuantizacion mas pequena que supera el umbral interno del 95 % de coincidencia de token top-1 (Q6_K, con 95,37 ± 0,33 %). Ademas de esa evaluacion de fidelidad, incluye mediciones de rendimiento (decode y prefill) sobre hardware AMD.

El modelo tiene 3.605.834.240 parametros en los pesos completos (aproximadamente 3,6 mil millones) y el paquete Q6_K ocupa 2,96 GB. Es importante senalar que, aunque el modelo upstream es multimodal (imagen y texto), el runtime Loom documentado en esta tarjeta no soporta entrada de imagen, por lo que en la practica este paquete se comporta como un modelo conversacional de texto con ventana de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de MiniCPM-V-4; tower de lenguaje convertido a GGUF; el runtimes Loom no expone el detalle arquitectonico) |
| Parametros totales | 3.605.834.240 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q6_K (incluida en este paquete); la escalera medida incluye Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado en formato Loom: ficheros `.loom` y `model.json`) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo en la tarjeta: se trata de un derivado directo de `OpenBMB/MiniCPM-V-4` (revision `c0d840f2` en openbmb/MiniCPM-V-4 y `60090eec` en OpenBMB/MiniCPM-V-4-gguf), del que el autor solo indica que contiene "tower de lenguaje" y "encoder de vision" (este ultimo no incluido en la evaluacion de fidelidad y no operativo en Loom). Tampoco se aportan datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

La innovacion tecnica documentada es la **evaluacion de cuantizacion**: el autor convirtio el checkpoint original a BF16 con `convert_hf_to_gguf.py` de llama.cpp (PPL 10,7436 ± 0,47034 sobre wikitext-2-raw) y midio divergencia KL y coincidencia de top-1 con `llama-perplexity --kl-divergence` (16 ventanas de 512 tokens, solo CPU, `-ngl 0 -t 4`). Los resultados justifican la eleccion de Q6_K: Q8_0 obtiene 98,09 ± 0,21 % (KLD 0,0013), Q6_K 95,37 ± 0,33 % (KLD 0,0101), mientras que Q5_K_M (93,26 %) y Q4_K_M (89,85 %) quedan por debajo del umbral del 95 %. Tambien se reporta un Q3_K_M generado aqui sin imatrix (84,39 %, KLD 0,1187) como referencia inferior.

## Capacidades

- Generacion de texto conversacional mediante API compatible OpenAI (`/v1/chat/completions`).
- Muestreo configurable: temperature, top_p, top_k, seed, min_p, presence_penalty, frequency_penalty y repeat_penalty.
- Ventana de contexto de 32.768 tokens por peticion.
- Concurrencia de hasta 4 peticiones simultaneas.
- Limite de salida de 4.096 tokens (valor de `max_tokens` del preset).
- No soporta tool calling: la plantilla de chat no define formato de herramientas y la puerta de agente se omite.
- No dispone de modo de razonamiento ni esfuerzo de razonamiento (`thinking: never`).
- No soporta decodificacion especulativa (no hay bloque `draft` en `llm_config.json`).
- **No soporta entrada de imagen** en Loom, aunque el modelo upstream si es multimodal.
- Audio: no aplicable.
- Capacidades multilingues: no disponibles como dato explicito; la plantilla no documenta idiomas.

## Casos de uso

- **Chatbot de atencion al cliente en texto sobre hardware AMD**: el paquete se sirve con `loom-serve` y expone un endpoint compatible con OpenAI, de modo que puede conectarse directamente a frameworks existentes (por ejemplo, clientes tipo OpenAI SDK) sin adaptadores adicionales; 32.768 tokens permiten hilos largos de conversacion.
- **Asistente de documentacion tecnica local**: con 3,6 mil millones de parametros y 2,96 GB en disco, es viable ejecutarlo en un equipo con APU Strix Halo para responder preguntas sobre manuales o wikis internos sin enviar datos a la nube.
- **Generacion de texto en pipelines por lotes**: el throughput medido de prefill (2.693 tokens/s en prompts de ~1,1k y 2.606 tokens/s en ~2,2k) y de decode (53,20 tokens/s en 300 tokens) permite procesar volumenes moderados de resumenes o clasificaciones por texto.
- **Prototipado de agentes conversacionales en ROCm/AMD**: sirve como banco de pruebas para integraciones que usen la API Loom; hay que tener en cuenta que el tool calling no esta soportado, por lo que los agentes necesitaran otra capa de orquestacion.
- **Evaluacion comparativa de cuantizaciones**: la tabla KLD/top-1 del autor permite reproducir y verificar que Q6_K es suficiente frente a Q8_0, útil para decidir el equilibrio memoria/fidelidad en despliegues propios.
- **Despliegue local en entornos sin GPU NVIDIA**: el empaquetado esta orientado explicitamente a AMD Ryzen AI Max+ 395 (gfx1151), cubriendo un nicho donde las alternativas CUDA no son aplicables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los unicos datos medidos son de fidelidad de cuantizacion y de rendimiento de inferencia:

**Fidelidad de cuantizacion (KLD y coincidencia top-1 frente a BF16):**

| Fichero | Tamano | KLD media vs BF16 | Mismo token top-1 |
|---|---|---|---|
| BF16 de referencia (convertido, no publicado) | — | 0,0000 | 100,00 % |
| `ggml-model-Q8_0.gguf` | 3,83 GB | 0,0013 | 98,09 ± 0,21 % |
| **`ggml-model-Q6_K.gguf` (este paquete)** | 2,96 GB | 0,0101 | 95,37 ± 0,33 % |
| `ggml-model-Q5_K_M.gguf` | 2,56 GB | 0,0175 | 93,26 ± 0,39 % (por debajo del umbral) |
| `ggml-model-Q4_K_M.gguf` | 2,19 GB | 0,0481 | 89,85 ± 0,47 % (por debajo del umbral) |
| `minicpm-v-4-local-Q3_K_M.gguf` (sin imatrix) | 1,79 GB | 0,1187 | 84,39 ± 0,57 % (por debajo del umbral) |

**Rendimiento del paquete Q6_K (Ryzen AI Max+ 395, gfx1151, 23-12-2026):**

| Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt de ~2k (256) | Prefill tok/s (~1,1k) | Prefill tok/s (~2,2k) |
|---|---|---|---|---|
| Greedy (sin drafter) | 53,20 | 49,22 | 2.693,3 | 2.606,2 |

No hay fila comparativa con llama.cpp para este paquete Q6_K: la comparacion previa correspondia al antiguo paquete Q4_K_M y no se ha trasladado.

## Requisitos de hardware

- Tamano en disco del paquete Q6_K: 2,96 GB (variante Q8_0 medida: 3,83 GB; Q4_K_M: 2,19 GB).
- Hardware de referencia de las mediciones: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con el runtime `hrx-loom` 0.3.0.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos se situa en torno a los 3 GB para Q6_K, aunque no hay cifra oficial.
- GPUs recomendadas: AMD Ryzen AI Max+ 395 (unico hardware sobre el que el autor publica mediciones). No se indican cifras para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: la orientacion es APU AMD con memoria unificada; no se documenta soporte en GPU NVIDIA.
- Opciones de despliegue: `loom-serve` (servidor con API OpenAI), instalado via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`. El GGUF subyacente es el oficial de `OpenBMB/MiniCPM-V-4-gguf`, por lo que en principio puede usarse tambien con otras herramientas GGUF, aunque el autor no lo documenta.
- Latencia y throughput estimados: decode de 53,20 tokens/s para 300 tokens de salida (49,22 tokens/s tras un prompt de ~2k) y prefill de 2.693 a 2.606 tokens/s en prompt de 1,1k a 2,2k. El autor advierte que las cifras son un suelo porque la maquina era compartida (con carga mas ligera se midio 62,91 / 56,11 / 3.175,4 / 3.028,0 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/minicpm-v-4-loom` (Q6_K) | 3,6 mil millones | 32.768 tokens | Sin benchmarks publicados; KLD 0,0101 y 95,37 % top-1 frente a BF16; decode 53,20 tok/s en Strix Halo | Apache 2.0 | Hugging Face (234 descargas) |
| `1bit-MONSTER/minicpm-v-4-loom` (Q4_K_M, tarjeta anterior) | 3,6 mil millones | 32.768 tokens | KLD 0,0481; 89,85 % top-1 (por debajo del umbral de 95 %) | Apache 2.0 | Sustituido por la version Q6_K |
| `OpenBMB/MiniCPM-V-4` / `MiniCPM-V-4-gguf` (upstream) | 3,6 mil millones | no disponible en la informacion | No medido aqui; es la referencia BF16 y su GGUF Q6_K | Apache 2.0 | Hugging Face |

No hay datos publicados en la informacion disponible sobre otros modelos de tipo VLM en el rango de 3-4 mil millones para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- **Sin vision en Loom**: aunque MiniCPM-V-4 es multimodal, el runtime Loom de esta tarjeta no soporta entrada de imagen. Quien necesite la parte de vision debe usar otra herramienta u otro empaquetado.
- **Sin tool calling ni modo de razonamiento**: la plantilla de chat no incluye formato de herramientas y `thinking: never`; cualquier flujo de agentes con llamadas a funciones quedara fuera.
- **Sin decodificacion especulativa**: no hay bloque `draft` en `llm_config.json`, de modo que no se aprovecha esa tecnica de aceleracion.
- **Verificacion de kernels incompleta**: la puerta `kernel_tests` da "no evidence" (sin evidencia de tests unitarios de los kernels generados frente a implementaciones de referencia), y la puerta `golden` aparece reflejada en la tarjeta sin resultado final visible en la informacion disponible.
- **Riesgo de alucinacion** y sesgos: no documentado por el autor; aplican los riesgos generales de modelos de lenguaje sin informacion sobre cribado de datos.
- **Idiomas**: no se proporciona la lista de idiomas soportados, por lo que el soporte multilingue no esta garantizado, aunque el modelo base es de origen chino/ingles.
- **Licencia**: Apache 2.0 permite uso comercial; no obstante, el autor no documenta restricciones adicionales debidas al runtime Loom ni a los requisitos de ROCm.
- **Rendimiento medido en maquina compartida**: el propio autor indica que las cifras de tok/s son un suelo y que con menos carga se obtuvo entre 15-20 % mas.
- **Caveat de empaquetado**: no se ha ejecutado cuantizador ni conversor sobre el fichero Q6_K del paquete (sha256 `fc78a557...` identico al original), pero el rendimiento solo esta medido en el runtime Loom; una comparacion oficial con llama.cpp sobre este mismo fichero no esta publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-v-4-loom
- GGUF upstream: https://huggingface.co/OpenBMB/MiniCPM-V-4-gguf
- Modelo base MiniCPM-V-4: https://huggingface.co/openbmb/MiniCPM-V-4
- Runtime Loom / ROCm: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
