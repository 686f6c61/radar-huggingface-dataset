# karwin7664/Qwen4-35B-A3B-KO-DMTP-v4

## Resumen

Qwen4-35B-A3B-KO-DMTP-v4 es un drafter especulativo bilingüe (coreano e inglés) desarrollado por el usuario karwin7664 para el modelo Qwen4-35B-A3B de Alibaba Qwen. No se trata de un modelo generativo completo, sino de una cabeza de predicción paralela de tipo DMTP (Diffusion-MTP) que se acopla al modelo objetivo para acelerar la decodificación especulativa mediante el runtime VoltaXceed. Su función es proponer varios tokens candidatos por paso, que el modelo objetivo verifica en paralelo, reduciendo el número de pasadas del modelo grande y aumentando el throughput.

Técnicamente es una red de 5 capas con dimensión oculta 2048, intermedia 6144, 16 cabezas de atención, ventana deslizante de 2048 y block_size de 8, condicionada por taps de atención de las capas 20, 24, 28, 32 y 36 del modelo objetivo. Se distribuye en BF16 safetensors (84 tensores) con un peso de aproximadamente 807 MB, y su repo ocupa 0,8 GB. La versión v4 se re-destiló contra el MTP oficial del checkpoint Qwen4-35B-A3B del 7 de diciembre (commit e45bb95) y contra un adaptador LoRA coreano con ratio de mezcla m=0.15.

La relevancia de esta ficha es acotada: es un componente de infraestructura muy especializado, orientado a despliegues en GPUs V100 con el stack VoltaXceed, no un modelo que se pueda usar de forma autónoma con transformers o llama.cpp. Los benchmarks publicados por el autor muestran ganancias de hasta +13,27 tok/s (+5,0%) en modo Relax sobre el target FITQ-5.1bpw, con paridad exacta sin pérdida verificada en el gate de comprobación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DMTP (Diffusion-MTP), drafter especulativo paralelo de 5 capas, condicionado por taps de atención del modelo objetivo |
| Parametros totales | 403.551.488 (dato real de safetensors) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | sliding_window de 2048 en el drafter; el contexto de servicio depende del target (ejemplo de quickstart con --ctx 16384) |
| Tipos de cuantizacion | pesos en BF16; no se documentan otras cuantizaciones para el drafter |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 84 tensores) |

## Arquitectura y entrenamiento

El drafter es una red de 5 capas transformer con dimensión oculta 2048, capa intermedia de 6144 y 16 cabezas de atención, que opera con una ventana deslizante de 2048 y un block_size de 8. Se condiciona mediante taps de atención (tap_mode attn_mix) extraídos de las capas 20, 24, 28, 32 y 36 del modelo objetivo Qwen4-35B-A3B, de modo que sus predicciones se alinean con los estados internos del modelo grande. El objetivo es generar propuestas de continuación en paralelo que el target verifica después, reduciendo el número de pasadas del modelo de 35B.

El entrenamiento se realizó por destilación on-policy estricta en modo greedy sobre 3.500 secuencias emparejadas coreano+inglés (3.436 de entrenamiento y 64 de validación), capturadas del target VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw con LoRA coreano m=0.15 y el MTP oficial del 7 de diciembre. La etapa 1 se ejecutó durante 5 épocas en DDP sobre 5 V100, con una pérdida compuesta de 88% Soft-KL y 12% entropía cruzada, backbone congelado, lr de 4e-5, multiplicador de condicionamiento de 8,0 y anclaje L2 de 0,001, inicializada desde el DMTP-v3. Respecto a v3, la validación baja el Soft-KL de 3,3048 a 3,0838 nats (-0,221), sube la coincidencia en posición 1 del 62,83% al 66,47% (+3,64 puntos) y eleva la aceptación esperada de 1,158 a 1,261 (+8,9%). El paquete incluye un vocabulario de borrador de 64K (qwen4_ko_vocab64k_ids.txt) que cubre el 100% del hangul y cobertura básica de inglés, código y matemáticas, además de la telemetría de entrenamiento en metrics_dmtp.json.

## Capacidades

