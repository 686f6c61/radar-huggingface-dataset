# kindlingai/Qwen4-35B-A3B-DFlash2-exlr8-k4

## Resumen

`kindlingai/Qwen4-35B-A3B-DFlash2-exlr8-k4` es un drafter de decodificacion especulativa (speculative decoding) para el modelo Qwen4-35B-A3B, empaquetado por Kindling AI en formato EXLR8 K4 (cuantizacion trellis `pmcgx`) para su uso con el runtime Tessera (`tesserax >= 0.6.3`). No es un modelo generativo autonomo: es un componente auxiliar que propone tokens candidatos que luego se verifican de forma completa contra el modelo objetivo Qwen4-35B-A3B, de modo que la salida final no se degrada por la cuantizacion del drafter.

El modelo deriva del drafter DFlash2 publicado por RadixArk (`RadixArk/Qwen4-35B-A3B-Dflash2`, commit `162f0a55`), a su vez construido sobre el modelo base Qwen4-35B-A3B de Alibaba Qwen. La contribucion de esta release es la compresion del drafter: pasa de 790,3 MB en BF16 a 405,4 MB en disco (un 48,7 % menos) sin overlay sobre el modelo objetivo, manteniendo verificacion lossless contra el target.

Su relevancia practica es el ahorro de memoria y el aumento de throughput en despliegues de Qwen4-35B-A3B con Tessera: segun el autor, en una bateria de 18 prompts multi-dominio (9.216 tokens) alcanza una longitud media aceptada de 3,71 tokens y 100,9 tok/s a temperatura 0,0, frente a 3,62 y 98,3 tok/s del drafter BF16 original. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (drafter de decodificacion especulativa); pesos en cuantizacion trellis EXLR8 K4 (`pmcgx`) |
| Parametros totales | no disponible (repo de 405,4 MB; 5 capas dense de 27.909.312 bytes cada una mas proyeccion de vocabulario de 265.848.544 bytes) |
| Parametros activos | no aplica (el MoE 35B-A3B es el modelo objetivo, no este drafter) |
| Longitud de contexto | no disponible (heredada del modelo objetivo Qwen4-35B-A3B) |
| Tipos de cuantizacion | EXLR8 K4 (trellis); el drafter original upstream esta en BF16 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; los tests cubren codigo, matematicas, texto estructurado, prosa, CJK y conteo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`dense/exlr8-dense-000.safetensors` a `004`, `dense/exlr8-vocab.safetensors`), con `config.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El artefacto es un drafter DFlash2 de 5 capas dense mas una proyeccion de vocabulario, configurado mediante `config.json` con los "target taps" que determinan que estados del modelo objetivo consume el drafter para proponer tokens. No se trata de un transformer generativo independiente, sino de un cabezal especulativo que se ejecuta en paralelo al modelo Qwen4-35B-A3B y cuyos candidatos se validan con verificacion de vocabulario completo contra el target. Esto implica que la cuantizacion EXLR8 K4 del drafter no afecta a la fidelidad de la salida final: solo puede reducir la tasa de aceptacion, no la calidad del texto generado.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de datos ni si hubo etapas de RLHF o DPO en el drafter. La model card solo documenta el proceso de cuantizacion y empaquetado: pesos upstream de RadixArk, cuantizacion trellis EXLR8 K4 y empaquetado Tessera por Kindling AI, con checksums SHA-256 para todos los ficheros. La innovacion tecnica destacable es la reduccion de huella (48,7 % menos que BF16) sin overlay sobre el modelo objetivo y con verificacion lossless.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen4-35B-A3B en el runtime Tessera.
- Aceleracion de inferencia en dominios diversos: la bateria de validacion cubre codigo, matematicas, texto estructurado, prosa, CJK y tareas de conteo.
- Verificacion lossless: la salida final la produce el modelo objetivo con vocabulario completo, por lo que la calidad no depende del drafter.
- Funcionamiento a temperatura 0,0 y 0,7, con metricas de aceptacion reportadas en ambos regimenes.
- Integracion via CLI (`--draft`) o mediante `recipe.toml` en la seccion `[weights] extra = { draft = ... }`.
- No soporta tool calling, agentes, vision, audio ni modo thinking por si mismo: esas capacidades, si existen, pertenecen al modelo objetivo Qwen4-35B-A3B.
- Capacidades multilingues: no disponible de forma explicita; los tests incluyen CJK pero la model card no declara cobertura de idiomas.

## Casos de uso

- Despliegue de Qwen4-35B-A3B con latencia reducida: incorporar este drafter como `--draft` en Tessera para aumentar la longitud media aceptada (3,71 tokens segun el autor) y el throughput (100,9 tok/s a T=0,0) en servicios de generacion de texto.
- Servidores de inferencia con memoria ajustada: al ocupar 405,4 MB en lugar de 790,3 MB y no requerir overlay sobre el target, encaja en nodos donde el presupuesto de VRAM esta copado por el modelo principal y la KV cache.
- Generacion de codigo en pipelines: el drafter fue validado en prompts de codigo, por lo que es adecuado para asistentes de programacion o tareas de autocompletado servidas con Qwen4-35B-A3B.
- Razonamiento matematico y texto estructurado: la bateria de 9.216 tokens incluye matematicas y salidas estructuradas, escenarios donde la decodificacion especulativa mantiene aceptacion alta.
- Procesamiento de texto en CJK: util en servicios multilingues con contenido en chino, japones o coreano, dado que esos dominios se incluyeron en la validacion del autor.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: sirve como referencia reproducible (checksums SHA-256, configuracion DFlash2) para comparar cuantizaciones trellis frente a BF16 en tasas de aceptacion.
- Sustitucion directa del drafter BF16 upstream en instalaciones Tessera existentes: mismo contrato de integracion (`recipe.toml`), menor huella de disco y, segun el autor, mayor throughput.

## Benchmarks y rendimiento

Datos reportados por el autor en 18 prompts multi-dominio (9.216 tokens; codigo, matematicas, estructurado, prosa, CJK y conteo), comparando EXLR8 K4 frente al drafter BF16 de origen:

| Metrica | EXLR8 K4 | BF16 upstream |
|---|---|---|
| Longitud media aceptada (T=0,0) | 3,71 | 3,62 |
| Throughput (T=0,0) | 100,9 tok/s | 98,3 tok/s |
| Longitud media aceptada (T=0,7) | 3,64 | 3,59 |
| Throughput (T=0,7) | 99,4 tok/s | 95,0 tok/s |
| Tamano en disco | 405,4 MB | 790,3 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo es un drafter y su rendimiento se mide en tasa de aceptacion y throughput, no en exactitud de tareas.

## Requisitos de hardware

- VRAM adicional para el drafter: aproximadamente 0,4 GB en EXLR8 K4 (frente a 0,79 GB en BF16), sumados al modelo objetivo Qwen4-35B-A3B y a la KV cache.
- GPU recomendadas: no disponibles de forma especifica; el requisito dominante es el del modelo objetivo Qwen4-35B-A3B, no el del drafter.
- Encaje en GPU de consumo: el drafter por si solo cabe en cualquier GPU consumer, pero el conjunto con Qwen4-35B-A3B depende de la cuantizacion del target; no disponible el detalle.
- Despliegue: exclusivamente mediante el runtime Tessera (`tesserax >= 0.6.3`), por CLI (`tesserax --recipe kindling:qwen4-35b-a3b serve --host 0.0.0.0 --port 8100`) o fijando el commit en `recipe.toml`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 100,9 tok/s a T=0,0 y 99,4 tok/s a T=0,7 en la configuracion de prueba del autor (k4 manifest, KV en FP8); cifras dependientes del hardware, que no se especifica.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kindlingai/Qwen4-35B-A3B-DFlash2-exlr8-k4 | Drafter especulativo EXLR8 K4 | 405,4 MB | no disponible | 3,71 aceptados; 100,9 tok/s (T=0,0) | Apache-2.0 | Hugging Face, runtime Tessera |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter especulativo BF16 | 790,3 MB | no disponible | 3,62 aceptados; 98,3 tok/s (T=0,0) | Apache-2.0 | Hugging Face |
| kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4 | Paquete EXLR8 k4 (referencia de comparacion) | no disponible | no disponible | 3,62 aceptados; 98,3 tok/s (T=0,0) con drafter BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo objetivo MoE 35B-A3B | 35B totales (A3B activos) | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen4-35B-A3B como modelo objetivo y el runtime Tessera (`tesserax >= 0.6.3`); no funciona con vLLM, llama.cpp, Ollama ni TGI segun la documentacion disponible.
- Las cifras de aceptacion y throughput provienen de una unica evaluacion del autor (18 prompts, 9.216 tokens) sin hardware especificado; no deben extrapolarse sin validacion propia.
- La cuantizacion EXLR8 K4 puede reducir la tasa de aceptacion frente a BF16 en dominios no cubiertos por la bateria de pruebas; la calidad de salida no se degrada por la verificacion lossless, pero el rendimiento si puede variar.
- Riesgo de alucinacion y sesgos: no evaluados en la model card; dependen del modelo objetivo Qwen4-35B-A3B, no del drafter.
- Cobertura de idiomas no declarada; los tests incluyen CJK pero no hay lista formal de idiomas soportados.
- Sin datos publicados de entrenamiento (tokens, composicion del dataset, alineamiento), lo que limita la trazabilidad mas alla de los pesos upstream de RadixArk.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo objetivo y del runtime Tessera por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de adopcion muy limitado, sin validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Qwen4-35B-A3B-DFlash2-exlr8-k4
- Drafter upstream (RadixArk, BF16): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete de comparacion (Kindling AI): https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4
- Organizacion Kindling AI: https://huggingface.co/kindlingai
- Paper, blog o repositorio de Tessera: no disponible en la informacion proporcionada.
