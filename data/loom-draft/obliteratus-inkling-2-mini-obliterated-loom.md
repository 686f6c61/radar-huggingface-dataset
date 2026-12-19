# loom-draft/OBLITERATUS-Inkling-2-Mini-OBLITERATED-loom

## Resumen

OBLITERATUS-Inkling-2-Mini-OBLITERATED-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Inkling-2-Mini-OBLITERATED-v2e-IQ4_NL.gguf` del modelo base OBLITERATUS/Inkling-2-Mini-OBLITERATED. Lo publica el usuario loom-draft y su proposito no es entrenar un modelo nuevo, sino portar un GGUF ya existente al runtime Loom para ejecutarlo sobre GPUs AMD, en concreto la APU Strix Halo (gfx1151).

El paquete lo genera `loom-port` (commit `85a695125d`) sin bucle de LLM, compilado contra ROCm/hrx-system `cffb8e5e85` con backports del runtime. Es un artefacto de borrador: la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y hace falta compilar `loom-serve` desde el mismo commit de loom-port. El repo ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada pero clara: demuestra el flujo de portado de checkpoints GGUF a Loom para hardware AMD de consumo, con una API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion y un limite de 4.096 tokens de salida. La informacion disponible no incluye detalles del modelo base (tamano de parametros, arquitectura, datos de entrenamiento), por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un port a Loom de un GGUF; no se describe la arquitectura del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | IQ4_NL (checkpoint `Inkling-2-Mini-OBLITERATED-v2e-IQ4_NL.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como programas Loom (`.loom`, `weights.loom`, `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Version de runtime | hrx-loom 0.3.0 no sirve el paquete; requiere build desde loom-port `85a695125d` |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo base Inkling-2-Mini-OBLITERATED en los datos proporcionados: no se indica si es un transformer denso, MoE o hibrido, ni el numero de parametros, capas o cabezas de atencion. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento.

Lo que si se describe es la capa de portado. `loom-port` genera programas `.loom` y kernels especificos para el runtime Loom a partir del GGUF sin modificarlo y sin intervencion de un LLM en el bucle. El paquete se compila contra ROCm/hrx-system `cffb8e5e85` con backports del runtime. La tarjeta menciona una bateria de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan el comportamiento de Loom frente a llama.cpp sobre el mismo GGUF, pero para Strix Halo todas figuran como "not yet re-measured", es decir, sin evidencia registrada. El paquete tampoco soporta decodificacion especulativa (marcada como "not applicable").

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia de que funcione ni de que no.
- Razonamiento / modo thinking: estado "not determined"; la tarjeta no confirma soporte de etiquetas think ni de control de esfuerzo de razonamiento.
- Entrada de imagen: no soportada en Loom, aunque el modelo original si la tiene ("not supported by Loom (the upstream model has it)").
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Idiomas: no disponible.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta pensado para ejecutarse en Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve` o Lemonade, lo que permite servir un chatbot local sin GPU dedicada. Es adecuado porque los programas `.loom` estan generados especificamente para ese backend.
- Prototipado de integraciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (SDK de OpenAI, frameworks de agentes) a `http://127.0.0.1:8080` cambiando solo la URL base, lo que facilita probar flujos sin reescribir codigo.
- Procesamiento de documentos largos de hasta 40.960 tokens: resumenes, extraccion de entidades o preguntas y respuestas sobre contratos o informes que quepan en esa ventana, con la salvedad de que la calidad del modelo base no esta documentada aqui.
- Evaluacion comparativa de runtimes: las puertas de correccion (`golden`, `compare`, `kl`, `agent`) estan disenadas para medir la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas para validar kernels nuevos en gfx1151.
- Desarrollo de herramientas del ecosistema Loom: al ser un paquete de borrador generado con `loom-port`, es util para probar `loom-fetch`, `loom-serve` y el formato de tarjeta `loom-card/3` antes de que salga una release estable de hrx-loom.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete permite uso comercial y modificacion, siempre que se respeten las condiciones del modelo base (no detalladas en la informacion disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo "are not yet re-measured", y todas las puertas de correccion figuran sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es IQ4_NL, pero se desconoce el numero de parametros del modelo base, por lo que no se puede calcular el consumo de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: el paquete esta generado para el backend `amdgpu://` de Loom; no se documenta soporte para NVIDIA ni para otras GPU AMD.
- Opciones de despliegue: `loom-serve` compilado desde loom-port `85a695125d` (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull loom-draft/OBLITERATUS-Inkling-2-Mini-OBLITERATED-loom` (aunque la tarjeta advierte de que la version publicada de Lemonade todavia no puede servir estos programas).
- Parametros de ejecucion recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no hay mediciones registradas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (mismo tamano o misma tarea), y sin el numero de parametros ni benchmarks del modelo base no es posible construir una comparativa rigurosa.

## Limitaciones y advertencias

- Paquete en estado de borrador: la tarjeta advierte de que hrx-loom 0.3.0 y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo, por lo que no hay garantia registrada de que la salida coincida con llama.cpp.
- Tool calling, razonamiento y muestreo sin determinar: la tarjeta marca estos apartados como "not determined"; no se deben asumir en produccion.
- Sin soporte de imagen: aunque el modelo original tiene capacidad de vision, Loom no la soporta en este paquete.
- Concurrencia de 1 peticion: limita el uso en escenarios de servidor con multiples usuarios simultaneos.
- Limite de 4.096 tokens de salida por peticion, ademas del contexto de 40.960 tokens.
- Sin datos del modelo base: se desconocen parametros, arquitectura, idiomas, sesgos y riesgo de alucinacion del checkpoint OBLITERATUS/Inkling-2-Mini-OBLITERATED.
- Licencia MIT del paquete, pero las condiciones del modelo base no se detallan en la informacion disponible; conviene revisar la tarjeta del modelo original antes de uso comercial.
- Repo sin descargas ni likes y con tamano de 0.0 GB: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/OBLITERATUS-Inkling-2-Mini-OBLITERATED-loom
- Modelo base: https://huggingface.co/OBLITERATUS/Inkling-2-Mini-OBLITERATED
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