- Predicción especulativa de tokens en paralelo para acelerar la decodificación del modelo objetivo Qwen4-35B-A3B.
- Generación de propuestas multi-token por paso con block_size de 8 y verificación posterior por el target.
- Condicionamiento sobre estados internos del target mediante taps de atención de cinco capas.
- Cobertura bilingüe coreano-inglés, con vocabulario de borrador específico de 64K orientado a hangul y a tokens de código y matemáticas.
- Integración con el runtime VoltaXceed en modo drafter embebido (@embedded) o como GPU auxiliar dedicada.
- Soporte de modos Strict (--no-relax) y Relax (--relax 0.30) para equilibrar fidelidad y throughput.
- Compatibilidad con los targets cuantizados FITQ-5.1bpw y FITQ-4.5bpw del mismo autor.
- No es un modelo de chat, razonamiento, visión ni tool calling por sí mismo: hereda las capacidades del modelo objetivo al que acelera.

## Casos de uso

- Servicio de inferencia en coreano con Qwen4-35B-A3B: el drafter añade +13,27 tok/s (+5,0%) en modo Relax sobre el target FITQ-5.1bpw, lo que se traduce en menor latencia por token en cargas de trabajo con predominio de coreano, donde el autor reporta las mayores ganancias (KO_Math +20,1 y KO_Code +14,4 en modo Strict).
- Despliegue multi-usuario con slots concurrentes: el quickstart del autor configura --slots 4 con contexto de 16384, y el drafter reduce las pasadas del target en 3,1 veces (de 3.738 a 1.214), lo que libera capacidad del modelo grande para atender más peticiones simultáneas.
- Aceleración de generación de código en inglés y coreano: el vocabulario de borrador de 64K incluye cobertura de tokens de código, y el modo Strict mantiene paridad exacta sin pérdida (48/48 tokens idénticos en el gate vx-spec check), requisito habitual en pipelines de generación de código en producción.
- Reducción de coste en clústeres V100 heredados: el drafter está diseñado y verificado sobre 4× V100-SXM2-16GB con NVLink más una V100 auxiliar, de modo que permite mejorar el throughput sin migrar a A100 o H100.
- Investigación en decodificación especulativa: el repo incluye telemetría completa (metrics_dmtp.json), checksums SHA256 y vocabulario de borrador, lo que facilita reproducir los experimentos A/B entre v3 y v4 y estudiar el efecto del condicionamiento por taps.
- Evaluación de paridad lossless en producción: el gate vx-spec check con --mode reproducible permite verificar que la salida acelerada es byte-idéntica a la del target sin drafter, útil para certificar despliegues en entornos con requisitos de determinismo.
- Benchmarking de serving con distintas políticas: los modos Strict y Relax y las cadenas chain7c0.5 y chain7 permiten medir el compromiso entre tasa de aceptación (τ) y velocidad según el caso de uso.

## Benchmarks y rendimiento

Resultados publicados por el autor en 4× V100-SXM2-16GB NVLink (GPUs 2, 3 y 5 a 877,5 MHz stock, GPU 4 a 1.053 MHz) más 1× V100 auxiliar (GPU 1 a 1.026 MHz), VoltaXceed fe1dae9, --lang-guard auto, vocabulario de borrador de 64K, 0 fallos y ECC DBE = 0.

| Target | Suite / politica | DMTP-v3 (τ / tok/s) | DMTP-v4 (τ / tok/s) | Delta |
|---|---|---:|---:|---|
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | bench12 Strict (--no-relax, chain7c0.5) | 2,546 / 246,22 | 2,546 / 247,38 | +1,16 tok/s |
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | bench12 Relax (--relax 0.30, chain7c0.5) | 2,802 / 266,18 | 2,977 / 279,45 | +0,175 τ (+6,2%) · +13,27 tok/s (+5,0%) |
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | bench12 Relax (--relax 0.30, chain7) | 3,197 / 265,92 | 3,204 / 269,12 | +0,007 τ · +3,20 tok/s |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | bench12 Strict (--no-relax, chain7c0.5) | 2,552 / 247,23 | 2,548 / 247,17 | Paridad (-0,06 tok/s) |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | vx bench Strict (N=1 / 2 / 4, 128t) | 203,4 / 350,5 / 450,8 | 202,2 / 341,5 / 446,3 | Overlap-dec N=4: 459,8 tok/s (TTFT 211 ms) |

