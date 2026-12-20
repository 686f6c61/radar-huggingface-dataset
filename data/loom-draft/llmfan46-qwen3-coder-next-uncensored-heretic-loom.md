# loom-draft/llmfan46-Qwen3-Coder-Next-Uncensored-Heretic-loom

## Resumen

`loom-draft/llmfan46-Qwen3-Coder-Next-Uncensored-Heretic-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `llmfan46/Qwen3-Coder-Next-Uncensored-Heretic-GGUF`, en su cuantización Q4_K_M. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un port de runtime que traduce el grafo de inferencia del GGUF a programas ejecutables sobre el stack ROCm/hrx-system de AMD.

El interés del artefacto es de infraestructura más que de modelado: permite servir un modelo de la familia Qwen3-Coder en GPUs AMD Strix Halo (APUs con memoria unificada) mediante `loom-serve` o Lemonade, con una API compatible con OpenAI en `/v1/chat/completions`. El autor publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware, con velocidades de decodificación de 31-39 tok/s y prefill de 692-800 tok/s según longitud de contexto.

Se trata de un borrador de runtime: los programas se generaron contra una revisión concreta de `loom-port` y `hrx-system`, y la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos sin recompilar `loom-serve`. El repositorio tiene 220 descargas y 0 likes, con licencia MIT y tamaño de repo de 0,0 GB (los pesos no se alojan aquí, solo los programas y metadatos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base de la familia Qwen3-Coder; no se detalla en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el GGUF base se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom incluye el preset generado para esa cuantización |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y programas `.loom` + `model.json` (formato de despliegue Loom) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base: no se indica número de capas, dimensión oculta, tipo de atención, ni si emplea mezcla de expertos. El identificador sugiere que deriva de Qwen3-Coder-Next, pero no hay datos verificables en la model card sobre parámetros totales o activos.

Lo que sí está documentado es el proceso de generación del paquete: `loom-port` (commit `85a695125d`) compila el grafo de inferencia del GGUF `Qwen3-Coder-Next-Uncensored-Heretic-Q4_K_M.gguf` a programas `.loom`, sin intervención de un LLM en el bucle ("the generator alone, no LLM in the loop"). El runtime objetivo es ROCm/hrx-system (commit `cffb8e5e85`) con backports de `loom-port`. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base recibió RLHF o DPO. El sufijo "Uncensored-Heretic" del checkpoint de origen indica que se trata de una variante con ajustes de alineación relajados, pero no se detalla el método.

## Capacidades

- Generación de texto y código: el modelo base pertenece a la familia Qwen3-Coder, orientada a tareas de programación, aunque la model card no enumera capacidades concretas.
- API compatible con OpenAI: expone `/v1/chat/completions` con el nombre de modelo `llmfan46/Qwen3-Coder-Next-Uncensored-Heretic`.
- Contexto de hasta 40.960 tokens por petición según el preset servido.
- Límite de 4.096 tokens de salida (`max_tokens` del preset).
- Concurrencia: 1 petición simultánea.
- Tool calling: estado "not determined" en la tabla de características; no hay evidencia de que funcione.
- Razonamiento / thinking: marcado como "not applicable" (no se sirve modo de razonamiento).
- Decodificación especulativa: "not applicable" (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen y audio: "not applicable".
- Muestreo: estado "not determined".

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete está diseñado específicamente para ejecutarse en `amdgpu://` con memoria unificada, de modo que un equipo con Strix Halo puede servir un modelo de codificación sin GPU discreta, usando `loom-serve` o Lemonade.
- Asistencia de código en estación de trabajo: con 40.960 tokens de contexto por petición, el modelo puede recibir ficheros completos o varios módulos y generar parches o funciones, siempre que el usuario acepte el límite de 4.096 tokens de salida por respuesta.
- Evaluación comparativa de runtimes: el paquete incluye métricas medidas frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en el mismo runner, por lo que sirve como caso de estudio reproducible para comparar motores de inferencia sobre el mismo GGUF.
- Integración en pipelines con API OpenAI: al exponer `/v1/chat/completions`, cualquier cliente compatible con OpenAI puede apuntar a `http://127.0.0.1:8080` y consumir el modelo sin adaptadores propios, útil para prototipos de herramientas internas.
- Experimentación con modelos sin censura: al derivar de un checkpoint "Uncensored-Heretic", es adecuado para investigación sobre comportamiento de modelos con alineación relajada, con las cautelas de uso responsable que ello implica.
- Servicio de un solo usuario en entornos de desarrollo: la concurrencia limitada a 1 petición simultánea lo hace apto para uso individual o equipos muy pequeños, no para servicio multiusuario.
- Benchmarking de cuantización Q4_K_M: permite medir el impacto de la cuantización Q4_K_M en calidad y velocidad sobre hardware AMD, comparando con el mismo GGUF en llama.cpp.

