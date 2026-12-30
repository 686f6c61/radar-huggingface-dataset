# AXERA-TECH/MedGemma-2-26B-A4B-it-AX8860-llama.cpp

## Resumen

AXERA-TECH/MedGemma-2-26B-A4B-it-AX8860-llama.cpp es una adaptación y empaquetado del modelo médico multimodal MedGemma-2-26B-A4B-it de Google para su ejecución en los SoC con NPU de la serie AX8860 y AX8860P de Axera, usando llama.cpp con el backend ggml-axera. No es un modelo nuevo: es la conversión del MoE médico de 25,23B de parámetros (unos 4B activos) a GGUF con cuantización dinámica mixta y binarios ARM64 listos para correr en placa.

El modelo resuelve un problema de despliegue: llevar un modelo médico bilingüe inglés/chino con capacidad de visión a un dispositivo embebido (edge) con 32-48 GiB de CMM y un NPU de 4 núcleos, sin GPU dedicada y sin retorno a CPU. Es relevante porque demuestra la ejecución 100% en NPU de una arquitectura MoE multimodal con ventana de contexto de 32K y hasta 1120 tokens de imagen (1632×1632), con throughput medido de 48,4 tok/s en decode y 141 tok/s agregados con 8 sesiones concurrentes.

El paquete incluye el GGUF principal (15,84 GiB), el proyector visual BF16 (1,11 GiB), los ejecutables de llama.cpp compilados para AX8860 y scripts de arranque y benchmark. Se distribuye bajo los términos Health AI Developer Foundations de Google, con uso restringido a investigación y desarrollo en IA médica, no a diagnóstico clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE basado en Gemma 4 (30 capas: 25 de atención de ventana deslizante SWA-1024 y 5 de atención global; 128 expertos con top-8 y FFN denso compartido en paralelo) con codificador visual gemma4v de 27 capas |
| Parámetros totales | 25.233.142.046 (~25,23B) |
| Parámetros activos | ~4B (A4B en la nomenclatura del modelo) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de servidor concurrente (`-c 32768`); ventana deslizante de 1024 en 25 de las 30 capas |
| Tipos de cuantización | GGUF dinámico Q4_K_XL: capas densas y vocabulario en 8-bit (MXFP8 en NPU) y expertos MoE en 4-bit (NVFP4 en NPU); proyector visual en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe según metadatos |
| Licencia | Health AI Developer Foundations Terms of Use (`license: other`) |
| Formato de pesos | GGUF (llama.cpp); ejecutables ARM64 en `bin/` |

## Arquitectura y entrenamiento

La arquitectura corresponde a MedGemma-2-26B-A4B-it: un modelo de mezcla de expertos con 30 capas en el que 25 capas utilizan atención de ventana deslizante con ventana de 1024 tokens y 5 capas mantienen atención global completa. El bloque MoE contiene 128 expertos con enrutamiento top-8 y un FFN denso compartido ejecutado en paralelo, lo que da 25,23B de parámetros totales con aproximadamente 4B activos por token. El componente multimodal es un codificador visual gemma4v de 27 capas que se suministra como proyector `mmproj-BF16.gguf` y acepta hasta 1120 tokens de imagen, correspondientes a resoluciones de hasta 1632×1632.

La cuantización Q4_K_XL es mixta e intencionadamente conservadora en las capas críticas: mantiene las capas densas, la atención y el vocabulario en 8 bits para preservar la fidelidad del razonamiento médico, y comprime los expertos MoE a 4 bits, que son los que dominan el coste de memoria. En el NPU de Axera ese esquema se mapea a MXFP8 para las capas densas y NVFP4 para los expertos. No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento clínico en inglés y chino, orientado a dominios médicos.
- Comprensión de imagen en modalidad image-text-to-text con hasta 1120 tokens de imagen (1632×1632), incluyendo lectura de hallazgos visuales en imágenes de alta resolución.
- Servicio conversacional con soporte de plantilla Jinja (`--jinja`) para chat multi-turno.
- API compatible con OpenAI (`/v1/chat/completions`) mediante `llama-server`, con capacidad de servir hasta 8 peticiones concurrentes.
- Ejecución de inferencia 100% en NPU sin retorno a CPU en los escenarios medidos (texto y visión).
- Modo de análisis rápido de imagen (280 tokens) y modo HD (1120 tokens) seleccionables.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni uso en agentes.

