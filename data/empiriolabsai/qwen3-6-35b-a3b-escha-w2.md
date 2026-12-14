# empiriolabsai/Qwen3.6-35B-A3B-Escha-W2

## Resumen

Escha-W2 es una compilación cuantizada a 2 bits del modelo Qwen3.6-35B-A3B, un transformer de tipo Mixture-of-Experts con 256 expertos desarrollado originalmente por Alibaba Qwen. La cuantización corre a cargo de Escha Labs Inc., que aplica su propio esquema `eschamoe` (mezcla de 2 y 3 bits por proyección, con capas densas en int8) para reducir el modelo hasta 12,3 GB en disco, lo que permite servirlo en una única GPU de consumo de 24 GB —o incluso de 16 GB con concesiones de concurrencia o contexto—.

El repositorio `empiriolabsai/Qwen3.6-35B-A3B-Escha-W2` es un espejo sin modificaciones del original `EschaLabs/Qwen3.6-35B-A3B-Escha-W2`, con los mismos ficheros, tamaños y hashes SHA-256. Se distribuye bajo licencia Apache-2.0 e incluye pesos en safetensors, tokenizer, configuración y plantillas Jinja, pero no los runtimes: estos viven en un repositorio separado (`EschaLabs/escha-runtime-qwen3moe`) con dos motores, SGLang (wheel `escha` + `serve.sh`) y ZML (binario único sin Python).

