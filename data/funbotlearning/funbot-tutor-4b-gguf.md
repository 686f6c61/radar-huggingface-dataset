# funbotlearning/funbot-tutor-4b-gguf

## Resumen

Funbot Tutor 4B es un modelo de lenguaje de 4.326 millones de parámetros (4,3B) especializado en tutoría educativa para estudiantes de primaria y secundaria (K-12). Lo desarrolla Funbot Learning y deriva de un ajuste fino QLoRA sobre Qwen/Qwen3.5-4B, el modelo base de la familia Qwen 3.5 de Alibaba Cloud. Su propósito no es responder preguntas de forma directa, sino guiar al estudiante mediante preguntas y pistas para que llegue a la solución por sí mismo, evitando entregar deberes resueltos.

El modelo se distribuye exclusivamente como archivo GGUF cuantizado en Q4_K_M, pensado para ejecutarse en local mediante llama.cpp o dentro de la aplicación de escritorio Funbot, que aporta el system prompt, las comprobaciones de seguridad y el contexto de la lección. Esto lo convierte en una opción de privacidad por diseño: los datos del menor no salen del ordenador de la familia.

Es relevante ahora porque demuestra el patrón de modelos pequeños, cuantizados y verticales para tareas concretas, desplegables en hardware de consumo. No obstante, la información pública disponible es escasa: no hay benchmarks publicados ni datos detallados sobre la composición del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles de atención y capas no disponibles) |
| Parámetros totales | 4.326.350.848 (4,3B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; la longitud máxima de secuencia usada en entrenamiento fue 4096 tokens |
| Tipos de cuantización | GGUF Q4_K_M (única variante publicada en el repo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `funbot-tutor-4b-Q4_K_M.gguf`, 2.783.446.432 bytes / 2,592 GiB) |
| Método de ajuste | QLoRA (rango 16, alpha 16), adaptadores fusionados en los pesos base |
| Runtime previsto | llama.cpp y la app de escritorio Funbot |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen3.5-4B, aunque la model card no detalla aspectos como el tipo de atención, el número de capas o la composición del tokenizador. El ajuste se realizó mediante QLoRA con rango 16 y alpha 16 durante 3 épocas, con una longitud máxima de secuencia de 4096 tokens, sobre una mezcla de conversaciones de tutoría propia de Funbot ("Funbot teaching mix"). Posteriormente los adaptadores se fusionaron en los pesos base y el resultado se exportó a GGUF Q4_K_M.

No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá del ajuste de comportamiento (coaching socrático) y del empaquetado cuantizado para inferencia local. El SHA-256 del archivo GGUF está publicado, lo que permite verificar la integridad de la descarga.

## Capacidades

- Generación de texto conversacional orientada a tutoría educativa (K-12).
- Coaching socrático: formula preguntas guía y pistas en lugar de dar respuestas finales.
- Conversaciones multi-turno dentro del contexto de una lección (hasta 4096 tokens en entrenamiento).
- Ejecución local y privada en el ordenador del usuario mediante llama.cpp.
- Integración con la app Funbot, que aporta system prompt, controles de seguridad y contexto de lección.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline de text-generation.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Tutoría de deberes en el hogar: el modelo guía al estudiante con preguntas y pistas paso a paso, de modo que el alumno complete el ejercicio por sí mismo; encaja porque su ajuste está orientado precisamente a no entregar respuestas acabadas.
- Refuerzo de matemáticas y ciencias en primaria y secundaria: puede descomponer un problema en subpreguntas y verificar la comprensión del alumno antes de avanzar.
- Aplicación educativa de escritorio con privacidad: al ejecutarse en local vía llama.cpp, permite desplegar un tutor sin enviar datos del menor a la nube, algo crítico en entornos familiares y escolares.
- Evaluación de modelos de tutoría: sirve como referencia para comparar comportamientos de coaching socrático frente a asistentes generalistas en tareas educativas.
- Prototipado de asistentes de estudio: desarrolladores pueden integrarlo en demos o pipelines de investigación sobre diálogo educativo usando llama.cpp.
- Soporte a docentes para generar guiones de preguntas: puede producir secuencias de pistas y preguntas guía que el profesor revise y adapte antes de usarlas en clase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye mediciones de velocidad en una máquina de prueba (RTX 3080 10 GB, Ryzen 9 5900X, 12 hilos, llama.cpp b12343 Vulkan, `llama-bench` pp256/tg64, 2 repeticiones):

| Configuración | Generación (tokens/s) | Procesamiento de prompt (tokens/s) |
|---|---|---|
| GPU completa (`ngl 99`) | 138,2 | 4515,5 |
| Solo CPU (`ngl 0`) | 7,4 | no disponible |

Estos datos provienen de un único equipo y no constituyen un requisito de hardware.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 2,592 GiB, por lo que la inferencia completa en GPU requiere aproximadamente 3 GB de VRAM (pesos más overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para offload completo; la prueba del autor usa una RTX 3080 de 10 GB. GPU de datacenter (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 3080 o superiores con holgura.
- Opciones de despliegue: llama.cpp (runtime previsto), la app Funbot y cualquier herramienta compatible con GGUF (Ollama, LM Studio, etc., aunque no se citan explícitamente en la model card).
- Latencia y throughput: 138,2 tokens/s de generación con offload completo en RTX 3080; 7,4 tokens/s en CPU pura. El procesamiento de prompt alcanza 4515,5 tokens/s en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Funbot Tutor 4B | 4,3B | no disponible (entrenado a 4096) | Apache-2.0 | Tutoría K-12 socrática | GGUF Q4_K_M |
| Qwen3.5-4B (base) | 4,3B | no disponible | Apache-2.0 | Asistente generalista | Pesos completos y cuantizaciones |
| Modelos de tutoría de 3-7B de la comunidad | variable | variable | variable | Educación | Variable |

La comparación directa con alternativas específicas de tutoría no está disponible en la información proporcionada. Frente a su modelo base, Funbot Tutor 4B sacrifica generalidad a cambio de un comportamiento de coaching más consistente, pero solo se distribuye en una cuantización de 4 bits, lo que reduce la calidad respecto a los pesos fusionados en precisión completa.

## Limitaciones y advertencias

- Al ser un GGUF de 4 bits, la calidad es inferior a la de los pesos fusionados en precisión completa.
- Puede ser inexacto, saltarse pasos o desviarse del tema; no es un profesor ni un evaluador, y se recomienda supervisión de un adulto o docente.
- Está entrenado como tutor, no como asistente de propósito general; su comportamiento fuera del prompt de la app Funbot puede diferir notablemente.
- Las garantías de seguridad y de comportamiento dependen en parte del system prompt y de las comprobaciones de la app Funbot; usar el GGUF en crudo puede producir resultados distintos.
- Solo soporta inglés según la model card; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en contexto educativo.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar la licencia y la model card del modelo base Qwen3.5-4B antes de redistribuir.
- No hay benchmarks publicados que permitan validar su calidad pedagógica de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/funbotlearning/funbot-tutor-4b-gguf
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor: https://huggingface.co/funbotlearning
- Colaborador: https://huggingface.co/zernon916
