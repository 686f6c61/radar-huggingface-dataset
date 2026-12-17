# loom-draft/Nanbeige-Nanbeige4.3-3B-loom

## Resumen

Nanbeige-Nanbeige4.3-3B-loom es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) generado a partir del checkpoint GGUF sin modificar Nanbeige/Nanbeige4.3-3B-GGUF, en su variante Q4_K_M. Lo publica el usuario loom-draft y no es un modelo entrenado desde cero, sino una conversión de formato: los pesos originales del modelo Nanbeige4.3-3B (3.000 millones de parametros) se empaquetan como programas `.loom` y una tarjeta `model.json` para su ejecucion en GPUs AMD, concretamente en la APU Strix Halo (gfx1151).

El interes practico esta en que permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD mediante `loom-serve` o Lemonade, sin depender de llama.cpp. La generacion se realizo con la herramienta loom-port, sin intervencion de un LLM en el proceso.

Se trata de un paquete en estado de borrador (draft runtime): las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir para Strix Halo, y la version publicada de hrx-loom 0.3.0 no puede servirlo todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Nanbeige4.3-3B; arquitectura del checkpoint original no detallada en la informacion disponible) |
| Parametros totales | 3B (segun el nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Nanbeige4.3-3B en la documentacion proporcionada (no se detalla si es un transformer denso, MoE u otra variante, ni el numero de capas, dimensiones o atencion). Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si se documenta es el proceso de empaquetado: loom-port (commit `c78994a957`) genera los programas `.loom` a partir del GGUF `Nanbeige4.3-3B-Q4_K_M.gguf` (revision `fe50591` del repositorio Nanbeige/Nanbeige4.3-3B-GGUF), compilando contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime propios. El paquete incluye `model.json` con hashes sha256 verificados por `loom-fetch`, `tokenizer.json`, `llm_config.json` e `info.json` con las mediciones y evidencias de las puertas de correccion.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no aplica.
- Entrada o salida de audio: no aplica.
- Decodificacion especulativa: no aplica.
- Ajuste de esfuerzo de razonamiento: no aplica.
- Muestreo (temperatura, top_k, semilla): no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el modelo se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite integrarlo en clientes de chat existentes sin cambios de codigo.
- Prototipado de aplicaciones de chat con contexto largo: los 40.960 tokens de ventana permiten procesar documentos extensos o historiales multi-turno largos en una sola peticion, con un limite de 4.096 tokens de salida.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye puertas de correccion (kernel_tests, golden, compare, kl, sampling, logits) disenadas para comparar token a token contra la referencia de llama.cpp sobre el mismo GGUF, lo que lo hace util como banco de pruebas del runtime.
- Desarrollo de agentes y tool calling (pendiente de validacion): la tarjeta contempla una puerta `agent` para bucles multi-turno con llamadas a herramientas, aunque el soporte de tool calling figura como no determinado; conviene verificarlo antes de usarlo en produccion.
- Inferencia de bajo consumo en hardware de escritorio AMD: al ser un modelo de 3B en Q4_K_M, el peso en memoria es reducido y encaja en APUs con memoria unificada, adecuado para prototipos y demos locales.
- Integracion en pipelines de CI para pruebas de regresion de runtime: las puertas de correccion y las metricas de `info.json` permiten automatizar comparaciones de salida frente a una referencia fija.
- Despliegue experimental en Lemonade: el flujo `lemonade pull loom-draft/Nanbeige-Nanbeige4.3-3B-loom` facilita la instalacion en entornos de desarrollo, siempre que la version de hrx-loom incluya la revision necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo de 3B en cuantizacion Q4_K_M, el checkpoint ocupa del orden de 2 GB, aunque la tarjeta no publica la cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la documentacion.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA ni para otras GPU AMD distintas de gfx1151.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/Nanbeige-Nanbeige4.3-3B-loom`) y `loom-fetch` para descargar el paquete.
- Nota de compatibilidad: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles (sin mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| Nanbeige-Nanbeige4.3-3B-loom | 3B | 40.960 tokens | `.loom` (Loom / hrx-loom) | MIT | Borrador, sin mediciones en Strix Halo |
| Nanbeige/Nanbeige4.3-3B-GGUF | 3B | no disponible | GGUF (llama.cpp) | MIT (segun el paquete derivado) | Checkpoint de origen, revision `fe50591` |
| Alternativas de 3B en GGUF | no disponible | no disponible | GGUF | no disponible | No se aportan datos de otros modelos en la informacion disponible |

La unica comparacion documentada es contra el propio checkpoint GGUF servido con llama.cpp, que actua como referencia de correccion (puertas `golden` y `compare`), pero sin cifras de rendimiento publicadas para este paquete.

## Limitaciones y advertencias

- Estado de borrador: el runtime procede de loom-port `c78994a957` con backports; hrx-loom 0.3.0 y Lemonade no pueden servir el paquete sin compilar `loom-serve` desde ese commit.
- Sin mediciones: rendimiento y puertas de correccion en Strix Halo figuran como "not yet re-measured"; no hay evidencia registrada de que las puertas pasen.
- Tool calling, razonamiento/thinking y muestreo figuran como "not determined"; no deben asumirse en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe escenarios de servidor con carga.
- Salida maxima de 4.096 tokens, inferior a la ventana de contexto de 40.960 tokens.
- Plataforma unica documentada (AMD gfx1151); no hay soporte declarado para NVIDIA ni para otras GPU AMD.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al ser un modelo de 3B cabe esperar limitaciones propias de su escala, pero no hay datos que lo confirmen.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes del ecosistema Loom/hrx-loom cuyos terminos no se detallan en la informacion proporcionada.
- El repositorio figura con 0 descargas, 0 likes y tamano de 0.0 GB, lo que sugiere un paquete recien creado o incompleto en el momento de la consulta.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Nanbeige-Nanbeige4.3-3B-loom
- Modelo base GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
