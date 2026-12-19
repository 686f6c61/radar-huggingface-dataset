# DevDock-AI/Qwen4-35B-A3B-Speedy-MTP

## Resumen

Qwen4-35B-A3B-Speedy-MTP es una cabeza de borrador (draft head) de prediccion multi-token (MTP) afinada por DevDock-AI para el modelo Qwen/Qwen4-35B-A3B, empaquetada para el motor de inferencia Speedy de DevDock-AI. No es un modelo generativo autonomo: es un componente de decodificacion especulativa que propone tokens candidatos que luego se verifican contra el modelo principal, de modo que no altera el conocimiento del modelo, solo su velocidad de decodificacion.

El paquete incluye una capa MTP y cabeza de borrador (dense.bin, experts.bin) mas un subconjunto de vocabulario de borrador (draft-vocab-q4-tok-latin.bin) orientado a texto en alfabeto latino y codigo. Segun el autor, el conjunto acelera la decodificacion de Qwen4-35B-A3B en torno a un 10 % en tareas de codigo y agentes con el mismo preset, y en la version 1.1 suma un 4,9 % adicional sobre turnos reales de agentes de codigo reproducidos.

Es relevante ahora porque la decodificacion especulativa es una de las tecnicas mas extendidas para reducir latencia en modelos MoE grandes sin perdida de calidad, y este repositorio ofrece un componente ya entrenado y verificado por SHA-256, integrado por defecto en el setup de Speedy para la familia Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de borrador MTP (una capa draft + draft head) sobre Qwen4-35B-A3B (MoE) |
| Parametros totales | no disponible (componente de borrador; el modelo base es Qwen4-35B-A3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probado hasta 442K tokens de contexto en el modelo base) |
| Tipos de cuantizacion | Tensores Q8_0, bf16 y f32 en formato runtime de Speedy |
| Idiomas soportados | no disponibles (vocabulario de borrador optimizado para alfabeto latino y codigo; el vocabulario completo es mejor para chino, japones y coreano) |
| Licencia | Apache-2.0 (ficheros de DevDock-AI bajo MIT) |
| Formato de pesos | Directorio runtime Speedy MTP: dense.bin, dense.txt, experts.bin, experts.txt, draft-vocab-q4-tok-latin.bin |

## Arquitectura y entrenamiento

El componente es una cabeza MTP de una sola capa de borrador mas una draft head, construida sobre los pesos MTP actualizados de Qwen (2026-12-07) y afinada por DevDock-AI para sesiones de codigo, depuracion y uso de herramientas en modo agente. Los ficheros dense.bin (1.148.401.664 bytes) y experts.bin (855.638.016 bytes) son los modificados respecto al drafter stock; dense.txt y experts.txt se mantienen sin cambios. Se anade draft-vocab-q4-tok-latin.bin (581.832 bytes), un subconjunto de tokens de borrador para texto latino y codigo que abarata cada paso de borrado.

El metodo de decodificacion especulativa verifica cada token propuesto contra el modelo principal, por lo que el drafter solo afecta a la velocidad. El autor reporta una tasa de aceptacion offline del 87,6 % en turnos de codigo agente retenidos (frente al 82,0 % del stock) y del 84,1 % en turnos reproducidos en vivo (frente al 82,1 %). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Aceleracion de decodificacion especulativa para Qwen4-35B-A3B en el motor Speedy (requiere `--spec 2` o superior).
- Borrador optimizado para texto en alfabeto latino y codigo mediante el subconjunto de vocabulario draft-vocab-q4-tok-latin.bin.
- Soporte de vocabulario completo de borrador si se omite `--mtp-draft-vocab`, recomendado para chino, japones y coreano.
- Enfoque en tareas de codigo, depuracion y sesiones agenticas con uso de herramientas.
- Verificacion de integridad mediante SHA-256 y fichero SHA256SUMS.
- No es un modelo generativo autonomo: no genera texto por si mismo, solo propone tokens candidatos que el modelo principal valida.

## Casos de uso

- Aceleracion de agentes de codigo en produccion: el drafter reduce la latencia de decodificacion en turnos de agente con respuestas cortas (ganancia reportada del 9,7 % en turnos reproducidos), manteniendo la misma calidad porque cada token se verifica contra el modelo principal.
- Asistentes de programacion interactivos: en sesiones de depuracion con muchas respuestas breves de codigo, el subconjunto de vocabulario latino y codigo abarata cada paso de borrado y mejora el throughput percibido.
- Recuperacion y respuesta en contexto largo: con 113K y 442K tokens de contexto se reportan ganancias del 6,4 % y 4,1 % respectivamente, util en tareas de recall sobre documentos extensos con Qwen4.
- Despliegue en hardware consumer: el autor valida el componente en dos RTX 3080 (20 GB + 10 GB) con el modelo principal cuantizado UD-Q4_K_XL, lo que permite acelerar inferencia local sin GPU de datacenter.
- Integracion automatica en pipelines Speedy: el setup de la familia Qwen4 descarga el repositorio con revision fijada y SHA-256 verificado, por lo que puede adoptarse sin cambios manuales en instalaciones existentes.
- Comparativas A/B de rendimiento: al diferir solo en `--mtp`, permite medir el impacto aislado del drafter frente al stock en el mismo build y preset.
- Uso multilingue con vocabulario completo: omitiendo `--mtp-draft-vocab` se obtiene el vocabulario de borrador completo, adecuado para texto en chino, japones o coreano.

