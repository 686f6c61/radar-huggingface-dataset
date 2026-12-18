# loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom

## Resumen

`loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `cyjin-yl/Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-GGUF`, en su variante cuantizada IQ4_XS con imatrix. El autor del paquete es `loom-draft`, y el modelo subyacente deriva de la familia Qwen3.8 en su variante de 27.000 millones de parametros, ajustada ("Uncensored") y orientada a tareas de ciberseguridad y uso agéntico.

El paquete no modifica los pesos: empaqueta el GGUF original para que pueda servirse con el runtime Loom sobre GPU AMD (en concreto, la APU Strix Halo) a traves de `loom-serve` o de Lemonade. Su relevancia es fundamentalmente de infraestructura: ofrece mediciones comparativas frente a llama.cpp ROCm en el mismo hardware, con decodificacion entre 11,5 y 14,2 tok/s y prefill entre 314,9 y 416,6 tok/s segun la longitud del contexto.

La ficha describe tanto el paquete Loom como las caracteristicas conocidas del modelo base. Conviene advertir que el paquete se publica como runtime en borrador y que la propia model card declara que no hay evidencia de las pruebas de correccion (`kernel_tests`, `golden`, `compare`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8); detalles completos no disponibles |
| Parametros totales | 27B (segun nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); `-c 65536` en la referencia llama.cpp |
| Tipos de cuantizacion | IQ4_XS con imatrix (unica variante en este paquete) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Modelo base | `cyjin-yl/Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-GGUF` |
| Runtime | Loom (`loom-serve` / Lemonade) sobre ROCm, GPU AMD |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Por el nombre del checkpoint se deduce que parte de la familia Qwen3.8 de 27.000 millones de parametros y que ha recibido un ajuste fino orientado a eliminar restricciones de contenido ("Uncensored") y a reforzar el comportamiento agéntico y de ciberseguridad. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni de innovaciones tecnicas como decodificacion especulativa (la model card indica explicitamente que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

El trabajo tecnico del paquete consiste en la generacion de kernels y programas `.loom` mediante `loom-port` (commit `c78994a957`), compilado contra `ROCm/hrx-system` (`4804a0259e`) con backports del runtime. La cuantizacion IQ4_XS con imatrix es la del checkpoint original, sin retejar.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modelo ajustado para respuesta sin filtros de contenido ("Uncensored"), orientado a ciberseguridad y flujos agénticos.
- Soporte de tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplica.
- Muestreo (sampling): no determinado.
- Decodificacion especulativa: no aplica (sin drafter ni cabeza MTP).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente local de ciberseguridad en estacion de trabajo AMD: el modelo puede servir como copiloto para analisis de vulnerabilidades, redaccion de informes tecnicos y explicacion de trazas, ejecutandose integramente en una APU Strix Halo sin depender de la nube.
- Automatizacion agéntica de tareas de reconocimiento: con 40.960 tokens de contexto por peticion, permite encadenar pasos de razonamiento sobre salidas de herramientas y mantener el estado de una tarea larga, siempre que se verifique el soporte real de tool calling antes de produccion.
- Analisis de documentos extensos de seguridad: el prefill de 314,9 tok/s a 32k tokens permite procesar informes largos (por ejemplo, auditorias o logs) en un tiempo razonable para uso interactivo.
- Generacion de codigo y scripts de automatizacion: el ajuste orientado a ciberseguridad y agentes lo hace adecuado para producir scripts de pentesting o utilidades de administracion, con revision humana obligatoria por el riesgo de alucinacion.
- Chat de soporte tecnico especializado sin censura de contenido: util en dominios donde los filtros estandar bloquean terminologia legitima (explotacion, malware, forense), con politicas de uso interno claras.
- Evaluacion comparativa de runtimes en AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para decidir el motor de inferencia en hardware Strix Halo.
- Prototipado de agentes con contexto largo: los 40.960 tokens por peticion y una concurrencia de 1 permiten validar disenos de agentes de un solo hilo antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S02-D03, limite de 85 W, Linux, 2026-12-17), comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1410` sobre el mismo GGUF:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 14,2 | +1 % |
| Decode, contexto 2k | 13,9 | +0 % |
| Decode, contexto 32k | 11,5 | -6 % |
| Prefill, documento 1k | 397,2 | +11 % |
| Prefill, documento 2k | 416,6 | +13 % |
| Prefill, documento 8k | 397,7 | +7 % |
| Prefill, documento 16k | 361,8 | +2 % |
| Prefill, documento 32k | 314,9 | -4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; margenes dentro de +-3 % se consideran empate. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 27B parametros en IQ4_XS (aproximadamente 4,25 bits por peso mas metadatos de imatrix), el peso del modelo ronda los 14-15 GB, a lo que hay que sumar la cache KV para 40.960 tokens de contexto; el conjunto encaja en el espacio de memoria unificada de una APU Strix Halo.
- GPU recomendadas: el paquete esta generado y medido para AMD Strix Halo (APU con memoria unificada). No hay datos para otras GPU.
- GPU de consumo: no hay informacion sobre compatibilidad con RTX 4090 u otras GPU NVIDIA; el runtime Loom es especifico de ROCm/AMD.
- Opciones de despliegue: `loom-serve` (requiere build desde el commit `c78994a957` de `loom-port` mientras no se publique una version de hrx-loom que lo incluya) o Lemonade (`lemonade pull loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom`). La version publicada hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia segun la model card.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: 14,2 tok/s de decode en prompt corto y 397-417 tok/s de prefill en documentos de 1k-8k tokens en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.8-27B Uncensored Cyber, Loom) | 27B | 40.960 tok (preset Loom) | 14,2 tok/s decode; 397 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime en borrador |
| `cyjin-yl/Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-GGUF` | 27B | no disponible | no disponible | no disponible | Hugging Face |
| llama.cpp ROCm `b1410` sobre el mismo GGUF | 27B | 65.536 tok (`-c 65536`) | Referencia: margen de Loom entre -6 % y +13 % | MIT (del paquete) | Disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `c78994a957` y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las pruebas `kernel_tests`, `golden` y `compare` figuran como "no evidence" en la model card; no hay verificacion token a token frente a la referencia de llama.cpp.
- Modelo "Uncensored": el ajuste elimina filtros de contenido, lo que incrementa el riesgo de generar material danino o ilegal; requiere politicas de uso y supervision humana.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K), por lo que no hay medida objetiva de fiabilidad.
- Capacidades inciertas: tool calling, razonamiento/thinking, reasoning effort y muestreo figuran como "not determined".
- Sin soporte de imagen en Loom aunque el modelo upstream la tenga.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida en el preset.
- Idiomas soportados no disponibles; no se puede asumir un buen rendimiento multilingue.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no aparece en la informacion disponible; conviene verificarla antes de uso comercial.
- Hardware restringido: disenado y medido solo para AMD Strix Halo con ROCm; no hay datos de otros aceleradores.
- Repositorio con 0,0 GB declarados y 91 descargas, lo que sugiere que los artefactos pueden no estar completos o que las metricas de Hugging Face no reflejan el contenido real.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom
- Checkpoint base GGUF: https://huggingface.co/cyjin-yl/Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50054603528
