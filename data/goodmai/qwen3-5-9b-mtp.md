# goodmai/Qwen3.5-9B-MTP

## Resumen

Qwen3.5-9B-MTP es un repositorio auxiliar que contiene exclusivamente la cabeza de prediccion multi-token (MTP, multi-token prediction) extraida del checkpoint oficial Qwen/Qwen3.5-9B. No es un modelo completo, sino un conjunto de 15 tensores en BF16 empaquetados en un unico fichero safetensors de aproximadamente 464 MiB. Lo publica el usuario goodmai a partir del trabajo original de guru87, y su proposito es habilitar la decodificacion especulativa real en despliegues del modelo base.

El problema que resuelve es concreto: la variante cuantizada z-lab/Qwen3.5-9B-PARO declara en su config.json la existencia de una capa MTP (mtp_num_hidden_layers: 1) pero no incluye ningun tensor mtp.* en sus safetensors. Como consecuencia, vLLM instancia el modulo draft con pesos aleatorios cuando se activa la configuracion de decodificacion especulativa con method mtp, lo que provoca un 0% de aceptacion de tokens y convierte la decodificacion especulativa en pura sobrecarga. Este repositorio aporta los pesos que faltan, extraidos sin modificacion del modelo base publico.

La relevancia es practica para quien quiera acelerar la inferencia del modelo Qwen3.5-9B en GPU de consumo: con estos pesos y la herramienta paroquant-inject-mtp, se puede montar un directorio de modelo que combine los pesos cuantizados INT4 con la cabeza MTP correcta y obtener ganancias de throughput en vLLM. El modelo base subyacente es un transformer de 9.000 millones de parametros de la familia Qwen3.5, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) asociada a un transformer Qwen3.5; 15 tensores BF16 |
| Parametros totales | No disponible (el repo solo contiene la cabeza MTP, ~464 MiB en BF16; el modelo base Qwen3.5-9B tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen/Qwen3.5-9B) |
| Tipos de cuantizacion | Pesos MTP en BF16; el modelo base se usa con la cuantizacion paroquant INT4 en el flujo documentado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-9B) |
| Formato de pesos | safetensors (mtp.safetensors) + SHA256SUMS |

## Arquitectura y entrenamiento

El repositorio no entrena nada: redistribuye un subconjunto de pesos del checkpoint oficial Qwen/Qwen3.5-9B. Concretamente, lee los dos shards de safetensors que contienen las claves mtp.* segun model.safetensors.index.json y los empaqueta en un unico fichero mtp.safetensors con 15 tensores en BF16. Los pesos no han sido modificados; se incluye un fichero SHA256SUMS con el hash por tensor para auditoria, de modo que cualquiera puede verificar que coinciden con los del modelo base.

La cabeza MTP es el componente que predice varios tokens futuros a la vez y que actua como modulo draft en la decodificacion especulativa de vLLM. En el flujo documentado, la herramienta paroquant-inject-mtp enlaza simbolicamente los safetensors del LM cuantizado (unos 14 GB) y escribe unicamente el shard MTP en el directorio de salida, evitando duplicar pesos. La cabeza fue entrenada (por el equipo de Qwen, no por el autor de este repo) contra los estados ocultos en BF16 del modelo base, detalle relevante para entender la tasa de aceptacion cuando se combina con pesos cuantizados a INT4.

## Capacidades

