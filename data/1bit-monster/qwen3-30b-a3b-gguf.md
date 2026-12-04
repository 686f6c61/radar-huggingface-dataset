# 1bit-MONSTER/Qwen3-30B-A3B-GGUF

## Resumen

Qwen3-30B-A3B-GGUF es un repositorio espejo del cuantizado oficial Q4_K_M que Qwen publicó para su modelo Qwen3-30B-A3B, un transformer de tipo mezcla de expertos (MoE) con 30.532 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El repositorio lo mantiene el usuario 1bit-MONSTER, que no ha recuantizado ni convertido los pesos: redistribuye los bytes originales de Qwen en la revisión e4d4bafdfb96a411a163846265362aceb0b9c63a y añade mediciones de rendimiento propias sobre hardware Strix Halo.

El interés de esta ficha es doble. Por un lado, documenta el comportamiento real de un GGUF Q4_K_M de un MoE de 30B en un motor de inferencia concreto (1bit engine), con cifras de throughput medidas. Por otro lado, el propio autor advierte de que la calidad de esta cuantización queda por debajo de su umbral interno: 87,5 % de coincidencia en top-1 y KLD media de 0,0968 frente al BF16 del modelo base, medido sobre 16 fragmentos de 512 tokens de wikitext-2 en CPU. Su criterio para una cuantización publicitada es del 95 %.

La relevancia práctica es que permite ejecutar un MoE de 30B con solo ~3B de parámetros activos en hardware de consumo, a costa de una pérdida de fidelidad medible. Para producción con requisitos de calidad conviene subir a Q8_0 o formatos mayores, como recomienda el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen3-30B-A3B |
| Parametros totales | 30.532.122.624 |
| Parametros activos | ~3B (según descripción del autor: "30B-total, ~3B-active MoE") |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (único archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`Qwen3-30B-A3B-Q4_K_M.gguf`); repo de 18,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-30B-A3B, un transformer con arquitectura de mezcla de expertos en el que cada token activa una fracción reducida de los 30.532 millones de parámetros totales (~3B activos). Esta configuración permite un coste computacional por token comparable a un modelo denso de ~3B, manteniendo la capacidad de representación de un modelo mucho mayor. El repositorio no aporta detalles sobre el dataset de entrenamiento, el número de tokens vistos ni las fases de alineación (RLHF/DPO) del modelo original; esa información corresponde a la model card de Qwen/Qwen3-30B-A3B.

La contribución técnica de este repositorio es la cuantización Q4_K_M y su evaluación. El autor reporta una comparación contra el BF16 del modelo base usando 16 fragmentos de 512 tokens de wikitext-2, ejecutada en CPU el 2026-11-29: 87,5 % de coincidencia en top-1 y KLD media de 0,0968. No se documentan innovaciones arquitectónicas adicionales ni modificaciones sobre los pesos originales; el proceso es un re-host sin recuantización.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y `endpoints_compatible`, lo que sugiere uso en APIs compatibles con endpoints de chat.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3-30B-A3B; no se detallan en la información disponible.
- Generación de código: no confirmado explícitamente en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Modo thinking: no disponible en la información proporcionada.
- Visión o audio: no disponible; el modelo base es de texto.

## Casos de uso

- Despliegue en hardware de consumo con presupuesto de VRAM ajustado: al ser un MoE con ~3B activos y un archivo Q4_K_M de 18,6 GB, permite servir un modelo de 30B totales en una única GPU de gama alta de consumo o en equipos con memoria unificada, aceptando la pérdida de calidad medida.
- Prototipado rápido de aplicaciones conversacionales: la etiqueta `endpoints_compatible` facilita integrarlo tras una API compatible con OpenAI para validar flujos de chat antes de migrar a una cuantización superior.
- Evaluación comparativa de cuantizaciones: sirve como referencia práctica para medir el impacto de Q4_K_M frente a Q8_0 en tareas de generación, usando la metodología de KLD y top-1 que documenta el autor.
- Inferencia en CPU o entornos sin GPU dedicada: el formato GGUF y las mediciones del autor en CPU para la evaluación de calidad lo hacen adecuado para entornos donde no hay acelerador disponible, con throughput reducido.
- Experimentación con motores de inferencia alternativos: el repositorio está pensado para el 1bit engine (`1bit serve -m ... --device hrx`), lo que permite comparar su rendimiento con llama.cpp u otros backends sobre el mismo archivo.
- Investigación sobre eficiencia de MoE: útil para estudiar cómo se comporta un modelo de 30B totales y ~3B activos en términos de latencia y calidad bajo cuantización de 4 bits en escenarios de investigación académica.
- Base para pipelines de generación de texto a gran escala con coste controlado: el bajo número de parámetros activos reduce el coste por token frente a un denso de 30B, siempre que la calidad de Q4_K_M sea aceptable para la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad de la cuantización y de throughput:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 87,5 % | 16 × 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0968 | Mismas condiciones |
| Umbral de calidad del autor | 95 % top-1 | Criterio interno para cuantizaciones publicitadas |
| pp512 (prefill) | 1230 tok/s | Strix Halo, backend Vulkan, medido en 2026-09 |
| tg128 (generación) | 76,7 tok/s | Strix Halo, backend Vulkan, medido en 2026-09 |

