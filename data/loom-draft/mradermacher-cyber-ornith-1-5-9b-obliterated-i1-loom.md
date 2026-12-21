# loom-draft/mradermacher-Cyber-Ornith-1.5-9B-OBLITERATED-i1-loom

## Resumen

Cyber-Ornith-1.5-9B-OBLITERATED-i1-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario `loom-draft` a partir del checkpoint GGUF sin modificar `mradermacher/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF`, en su cuantización Q4_K_M. No es un modelo entrenado desde cero, sino un artefacto de portabilidad que empaqueta un modelo de 9B de parámetros para su ejecución sobre hardware AMD, concretamente los aceleradores Strix Halo (APUs con memoria unificada), mediante el runtime `hrx-loom` del ecosistema ROCm/hrx-system.

El problema que resuelve es la falta de una vía de ejecución optimizada para GPUs AMD de gama integrada en modelos GGUF: el paquete permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) usando `loom-serve`, con un rendimiento de decodificación de 40,0 tok/s en prompt corto y 32,6 tok/s con contexto de 32k, y un prefill de hasta 1674,5 tok/s en documentos de 2k tokens, según las mediciones del autor en runners Strix Halo a 85 W.

Es relevante ahora porque demuestra que el stack Loom puede igualar o superar a llama.cpp ROCm (b1412) en prefill (hasta +57 % en documentos de 1k) manteniendo la decodificación en empate técnico (±3 %), lo que abre la puerta a servir modelos de 9B en equipos con memoria unificada sin GPU dedicada. La licencia es MIT y el contexto configurado es de 40.960 tokens por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 9B; familia Cyber-Ornith-1.5, detalles no publicados en la ficha) |
| Parametros totales | 9B (según el nombre del checkpoint) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 40.960 tokens por petición (preset Loom); el servidor llama.cpp de referencia se configuró con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom sirve esa cuantización |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `Cyber-Ornith-1.5-9B-OBLITERATED`: la ficha del paquete Loom no incluye detalles sobre tipo de transformer, capas, atención, datos de entrenamiento, número de tokens vistos ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo único deducible del nombre es que se trata de un modelo de 9B de parámetros de la familia Cyber-Ornith-1.5, y que el sufijo "OBLITERATED" corresponde a un fine-tune o modificación publicada por `mradermacher` sobre el que no se aportan detalles.

