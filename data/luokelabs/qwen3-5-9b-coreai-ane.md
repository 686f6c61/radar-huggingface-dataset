# luokelabs/Qwen3.5-9B-CoreAI-ANE

## Resumen

Qwen3.5-9B-CoreAI-ANE es una conversión experimental de Qwen/Qwen3.5-9B (9.000 millones de parámetros, licencia Apache-2.0) compilada para ejecutarse en la Apple Neural Engine (ANE) mediante Core AI, el framework de inferencia de macOS 27. Lo publica Luoke Labs como release de investigación, no como modelo de producto, y su objetivo es demostrar que un modelo de 9B puede correr en la NPU de un Mac con una eficiencia energética y una velocidad en contexto largo muy superiores a las del camino GPU con MLX.

La conversión incluye el modelo objetivo en dos variantes por generación de chip (M6 y M4), dos drafters de decodificación especulativa (DFlash, destilado del propio objetivo, y el cabezal MTP nativo de Qwen3.5) y capas empaquetadas para un prefill en pipeline ANE+GPU. Solo los pesos del objetivo están cuantizados: la salida greedy es la del modelo original sin cambios de distribución, lo que se confirma con CMMLU idéntico al bf16 (81,5 % en M6).

Es relevante porque la inferencia en NPU de Apple ha estado históricamente limitada a modelos pequeños o a operaciones parciales; esta conversión lleva un transformer híbrido de 9B con ventana de 16K tokens al ANE completo, con 137-148 tok/s de decodificación tras un prompt de 8K-16K en un M6 y 67-68 tok/s en un M4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de Qwen3.5 (atención lineal DeltaNet + atención completa, con cabezal MTP), compilado a paquetes Core AI para Apple Neural Engine; 8 chunks de 4 capas + LM head en el objetivo |
| Parámetros totales | 9B (modelo base Qwen/Qwen3.5-9B); recuento sin verificar según la plataforma |
| Parámetros activos | no disponible |
| Longitud de contexto | 16.384 tokens (variantes de 8K y 16K) |
| Tipos de cuantización | GPTQ LUT4 (tabla de 16 entradas por matriz + escala por fila, base Hadamard online por bloques); capas 8-15 en INT8 por canal en `target_m6/` y en LUT6 en `target_m4/`; embeddings en fp16; drafters en LUT4 |
| Idiomas soportados | zh (chino), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquetes Core AI compilados, safetensors y `embed_tokens_fp16.npy`; no hay checkpoint completo (el `model.safetensors` solo contiene la norma final, 8 KB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer híbrido que combina capas de atención lineal DeltaNet con capas de atención completa, y dispone de un cabezal MTP (multi-token prediction) propio. Luoke Labs no reentrena el objetivo (no hay datos de tokens, composición de dataset ni RLHF/DPO en la información disponible): lo cuantiza y lo compila. La cuantización es GPTQ LUT4 con base de Hadamard por bloques y escala por fila; las capas 8-15 reciben un tratamiento distinto según el chip (INT8 por canal en M6, LUT6 en M4). El prefill puede acelerarse con las capas 16-31 en formato empaquetado (`gh_packed/`), reconstruidas en fp16 en el primer arranque para un pipeline ANE + GPU que se desactiva con `PP=0`.

La innovación principal es la decodificación especulativa sobre ANE con dos drafters: DFlash (bloque 16, LUT4, cabezal reducido a 98.304 filas, destilado por knowledge distillation sobre las salidas de este mismísimo objetivo) y el cabezal MTP nativo de Qwen3.5 (LUT4, 32.768 filas). El objetivo verifica 8 o 16 filas por paso. Como solo se cuantiza el objetivo y la decodificación es greedy, la salida coincide con la del modelo sin cuantizar. La variante M4 adapta la conversión a las restricciones del compilador ANE de M4 (convolución DeltaNet en orden de canal, signos + matmul Hadamard compartida, sin FP8).

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Modo de razonamiento ("thinking") soportado en el base; las mediciones publicadas se hicieron con thinking desactivado.
- Generación de código y JSON estructurado (los puntos fuertes de rendimiento: 135/160 tok/s en M6 y 72,9/78,8 tok/s en M4 con prompts cortos).
- Contexto largo: decodificación estable tras prompts de 8K y 16K tokens.
- Decodificación especulativa con drafters DFlash y MTP.
- Servidor compatible con la API de OpenAI en `127.0.0.1:8775`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible (no se documentan).
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistente de código local en Mac: el modelo despacha 135-160 tok/s en código y JSON con prompts cortos en un M6, y soporta un servidor con API de OpenAI, por lo que puede sustituir a un endpoint remoto en herramientas de autocompletado o generación de snippets sin salir del equipo.
- Procesamiento de documentos largos en local: con 16K de contexto y 143-148 tok/s de decodificación tras un prompt de 8K en M6 (68 tok/s en M4), es adecuado para resumir, extraer campos o responder preguntas sobre informes, contratos o logs de varias páginas con privacidad total.
- Extracción de JSON estructurado en pipelines de datos: la combinación de cuantización LUT4 y drafter DFlash da el mejor rendimiento del modelo en salidas estructuradas, útil para normalizar registros, clasificar tickets o generar esquemas en una estación de trabajo.
- Chat en chino de bajo consumo: 40,7 tok/s y 0,47 J/token en M6 (18,8 tok/s y 0,21 J/token en M4) lo hacen viable para asistentes conversacionales en portátiles o Mac mini alimentados por batería o con presupuesto térmico ajustado.
- Prototipado de investigación sobre inferencia en NPU: el repositorio incluye receta de compilación, parches de anemll-forge y resultados completos, por lo que sirve como base reproducible para estudiar cuantización LUT, decodificación especulativa en ANE o pipelines ANE+GPU.
- Servicio local de inferencia para equipos pequeños: el servidor OpenAI-compatible permite exponer el modelo en la red interna de una oficina o laboratorio sin GPU dedicada ni coste de nube.
- Evaluación comparativa de hardware Apple: las tablas M6 frente a M4 frente a MLX permiten decidir qué ruta usar (ANE para contexto largo y salida estructurada, GPU para chat corto en chino y prosa inglesa).

## Benchmarks y rendimiento

Mac mini M6 (32 GB), greedy, thinking off, mismo arnés para todas las columnas:

| Métrica | ANE (este modelo) | GPU MLX 4-bit + DFlash | GPU MLX 4-bit |
|---|---|---|---|
| Chat en chino, 40 prompts (tok/s) | 40,7 | 38,3 | 30,8 |
| Chat en chino, J/token (máquina completa) | 0,47 | 1,10 | 0,78 |
| Código / JSON, prompts cortos (tok/s) | 135 / 160 | 96 / 103 | ~32 |
| Prosa en inglés, prompts cortos (tok/s) | 37,3 | 46,3 | ~32 |
| Decodificación tras prompt de 8K / 16K (tok/s) | 143-148 / 137-141 | 65-76 / 56-66 | 29,5 / 27,9 |
| Prefill 8K / 16K (tok/s) | 1157 / 1127 | 1130 / 1050 | 1027 / 996 |
| CMMLU (335 preguntas) | 81,5 % | 81,5 % | 81,5 % (bf16: 81,5 %) |

Mac mini M4 (24 GB), target `target_m4/`, mismo arnés:

| Métrica | ANE (target M4) | GPU MLX 4-bit + DFlash | GPU MLX 4-bit |
|---|---|---|---|
| Chat en chino, 40 prompts (tok/s) | 18,8 | 23,3 | 21,3 |
| Código / JSON, prompts cortos (tok/s) | 72,9 / 78,8 | 62,4 / 64,0 | ~21,5 |
| Decodificación tras prompt de 8K / 16K (tok/s) | 68,2 / 67,0 | 44,2 / 32,5 | 20,1 / 19,2 |
| Decodificación tras 8K, J/token (máquina completa) | 0,21 | 0,75 | 1,52 |
| Prefill 8K / 16K (tok/s) | 419 / 416 | 223 / 209 | 223 / 209 |
| CMMLU (335 preguntas, medido en ANE) | 80,3 % | 81,5 % | 81,5 % |

La decodificación en contexto largo ronda 2,2 veces la velocidad de GPU + DFlash (rango 1,9-2,5×) con un 72-80 % menos de energía por token en M6. Los resultados de IFEval y HumanEval+ están en el `RESULTS.md` del repositorio, pero sus cifras concretas no figuran en la información disponible.

## Requisitos de hardware

- Solo Apple silicon con macOS 27 (Core AI); probado en Mac mini M6 de 32 GB con `target_m6/` y Mac mini M4 de 24 GB con `target_m4/`. Otros chips no están probados.
- Repo de 14,4 GB completos: `target_m6/` 4,8 GB, `target_m4/` 4,5 GB, `dflash/` 0,8 GB, `mtp/` 0,2 GB, `gh_packed/` 1,6 GB y embeddings fp16 2,0 GB (6,7 GB de reconstrucción en primer arranque si se usa prefill en pipeline).
- Descarga selectiva recomendada: `--exclude "target_m4/*"` en M6 o `--exclude "target_m6/*" --exclude "gh_packed/*"` en M4.
- `PP=0` desactiva el prefill en pipeline: sin pesos en GPU y unos 6,5 GB menos de memoria (es el valor por defecto en M4 porque no compensa en ese chip).
- El primer arranque compila los paquetes para el Mac (varios minutos); los siguientes salen de la caché de Core AI.
- Despliegue: runtime propio del repositorio (`runtime/serve_q9.sh`, API OpenAI en 127.0.0.1:8775) sobre anemll-forge con parches; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- No hay datos de VRAM para GPU dedicada: el modelo no está pensado para NVIDIA u otras GPU.
- Throughput: 40,7 tok/s en chat chino y 135-160 tok/s en código/JSON en M6; 18,8 y 72,9-78,8 tok/s en M4. Latencia de prefill: 1157/1127 tok/s (8K/16K) en M6 y 419/416 en M4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-CoreAI-ANE (este) | 9B (cuantizado LUT4/INT8) | 16K | CMMLU 81,5 % (M6) / 80,3 % (M4); 143-148 tok/s tras 8K en M6 | Apache-2.0 | Hugging Face + repo GitHub, solo macOS 27 / Apple silicon |
| Qwen/Qwen3.5-9B (base bf16) | 9B | no disponible | CMMLU 81,5 % (bf16, referencia de las tablas) | Apache-2.0 | Hugging Face; requiere GPU o peso fp16/bf16 (~18 GB) |
| Qwen3.5-9B vía GPU MLX 4-bit + DFlash | 9B (4 bits) | 16K en estas pruebas | CMMLU 81,5 %; 65-76 tok/s tras 8K en M6; 1,10 J/token | Apache-2.0 | Apple silicon con MLX, sin Core AI |
| qwen3.5-9b-ane (GPU MLX 4-bit, sin drafter) | 9B (4 bits) | 16K en estas pruebas | 29,5 tok/s tras 8K en M6; 27,9 tras 16K | Apache-2.0 | Apple silicon con MLX |

## Limitaciones y advertencias

- Release de investigación de Luoke Labs: no se usa en sus productos, sin garantías de soporte ni actualizaciones.
- Requiere macOS 27 y Core AI; no funciona en versiones anteriores ni en hardware que no sea Apple silicon. M6 y M4 son los únicos chips probados.
- El repositorio no contiene un checkpoint autónomo: el `model.safetensors` es solo la norma final; la inferencia exige el runtime del repositorio y aplica a los parches de anemll-forge.
- Idiomas limitados a chino e inglés; no hay evaluación publicada en castellano ni en otras lenguas.
- No se documentan tool calling, function calling ni flujos de agente; quien los necesite debe verificarlos por su cuenta.
- En contexto largo y salida estructurada el ANE gana, pero en chat chino corto (18,8 frente a 23,3 tok/s en M4) y en prosa inglesa (37,3 frente a 46,3 tok/s en M6) la ruta GPU es más rápida; la ventaja energética es la compensación.
- CMMLU baja 1,2 puntos en M4 (80,3 % frente a 81,5 %), señal de mayor pérdida de precisión por la cuantización LUT6 en ese chip.
- No hay datos sobre sesgos del modelo; los sesgos de Qwen3.5-9B aplican, pero no están documentados en esta información.
- Las cifras de benchmarks corresponden a un único arnés y máquinas concretas; el autor indica rangos por variabilidad entre ejecuciones (1,9-2,5× en contexto largo).
- Licencia Apache-2.0 heredada de Qwen (© Alibaba Cloud / Qwen team) y del drafter DFlash (Z-Lab y Modal); la conversión se hizo con anemll-forge (MIT). Es compatible con uso comercial, pero conviene revisar `NOTICE` y `LICENSE` para las obligaciones de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/Qwen3.5-9B-CoreAI-ANE
- Repositorio del proyecto: https://github.com/luokelabs/qwen3.5-9b-ane
- Resultados completos: https://github.com/luokelabs/qwen3.5-9b-ane/blob/main/RESULTS.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Drafter DFlash de referencia: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Herramienta de conversión: https://github.com/Anemll/anemll-forge
