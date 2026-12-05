# mpreetham/sarvam-30b-IQ2_M-GGUF

## Resumen

Sarvam-30B IQ2_M GGUF es una cuantización de 2 bits del modelo sarvamai/sarvam-30b, un transformer de arquitectura mixture-of-experts (MoE) desarrollado por Sarvam AI y orientado a tareas conversacionales en inglés e hindi. Esta versión concreta la publica el usuario mpreetham y reduce el peso del modelo a 11,0 GB (10.519 MiB, 2,74 bits por peso), lo que permite ejecutarlo íntegramente en una GPU de 16 GB de VRAM conservando los 128 expertos y el vocabulario completo, con una ventana de contexto de 131.000 tokens.

El modelo resuelve un problema práctico de despliegue: el checkpoint original en fp32 y su cuantización oficial Q4_K_M (19,6 GB) no caben en GPUs de consumo de 16 GB. Esta cuantización IQ2_M, generada con una importance matrix (imatrix) calculada sobre texto en inglés, código, matemáticas y tool calls, mantiene el rendimiento en HumanEval (79,3 % pass@1, idéntico al Q4_K_M) a costa de una ligera pérdida en GSM8K (85,3 % frente a 88,2 %) y en traducción inglés-hindi (49,2 frente a 52,0 chrF++).

Es relevante para desarrolladores que quieran experimentar con un MoE de 32.152.650.368 parámetros totales en hardware asequible (RTX 5070 Ti de 16 GB), con velocidades medidas de 344 tok/s en decodificación codiciosa y hasta 2.291 tok/s agregados con 128 usuarios concurrentes. La licencia es Apache-2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), 128 expertos |
| Parametros totales | 32.152.650.368 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.000 tokens (131k) |
| Tipos de cuantizacion | IQ2_M (2,74 bits por peso); existe Q4_K_M oficial de 19,6 GB |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), fichero sarvam-30b-IQ2_M.gguf de 11.045.052.960 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 128 expertos y 32.152.650.368 parámetros totales, según los metadatos de safetensors del checkpoint original. La model card de esta cuantización no detalla el número de parámetros activos por token, la composición exacta del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO; esa información corresponde a la model card del modelo base sarvamai/sarvam-30b y no está incluida en la información disponible.

El proceso de cuantización sí está documentado con precisión: los pesos oficiales en fp32 se reescribieron a bf16 (transformación sin pérdida, ya que los 16 bits bajos de mantisa son cero), se convirtieron con `convert_hf_to_gguf.py --outtype bf16` de llama.cpp (commit `a956a852c`) y se cuantizaron con `llama-quantize` en modo IQ2_M usando una importance matrix generada con `llama-imatrix` sobre aproximadamente 1 MB de texto en inglés, código, matemáticas y tool calls. Todo el pipeline está automatizado en `scripts/make_2bit.sh` del repositorio sarvam-30b-speedrun. Como innovación de despliegue, el repositorio incluye un draft head EAGLE-3 que permite decodificación especulativa y eleva la velocidad de un solo usuario a 430 tok/s.

## Capacidades

- Generación de texto conversacional en inglés e hindi, con contexto largo de hasta 131.000 tokens.
- Razonamiento de múltiples pasos y resolución de problemas matemáticos (GSM8K evaluado).
- Generación de código: 79,3 % pass@1 en HumanEval con decodificación codiciosa.
- Tool calling / function calling: la evaluación reporta 132 de 200 tool calls completamente correctas con esta cuantización, por encima de las 119 del Q4_K_M.
- Traducción bidireccional inglés-hindi, medida con FLORES-200 y chrF++.
- Modo "thinking" desactivable (las evaluaciones se hicieron con thinking off); la model card menciona etiquetas think en el modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el servidor `llama-server` de llama.cpp mediante `--jinja`.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en hindi e inglés en hardware de consumo: con 11 GB de pesos y 131k de contexto, un único equipo con RTX 5070 Ti puede servir conversaciones multi-turno largas sin cuantización adicional.
- Traducción automática inglés-hindi en producción: la evaluación FLORES-200 (49,2 chrF++ en en→hi y 59,8 en hi→en) permite integrar el modelo en pipelines de localización con calidad medible.
- Generación de código asistida en entornos con VRAM limitada: el 79,3 % de HumanEval pass@1, idéntico al Q4_K_M, lo hace apto para autocompletado y generación de funciones en IDE o CI/CD.
- Agentes con tool calling: las 132/200 llamadas correctas y el soporte `--jinja` permiten construir agentes que invocan APIs externas desde llama.cpp sin infraestructura adicional.
- Servicio multiusuario de bajo coste: 2.291 tok/s agregados con 128 usuarios concurrentes y 12,9 GB de VRAM lo hacen viable para prototipos de atención al cliente o demos internas.
- Investigación y experimentación con MoE: permite estudiar el comportamiento de un MoE de 32B con todos los expertos activos en una sola GPU, algo imposible con el checkpoint fp32 o el Q4_K_M.
- Procesamiento de documentos largos: los 131k tokens de contexto admiten resumen y extracción sobre contratos, informes o bases de código extensas en una sola pasada.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 5070 Ti de 16 GB con llama.cpp parcheado, decodificación codiciosa y thinking desactivado:

