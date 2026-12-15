# loom-draft/ggml-org-gemma-4-31B-it-loom

## Resumen

`loom-draft/ggml-org-gemma-4-31B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/gemma-4-31B-it-GGUF`, en su cuantizacion Q8_0. No es un modelo entrenado ni afinado: es un artefacto de portabilidad que traduce el grafo de inferencia del GGUF a programas nativos ejecutables por el runtime Loom sobre GPUs AMD (en concreto, la APU Strix Halo, gfx1151).

Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `40c6eb6cf9`), compilada contra ROCm/hrx-system `4804a0259e`. Su relevancia es acotada pero tecnica: permite servir el modelo Gemma 4 de 31B en hardware AMD integrado mediante una pila alternativa a llama.cpp, con API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

El paquete es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion aparecen como no re-medidas. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada del GGUF base `gemma-4-31B-it`) |
| Parametros totales | 31B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como `weights.loom` y programas `.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

Este repositorio no contiene entrenamiento propio. El modelo subyacente es `gemma-4-31B-it`, la variante instruct de 31B de la familia Gemma 4 de Google, distribuida en GGUF por `ggml-org`. La model card no aporta detalles sobre arquitectura interna, numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la documentacion del modelo original, no a este paquete.

La innovacion tecnica del paquete es de compilacion e inferencia, no de modelado: `loom-port` genera kernels y programas Loom a partir del grafo del GGUF, y `loom-serve` los ejecuta sobre ROCm con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El paquete incluye `llm_config.json`, `tokenizer.json`, `info.json` y `REPORT.md` con la metodologia de medicion. No se aplica decodificacion especulativa (`speculative decoding`: no aplicable) ni ajuste de esfuerzo de razonamiento (`reasoning effort`: no aplicable).

## Capacidades

- Generacion de texto conversacional a traves de una API estilo OpenAI.
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos.
- Hasta 4.096 tokens de salida por respuesta.
- Tool calling / function calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; las etiquetas think no estan confirmadas.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Entrada de imagen: no soportada por Loom (el modelo original si la soporta).
- Entrada y salida de audio: no soportadas por Loom (el modelo original si las soporta).
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Sirve para evaluar la pila Loom en hardware AMD Strix Halo: es el caso principal del paquete, pensado para validar kernels y programas generados por `loom-port` frente a la referencia de llama.cpp.
- Prototipos de asistente conversacional local: la API compatible con OpenAI permite apuntar clientes existentes a `http://127.0.0.1:8080/v1/chat/completions` sin reescribir integraciones.
- Analisis de documentos largos en local: con 40.960 tokens de contexto se pueden procesar informes o contratos completos en una sola peticion sobre una APU con memoria unificada.
- Generacion de codigo asistida en estacion de trabajo: el modelo base es instruct y de 31B, adecuado para autocompletado y explicacion de codigo, aunque el tool calling no este confirmado.
- Resumen y extraccion de informacion en entornos sin GPU dedicada: al ejecutarse sobre Ryzen AI Max+ 395 no requiere tarjeta grafica discreta.
- Banco de pruebas de cuantizacion Q8_0: permite comparar la fidelidad de Loom frente a llama.cpp con el mismo GGUF y los mismos prompts.
- Investigacion sobre runtimes alternativos: util para medir divergencias token a token y distribuciones de log-probs entre implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran sin medicion registrada. Tampoco hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 31B en Q8_0 ronda los 32-33 GB de pesos, lo que exige memoria unificada o VRAM de ese orden.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090 en esta informacion.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB en Q8_0; no hay datos para cuantizaciones menores porque el paquete solo incluye Q8_0.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade mediante `lemonade pull loom-draft/ggml-org-gemma-4-31B-it-loom`; las versiones publicadas actualmente no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-gemma-4-31B-it-loom` | 31B | 40.960 | Loom (`.loom`, `weights.loom`) | MIT | Borrador de runtime para AMD Strix Halo; gates sin medir |
| `ggml-org/gemma-4-31B-it-GGUF` | 31B | no disponible | GGUF | MIT | Checkpoint de origen, ejecutable con llama.cpp |
| Gemma 4 31B-it (original) | 31B | no disponible | safetensors | MIT | Modelo base de Google; incluye vision y audio |

No se dispone de datos de rendimiento comparativos entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Es un borrador de runtime: `hrx-loom` 0.3.0 y Lemonade publicados no pueden servirlo; requiere compilar `loom-serve` desde el commit indicado.
- Ninguna puerta de correccion tiene medicion registrada, por lo que no hay evidencia publicada de fidelidad frente a llama.cpp.
- Sin datos de rendimiento en Strix Halo: no se conocen latencia ni throughput.
- Sin soporte de vision ni de audio en Loom, pese a que el modelo original si las ofrece.
- Tool calling, modo thinking y muestreo figuran como "no determinado": no apto para produccion con agentes o function calling sin validacion previa.
- Concurrencia limitada a una peticion simultanea.
- Salida maxima de 4.096 tokens, inferior al contexto total disponible.
- Riesgo de alucinacion y sesgos: no evaluados en este paquete; heredados del modelo base.
- Idiomas soportados no documentados.
- Licencia MIT en el paquete, pero conviene revisar los terminos del modelo base y del checkpoint GGUF antes de uso comercial.
- Repositorio sin descargas ni likes y con tamano reportado de 0,0 GB, lo que sugiere un artefacto incompleto o de publicacion reciente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-4-31B-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-4-31B-it-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
