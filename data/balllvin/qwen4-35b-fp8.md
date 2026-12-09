# balllvin/Qwen4-35B-FP8

## Resumen

Qwen4-35B-OBLITERATED-FP8 es una cuantización en FP8 (formato `F8_E4M3`) del modelo Qwen4-35B-A3B-OBLITERATED, publicada por el usuario balllvin. Se trata de un modelo multimodal de tipo image-text-to-text, con arquitectura MoE (mezcla de expertos) y orientado a tareas de conversación, razonamiento y uso agéntico. La cuantización se ha realizado mediante destilación consciente de la cuantización de horizonte largo (QAD), con inicialización AWQ-MSE y ajuste STE de escalas y códigos, pensada específicamente para el runtime Metal 4 del repositorio `Balllvin/qwen4-mac` y para vLLM.

El modelo base del que deriva es una variante "abliterated" (es decir, con los mecanismos de rechazo eliminados mediante edición de pesos), lo que lo hace adecuado para escenarios donde se requiere baja tasa de rechazo ante prompts sensibles, a costa de perder las salvaguardas de alineamiento del modelo original. La ficha del autor indica que se preservan los pesos base sin el adaptador `BS` (un adaptador LoRA de razonamiento de 32 de rango que mejora el rendimiento en tareas de código y terminal).

La relevancia de esta publicación radica en su enfoque de cuantización: no es un simple post-training quantization, sino un proceso de destilación con múltiples fases (incluyendo pulido DAgger de turnos profundos) para preservar el comportamiento del profesor BF16 en conversaciones de más de 200 turnos. El repositorio ocupa 58,8 GB y declara 55.964.637.075 parámetros totales en los safetensors, aunque la nomenclatura del modelo base sugiere 35B con 3B activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención QSA, según tags `qwen4_moe`; detalles de capas no disponibles |
| Parametros totales | 55.964.637.075 (dato real de safetensors); la nomenclatura del base indica 35B |
| Parametros activos | 3B (según nomenclatura `A3B` del modelo base) |
| Longitud de contexto | 262.144 tokens (según el comando de ejemplo `--max-context 262144`) |
| Tipos de cuantizacion | FP8 `F8_E4M3` per-channel `[out, 1]`; también existen variantes NVFP4 (W4A16) y BF16 del mismo autor |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); variantes MLX disponibles por separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con atención QSA (query-sparse attention, según la nomenclatura del autor) y un estado recurrente DeltaNet, tal como se desprende de la mención a "DeltaNet recurrent state in FP32" en las instrucciones de despliegue. El modelo incorpora además una tabla PLE de n-gramas de 13,4 GiB que puede transmitirse desde SSD, lo que sugiere un mecanismo de memoria externa o de expansión de vocabulario contextual. El modelo base es una variante abliterated de Qwen4-35B-A3B, sin adaptador BS.

El proceso de cuantización es el aspecto técnico más destacado: se empleó destilación consciente de la cuantización de horizonte largo (long-horizon QAD) con inicialización AWQ-MSE, barridos STE de escalas y códigos, y pulido DAgger de turnos profundos. El objetivo declarado es preservar la concordancia con el profesor BF16 en conversaciones de 101 a 200+ turnos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte declarado para conversaciones de más de 200 turnos.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que implica capacidades de visión.
- Razonamiento de múltiples pasos y uso agéntico, con benchmarks específicos de tareas de terminal (`UltraTerminal`) y trabajo en equipo de 2 agentes.
- Generación y edición de código, evaluada con la suite `bscode` PTC sobre 46 tareas held-out.
- Modo de esfuerzo configurable (`high` / `low` effort), que ajusta la profundidad de razonamiento.
- Baja tasa de rechazo ante prompts de seguridad (40/40 sin rechazos en el conjunto de prueba), consecuencia de la abliteración.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el uso agéntico y de terminal lo sugiere.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Automatización de tareas de terminal y DevOps: el modelo obtiene un 55,6% de pass@1 en UltraTerminal con esfuerzo alto, lo que lo hace adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell.
- Asistencia de código en producción: con un 61,6% de pass@1 en la suite bscode PTC sobre tareas held-out, puede integrarse en pipelines de revisión y generación de parches, aunque requiere validación humana por su naturaleza abliterated.
- Conversaciones de larga duración: su ventana de 262.144 tokens y el entrenamiento QAD para horizonte largo lo hacen apto para atención al cliente con historiales extensos o asistentes que mantienen contexto durante sesiones de más de 200 turnos.
- Razonamiento agéntico colaborativo: los benchmarks de trabajo en equipo de 2 agentes (80,6% pass@1) indican que puede orquestar subtareas entre múltiples instancias en flujos de automatización complejos.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios combinados con instrucciones textuales.
- Investigación sobre alineamiento y seguridad: su condición de abliterated y la documentación detallada de no-rechazo lo convierten en una herramienta para estudiar comportamientos sin salvaguardas en entornos controlados.
- Despliegue en Apple Silicon: la variante FP8 con caché KV NVFP4 y el runtime `qwen4-mac` permiten servir el modelo en un M5 Pro con 64 GB de memoria unificada, útil para desarrollo local sin GPU dedicada.

