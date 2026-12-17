# jashepp/Qwen3.8-27B-super-adapter-Quants-LoRA-GGUF

## Resumen

`jashepp/Qwen3.8-27B-super-adapter-Quants-LoRA-GGUF` es un repositorio de adaptadores LoRA cuantizados en formato GGUF para el adaptador `harness-hub/Qwen3.8-27B-super-adapter`, pensado para usarse sobre modelos derivados de `Qwen/Qwen3.8-27B` (fine-tunes y merges de la familia). Lo publica el usuario jashepp con licencia Apache-2.0 y lo distribuye como ficheros GGUF independientes, sin fusionar con el modelo base.

El adaptador anade sintaxis alternativa de tool calling para clientes y harnesses de agentes como Pi, OpenCode y Hermes, de modo que no sea necesario depender de modelos especificos ya soportados por esos clientes. La aportacion practica del repositorio es la cuantizacion del propio adaptador (BF16, F16, Q8_0, Q5_1 y Q4_1) para reducir el consumo de VRAM frente a cargar las capas en precision completa, con el objetivo declarado de poder combinarlo con modelos base ya cuantizados a Q8 o inferior.

El autor indica que las cuantizaciones Q5_1 y Q4_1 se generaron con una modificacion propia de llama.cpp, y que no incluye cuantizaciones por debajo de Q4_1 porque, segun su experiencia, alucinan con demasiada frecuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/adaptador PEFT sobre modelos derivados de Qwen3.8-27B (arquitectura del modelo base no disponible) |
| Parametros totales | No disponible (recuento sin verificar; no se infiere tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q5_1, Q4_1 (solo del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA independiente, no fusionado); el adaptador original se distribuye en safetensors |

Tamano de los ficheros del adaptador:

| Fichero | Tamano | Cuantizacion |
|---|---|---|
| Qwen3.8-27B-super-adapter-LoRA-BF16.gguf | 656 MB | BF16 (origen) |
| Qwen3.8-27B-super-adapter-LoRA-F16.gguf | 656 MB | F16 |
| Qwen3.8-27B-super-adapter-LoRA-Q8_0.gguf | 508 MB | Q8_0 |
| Qwen3.8-27B-super-adapter-LoRA-Q5_1.gguf | 359 MB | Q5_1 |
| Qwen3.8-27B-super-adapter-LoRA-Q4_1.gguf | 299 MB | Q4_1 |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (libreria `peft`) que se aplica en tiempo de inferencia sobre el modelo base, sin fusion. El adaptador original `harness-hub/Qwen3.8-27B-super-adapter` fue entrenado con TRL y GRPO/async-GRPO segun las etiquetas del repositorio, sobre los datasets `harness-hub/scale800-harbor`, `harness-hub/harness-adapters`, `harness-hub/termgrade-train-harbor` y `ai-and/termgrade-environments`. No se detalla el numero de tokens, la composicion exacta del dataset ni si hubo fases adicionales de DPO o RLHF.

La innovacion tecnica del repositorio es la cuantizacion del propio adaptador. El autor modifico llama.cpp para aceptar los tipos de cuantizacion Q5_1 y Q4_1, y afirma que funcionan correctamente en llama.cpp sin cambios adicionales. El adaptador puede cargarse con escala mediante la opcion `lora-scaled`, y es posible cargar varios adaptadores simultaneamente con escalas distintas.

## Capacidades

- Generacion de texto sobre el modelo base Qwen3.8-27B (capacidades del base no detalladas en la informacion disponible).
- Tool calling con sintaxis alternativa compatible con clientes de agentes: Pi, OpenCode y Hermes.
- Uso en flujos de agentes y harnesses que requieren formatos de llamada a herramientas especificos.
- Composicion con otros adaptadores LoRA mediante escalas independientes en llama.cpp.
- Capacidades multilingues: no disponible.
- Vision, audio, modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Integracion en clientes de agentes tipo OpenCode o Hermes: el adaptador anade la sintaxis de tool calling que estos clientes esperan, permitiendo usar fine-tunes y merges de Qwen3.8-27B que no la incorporan de serie.
- Despliegue local con VRAM limitada: al cargar el adaptador cuantizado a Q4_1 (299 MB) o Q5_1 (359 MB) sobre un modelo base ya cuantizado a Q8 o inferior, se evita cargar las capas del adaptador en F32 y se reduce el consumo de memoria.
- Pipelines de agentes con multiples adaptadores: la opcion `lora-scaled` permite combinar este adaptador con otros (por ejemplo, uno de dominio) asignando escalas distintas, util en entornos donde un mismo modelo base sirve varias tareas.
- Evaluacion de harnesses de agentes: los datasets de entrenamiento (harbor, termgrade) apuntan a entornos de evaluacion de agentes; el adaptador sirve para reproducir ese comportamiento en modelos derivados.
- Prototipado en equipos con GPU de consumo: los ficheros Q4_1 y Q5_1 permiten probar el adaptador en llama.cpp en equipos donde no cabria la version BF16 del adaptador junto al modelo base.
- Personalizacion de fine-tunes existentes: el autor indica que el adaptador es usable sobre merges y fine-tunes derivados de Qwen3.8-27B, de modo que se puede anadir soporte de tool calling a un modelo ya especializado sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una observacion cualitativa: las cuantizaciones por debajo de Q4_1 (por ejemplo, MXFP4) alucinan con demasiada frecuencia y por eso no se incluyen.

## Requisitos de hardware

- VRAM del adaptador: entre 299 MB (Q4_1) y 656 MB (BF16/F16) de tamano de fichero; el autor senala que el adaptador consume menos VRAM que su tamano en disco.
- VRAM total: depende del modelo base Qwen3.8-27B y de su cuantizacion, dato no disponible en la informacion proporcionada.
- Si la VRAM esta al limite, el autor recomienda reducir la ventana de contexto entre 5k y 10k tokens para que quepa el adaptador.
- GPU recomendadas: no disponible.
- Despliegue: llama.cpp, con carga del adaptador mediante `lora-scaled` en `config.ini` o en linea de comandos. Otras opciones (vLLM, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|
| jashepp/Qwen3.8-27B-super-adapter-Quants-LoRA-GGUF | Adaptador LoRA GGUF | BF16, F16, Q8_0, Q5_1, Q4_1 | Apache-2.0 | No fusionado; requiere llama.cpp con soporte de Q5_1/Q4_1 para esas variantes |
| harness-hub/Qwen3.8-27B-super-adapter | Adaptador LoRA original | safetensors (sin cuantizar) | Apache-2.0 (segun el repositorio derivado) | Version de referencia; mayor consumo de VRAM |
| harness-hub/Qwen3.8-27B-super-adapter-GGUF | Adaptador GGUF | F16 | No disponible | Version F16 en GGUF del adaptador original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q4_1 no se incluyen porque, segun el autor, alucinan con demasiada frecuencia.
- Las variantes Q5_1 y Q4_1 requieren una version de llama.cpp que acepte esos tipos de cuantizacion; el soporte procede de un commit propio del autor, no necesariamente presente en versiones oficiales.
- El adaptador no es autonomo: necesita un modelo base derivado de Qwen3.8-27B compatible.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se detallan sesgos, idiomas soportados ni limitaciones de contexto del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y de los datasets de entrenamiento.
- El autor no publica evaluaciones cuantitativas del efecto de la cuantizacion del adaptador sobre la calidad del tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jashepp/Qwen3.8-27B-super-adapter-Quants-LoRA-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Adaptador original en GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter-GGUF
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Articulo sobre harness adapters: https://huggingface.co/blog/harness-adapters-at-scale
- Commit de llama.cpp con soporte Q5_1/Q4_1: https://github.com/Jashepp/llama-cpp-misc/commit/0eebbc984a3919d7eae412646481606e03a7503f
- Perfil del autor en Hugging Face: https://huggingface.co/jashepp
- Perfil del autor en GitHub: https://github.com/Jashepp
- Ejemplo de merge de Qwen3.8-27B: https://huggingface.co/jashepp/Qwen3.8-27B-5x-ties-merge-brilliance-omnisre-coder390-cybersecurity-veriloop-GGUF
- Ejemplo de fine-tune de Qwen3.8-27B: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored
