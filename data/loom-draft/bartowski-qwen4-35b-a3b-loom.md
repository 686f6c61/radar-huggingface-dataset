# loom-draft/bartowski-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/bartowski-Qwen4-35B-A3B-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene programas `.loom` generados automaticamente por `loom-port` (sin intervencion de un LLM en el bucle) a partir del checkpoint GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` de bartowski, junto con un `model.json` que describe el paquete. El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador.

Su relevancia es operativa: permite ejecutar el checkpoint GGUF sin modificar sobre hardware AMD (en concreto el Ryzen AI Max+ 395 "Strix Halo", gfx1151) mediante el stack `hrx-loom`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Es un paquete en estado de borrador: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo y que hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (segun nomenclatura del modelo base; detalles internos no disponibles) |
| Parametros totales | 35.000 millones (35B, segun identificador) |
| Parametros activos | 3.000 millones (3B, segun identificador) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa `weights.loom` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) convertido a `weights.loom` + `program/*.loom`; tokenizer en `tokenizer.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI: `/v1/chat/completions` |
| Backend | AMD Loom (`hrx-loom` 0.3.0 o superior compilado desde `loom-port` `c78994a957`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: es una compilacion de programas Loom generados por `loom-port` a partir del GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` de bartowski (commit `beca70c`). El modelo subyacente, Qwen4-35B-A3B, emplea una arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica del paquete es el propio runtime: los programas `.loom` se generan de forma automatica y se ejecutan sobre GPU AMD via ROCm/hrx-system, con opciones de configuracion como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, usada en las mediciones de rendimiento) y `--pool_backing=fixed` (reserva fija del pool de memoria). La decodificacion especulativa no aplica en este paquete.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo thinking: estado no determinado.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada y salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD Strix Halo: ejecutar un MoE de 35B en cuantizacion Q4_K_M sobre un Ryzen AI Max+ 395 sin GPU dedicada, usando `loom-serve` con el backend ROCm. Es el escenario principal para el que se publica el paquete.
- Evaluacion de rendimiento de runtimes alternativos: comparar Loom frente a llama.cpp sobre el mismo GGUF (gates `golden`, `compare`, `kl`) para medir fidelidad numerica y velocidad.
- Prototipado de asistentes conversacionales con contexto largo: la ventana de 40.960 tokens permite procesar documentos extensos en una sola peticion, con salida de hasta 4.096 tokens.
- Integracion con clientes compatibles con OpenAI: al exponer `/v1/chat/completions`, herramientas existentes (SDKs, frameworks de agentes) pueden apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Despliegue con Lemonade: `lemonade pull loom-draft/bartowski-Qwen4-35B-A3B-loom` como via de instalacion cuando el runtime sea compatible.
- Investigacion sobre generacion automatica de kernels: el paquete sirve como caso de estudio de `loom-port` (compilacion de GGUF a programas Loom sin intervencion de un LLM).
- Validacion de correctitud de kernels: los gates `kernel_tests`, `consistency` y `sampling` permiten verificar la implementacion frente a implementaciones de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguno de los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada. Un gate sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 35B parametros en Q4_K_M (aproximadamente 4,5 bits por peso), el peso del modelo ronda los 19-20 GB, mas overhead de contexto y pool de memoria; el paquete usa `--pool_backing=fixed`, que reserva el pool por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un APU con memoria unificada. No se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el paquete esta generado especificamente para AMD Loom/ROCm.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`) y `loom-fetch` para descargar el paquete. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (sin mediciones registradas).
- Concurrencia: 1 peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| `loom-draft/bartowski-Qwen4-35B-A3B-loom` | 35B totales / 3B activos (MoE) | 40.960 tokens | MIT | `.loom` sobre AMD Loom |
| `bartowski/Qwen4-35B-A3B-GGUF` (modelo base del paquete) | 35B totales / 3B activos (MoE) | no disponible | MIT (heredada) | GGUF, ejecutable con llama.cpp |
| Qwen4-35B-A3B (modelo upstream) | 35B totales / 3B activos (MoE) | no disponible | MIT (heredada) | safetensors / GGUF |

La diferencia clave frente al GGUF de bartowski y al modelo upstream no esta en los pesos (son los mismos, sin modificar), sino en el runtime: Loom esta orientado a GPU AMD via ROCm, mientras que el GGUF de bartowski se ejecuta con llama.cpp en multiples plataformas. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- Estado de borrador: la model card advierte explicitamente de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correctitud: ninguno de los gates de correctitud tiene ejecucion registrada; no hay garantia documentada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: los resultados en Strix Halo no se han vuelto a medir.
- Capacidades no determinadas: tool calling, razonamiento/thinking, reasoning effort y muestreo figuran como "not determined".
- Sin soporte de imagen: Loom no soporta entrada de imagen, aunque el modelo upstream si la tiene.
- Concurrencia limitada a 1 peticion simultanea.
- Contexto limitado a 40.960 tokens por peticion y salida a 4.096 tokens (preset).
- Hardware restringido: orientado a AMD Strix Halo (gfx1151); no hay informacion sobre otros aceleradores.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada (no hay evaluaciones del modelo subyacente en esta ficha).
- Licencia MIT: permisiva para uso comercial, pero el modelo base y el paquete deben cumplirla conjuntamente.
- Idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
