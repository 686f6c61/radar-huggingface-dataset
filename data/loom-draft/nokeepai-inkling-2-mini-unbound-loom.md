# loom-draft/nokeepai-Inkling-2-Mini-Unbound-loom

## Resumen

`loom-draft/nokeepai-Inkling-2-Mini-Unbound-loom` es un paquete de ejecución para la plataforma AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF `Inkling-2-Mini-Unbound-Q4_K_M.gguf` del autor nokeepai en forma de programas `.loom` y una tarjeta `model.json`, generados automáticamente con la herramienta `loom-port` (sin intervención de un LLM en el bucle) contra la revisión `85a695125d` del runtime `ROCm/hrx-system`.

Su relevancia es acotada pero específica: permite servir el modelo Inkling-2-Mini-Unbound (cuantización Q4_K_M) sobre aceleradores AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con una API compatible con OpenAI (`/v1/chat/completions`). El paquete es un borrador de runtime: requiere compilar `loom-serve` desde el mismo commit de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

La información disponible se centra en la infraestructura de ejecución (features, puertas de corrección, comandos de despliegue); los datos propios del modelo base (arquitectura, número de parámetros, entrenamiento) no están incluidos en la model card de este repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantización | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y `weights.loom` (formato propio de Loom) |
| Modelo base | `nokeepai/Inkling-2-Mini-Unbound-GGUF` (revisión `6b0dba3`) |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Entrada de imagen | no soportada en Loom (el modelo original sí la soporta) |
| Etiquetas think / razonamiento | no aplicable |
| Decodificación especulativa | no aplicable |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base (transformer, MoE, híbrido u otra), ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se indica el número de parámetros ni la ventana de contexto nativa del checkpoint.

Lo que sí documenta el paquete es la capa de ejecución: los programas `.loom` se generan a partir del GGUF sin modificar, mediante `loom-port` (`85a695125d`), compilado contra `ROCm/hrx-system` (`cffb8e5e85`) con backports del propio runtime. El paquete incluye `tokenizer.json`, `llm_config.json` (configuración desde la que se generaron los programas), `model.json` con los hashes SHA-256 fijados de los ficheros fuente, e `info.json`/`REPORT.md` con las mediciones y la evidencia de las puertas de corrección. El repositorio ocupa 0,0 GB en el momento de la consulta, lo que sugiere que los artefactos no están materializados o que el paquete solo contiene metadatos y programas.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición.
- Salida limitada a 4.096 tokens por petición (preset `max_tokens`).
- Tool calling / function calling: estado "no determinado" en la tabla de features del autor.
- Razonamiento o modo de pensamiento: no aplicable.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la admite.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado en la documentación del paquete.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio local de chat sobre hardware AMD: el paquete se sirve con `loom-serve` en el dispositivo `amdgpu://` y expone `/v1/chat/completions`, lo que permite integrarlo en clientes que ya hablan el protocolo OpenAI sin adaptadores adicionales.
- Despliegue en Ryzen AI Max+ 395 (Strix Halo): es el escenario objetivo declarado por las etiquetas y la sección de rendimiento; útil para prototipos y entornos de desarrollo con GPU integrada AMD.
- Evaluación de la plataforma Loom frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`) diseñadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Procesamiento de documentos largos de hasta 40k tokens: la ventana de contexto por petición permite resumir o consultar documentos extensos en una sola llamada, siempre que la salida no supere 4.096 tokens.
- Entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribución e integración en productos internos o comerciales, sujeto a las condiciones del modelo base.
- Pruebas de integración con Lemonade: el flujo `lemonade pull loom-draft/nokeepai-Inkling-2-Mini-Unbound-loom` está documentado, aunque el autor advierte de que las versiones publicadas de Lemonade todavía no pueden servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran todas como "— not yet re-measured", es decir, sin evidencia registrada. El autor señala que una puerta sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible (no se indican parámetros del modelo). Con cuantización Q4_K_M, el consumo depende del tamaño del checkpoint, que no figura en la información.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según las etiquetas y la sección de rendimiento.
- Compatibilidad con GPU NVIDIA o consumer GPU de otras marcas: no disponible; el paquete está construido contra `ROCm/hrx-system` y usa el dispositivo `amdgpu://`.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade; el autor advierte de que hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque las versiones publicadas no sirven estos programas.
- Opciones de ejecución documentadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria del preset por adelantado).
- Latencia y throughput: no disponibles; las mediciones para Strix Halo no se han repetido.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto nativo ni rendimiento del modelo base, por lo que no es posible establecer una comparación cuantitativa con alternativas de la misma categoría. La única comparación documentada es de infraestructura: Loom frente a llama.cpp sobre el mismo GGUF, con las puertas de corrección descritas, pero sin resultados registrados para Strix Halo.

## Limitaciones y advertencias

- Estado de borrador: el autor califica el runtime como "draft"; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas y es necesario compilar `loom-serve` desde un commit concreto.
- Sin evidencia de corrección: todas las puertas de corrección figuran como no re-medidas; no hay garantía publicada de paridad con llama.cpp en tokens, log-probs, muestreo, tool calling ni concurrencia.
- Tool calling y muestreo sin determinar: la tabla de features marca ambos como "not determined", lo que impide asumir su funcionamiento en producción.
- Entrada de imagen no soportada en Loom, pese a que el modelo upstream sí la admite.
- Concurrencia limitada a una petición simultánea, lo que descarta cargas de trabajo con múltiples usuarios concurrentes.
- Salida máxima de 4.096 tokens por petición, independientemente de la ventana de contexto de 40.960 tokens.
- Sin datos de sesgos, alucinación, idiomas ni entrenamiento del modelo base en la información disponible.
- Licencia MIT en el paquete, pero las condiciones del modelo base (`nokeepai/Inkling-2-Mini-Unbound-GGUF`) no se detallan en esta ficha.
- El repositorio figura con 0,0 GB y 0 descargas, lo que sugiere un artefacto incompleto o no materializado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/nokeepai-Inkling-2-Mini-Unbound-loom
- Modelo base (GGUF): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