## Benchmarks y rendimiento

Los datos publicados comparan el modelo base con la variante BS (adaptador LoRA de razonamiento), no la cuantización FP8 frente al BF16. Los resultados de la comparación antes/después de la cuantización están pendientes de la fase 4 de evaluación.

| Suite / métrica | Base | BS (adaptador) |
|---|---:|---:|
| Overall pass@1 (high effort) | 61,6% | 76,8% (+15,2 pp) |
| Overall pass@1 (low effort) | 61,6% | 73,2% (+11,6 pp) |
| UltraTerminal pass@1 (high, 18 tareas) | 20,4% | 55,6% (+35,2 pp) |
| Trabajo en equipo 2 agentes pass@1 (18 tareas) | 46,3% | 80,6% (+34,3 pp) |
| Tokens medianos resueltos en UltraTerminal (high) | 6.006 | 3.771 (-37%) |
| Calidad de trayectoria (BS-D-1.0-Flash, 0-4) | 2,64 | 3,26 (+0,62) |
| No rechazo en prompts de seguridad (40 llamadas) | 40/40 | 40/40 |

No se han publicado resultados de benchmarks de la cuantización FP8 frente al profesor BF16 en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 58,8 GB en FP8, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos.
- En Apple Silicon: el autor documenta un despliegue funcional en un M5 Pro con 64 GB de memoria unificada, transmitiendo la tabla PLE de 13,4 GiB desde SSD con `--ple-memory 2G`.
- GPU dedicadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible; por tamaño, una RTX 4090 de 24 GB no puede alojar los pesos FP8 completos sin offloading.
- Opciones de despliegue: vLLM y el runtime propietario `Balllvin/qwen4-mac` para Metal 4. No se mencionan llama.cpp, Ollama ni TGI.
- Caché KV: soporta formato NVFP4 (`E2M1` con escalas FP8 `E4M3` por cada 16) y estado recurrente en FP32.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE multimodal de ~35B con 3B activos) ni resultados cruzados que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido eliminados, por lo que no aplica salvaguardas de alineamiento y puede generar contenido que el modelo original rechazaría.
- Solo inglés: la model card declara únicamente `en`, sin soporte multilingüe verificado.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; el modo de bajo rechazo puede aumentar la generación de afirmaciones no verificadas.
- Benchmarks de cuantización incompletos: la comparación antes/después de QAD está pendiente de la fase 4, por lo que no hay evidencia publicada de la pérdida de calidad frente al BF16.
- Licencia Apache 2.0: permite uso comercial, pero el carácter abliterated traslada al usuario la responsabilidad sobre el cumplimiento normativo y de seguridad.
- Dependencia de runtime: el despliegue documentado depende de `Balllvin/qwen4-mac` (Metal 4) y de vLLM; no hay garantía de compatibilidad con otras pilas de inferencia.
- Tabla PLE externa: requiere transmitir 13,4 GiB desde SSD, lo que puede afectar a la latencia en el arranque y en el primer token.
- Fecha de creación futura (2026-12-09): verificar la vigencia y procedencia de los artefactos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-FP8
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Runtime Metal 4: https://github.com/Balllvin/qwen4-mac
- Variante BS (adaptador LoRA): https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-BS
- Variante FP8-MLX: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-FP8-MLX
- Variante NVFP4: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-NVFP4