La relevancia del modelo radica en que demuestra que un MoE de 35B con 256 expertos puede ejecutarse en hardware de consumo con una pérdida de calidad presumiblemente controlada, ofreciendo una API compatible con OpenAI en el puerto 30000 y soporte nativo para Apple Silicon vía MLX. Es una pieza pensada para despliegues locales de código y razonamiento, no para entrenamiento ni ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (256 expertos), tipo `qwen3_5_moe` |
| Parametros totales | 35B (modelo base); pesos completos en metadatos del Hub: 7.300.654.928 |
| Parametros activos | No disponible (MoE con 256 expertos; el número de expertos activos por token no se especifica en la información proporcionada) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona límites prácticos en GPUs de 16 GB (fallos desde ~700 tokens en una RTX 5060 Ti con ZML y desde ≥2.048 tokens en una RTX 5080) |
| Tipos de cuantizacion | 2 bits en expertos (`eschamoe`, mezcla 2/3 bits por proyección); capas densas en int8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (con `config.json`, tokenizer, `vocab.json`, `merges.txt`, plantillas `*.jinja`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de tipo Mixture-of-Experts con 256 expertos, etiquetado en el Hub como `qwen3_5_moe`. Escha-W2 no reentrena ni modifica la arquitectura: aplica una cuantización post-entrenamiento con el esquema propietario `eschamoe`, que asigna 2 o 3 bits por proyección según la sensibilidad de cada capa, y mantiene las capas densas en int8. El resultado son 12,3 GB en disco y un peso total declarado en metadatos de 7.300.654.928 parámetros (cifra que corresponde a los pesos cuantizados, no al recuento del modelo original).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card tampoco detalla innovaciones de decodificación especulativa o atención lineal. El aspecto técnico destacable es el ecosistema de serving: el motor SGLang (wheel `escha`, requiere Python 3.12 y torch 2.9.x fijado por ABI) soporta concurrencia, tool calling, salida estructurada y parser de razonamiento; el motor ZML es un binario único sin Python que fusiona 16 pasos de decodificación por dispatch de GPU con argmax en dispositivo, pero solo en modo greedy (`temperature: 0`), cayendo a un bucle por token ~2,15× más lento con temperatura > 0. En Apple Silicon, `escha-mlx` sirve los pesos nativamente en MLX sin conversión.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (etiquetas think gestionadas por el parser del motor SGLang).
- Generación de código, con métricas declaradas `code_eval` en los metadatos del repositorio.
- Tool calling y function calling a través del motor SGLang.
- Salida estructurada (structured output) en SGLang.
- Concurrencia de peticiones en SGLang; ZML está limitado a un único usuario.
- API compatible con OpenAI en `/v1`, puerto 30000, lo que facilita la integración con clientes existentes.
- Soporte nativo en Apple Silicon vía MLX (`escha-mlx`), leyendo el repositorio directamente.
- Capacidades multilingües limitadas al inglés según los metadatos (`language: en`).
- No se declaran capacidades de visión, audio ni modo thinking explícito más allá de las etiquetas think.

## Casos de uso

- Asistente de código en estación de trabajo local: con 12,3 GB en disco y una GPU de 24 GB, el modelo puede servir autocompletado y generación de funciones vía API compatible con OpenAI, integrándose en editores que ya hablan el protocolo OpenAI sin cambios de cliente.
- Servidor de razonamiento en una sola RTX 4090 o 5090: el motor ZML ofrece entre un 2 % y un 26 % más de velocidad de decodificación en respuestas largas (≥1k tokens) con `temperature: 0`, adecuado para pipelines batch de análisis o resumen donde no se necesita muestreo.
- Despliegue en Apple Silicon: mediante `escha-mlx`, un Mac con memoria unificada puede servir el modelo de forma nativa en MLX, útil para equipos de desarrollo que trabajan exclusivamente en macOS.
- Backend de agentes con tool calling: SGLang expone function calling y salida estructurada, lo que permite orquestar agentes que consulten APIs externas, ejecuten comandos o encadenen pasos con validación de esquema.
- Entorno de pruebas sin Python: el motor ZML, al ser un binario único sin dependencias, permite levantar el modelo en máquinas con restricciones de instalación (sin venv, sin toolkit CUDA), útil para demos y validaciones rápidas.
- Atención al cliente o chat multi-turno en inglés: al soportar concurrencia en SGLang y una API estándar, puede integrarse en un servicio web que gestione varias conversaciones simultáneas, siempre que el contexto se mantenga dentro de los límites que impone la VRAM disponible.
- Evaluación comparativa de cuantizaciones: investigadores pueden medir la degradación de un MoE de 35B a 2 bits frente al modelo original, usando las métricas `accuracy` y `code_eval` declaradas en los metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye mediciones de rendimiento de serving (no de calidad): en respuestas de ≥1k tokens con `temperature: 0`, ZML supera a SGLang en +15–26 % en RTX 5090 y 3090, +8–11 % en RTX 5080, +2–5 % en RTX 4090 y empata en RTX 5060 Ti. Con `temperature: 0.6` en una RTX 4090 y respuesta de 512 tokens, ZML cae a 102 tok/s frente a 218 tok/s en modo greedy. El primer arranque de ZML compila grafos: 75–145 s en una RTX 4090 y varios minutos en una tarjeta de 16 GB, frente a ~33 s de SGLang.

## Requisitos de hardware

- VRAM mínima: 16 GB (con menos concurrencia o menos contexto); 24 GB recomendados.
- GPU compatibles: NVIDIA Ampere (sm_80) hasta Blackwell (sm_120); se mencionan explícitamente RTX 3090, RTX 4090, RTX 5080, RTX 5090 y RTX 5060 Ti.
- En tarjetas de 16 GB, ZML falla con `HTTP 500` en prompts largos (desde ≥2.048 tokens en una 5080 y desde ~700 en una 5060 Ti); se recomienda SGLang en ese caso.
- Plataforma: Linux x86-64 con glibc ≥ 2.28 (Ubuntu 20.04+, RHEL/Rocky/Alma 8+); el wheel es `manylinux_2_28`.
- CUDA: solo se necesita driver NVIDIA, no toolkit (ptxas va dentro de triton).
- Python 3.12 para SGLang; torch fijado a 2.9.x por enlace ABI con `escha._C`.
- Apple Silicon: soporte nativo vía `escha-mlx` (MLX).
- Opciones de despliegue: SGLang (wheel `escha` + `serve.sh`), ZML (binario único), MLX en macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 218 tok/s en RTX 4090 con ZML greedy y respuesta de 512 tokens; 102 tok/s con `temperature: 0.6`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Escha-W2 | 35B (MoE, 256 expertos) | No disponible | 2/3 bits (`eschamoe`) + int8 densas | Apache-2.0 | Hugging Face (espejo) |
| Qwen3.6-35B-A3B (base) | 35B (MoE, 256 expertos) | No disponible | BF16/FP16 presumible | Apache-2.0 (según modelo base) | Hugging Face |
| Alternativas de 2 bits para MoE de ~35B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 2 bits puede degradar la calidad frente al modelo base; no se publican métricas de calidad comparativas en la información disponible.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- En GPUs de 16 GB, el motor ZML falla con errores opacos (`HTTP 500`) en prompts largos; usar SGLang en ese escenario.
- El rendimiento de ZML depende de `temperature: 0`; con muestreo cae ~2,15× (RTX 4090), lo que puede sorprender en producción si el cliente envía temperatura por defecto.
- El wheel `escha` no declara dependencia de torch y está enlazado por ABI a 2.9.x; instalar una versión superior rompe `import escha` con `undefined symbol`.
- El repositorio es un espejo: incidencias y soporte deben dirigirse al repositorio original de EschaLabs.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse los textos de `LICENSE` y `THIRD_PARTY_LICENSES/`.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio del modelo (espejo): https://huggingface.co/empiriolabsai/Qwen3.6-35B-A3B-Escha-W2
- Repositorio original: https://huggingface.co/EschaLabs/Qwen3.6-35B-A3B-Escha-W2
- Runtime Escha para Qwen3 MoE: https://huggingface.co/EschaLabs/escha-runtime-qwen3moe
- Runtime MLX para Apple Silicon: https://github.com/EschaLabs/escha-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Sitio de Escha Labs: https://eschalabs.com/
