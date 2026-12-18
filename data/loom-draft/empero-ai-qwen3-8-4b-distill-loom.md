# loom-draft/empero-ai-Qwen3.8-4B-Distill-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje nuevo, sino un paquete de despliegue en formato Loom (`.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3.8-4B-Q4_K_M.gguf` procedente de `empero-ai/Qwen3.8-4B-Distill-GGUF`. El autor del empaquetado es `loom-draft`, que lo genera con la herramienta `loom-port` contra el runtime ROCm `hrx-system`, sin bucle de LLM en el proceso de generación. El objetivo es servir el modelo sobre GPUs AMD, en concreto Strix Halo, mediante `loom-serve` o Lemonade.

El modelo subyacente es un Qwen3.8 de 4.000 millones de parámetros en su variante destilada, cuantizado en Q4_K_M, con una ventana de contexto configurada de 40.960 tokens por petición y un límite de salida de 4.096 tokens en el preset. La relevancia inmediata del repositorio es de infraestructura: publica mediciones de rendimiento frente a llama.cpp ROCm b1410 en runners AMD DevLab Dispatch a 85 W, con mejoras del 3-4 % en decodificación y del 21-62 % en prefill.

Conviene señalar que el paquete se publica como runtime en borrador: requiere `loom-serve` compilado desde un commit concreto de `loom-port` y no funciona todavía con `hrx-loom` 0.3.0 publicado ni con Lemonade. El repositorio ocupa 0,0 GB y registra 70 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8 de 4B; detalles de arquitectura no publicados en el repositorio) |
| Parametros totales | 4.000 millones (indicado por el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (preset Loom); el GGUF se ejecuta con `-c 65536` en las pruebas de llama.cpp |
| Tipos de cuantizacion | Q4_K_M (checkpoint `Qwen3.8-4B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo base `empero-ai/Qwen3.8-4B-Distill-GGUF` en la documentación proporcionada. El nombre indica una destilación de un Qwen3.8 de 4B, pero no se detallan tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

La innovación técnica de este repositorio es el propio pipeline de empaquetado: `loom-port` (commit `c78994a957`) genera kernels y programas Loom contra `ROCm/hrx-system` (`4804a0259e`) con backports de runtime. El preset fija `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado. No hay cabeza MTP en el GGUF ni drafter publicado, por lo que la decodificación especulativa queda marcada como no aplicable. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la tarjeta.

## Capacidades

- API compatible con OpenAI en `/v1/chat/completions`.
- Contexto de 40.960 tokens por petición y máximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: no determinado en la tarjeta.
- Razonamiento / modo thinking: no determinado; "reasoning effort" no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la admite.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU AMD Strix Halo: el paquete permite servir un modelo de 4B en Q4_K_M a través de una API compatible con OpenAI, con 40.960 tokens de contexto, lo que cubre conversaciones multi-turno largas sin salir del equipo.
- Procesamiento de documentos extensos en local: el rendimiento de prefill medido (1.770-2.831 tok/s entre 1k y 32k tokens) lo hace adecuado para resumir o extraer información de documentos de decenas de miles de tokens en hardware de consumo AMD.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente al endpoint local cambiando la URL base, útil para desarrollar sin coste de API en un entorno con GPU AMD.
- Evaluación de la pila Loom frente a llama.cpp: el repositorio incluye metodología y datos brutos (`info.json`) para reproducir comparativas de throughput en Strix Halo, por lo que sirve como referencia para decidir motor de inferencia.
- Generación de texto en entornos con restricciones de memoria: la cuantización Q4_K_M reduce la huella de un modelo de 4B para caber en GPUs integradas con memoria unificada, permitiendo despliegues en portátiles o mini-PCs AMD.
- Integración en pipelines de CI con Lemonade: el comando `lemonade pull loom-draft/empero-ai-Qwen3.8-4B-Distill-loom` permite incorporar el modelo a un flujo de pruebas, siempre que se resuelva la limitación de versión del runtime.

## Benchmarks y rendimiento

Datos publicados en la tarjeta, medidos el 2026-12-17 en runners AMD DevLab Dispatch Strix Halo (X2-LA03-S03-D06), Linux, límite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1410` con los mismos prompts y el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 69,5 | +4 % |
| Decode tok/s, contexto 2k | 67,0 | +3 % |
| Decode tok/s, contexto 32k | 50,2 | +3 % |
| Prefill tok/s, documento 1k | 2772,9 | +62 % |
| Prefill tok/s, documento 2k | 2831,1 | +56 % |
| Prefill tok/s, documento 8k | 2640,9 | +45 % |
| Prefill tok/s, documento 16k | 2251,7 | +33 % |
| Prefill tok/s, documento 32k | 1770,9 | +21 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin ajuste fino de parámetros en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. Roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Para un modelo de 4B en Q4_K_M cabe esperar del orden de 2,5-3 GB de pesos más overhead de contexto KV, pero no se publica una cifra medida.
- GPU objetivo: AMD Strix Halo (memoria unificada), único dispositivo en el que se han publicado mediciones.
- Compatibilidad con GPU consumer: el paquete está orientado a AMD; no se indica soporte para NVIDIA ni para GPUs AMD discretas distintas de Strix Halo.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port`), `hrx-loom` 0.3.0 (limitado, ver advertencias) y Lemonade.
- Latencia y throughput: 69,5 tok/s de decodificación en prompt corto y 1.770-2.831 tok/s de prefill según longitud, medidos a 85 W en Strix Halo.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool completo al arrancar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/empero-ai-Qwen3.8-4B-Distill-loom | 4B | 40.960 tokens (preset) | 69,5 tok/s decode, hasta 2.831 tok/s prefill en Strix Halo | MIT | Paquete Loom en borrador |
| empero-ai/Qwen3.8-4B-Distill-GGUF | 4B | no disponible | no disponible | MIT (heredada) | GGUF estándar |
| llama.cpp ROCm b1410 sobre el mismo GGUF | 4B | 65.536 tokens (`-c`) | Base de comparación: Loom es 3-4 % más rápido en decode y 21-62 % en prefill | MIT | Motor ampliamente disponible |

No se dispone de datos de otros modelos de 4B comparables en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra un commit concreto de `loom-port` y no funcionan con `hrx-loom` 0.3.0 publicado ni con Lemonade; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay validación publicada frente a la implementación de referencia.
- Concurrencia limitada a 1 petición simultánea, lo que restringe el uso en producción con múltiples usuarios.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la admite.
- Tool calling, razonamiento y muestreo marcados como "no determinado".
- Sin datos de idiomas soportados ni de sesgos conocidos.
- Riesgo de alucinación no evaluado en la documentación disponible.
- Licencia MIT en el empaquetado, pero conviene verificar la licencia del modelo base antes de uso comercial.
- Las mediciones de rendimiento provienen de un único tipo de dispositivo (Strix Halo a 85 W) y de runners que varían entre sesiones; no hay datos para otras GPUs.
- El repositorio ocupa 0,0 GB según Hugging Face, lo que puede indicar que los artefactos no están completos o se sirven por otra vía.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-4B-Distill-loom
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill-GGUF
- Repositorio Loom: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50074593488