Nota: el autor indica que el backend Vulkan fue eliminado del motor y que las cifras sobre la ruta HRX GPU están pendientes de remedición.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 18,6 GB, por lo que se necesita al menos esa cantidad de memoria más overhead de contexto y caché KV; una estimación práctica ronda los 20-24 GB para contextos moderados.
- GPU recomendadas: no se especifican en la información proporcionada. Las mediciones del autor se realizaron en un equipo Strix Halo (memoria unificada) con backend Vulkan.
- ¿Cabe en GPU de consumo? Con 18,6 GB de pesos, encaja en GPUs de 24 GB (por ejemplo, RTX 4090) y en equipos con memoria unificada de 32 GB o más; no cabe en GPUs de 8-16 GB sin offloading parcial a RAM.
- Opciones de despliegue: el autor documenta el 1bit engine (`1bit serve -m Qwen3-30B-A3B-Q4_K_M.gguf --device hrx`); al ser un GGUF estándar, es compatible con llama.cpp y, previsiblemente, con Ollama; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: 1230 tok/s en prefill (pp512) y 76,7 tok/s en generación (tg128) sobre Strix Halo con Vulkan, medidos en 2026-09. No hay cifras para la ruta HRX GPU ni para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-GGUF (este repo, Q4_K_M) | 30,5B / ~3B | no disponible | Apache 2.0 | GGUF, 18,6 GB | 87,5 % top-1 vs BF16; 76,7 tok/s tg128 en Strix Halo |
| Qwen/Qwen3-30B-A3B (BF16) | 30,5B / ~3B | no disponible | Apache 2.0 | Pesos originales en Hugging Face | Referencia de calidad; requiere mucha más memoria |
| Qwen/Qwen3-30B-A3B-GGUF (oficial) | 30,5B / ~3B | no disponible | Apache 2.0 | GGUF oficial de Qwen | Fuente original de los bytes redistribuidos aquí |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con alternativas de la misma categoría; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: 87,5 % de coincidencia top-1 frente al 95 % que el autor considera aceptable para una cuantización publicitada. Para producción con requisitos de fidelidad, usar Q8_0 o superior.
- Riesgo de divergencia acumulada: la KLD media de 0,0968 indica que las distribuciones de probabilidad se desvían del BF16, lo que puede amplificar errores en generaciones largas o tareas de razonamiento.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan del modelo base Qwen3-30B-A3B.
- Riesgo de alucinación: no cuantificado en la información disponible; previsiblemente similar al del modelo base, con posible incremento por la cuantización de 4 bits.
- Limitaciones de contexto e idioma: no se declaran en el repositorio; la longitud de contexto y los idiomas soportados no están disponibles.
- Licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base. No se imponen restricciones adicionales en el repositorio.
- Caveat de rendimiento: las cifras de throughput corresponden a un backend (Vulkan) que el autor ya ha eliminado de su motor; las mediciones sobre la ruta HRX GPU están pendientes, por lo que no deben tomarse como representativas del estado actual.
- Repositorio con muy poca tracción: 640 descargas y 0 likes en la fecha de consulta, lo que reduce la validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF
- Revisión de origen citada por el autor: Qwen/Qwen3-30B-A3B-GGUF@e4d4bafdfb96a411a163846265362aceb0b9c63a
- Motor de inferencia del autor: https://github.com/1bit-MONSTER/engine
- Familias de modelos del autor: https://huggingface.co/1bit-MONSTER#families
