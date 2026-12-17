# loom-draft/MouseWurX-Qwen4-35B-A3B-Uncensored-loom

## Resumen

MouseWurX-Qwen4-35B-A3B-Uncensored-loom es un paquete de inferencia en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF `MouseWurX/Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf`, un fine-tune sin censura del modelo Qwen4-35B-A3B. No es un modelo nuevo: es una reempaquetadura de pesos para el runtime Loom orientado a GPUs AMD (ROCm/hrx-system), con foco en el APU Strix Halo (gfx1151) y en el Ryzen AI Max+ 395.

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade, con un límite de contexto de 40.960 tokens por petición, un máximo de 4.096 tokens de salida y una sola petición concurrente. Su relevancia es de nicho: permite ejecutar un modelo MoE de ~35.000 millones de parámetros totales y ~3.000 millones activos (según la nomenclatura A3B) en hardware AMD integrado, aunque el propio autor advierte de que el runtime es un borrador y las mediciones de rendimiento y corrección aún no se han vuelto a medir.

La licencia es MIT y la fecha de publicación en Hugging Face es el 17 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (deducida de la nomenclatura A3B del modelo base; no detallada en la informacion disponible) |
| Parametros totales | ~35.000 millones (segun nomenclatura 35B del modelo base) |
| Parametros activos | ~3.000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) reempaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | hrx-loom 0.3.0 (requiere build desde el commit `c78994a957` de loom-port) |
| Hardware objetivo | AMD ROCm, en particular Strix Halo (gfx1151) |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base más allá de lo que sugiere su nombre: un Mixture-of-Experts de ~35B parámetros totales con ~3B activos por token, cuantizado a Q4_K_M. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el fine-tune "Uncensored".

La innovación técnica del paquete es el propio runtime Loom: `loom-port` genera programas `.loom` y kernels específicos para la GPU AMD a partir del GGUF, con soporte de `completion_spin_ns` (espera activa de finalizaciones GPU) y `pool_backing=fixed` (reserva fija de memoria). El autor indica que la decodificación especulativa no aplica en esta configuración y que la entrada de imagen no está soportada por Loom aunque el modelo upstream sí la tenga.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo "thinking": marcado como "not determined" en la model card; no hay confirmación de que funcione.
- Tool calling / function calling: marcado como "not determined".
- Soporte de agentes multi-turno: existe una puerta de corrección `agent` definida, pero sin medición registrada.
- Capacidades multilingües: no disponibles.
- Visión: no soportada por Loom (el modelo upstream sí la tiene).
- Audio: no aplica.
- Muestreo configurable: marcado como "not determined" (temperatura, top_k, semilla).
- Decodificación especulativa: no aplica.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete está diseñado para ejecutarse en el Ryzen AI Max+ 395 (gfx1151), aprovechando la memoria unificada del APU para cargar un MoE de ~35B en Q4_K_M sin GPU discreta.
- Servidor de chat compatible con OpenAI en red local: `loom-serve` expone `/v1/chat/completions`, lo que permite conectar clientes existentes (SDKs de OpenAI, interfaces de chat) sin adaptar el código.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, es adecuado para resumir o analizar contratos, informes o hilos de conversación extensos en una sola pasada.
- Generación de texto sin filtros editoriales: el fine-tune "Uncensored" está orientado a usos creativos o de investigación donde se quiere evitar rechazos del modelo base, siempre que el despliegue cumpla la legislación aplicable.
- Prototipado de agentes: aunque el soporte de tool calling no está confirmado, la API y el contexto largo permiten experimentar con bucles multi-turno en entornos de desarrollo.
- Evaluación comparativa de runtimes: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `agent`, `sampling`, `logits`) pensadas para comparar Loom frente a llama.cpp sobre el mismo GGUF, útil para ingenieros que validan backends de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados de rendimiento en Strix Halo "not yet re-measured" y que ninguna de las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene medición registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; un MoE de ~35B en Q4_K_M requiere del orden de 20 GB de pesos, pero el dato no está confirmado en la ficha.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado; no se mencionan otras GPU.
- GPU de consumo: el paquete está orientado a APU AMD con memoria unificada; no hay datos para RTX 4090 u otras GPU NVIDIA.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port) o Lemonade (`lemonade pull loom-draft/MouseWurX-Qwen4-35B-A3B-Uncensored-loom`).
- Latencia y throughput: no disponibles; las mediciones de rendimiento aún no se han vuelto a medir.
- Nota: el runtime publicado (hrx-loom 0.3.0 y Lemonade) no puede servir estos programas todavía; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| MouseWurX-Qwen4-35B-A3B-Uncensored-loom | ~35B totales, ~3B activos | 40.960 tokens | MIT | Loom (AMD ROCm) | Paquete de borrador, sin mediciones |
| MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF | ~35B totales, ~3B activos | no disponible | MIT (segun este paquete) | GGUF (llama.cpp) | Checkpoint base del que deriva este paquete |
| Qwen4-35B-A3B (modelo original) | ~35B totales, ~3B activos | no disponible | no disponible | no disponible | Modelo upstream sin fine-tune "Uncensored" |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa; la comparación se limita a formato, licencia y runtime.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` y no los sirve hrx-loom 0.3.0 ni Lemonade sin compilar desde ese commit.
- Sin mediciones de corrección: todas las puertas (`golden`, `compare`, `kl`, etc.) aparecen como "not yet re-measured", por lo que no hay evidencia de que la salida coincida con llama.cpp.
- Tool calling, razonamiento y muestreo sin confirmar ("not determined").
- Visión no soportada por Loom aunque el modelo upstream la tenga.
- Concurrencia limitada a 1 petición simultánea.
- El fine-tune "Uncensored" puede producir contenido sensible; el despliegue debe cumplir la normativa aplicable.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia MIT: permite uso comercial, pero el modelo base y el fine-tune pueden tener condiciones adicionales no reflejadas aquí.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/MouseWurX-Qwen4-35B-A3B-Uncensored-loom
- Checkpoint base: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