| Benchmark | IQ2_M (este fichero) | Q4_K_M oficial (19,6 GB) |
|---|---:|---:|
| HumanEval pass@1 | 79,3 % | 79,3 % |
| GSM8K | 85,3 % | 88,2 % |
| Inglés → hindi (FLORES-200, chrF++) | 49,2 | 52,0 |
| Hindi → inglés (chrF++) | 59,8 | 59,5 |
| Tool calls correctas (de 200) | 132 | 119 |
| Velocidad un usuario con draft head EAGLE-3 | 430 tok/s | 310 tok/s (caché de expertos en GPU) |

Datos adicionales de velocidad: 344 tok/s sin draft head con los parches del repositorio y 321 tok/s con llama.cpp estándar; 2.291 tok/s agregados con 128 usuarios sin draft head, usando 12,9 GB de VRAM.

## Requisitos de hardware

- VRAM estimada: 11,0 GB para los pesos más overhead de contexto y caché KV; el autor reporta 12,9 GB en uso con 128 usuarios concurrentes y contexto de 8.192 tokens.
- GPU recomendadas: RTX 5070 Ti de 16 GB (medida de referencia), RTX 4080/4090, RTX 5080, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo de 16 GB; no cabe en GPUs de 8 o 12 GB sin offloading parcial a CPU.
- Despliegue: llama.cpp (`llama-server -m sarvam-30b-IQ2_M.gguf -ngl 99 -fa on --jinja -c 8192`), con soporte de draft head EAGLE-3 del repositorio sarvam-30b-speedrun. No se documenta soporte en vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: 430 tok/s por usuario con draft head, 344 tok/s sin él con parches, 321 tok/s en llama.cpp estándar, 2.291 tok/s agregados a 128 usuarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sarvam-30B IQ2_M (este) | 32,15B totales, MoE 128 expertos | 131k | IQ2_M, 11,0 GB | Apache-2.0 | GGUF en HF |
| Sarvam-30B Q4_K_M oficial | 32,15B totales, MoE 128 expertos | 131k | Q4_K_M, 19,6 GB | Apache-2.0 | GGUF en HF |
| Sarvam-30B fp32 (base) | 32,15B totales, MoE 128 expertos | 131k | fp32 | Apache-2.0 | safetensors en HF |

No se dispone en la información proporcionada de comparaciones con modelos de otros fabricantes de tamaño o tarea equivalentes; ese dato figura como no disponible.

## Limitaciones y advertencias

- La cuantización de 2 bits introduce degradación medible: GSM8K baja de 88,2 % a 85,3 % y la traducción inglés-hindi de 52,0 a 49,2 chrF++, aunque HumanEval se mantiene y el tool calling incluso mejora.
- Solo se declaran inglés e hindi; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- No se documentan sesgos conocidos del modelo base en la información disponible; al ser un modelo entrenado principalmente en inglés e hindi, es esperable un sesgo cultural y lingüístico hacia esos contextos.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de factualidad en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre la calidad del resultado cuantizado.
- El rendimiento de 430 tok/s depende de parches específicos de llama.cpp y del draft head EAGLE-3 del repositorio; con llama.cpp estándar la velocidad cae a 321 tok/s.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mpreetham/sarvam-30b-IQ2_M-GGUF
- Modelo base: https://huggingface.co/sarvamai/sarvam-30b
- Proyecto sarvam-30b-speedrun (scripts y draft head EAGLE-3): https://github.com/EnergeticQuanta17/sarvam-30b-speedrun
- llama.cpp (commit de referencia `a956a852c`): https://github.com/ggml-org/llama.cpp
