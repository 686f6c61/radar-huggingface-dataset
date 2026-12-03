# mradermacher/CIG-9B-IPR-i1-GGUF

## Resumen

CIG-9B-IPR-i1-GGUF es la versión cuantizada en formato GGUF del modelo Pictor-9B, desarrollado originalmente por CodeImageGen. Se trata de un modelo de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) especializado en generación de imágenes basada en código, concretamente mediante la síntesis de JavaScript que, al ejecutarse, produce una representación visual. La cuantización ha sido realizada por mradermacher utilizando técnicas de imatrix (importance matrix) para preservar la calidad del modelo original en cada nivel de compresión.

El modelo aborda un problema poco convencional: en lugar de generar píxeles directamente como los modelos de difusión (Stable Diffusion, Flux), Pictor produce código JavaScript que renderiza la imagen. Esto lo sitúa en la intersección entre modelos de lenguaje para código y sistemas de generación visual, con implicaciones interesantes para pipelines donde el resultado debe ser reproducible, editable o ejecutable en un navegador. La licencia Apache 2.0 facilita su uso comercial sin restricciones significativas.

Esta versión GGUF es relevante porque permite ejecutar un modelo de 9B en hardware de consumo mediante llama.cpp y herramientas compatibles, algo imposible con los pesos originales en safetensors completos. El repositorio incluye 22 variantes de cuantización desde Q2_K (4,1 GB) hasta Q6_K (7,7 GB), todas generadas con imatrix para mejorar la fidelidad respecto a cuantizaciones estáticas. El modelo está etiquetado únicamente para inglés y su pipeline declarado es text-to-image.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta en la información disponible) |
| Parámetros totales | 9.197.093.888 (~9,2B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más imatrix base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Pictor-9B más allá de su naturaleza transformer y su especialización en generación de imágenes basada en código. El modelo produce JavaScript como salida, lo que sugiere un entrenamiento orientado a la síntesis de código con un objetivo visual: el texto generado se ejecuta para renderizar la imagen final. No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución técnica de esta ficha concreta es la cuantización con imatrix realizada por mradermacher, que calcula una matriz de importancia a partir de datos de calibración para asignar bits de forma más eficiente a los pesos relevantes. El autor indica que las cuantizaciones IQ suelen superar a las Q de tamaño similar, y que i1-Q4_K_M es la opción recomendada por equilibrio entre velocidad y calidad. No se documentan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa, etc.) en la información disponible.

## Capacidades

- Generación de imágenes mediante síntesis de código JavaScript: el modelo produce código que, al ejecutarse, renderiza una representación visual.
- Generación de texto orientada a código (JavaScript) como formato de salida principal.
- Conversación: la etiqueta "conversational" sugiere soporte de interacción multi-turno, aunque no se detallan sus límites.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su integración en servicios de inferencia.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de ilustraciones reproducibles en pipelines web: el modelo produce JavaScript que puede ejecutarse directamente en un navegador para renderizar la imagen, lo que permite versionar el código generado en lugar de binarios de imagen.
- Prototipado rápido de gráficos vectoriales y visualizaciones: al generar código en lugar de píxeles, el resultado es editable y adaptable a distintos tamaños sin pérdida de calidad, útil en diseño de dashboards y mockups.
- Integración en entornos de desarrollo frontend: el código JavaScript generado puede incorporarse a aplicaciones web existentes, facilitando la creación de componentes visuales dinámicos sin dependencias de modelos de difusión.
- Educación y experimentación con modelos de código: investigadores pueden estudiar la relación entre generación de código y resultado visual usando las cuantizaciones ligeras (Q4_K_M, ~5,9 GB) en GPUs de consumo.
- Automatización de assets para documentación técnica: generar diagramas o esquemas simples a partir de descripciones textuales, ejecutando el JavaScript resultante en un entorno controlado.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF, el modelo puede ejecutarse con llama.cpp en hardware sin GPU dedicada de gama alta, útil para equipos que no pueden enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para i1-Q4_K_M (5,9 GB de pesos), 4-5 GB para cuantizaciones Q2/Q3, y 8-9 GB para Q6_K (7,7 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 24 GB para cuantizaciones medias y altas; A100 o H100 para servir múltiples instancias o usar el modelo base en safetensors.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con al menos 6-8 GB de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (mediante importación del GGUF), LM Studio, y servidores compatibles con endpoints según la etiqueta del repositorio. vLLM y TGI no soportan GGUF de forma nativa en el momento de redactar esta ficha.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| CIG-9B-IPR-i1-GGUF (este) | ~9,2B | No disponible | Generación de imagen vía código JS | Apache 2.0 | GGUF |
| CodeImageGen/Pictor-9B (base) | ~9,2B | No disponible | Generación de imagen vía código JS | Apache 2.0 | Safetensors |
| Modelos de difusión (p. ej. SDXL) | No comparable | No aplica | Generación de imagen vía píxeles | Varía | Safetensors/Diffusers |

La comparación directa con modelos de difusión no es homogénea: Pictor genera código ejecutable, no píxeles, lo que lo diferencia en flujo de trabajo, reproducibilidad y editabilidad. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como modelo generativo de código, puede producir JavaScript sintácticamente válido pero semánticamente incorrecto o inseguro; el código generado debe ejecutarse en entornos aislados (sandbox).
- Contexto: no se especifica la longitud de contexto, lo que impide planificar prompts largos con garantías.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Pictor-9B y de los datos de entrenamiento originales.
- Cuantización: las variantes Q2 y Q3 degradan la calidad; el autor recomienda Q4_K_M o superiores para producción.
- Seguridad: ejecutar código JavaScript generado por un modelo conlleva riesgos de seguridad (acceso a APIs del navegador, inyección); requiere sandboxing estricto.
- Documentación: la model card del repositorio cuantizado es escasa y no detalla arquitectura, entrenamiento ni evaluación; se recomienda consultar la ficha del modelo base.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/CIG-9B-IPR-i1-GGUF
- Modelo base Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/CIG-9B-IPR-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#CIG-9B-IPR-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
