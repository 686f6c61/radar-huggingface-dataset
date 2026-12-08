# Convergent-ch/Quasar-3.2-246M

## Resumen

Quasar-3.2-246M es un modelo de lenguaje de pequeno tamano (SLM) desarrollado por Convergent-ch, derivado mediante cuantizacion y ajuste del modelo base Andromeda-1. Con 245.928.960 parametros totales (aproximadamente 246M), se posiciona en la categoria de modelos ultraligeros orientados a generacion de texto, conversacion, matematicas, codigo y uso de herramientas (tool use). Su identificador sugiere una version 3.2 dentro de la familia Quasar, aunque no se dispone de informacion publica sobre versiones anteriores.

El modelo se distribuye en formatos safetensors y GGUF, lo que facilita su despliegue tanto en entornos de inferencia basados en transformers como en soluciones optimizadas para CPU y GPU de gama baja. Esta etiquetado como "small-language-model" y "convergent", lo que apunta a un enfoque de eficiencia computacional. Su licencia es propietaria ("andromeda-license") y el acceso esta restringido (gated), requiriendo la aceptacion de condiciones en Hugging Face.

La relevancia de este modelo radica en su tamano reducido, que permite ejecucion en hardware de consumo y escenarios con latencia estricta, aunque la ausencia de documentacion tecnica publica y de resultados de benchmarks limita significativamente su evaluacion rigurosa. El soporte declarado es unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "llama" sugiere familia transformer tipo Llama) |
| Parametros totales | 245.928.960 (~246M) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible (variantes no especificadas); safetensors en precision original no detallada |
| Idiomas soportados | en (ingles) |
| Licencia | andromeda-license (propietaria, acceso restringido) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo. La etiqueta "llama" en Hugging Face sugiere que emplea una arquitectura transformer de tipo Llama, pero no se confirma si se trata de un transformer denso convencional o de una variante con innovaciones como atencion lineal o decodificacion especulativa. El modelo base es Convergent-ch/Andromeda-1, sobre el cual Quasar-3.2-246M se ha derivado mediante cuantizacion (segun la etiqueta "base_model:quantized:Convergent-ch/Andromeda-1"), lo que indica que no se trata de un entrenamiento desde cero sino de una adaptacion o compresion del modelo original.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas especificas. La falta de una model card detallada impide verificar afirmaciones sobre capacidades declaradas en las etiquetas (math, code, tool-use).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico basico (segun etiqueta "math", sin datos de rendimiento).
- Generacion de codigo (segun etiqueta "code", sin datos de rendimiento).
- Uso de herramientas / function calling (segun etiqueta "tool-use", sin documentacion de formato).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multilingues: limitadas al ingles segun la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Clasificacion y etiquetado de texto en ingles: con 246M de parametros, el modelo puede ejecutarse en CPU o GPU de gama baja para tareas de clasificacion por lotes, aunque no se especifica si ha sido ajustado para ello.
- Generacion de respuestas cortas en chatbots de bajo coste: su tamano reducido permite desplegarlo en entornos con recursos limitados para conversaciones simples en ingles, siempre que se valide la calidad empiricamente.
- Prototipado rapido de pipelines de tool calling: las etiquetas indican soporte de uso de herramientas, lo que permitiria experimentar con integracion de funciones en entornos de desarrollo, aunque sin documentacion del formato exacto.
- Asistencia en tareas de codigo para autocompletado ligero: adecuado para entornos de desarrollo con restricciones de memoria, aunque la falta de benchmarks impide garantizar calidad en HumanEval o similares.
- Educacion y demostraciones: su licencia restringida y acceso gated limitan su uso en produccion, pero puede servir para fines academicos o de investigacion tras aceptar las condiciones.
- Inferencia en dispositivos edge: el formato GGUF y los 246M de parametros permiten ejecucion en hardware modesto (por ejemplo, Raspberry Pi o portatiles sin GPU dedicada) para tareas de generacion de texto en ingles.
- Filtrado y preprocesado de datos: puede emplearse para tareas auxiliares de generacion de texto en pipelines de datos, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP16 (246M x 2 bytes), ~0,25 GB en cuantizacion de 8 bits y ~0,15 GB en 4 bits, sin contar overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; tarjetas como GTX 1650, RTX 3050 o superiores son suficientes. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp / Ollama (GGUF), text-generation-inference (segun etiqueta), y endpoints compatibles.
- Latencia y throughput estimados: no disponibles. Por tamano, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quasar-3.2-246M | 246M | no disponible | andromeda-license (propietaria, gated) | Hugging Face (acceso restringido) |
| SmolLM-135M (HuggingFace) | 135M | 2K-8K (segun variante) | Apache 2.0 | Publico |
| Qwen2.5-0.5B | 494M | 32K | Apache 2.0 | Publico |
| TinyLlama-1.1B | 1.1B | 2K | Apache 2.0 | Publico |

La comparativa se basa en el tamano y la categoria (SLM); no se dispone de datos de rendimiento de Quasar-3.2-246M para comparar calidad. Los modelos alternativos citados tienen licencias permisivas y acceso abierto, a diferencia de Quasar-3.2-246M.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso en produccion.
- Licencia propietaria ("andromeda-license"): no se conocen los terminos exactos; es imprescindible revisarlos antes de cualquier uso comercial.
- Solo soporta ingles: no apto para aplicaciones en castellano u otros idiomas sin validacion adicional.
- Ausencia de model card detallada: no hay informacion sobre datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion: inherente a modelos de este tamano; la falta de benchmarks impide cuantificarlo.
- Capacidades declaradas (math, code, tool-use) no verificadas: las etiquetas no van acompanadas de documentacion ni ejemplos.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Sin resultados de benchmarks publicados: imposible comparar objetivamente con alternativas.
- Modelo derivado por cuantizacion: puede presentar degradacion respecto al modelo base Andromeda-1, no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-246M
- Modelo base: https://huggingface.co/Convergent-ch/Andromeda-1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