Gate de paridad lossless (vx-spec check, FITQ-5.1bpw + DMTP-v4, --mode reproducible --lang-guard force): S2 check all passed (0 fallos), 48/48 tokens idénticos frente a S1 con T=1, 0 tokens prohibidos emitidos y KV del MTP byte-idéntica (532.480 B). En modo Strict de una sola petición sobre FITQ-5.1bpw con el MTP oficial del 7 de diciembre, el target @embedded alcanza 252,55 tok/s (τ = 2,531) con 3.738 pasadas MTP, mientras que 4+1 DMTP-v4 reduce las pasadas a 1.214 (3,1× menos) y rinde mejor en Relax, en prompts con predominio de coreano y en serving multi-usuario. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: unos 0,8 GB en BF16 (807 MB de pesos, repo de 0,8 GB); el consumo real añade el estado de atención y el vocabulario de borrador.
- Configuración verificada por el autor: 4× V100-SXM2-16GB con NVLink para el target cuantizado FITQ-5.1bpw más 1× V100 auxiliar dedicada al drafter (VX_DFLASH2_DEVICE=4).
- GPUs recomendadas: V100-SXM2-16GB es la plataforma de referencia y la única con benchmarks publicados; no se documentan resultados en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: el drafter por sí solo sí (menos de 1 GB), pero el target Qwen4-35B-A3B cuantizado a 5,1 bpw requiere varios GPUs de 16 GB o más; no se documenta un despliegue en una sola consumer GPU.
- Opciones de despliegue: exclusivamente el runtime VoltaXceed (build-volta/vx serve), con --drafter @embedded, --stages 0,1,2,3, --parallel tp_ep, --lang-guard auto y --slots; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 279,45 tok/s en Relax con FITQ-5.1bpw y 247,38 tok/s en Strict; en vx bench con N=4 se alcanzan 459,8 tok/s con TTFT de 211 ms; el target @embedded sin DMTP llega a 252,55 tok/s en Strict de una sola petición.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-v4 | Drafter DMTP para Qwen4-35B-A3B | 403,6 M | ventana 2048 en el drafter | 279,45 tok/s en Relax; τ 2,977 | Apache 2.0 | Hugging Face, repo de 0,8 GB |
| Qwen4-35B-A3B-KO-DMTP-v3 | Drafter DMTP versión anterior | no disponible | ventana 2048 | 266,18 tok/s en Relax; τ 2,802 | Apache 2.0 | Hugging Face (referenciado por el autor) |
| MTP oficial e45bb95 de Qwen4-35B-A3B | Cabeza MTP embebida en el target | no disponible | no disponible | 252,55 tok/s en Strict de una petición | Apache 2.0 (heredada del base) | Incluida en el checkpoint Qwen/Qwen4-35B-A3B |
| Drafters especulativos genéricos (EAGLE, Medusa) | Drafters de propósito general | variable | variable | no disponible | variable | ecosistema transformers/vLLM |

La comparación se limita al ecosistema del propio autor y al MTP oficial del target, porque no hay datos públicos de drafters DMTP equivalentes para Qwen4-35B-A3B en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el runtime VoltaXceed y sin el target Qwen4-35B-A3B cuantizado no puede generar texto por sí mismo.
- Dependencia fuerte de la plataforma: los benchmarks y el soporte se limitan a V100-SXM2-16GB con NVLink; no hay evidencia de funcionamiento en A100, H100, RTX 4090 ni en otros runtimes.
- Idiomas acotados a coreano e inglés; el vocabulario de borrador de 64K está optimizado para hangul y cobertura básica de inglés, código y matemáticas, por lo que el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación heredado del target: el drafter solo propone tokens y el target los verifica, pero en modo Relax (--relax 0.30) se aceptan tokens relajados, lo que puede introducir desviaciones respecto a la salida estricta; el autor reporta 293 aceptaciones relajadas frente a 274 en una de las suites.
- En modo Strict la ganancia es modesta (+1,16 tok/s en FITQ-5.1bpw y paridad en FITQ-4.5bpw), por lo que el beneficio se concentra en Relax, en prompts coreanos y en serving multi-usuario.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y los targets cuantizados tienen sus propias condiciones que deben verificarse por separado.
- Repo con 0 descargas y 0 likes en el momento de la consulta, creado el 9 de diciembre de 2026 y actualizado un minuto después: no hay validación independiente de terceros sobre los resultados publicados.
- El entrenamiento usó solo 3.500 secuencias (3.436 de entrenamiento y 64 de validación), un volumen pequeño que puede limitar la generalización fuera de las distribuciones evaluadas.
- Los datos de benchmarks provienen exclusivamente del autor; no se han replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Target cuantizado FITQ-5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
- Target cuantizado FITQ-4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Runtime VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