## Benchmarks y rendimiento

La model card publica mediciones de throughput del runtime Loom frente a llama.cpp ROCm, realizadas en runners AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia. No son benchmarks de calidad del modelo (no hay MMLU, HumanEval ni similares).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,4 | -5 % |
| Decode tok/s, contexto 2k | 38,5 | -6 % |
| Decode tok/s, contexto 32k | 31,0 | -14 % |
| Prefill tok/s, documento 1k | 732,2 | -21 % |
| Prefill tok/s, documento 2k | 800,2 | -16 % |
| Prefill tok/s, documento 8k | 781,6 | -21 % |
| Prefill tok/s, documento 16k | 782,4 | -15 % |
| Prefill tok/s, documento 32k | 691,7 | -16 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | n/a | n/a |

Metodología resumida: comparación contra llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner y mismos prompts; Loom servido con espera activa (`completion_spin_ns=4294967295`); valores como mediana de 3 sesiones; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medición del 2026-12-20 en un runner X2-LA03-S03-D04. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. No se calculó techo roofline.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El paquete está orientado a AMD Strix Halo, APU con memoria unificada, donde los pesos Q4_K_M se cargan en la memoria compartida del sistema; el tamaño exacto del GGUF no se indica en la información proporcionada.
- GPU recomendadas: AMD Strix Halo (probado en runners DevLab Dispatch). No hay datos de compatibilidad con GPUs NVIDIA ni con GPUs AMD discretas.
- GPU de consumo: el hardware objetivo es una APU de consumo/prosumer (Strix Halo), no una GPU discreta convencional; no se documenta funcionamiento en RTX 4090 ni similares.
- Opciones de despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la card advierte de que esa versión publicada aún no sirve estos programas y hay que recompilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/llmfan46-Qwen3-Coder-Next-Uncensored-Heretic-loom`). Descarga de artefactos con `loom-fetch huggingface:...`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: 31-39,4 tok/s de decodificación y 691,7-800,2 tok/s de prefill en Strix Halo a 85 W, según la tabla anterior.
- Ajustes de ejecución recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom port de Qwen3-Coder-Next-Uncensored-Heretic (Q4_K_M) | no disponible | 40.960 tokens (preset Loom); 65.536 en llama.cpp | 31-39,4 tok/s decode, 691,7-800,2 tok/s prefill en Strix Halo | MIT | Paquete Loom en Hugging Face, runtime en borrador |
| GGUF original `llmfan46/Qwen3-Coder-Next-Uncensored-Heretic-GGUF` | no disponible | hasta 65.536 con `-c 65536` en llama.cpp | referencia de la comparativa (llama.cpp ROCm) | MIT (según el paquete derivado) | GGUF en Hugging Face |
| Otros modelos de la familia Qwen3-Coder | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría en parámetros, contexto o calidad; la única comparación documentada es de runtime (Loom frente a llama.cpp) sobre el mismo GGUF y el mismo hardware.

## Limitaciones y advertencias

- Estado de borrador del runtime: los programas se generaron contra `loom-port` `85a695125d` y `hrx-system` `cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve`. No es un artefacto listo para producción sin ese paso.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la tabla de la model card; no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Tool calling no determinado: no hay evidencia de que el soporte de function calling funcione en este runtime.
- Concurrencia limitada a 1 petición simultánea: no apto para servicio multiusuario.
- Límite de salida de 4.096 tokens por respuesta, que puede ser insuficiente para generación de código extensa.
- Modelo derivado de un checkpoint "Uncensored-Heretic": la alineación relajada implica mayor riesgo de generar contenido inapropiado o de seguir instrucciones dañinas; requiere filtros y supervisión en producción.
- Riesgo de alucinación: no hay evaluación de calidad publicada; al ser un modelo de codificación, los errores pueden manifestarse como APIs inexistentes o código que compila pero es incorrecto.
- Idiomas soportados no declarados en la información disponible.
- Hardware restringido: solo se ha probado en AMD Strix Halo con ROCm; no hay garantías en otras GPUs ni en CPU.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base original (Qwen3-Coder) por si impone condiciones adicionales no reflejadas en este paquete derivado.
- Repositorio con 0,0 GB: los pesos no están en este repo; el paquete depende de descargar el GGUF de origen desde `llmfan46/Qwen3-Coder-Next-Uncensored-Heretic-GGUF`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/llmfan46-Qwen3-Coder-Next-Uncensored-Heretic-loom
- Modelo base (GGUF): https://huggingface.co/llmfan46/Qwen3-Coder-Next-Uncensored-Heretic-GGUF
- Loom / ROCm hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación y guía): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50579514273): https://github.com/loom-fun/loom-port/actions/runs/50579514273