- No aporta capacidades generativas por si misma: es un modulo auxiliar de aceleracion, no un modelo invocable de forma autonoma.
- Habilita la decodificacion especulativa con method mtp en vLLM cuando se combina con el modelo base o con la variante PARO.
- Prediccion multi-token: genera borradores de varios tokens que el modelo verificador acepta o rechaza.
- Compatible con el encoder de vision multimodal del modelo base: la model card indica que el encoder de vision multimodal funciona correctamente en la configuracion medida.
- Tool calling, agentes, razonamiento, codigo y capacidades multilingues: dependen integramente del modelo base Qwen3.5-9B, no de este repositorio.
- Verificabilidad: hashes SHA256 por tensor para auditar la procedencia de los pesos.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: servir Qwen3.5-9B-PARO-MTP con --speculative-config '{"method": "mtp", "num_speculative_tokens": 2}' para reducir la latencia por token en cargas de un solo stream, donde se midieron unos 120 tok/s en una GPU de 24 GB.
- Despliegue en GPU de consumo: al combinar pesos INT4 (~14 GB) con la cabeza MTP, el conjunto cabe en tarjetas de 24 GB y permite servir el modelo de 9B con decodificacion especulativa en hardware no empresarial.
- Reparacion de pipelines existentes: si ya se usa z-lab/Qwen3.5-9B-PARO con decodificacion especulativa y se observa 0% de aceptacion, inyectar esta cabeza corrige el problema sin reentrenar ni re-cuantizar.
- Servicio de chat interactivo de baja latencia: la decodificacion especulativa reduce el tiempo hasta el primer token completado en respuestas largas, adecuado para asistentes conversacionales.
- Auditoria y reproducibilidad de pesos: el fichero SHA256SUMS permite verificar en CI que los tensores MTP desplegados son identicos a los del modelo base oficial, util en entornos regulados.
- Investigacion sobre decodificacion especulativa: sirve como caso controlado para medir tasas de aceptacion con distintas cuantizaciones (BF16 frente a INT4) sobre un mismo modelo.
- Despliegue en Apple Silicon: la model card ofrece integracion con Basalt v0.11.0 (macOS, Swift, sin Python) mediante basalt serve --model goodmai/Qwen3.5-9B-MTP --mtp --rest.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las mediciones del autor para la combinacion paroquant + esta cabeza MTP con num_spec=2 en una unica GPU de 24 GB:

| Metrica | Valor medido |
|---|---|
| Throughput de salida (single-stream greedy) | ~120 tok/s |
| Aceptacion del draft (media por posiciones) | ~72% |
| Encoder de vision multimodal | Verificado funcionando |
| Aceptacion en el hermano de 27B (referencia) | ~92% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el repositorio no contiene el modelo completo.

## Requisitos de hardware

- VRAM estimada: la cabeza MTP ocupa ~464 MiB en BF16; el modelo base PARO INT4 ocupa unos 14 GB, por lo que el conjunto requiere aproximadamente 15-16 GB de VRAM para inferencia.
- GPU recomendadas: el autor midio en una unica GPU de 24 GB (clase RTX 4090 o A10/L4 de 24 GB); cabe tambien en A100 y H100 con margen amplio.
- GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) segun la medicion del autor.
- Opciones de despliegue: vLLM con --speculative-config method mtp; Basalt v0.11.0 en macOS Apple Silicon; la herramienta paroquant-inject-mtp para montar el directorio de modelo.
- Latencia y throughput: ~120 tok/s de salida en single-stream greedy con num_spec=2 en GPU de 24 GB. El autor advierte que la ganancia neta de la decodificacion especulativa puede ser marginal en el tamano de 9B y recomienda medir la carga de trabajo concreta antes de depender de ella.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.5-9B-MTP | Solo cabeza MTP (~464 MiB BF16) | Depende del base | ~72% aceptacion draft, ~120 tok/s | Apache 2.0 | Hugging Face, 0 descargas |
| z-lab/Qwen3.5-9B-PARO | 9B (INT4) | No disponible | Sin cabeza MTP funcional (0% aceptacion) | Apache 2.0 | Hugging Face |
| guru87/Qwen3.5-9B-MTP | Solo cabeza MTP | Depende del base | Upstream del presente repo | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B (BF16) | No disponible | Modelo base completo, multimodal | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto por si mismo; requiere el modelo base o la variante PARO para funcionar.
- Tasa de aceptacion inferior a la de hermanos mayores: ~72% frente al ~92% del 27B, atribuido a que la cabeza se entreno contra estados ocultos BF16 y el ruido de la cuantizacion INT4 afecta proporcionalmente mas a modelos pequenos.
- Ganancia neta incierta en 9B: el propio autor advierte que la mejora de throughput puede ser marginal en el tamano mas pequeno y recomienda hacer benchmarks de la carga real.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria independiente en el momento de la consulta.
- Idiomas y contexto no documentados en este repositorio: dependen del modelo base y no se detallan aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen3.5-9B y conviene revisar la licencia upstream para obligaciones adicionales.
- Riesgo de alucinacion y sesgos: no evaluables en este repositorio; son los del modelo base.
- Procedencia: los pesos se extraen de un checkpoint publico; el SHA256SUMS permite verificacion, pero la confianza depende de auditar contra la descarga oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Qwen3.5-9B-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repositorio upstream de la cabeza MTP: https://huggingface.co/guru87/Qwen3.5-9B-MTP
- Variante cuantizada PARO: https://huggingface.co/z-lab/Qwen3.5-9B-PARO
- Herramienta paroquant-inject-mtp: https://github.com/guru1987/paroquant
- Basalt (releases v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Demo de ejecucion Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.5-9B-MTP&role=mtp
