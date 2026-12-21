# loom-draft/InternScience-Sage-A1.5-Q8_0-loom

## Resumen

InternScience-Sage-A1.5-Q8_0-loom es un paquete de despliegue para el runtime Loom de AMD, generado por la herramienta loom-port a partir del checkpoint GGUF cuantizado InternScience/Sage-A1.5-Q8_0-GGUF. No es un modelo nuevo: es una reempaquetadura del GGUF original (sin modificar) en programas `.loom` y una tarjeta `model.json`, pensada para ejecutarse en GPU AMD Strix Halo mediante el stack hrx-loom/ROCm. El autor del paquete es loom-draft y la licencia declarada es MIT.

Su relevancia es acotada pero concreta: permite servir el modelo Sage-A1.5 con el motor Loom y comparar su rendimiento frente a llama.cpp ROCm en el mismo hardware. Segun la model card, Loom alcanza 54,2 tok/s en decodificacion de prompt corto (+3 % frente al mejor backend de llama.cpp) y hasta 1521,1 tok/s en prefill de documentos de 8k (+12 %), con una ventana de contexto de 40.960 tokens por peticion y una concurrencia de 1 peticion.

El estado del proyecto es de borrador: los programas se generaron con un commit concreto de loom-port (85a695125d) y requieren compilar `loom-serve` desde ese mismo commit, ya que la version publicada hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos. El repositorio ocupa 0,0 GB y registra 48 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (GGUF de origen); el paquete Loom sirve el preset incluido |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (backend `amdgpu://`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo Sage-A1.5 ni sobre su proceso de entrenamiento: la model card del paquete Loom no describe capas, atencion, datos de preentrenamiento, tokens vistos ni tecnicas de alineamiento como RLHF o DPO. Todo lo relativo a la arquitectura del modelo subyacente queda fuera del alcance de esta ficha y deberia consultarse en la ficha del GGUF original (InternScience/Sage-A1.5-Q8_0-GGUF).

La innovacion tecnica documentada pertenece al runtime, no al modelo: loom-port genera kernels y programas `.loom` especificos para el GGUF, y `loom-serve` los ejecuta sobre ROCm con opciones de espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y de reserva fija de memoria (`--pool_backing=fixed`). La decodificacion especulativa no aplica: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset.
- Concurrencia de una sola peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado en la informacion disponible.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplica.
- Decodificacion especulativa: no aplica.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI, de modo que un cliente existente puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de codigo, aprovechando los 40.960 tokens de contexto.
- Procesamiento de documentos largos en local: el prefill medido de 1.104 a 1.521 tok/s en documentos de 8k a 32k permite resumir o extraer informacion de contratos, informes o expedientes sin salir del equipo.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia y resultados frente a llama.cpp ROCm b1412 en el mismo runner, por lo que sirve como banco de pruebas reproducible para decidir entre Loom y llama.cpp en Strix Halo.
- Prototipado de asistentes conversacionales de un solo usuario: con concurrencia de 1 peticion y 54,2 tok/s de decodificacion, es adecuado para uso personal o demos interactivas, no para atencion al cliente multiusuario.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/InternScience-Sage-A1.5-Q8_0-loom` permite incorporar el modelo a un entorno de servidor local gestionado, una vez que la version publicada de hrx-loom incluya el commit requerido.
- Analisis de codigo o texto tecnico en entornos con GPU AMD: al no requerir CUDA, encaja en estaciones de trabajo con Strix Halo donde no hay GPU NVIDIA disponible.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D08, limite de 85 W), Loom frente a llama.cpp ROCm b1412, mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 54,2 | +3 % |
| Decodificacion tok/s, contexto 2k | 52,9 | +2 % |
| Decodificacion tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1233,3 | -1 % |
| Prefill tok/s, documento 2k | 1499,1 | +16 % |
| Prefill tok/s, documento 8k | 1521,1 | +12 % |
| Prefill tok/s, documento 16k | 1339,9 | +8 % |
| Prefill tok/s, documento 32k | 1104,2 | +1 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo con ROCm; el paquete se sirve con `--device=amdgpu://`.
- VRAM estimada: no disponible en la informacion proporcionada; depende del tamano del GGUF Q8_0, que no se indica.
- GPU recomendadas: Strix Halo (APU con memoria unificada); no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos con Strix Halo; no hay datos para GPUs de consumo NVIDIA.
- Despliegue: `loom-serve` de hrx-loom 0.3.0 (o compilado desde el commit 85a695125d de loom-port) y Lemonade; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Rendimiento estimado: 54,2 tok/s de decodificacion en prompt corto y 1.104-1.521 tok/s de prefill segun longitud, a 85 W.
- Ajustes recomendados por el autor: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija de memoria).

## Comparativa con modelos similares

| Aspecto | Sage-A1.5-Q8_0-loom | Sage-A1.5-Q8_0-GGUF (original) | llama.cpp ROCm b1412 sirviendo el mismo GGUF |
|---|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF | GGUF |
| Motor | Loom (hrx-loom) | Cualquiera compatible con GGUF | llama.cpp |
| Contexto | 40.960 tokens | no disponible | 65.536 configurados (`-c 65536`) |
| Decodificacion (prompt corto) | 54,2 tok/s | no disponible | ~52,6 tok/s (inferido del margen +3 %) |
| Prefill 8k | 1521,1 tok/s | no disponible | ~1358 tok/s (inferido del margen +12 %) |
| Licencia | MIT | MIT | MIT (hereda del modelo) |
| Disponibilidad | Borrador, requiere build concreta | Publicado | Publicado |

No se dispone de datos de otros modelos de la misma categoria para comparar parametros o calidad.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen del commit 85a695125d de loom-port y no los sirven hrx-loom 0.3.0 ni Lemonade publicados; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", por lo que no hay garantia documentada de equivalencia numerica con llama.cpp.
- Concurrencia limitada a 1 peticion, lo que descarta cargas multiusuario.
- Sin tool calling ni modo thinking confirmados.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Sin decodificacion especulativa (no hay cabeza MTP ni drafter).
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU.
- Sesgos, riesgo de alucinacion y comportamiento multilingue: no disponibles en la informacion proporcionada.
- Licencia MIT en el paquete; conviene verificar la licencia del modelo base antes de uso comercial.
- El repositorio ocupa 0,0 GB segun Hugging Face, dato que puede reflejar un empaquetado incompleto o una medicion no actualizada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/InternScience-Sage-A1.5-Q8_0-loom
- Modelo base GGUF: https://huggingface.co/InternScience/Sage-A1.5-Q8_0-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sistema hrx (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark: https://github.com/loom-fun/loom-port/actions/runs/50569123529