## Casos de uso

- Asistente de preguntas y respuestas médicas bilingües (en/zh) en un dispositivo local: el modelo responde consultas clínicas con un contexto de hasta 32K tokens y tolera historiales largos sin salir del equipo, lo que resulta adecuado para entornos con restricciones de privacidad.
- Análisis descriptivo de imágenes médicas en el punto de atención: con el proyector gemma4v a 1120 tokens se pueden procesar imágenes de 1632×1632 para descripción de hallazgos, a un coste de TTFT de 56,24 s en placa y 40,4 tok/s de decode posterior.
- Apoyo a documentación clínica y resumen de historiales: procesando lotes de hasta 2048 tokens en prefill (3278,67 tok/s medidos) el modelo puede digerir notas clínicas extensas y devolver resúmenes estructurados.
- Servicio multiusuario de bajo coste en hardware embebido: `llama-server -np 8 -c 32768` sostiene 8 sesiones concurrentes con 141,0 tok/s agregados y un pico de 23,21 GiB de CMM, adecuado para un nodo edge compartido.
- Prototipado de pipelines de IA sanitaria sin GPU: los binarios ARM64 y los scripts `run.sh`/`bench.sh` permiten validar prompts, plantillas y latencias en una placa AX8860P antes de portar el flujo a infraestructura mayor.
- Evaluación de modelos médicos multimodales en laboratorio: `llama-mtmd-cli` con `IMG_MAX_TOK=1120` permite comparar respuestas sobre un conjunto de imágenes de referencia con latencias reproducibles (TTFT de 8,04 s en modo 280 frente a 13,24 s en modo 1120).
- Investigación y docencia sobre cuantización Mixta en MoE sobre NPU: el paquete expone la separación 8-bit en capas densas y 4-bit en expertos, útil para estudiar efectos de la cuantización sobre fidelidad en tareas médicas.

## Benchmarks y rendimiento

Datos medidos en placa AX8860P (48 GiB CMM, 4 núcleos NPU), build `2c833225c`, en caliente:

| Prueba | Resultado | Memoria CMM | Condiciones |
|---|---|---|---|
| Prefill `pp512` | 2.020,44 ± 26,99 tok/s | 15,3-15,4 GiB | `-ngl 99 -fa 1 -b 2048 -ub 2048 -r 3` |
| Prefill `pp2048` | 3.278,67 ± 119,97 tok/s | 15,3-15,4 GiB | 100% NPU, sin retorno a CPU |
| Decode `tg128` | 48,41 ± 0,05 tok/s | 15,3-15,4 GiB | Texto puro |
| Concurrencia B=1 | 39,7 tok/s (agregado) | — | `llama-server -np 8 -c 32768` |
| Concurrencia B=2 | 59,2 tok/s (agregado) | — | 29,6 tok/s por sesión |
| Concurrencia B=4 | 98,1 tok/s (agregado) | — | 24,5 tok/s por sesión |
| Concurrencia B=8 | 141,0 tok/s (agregado) | 23,21 GiB pico | 17,6 tok/s por sesión |
| Prefill 8 × 512 | 2.829,4 tok/s (wall) | — | 1.448 ms por lote |
| Visión, 280 tokens de imagen | ViT 1,14 s; TTFT 8,04 s | 21,94 GiB | Decode posterior 41,0 tok/s |
| Visión, 1120 tokens de imagen | ViT ~2,7 s; TTFT 13,24 s | 23,47 GiB | Decode posterior 40,8 tok/s |
| Visión 1632×1632 (1089 tokens imagen) | TTFT 56,24 s | 23,47 GiB | Decode posterior 40,4 tok/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son medidas de rendimiento de inferencia, no de calidad.

## Requisitos de hardware

