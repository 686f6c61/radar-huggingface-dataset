# loom-draft/bartowski-Mistral-7B-Instruct-v0.3-loom

## Resumen

`loom-draft/bartowski-Mistral-7B-Instruct-v0.3-loom` es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente a partir del checkpoint GGUF cuantizado `Mistral-7B-Instruct-v0.3-Q4_K_M.gguf` de bartowski, que a su vez deriva de Mistral-7B-Instruct-v0.3. No es un modelo nuevo ni un fine-tuning: los pesos son los del GGUF original sin modificar; lo que aporta el repositorio es una compilación de kernels y un runtime específico para GPUs AMD (gfx1151, "Strix Halo", Ryzen AI Max+ 395).

El propósito es servir el modelo con el stack Loom de ROCm (`hrx-loom` / `loom-serve`), exponiendo una API compatible con OpenAI (`/v1/chat/completions`). El paquete se generó con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system `cffb8e5e85`, sin intervención de un LLM en el bucle de generación.

Su relevancia es acotada y experimental: la propia tarjeta lo marca como "draft runtime", indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y que las mediciones de rendimiento y las puertas de corrección en Strix Halo aún no se han vuelto a medir. Es, por tanto, un artefacto de borrador para probar el ecosistema Loom sobre Mistral 7B Instruct v0.3 en hardware AMD, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-Instruct-v0.3; no se detalla en la información disponible) |
| Parametros totales | 7B (según el nombre del modelo base; no se detalla en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete distribuye `weights.loom` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `.loom` (programas y pesos generados para Loom) |

Otros datos del paquete: tamaño del repositorio 0,0 GB; salida máxima 4.096 tokens (preset `max_tokens`); concurrencia de 1 petición simultánea; esquema de tarjeta `loom-card/3`; generador de tarjeta `7742274`.

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer decoder-only de 7.000 millones de parámetros afinado para instrucciones. La información proporcionada no incluye detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO; esos datos corresponden a la model card original de Mistral, no a este repositorio.

La innovación de este paquete no está en el modelo sino en el runtime: `loom-port` genera programas `.loom` y kernels a partir del GGUF y de `llm_config.json`, con backports del runtime de ROCm/hrx-system. El paquete incluye `model.json` y `model.json.lock` con ficheros fuente fijados por sha256, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El servidor se lanza con `loom-serve --device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`, donde `completion_spin_ns` activa espera activa de las finalizaciones de GPU y `pool_backing=fixed` reserva por adelantado el pool de memoria del preset. No hay decodificación especulativa ni modo de razonamiento: la tabla de características los marca como "not applicable".

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`), con 32.768 tokens de contexto por petición y hasta 4.096 tokens de salida.
- Tool calling / function calling: no aplicable según la tabla de características del paquete.
- Modo de razonamiento o etiquetas think: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no determinada.
- Entrada o salida de audio: no determinada.
- Muestreo (temperatura, top_k, semilla): no determinado.
- Capacidades multilingües: no disponible (los idiomas del modelo no se listan en la información proporcionada).
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Pruebas de integración del stack Loom en GPUs AMD: usar el paquete para validar `loom-fetch` y `loom-serve` sobre Strix Halo (gfx1151) con un modelo conocido y comparar después las puertas de corrección (`golden`, `compare`, `kl`) frente a llama.cpp.
- Desarrollo de clientes compatibles con OpenAI: el endpoint `/v1/chat/completions` permite apuntar SDKs de OpenAI existentes a `http://127.0.0.1:8080` y validar formatos de petición y respuesta sin cambiar el código cliente.
- Prototipado local de asistentes conversacionales: con 32.768 tokens de contexto por petición y 4.096 de salida, el modelo puede mantener conversaciones multi-turno de documentación o soporte técnico en un equipo con GPU AMD integrada.
- Evaluación de cuantización Q4_K_M en la práctica: comparar la calidad de salida del GGUF Q4_K_M servido por Loom frente a la referencia de llama.cpp sobre el mismo fichero, usando las puertas `compare` y `kl` del repositorio.
- Generación de resúmenes y extracción de información sobre documentos de hasta 32k tokens en flujos internos de desarrollo, sin depender de servicios en la nube.
- Benchmarking de kernels generados: emplear `kernel_tests` y `logits` (lectura de logits en host con `llm.logits on`) para verificar que los kernels generados coinciden con las implementaciones de referencia.
- Entorno de pruebas para Lemonade: aunque la tarjeta indica que Lemonade aún no puede servir estos programas, el paquete sirve como caso de prueba para la futura integración de hrx-loom con Lemonade.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La sección "Performance vs llama.cpp" indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395. No se documentan requisitos para otras GPU.
- VRAM estimada: no disponible. El peso es un GGUF Q4_K_M de un modelo de 7B, pero la tarjeta no publica cifras de memoria; además, el arranque usa `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/bartowski-Mistral-7B-Instruct-v0.3-loom`), aunque la tarjeta avisa de que ni hrx-loom 0.3.0 ni Lemonade pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles (mediciones pendientes de repetir en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-Mistral-7B-Instruct-v0.3-loom | 7B (Q4_K_M) | 32.768 tokens | Sin mediciones publicadas (puertas pendientes) | MIT | Paquete Loom en HF; runtime en borrador |
| bartowski/Mistral-7B-Instruct-v0.3-GGUF | 7B (varias cuantizaciones GGUF) | 32.768 tokens (según el modelo base) | No disponible en la información proporcionada | MIT | GGUF en HF, ejecutable con llama.cpp, Ollama, etc. |
| Mistral-7B-Instruct-v0.3 (original) | 7B | 32.768 tokens (según el modelo base) | No disponible en la información proporcionada | Apache 2.0 (según el modelo original; no verificado en la información proporcionada) | Pesos safetensors en HF |

La comparación se limita a variantes del mismo modelo: este repositorio no cambia pesos ni arquitectura respecto al GGUF de bartowski, solo el formato de ejecución. No se han proporcionado datos de rendimiento que permitan comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de corrección: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `agent`, etc.) tiene ejecución registrada en Strix Halo; la tarjeta indica que "a gate without a recorded run shows no evidence".
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp en el hardware objetivo.
- Concurrencia limitada a 1 petición simultánea, lo que impide su uso como servidor multiusuario.
- Tool calling, modo de razonamiento y decodificación especulativa no aplicables; entrada de imagen, audio y muestreo sin determinar.
- Idiomas soportados no disponibles en la información proporcionada.
- Licencia MIT declarada en el paquete, pero conviene verificar la licencia del modelo base Mistral-7B-Instruct-v0.3 antes de uso comercial.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; son los propios de Mistral-7B-Instruct-v0.3, no evaluados aquí.
- Repositorio con 26 descargas y 0 likes; sin pipeline declarado. Es un artefacto de bajo uso y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Mistral-7B-Instruct-v0.3-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/Mistral-7B-Instruct-v0.3-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