## Benchmarks y rendimiento

Datos del autor (version 1.0 frente a stock; motor Speedy 0.6.9, preset Qwen4 1M, RTX 3080 20 GB + RTX 3080 10 GB, modelo principal Unsloth UD-Q4_K_XL):

| Carga de trabajo | Stock MTP | Este MTP + draft vocab | Ganancia |
|---|---|---|---|
| Turnos reales de agente de codigo (respuestas cortas) | 172,4 tok/s | 189,2 tok/s | +9,7 % |
| Recall + respuesta a 113K tokens de contexto | 137,0 tok/s | 145,8 tok/s | +6,4 % |
| Recall + respuesta a 442K tokens de contexto | 108,5 tok/s | 112,9 tok/s | +4,1 % |
| Mismo replay, Qwen4 abliterated (Mix-33G) | 180,9 tok/s | 201,8 tok/s | +11,6 % |

| Prueba de aceptacion | Stock MTP | Este MTP |
|---|---|---|
| Turnos agenticos retenidos (offline, teacher-forced) | 82,0 % | 87,6 % |
| Turnos reproducidos en vivo | 82,1 % | 84,1 % |

La version 1.1 reporta un +4,9 % adicional sobre turnos de agente de codigo reproducidos (218,1 / 218,8 frente a 208,4 / 208,1 tok/s), con aceptacion offline del 87,6 % y 81,2 % frente a 79,3 % con dos borradores. La velocidad de prefill no cambia y el recall en contexto largo fue 3/3 claves encontradas por ambos drafters a 113K y 442K. En una suite de 24 tareas de codigo y agentes ambos drafters pasan 24/24.

## Requisitos de hardware

- VRAM adicional del componente: el repositorio ocupa 4,0 GB; dense.bin y experts.bin suman aproximadamente 2,0 GB en disco.
- GPU recomendadas: el autor valida en RTX 3080 20 GB + RTX 3080 10 GB con el modelo principal cuantizado UD-Q4_K_XL; no se reportan datos en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, segun la validacion del autor con dos RTX 3080.
- Opciones de despliegue: motor Speedy de DevDock-AI (integracion automatica via setup de la familia Qwen4 o carga manual con `--mtp` y `--mtp-draft-vocab`); requiere `--spec 2` o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 189,2 tok/s en turnos cortos de codigo agente y 112,9 tok/s a 442K de contexto en el hardware citado; prefill sin cambios dentro del ruido.

## Comparativa con modelos similares

| Componente | Base | Tipo | Ganancia reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Speedy-MTP | Qwen/Qwen4-35B-A3B | Cabeza MTP afinada + draft vocab | +9,7 % turnos cortos; +6,4 % a 113K; +4,1 % a 442K | Apache-2.0 (MIT en ficheros DevDock-AI) | Hugging Face, integrado en Speedy |
| Drafter MTP stock de Qwen4 | Qwen/Qwen4-35B-A3B | Cabeza MTP original | Referencia (0 %) | Apache-2.0 | Incluido con Qwen4 / Speedy |
| Qwen4-35B-A3B-Speedy-MTP v1.0 | Qwen/Qwen4-35B-A3B | Version anterior del drafter | +4,9 % menos que v1.1 en turnos de agente | Apache-2.0 | Revision anterior del mismo repositorio |

No se dispone de datos de otros drafters especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El drafter no cambia lo que escribe el modelo mas alla de la variacion normal entre ejecuciones; no debe esperarse mejora de calidad, solo de velocidad.
- Las respuestas en prosa pueden ser aproximadamente un 3 % mas lentas en la version 1.1, segun el autor.
- El subconjunto draft-vocab-q4-tok-latin.bin esta optimizado para alfabeto latino y codigo; para chino, japones o coreano conviene omitir `--mtp-draft-vocab` y usar el vocabulario completo.
- Requiere el motor Speedy y `--spec 2` o superior; no es utilizable con otros runtimes segun la informacion disponible.
- Los benchmarks publicados corresponden a la version 1.0 y a un hardware concreto (dos RTX 3080); las ganancias pueden variar en otras configuraciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa es limitada.
- Licencia Apache-2.0 para el componente y MIT para los ficheros de DevDock-AI; el uso comercial esta permitido, pero debe respetarse la atribucion y la licencia del modelo base.
- No se detallan sesgos conocidos ni tasas de alucinacion del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevDock-AI/Qwen4-35B-A3B-Speedy-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Speedy: https://github.com/DevDock-AI/Speedy
- Organizacion DevDock-AI: https://github.com/DevDock-AI