La innovación técnica destacable de este repositorio no está en el modelo sino en el runtime: `loom-port` (commit `85a695125d`) genera programas `.loom` y una tarjeta `model.json` a partir del GGUF sin modificar, sin LLM en el bucle, y los ejecuta sobre `hrx-loom` construido contra ROCm/hrx-system `cffb8e5e85`. El paquete usa espera activa para completaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Límite de salida de 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia de 1 petición simultánea en la configuración publicada.
- Tool calling: no determinado (la ficha del paquete lo marca como "not determined").
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingües: no disponibles.
- Decodificación especulativa: no aplicable (sin MTP head ni drafter).

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone una API OpenAI, por lo que puede conectarse a clientes de chat existentes sin adaptar el código; el contexto de 40.960 tokens permite mantener conversaciones largas con historial completo.
- Procesamiento de documentos en local: el prefill de 1626,8 tok/s en documentos de 8k y 1389,7 tok/s en 16k hace viable resumir, extraer información o responder preguntas sobre contratos, informes o artículos sin enviar datos a la nube.
- Prototipado de aplicaciones de IA en hardware AMD sin GPU dedicada: al empaquetar el GGUF en un preset Loom, el desarrollador obtiene un endpoint HTTP listo para consumir con `curl` o con cualquier SDK compatible con OpenAI, útil para pruebas de integración en entornos de desarrollo.
- Evaluación comparativa de runtimes de inferencia: el repositorio incluye metodología y resultados frente a llama.cpp ROCm b1412 sobre el mismo GGUF, runner y prompts, lo que lo convierte en un banco de pruebas reproducible para medir el impacto de cambios en el runtime sobre un modelo de 9B cuantizado a Q4_K_M.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del checkpoint base facilita su incorporación a productos internos o comerciales sin obligaciones de atribución complejas, siempre que se respete el aviso de copyright.
- Investigación sobre cuantización y portabilidad: al partir de un GGUF Q4_K_M sin modificar y generar programas específicos de dispositivo, el paquete sirve para estudiar la fidelidad numérica de kernels generados frente a la referencia de llama.cpp (aunque las puertas de corrección del autor figuran sin evidencia).

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en runners AMD DevLab Dispatch Strix Halo a 85 W comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner, trabajo y prompts. Loom se sirvió con espera activa; los valores son la mediana de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 40,0 | +1 % |
| Decode, contexto 2k | 38,9 | +0 % |
| Decode, contexto 32k | 32,6 | +0 % |
| Prefill, documento 1k | 1656,1 | +57 % |
| Prefill, documento 2k | 1674,5 | +53 % |
| Prefill, documento 8k | 1626,8 | +46 % |
| Prefill, documento 16k | 1389,7 | +30 % |
| Prefill, documento 32k | 1059,4 | +8 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la parte visible de la ficha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 9B en Q4_K_M cabe esperar del orden de 5-6 GB de pesos, más el pool de memoria fijo y la caché KV para 40.960 tokens, que en Strix Halo se asigna desde memoria unificada.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), hardware objetivo del paquete; las mediciones se hicieron en runners DevLab Dispatch con límite de 85 W.
- Cabe en GPU consumer: no hay datos sobre GPUs NVIDIA o AMD dedicadas; el paquete está generado específicamente para el backend `amdgpu://` de Loom y no se ha validado en otras plataformas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `85a695125d` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/mradermacher-Cyber-Ornith-1.5-9B-OBLITERATED-i1-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía según el autor.
- Latencia y throughput: 40,0 tok/s de decode en prompt corto, 32,6 tok/s con 32k de contexto y 1059,4-1674,5 tok/s de prefill según el tamaño del documento, en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Ornith-1.5-9B-OBLITERATED-i1-loom (este) | 9B | 40.960 tokens (preset) | 40,0 tok/s decode, 1674,5 tok/s prefill (Strix Halo, 85 W) | MIT | Paquete Loom en Hugging Face; runtime en draft |
| mradermacher/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF | 9B | no disponible | no disponible | MIT (según este paquete) | GGUF en Hugging Face |
| llama.cpp ROCm b1412 sobre el mismo GGUF | 9B | 65.536 configurado | Inferior en prefill (+8 % a +57 % para Loom), empate en decode (±3 %) | MIT (herramienta) | Ampliamente disponible |

No se dispone de datos de otros modelos comparables de 9B en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` `85a695125d` contra ROCm/hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía y es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección numérica: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la ficha, por lo que no está demostrada la equivalencia de salida frente a la referencia de llama.cpp.
- Concurrencia limitada a 1 petición simultánea en el preset publicado, lo que restringe su uso en servicios con múltiples usuarios.
- Límite de 4.096 tokens de salida por respuesta, insuficiente para tareas de generación muy larga sin trocear.
- Tool calling, razonamiento y muestreo figuran como "not determined": no deben asumirse en producción sin validación previa.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación y sesgos: no hay información sobre el entrenamiento del modelo base, por lo que no se pueden evaluar sesgos conocidos ni fiabilidad factual.
- Dependencia de hardware AMD: el paquete está orientado a `amdgpu://` y Strix Halo; no hay validación publicada en GPUs NVIDIA ni en CPU.
- Aunque la licencia es MIT, el modelo base es un fine-tune de terceros (`mradermacher`) sobre la familia Cyber-Ornith-1.5; conviene verificar las condiciones del checkpoint original antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Cyber-Ornith-1.5-9B-OBLITERATED-i1-loom
- GGUF base: https://huggingface.co/mradermacher/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50592587660