- Hardware objetivo: placa Axera AX8860 o AX8860P con 32 QiB o 48 GiB de CMM recomendados (la configuración medida es 48 GiB).
- Almacenamiento: aproximadamente 17,1 GiB para modelo principal (15,84 GiB), proyector visual (1,11 GiB) y ejecutables.
- Consumo de memoria en inferencia de texto: 15,3-15,4 GiB de CMM.
- Consumo en visión y concurrencia: hasta 23,47 GiB de CMM en imágenes HD y 23,21 GiB de pico con 8 sesiones; el RSS del host es de solo 0,55 GiB (VmHWM 1,32 GiB).
- No está pensado para GPU de consumo (RTX 4090, etc.); los binarios incluidos son ARM64 para AX8860. Para ejecutar el GGUF en GPU sería necesario un runtime llama.cpp genérico y un proyector compatible, no incluido en este repositorio.
- Opciones de despliegue: `llama-server` (API OpenAI y WebUI), `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity`, todos bajo llama.cpp + ggml-axera, con scripts `run.sh` y `bench.sh`.
- Latencia y throughput estimados: ver tabla de benchmarks; en texto puro, 48,41 tok/s de decode y hasta 3.278,67 tok/s de prefill; en visión HD, TTFT de 13,24 s para 1120 tokens de imagen.
- Dependencias: bibliotecas del sistema en placa (`/soc/lib`); los scripts configuran `LD_LIBRARY_PATH` y deben invocarse con `sh` porque los archivos descargados carecen de permiso de ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXERA-TECH/MedGemma-2-26B-A4B-it-AX8860-llama.cpp | 25,23B totales / ~4B activos | 32K (SWA-1024 en 25 capas) | Texto + imagen | HAI-DEF (`other`) | GGUF + binarios ARM64 AX8860 |
| google/medgemma-2-26B-A4B-it | 25,23B totales / ~4B activos | No disponible en la información | Texto + imagen | HAI-DEF | Pesos originales (no detallado) |
| unsloth/medgemma-2-26B-A4B-it-GGUF | 25,23B totales / ~4B activos | No disponible en la información | Texto + imagen | HAI-DEF | GGUF de propósito general |
| Otros modelos médicos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia práctica entre las tres variantes es el destino de ejecución: el paquete de AXERA añade binarios y cuantización mixta optimizada para el NPU AX8860, mientras que el GGUF de unsloth está orientado a runtimes genéricos. No hay datos públicos de benchmarks de calidad en la información proporcionada para comparar el rendimiento de los tres.

## Limitaciones y advertencias

- Uso restringido: el modelo está bajo Health AI Developer Foundations Terms of Use; queda expresamente prohibido usarlo para diagnóstico clínico, decisión terapéutica o cualquier decisión directa sobre pacientes. Solo está autorizado para investigación, desarrollo y evaluación de IA médica.
- Riesgo de alucinación: la propia model card advierte de que las salidas pueden contener errores, omisiones o invenciones, y exige verificación independiente por personal sanitario cualificado.
- Sin datos de evaluación de calidad: no se publican resultados de benchmarks médicos ni de seguridad clínica en la información disponible, por lo que no es posible cuantificar su fiabilidad.
- Cobertura idiomática limitada: los idiomas declarados son inglés y chino; el castellano no está listado, por lo que su comportamiento en español no está garantizado.
- Acoplamiento al hardware: los ejecutables incluidos son específicos para AX8860/AX8860P ARM64; el repositorio no proporciona binarios para x86 ni para GPU, lo que limita la portabilidad.
- Restricciones de memoria: 32 GiB de CMM es el mínimo práctico si se quiere visión HD y concurrencia; con 8 sesiones y visión simultánea el margen es reducido.
- Latencia alta en visión de alta resolución: el TTFT de 56,24 s con 1632×1632 lo descarta para flujos interactivos en tiempo real con imágenes grandes.
- Aspecto operativo: es necesario detener el servicio con SIGINT para liberar recursos del NPU y la memoria CMM; los scripts de descarga no traen permisos de ejecución y deben lanzarse con `sh`.
- Advertencia de cuantización: la búsqueda de 4-bit en los expertos MoE es una decisión de ingeniería que puede afectar a la precisión en casos límite; no se documentan evaluaciones comparativas frente al modelo en BF16.

## Enlaces

- Repositorio del modelo: https://huggingface.co/AXERA-TECH/MedGemma-2-26B-A4B-it-AX8860-llama.cpp
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- GGUF de referencia: https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF
- Términos de uso de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
