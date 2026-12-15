# mradermacher/Ling-3.0-tiny-Uncensored-i1-GGUF

## Resumen

Ling-3.0-tiny-Uncensored-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" (sin las capas de rechazo habituales) del modelo Ling-3.0-tiny. El modelo emplea una arquitectura híbrida de tipo MoE (mixture of experts) etiquetada como `bailing_hybrid`, con aproximadamente 7.893 millones de parámetros totales según los metadatos del Hub.

El propósito de esta publicación es ofrecer versiones cuantizadas con `imatrix` (importancia matricial) en un rango muy amplio de niveles de compresión, desde IQ1_S (1,9 GB) hasta Q6_K (6,6 GB), lo que permite ejecutar el modelo en hardware muy limitado, incluidas GPU de consumo y CPU. Al estar basado en una variante "uncensored", el modelo no aplica los filtros de rechazo típicos del modelo original, lo que lo hace relevante para investigadores que necesitan evaluar comportamientos sin restricciones o para aplicaciones donde los filtros del modelo base resultan demasiado restrictivos.

La licencia es MIT y el modelo está orientado a conversación en inglés (`conversational`, `en`). No se dispone de información detallada sobre la longitud de contexto, el proceso de entrenamiento ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE (etiqueta `bailing_hybrid`, `moe`) |
| Parametros totales | 7.893.392.800 (~7,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix, prefijo `i1-`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en bfloat16 |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como `bailing_hybrid` y `moe`, lo que indica un diseño híbrido con mezcla de expertos. Sin embargo, la model card no detalla la proporción de parámetros activos, el número de expertos, la composición del dataset de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta el número de tokens de entrenamiento.

La variante base (hletrd/Ling-3.0-tiny-Uncensored) es una versión "abliterated", es decir, se han modificado los pesos para eliminar la dirección de rechazo aprendida durante el ajuste, lo que reduce la tendencia del modelo a negarse a responder. Las cuantizaciones de mradermacher se han generado con `imatrix` (importancia matricial), una técnica que pondera los tensores según su importancia para preservar la calidad en niveles de compresión bajos; la model card indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamaño similar.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta a instrucciones sin los filtros de rechazo del modelo original (variante uncensored).
- Capacidad de ejecución en entornos con recursos limitados gracias a las cuantizaciones GGUF de bajo bit.
- Compatibilidad con endpoints y pipelines basados en `transformers` y `llama.cpp` (formato GGUF).
- Soporte de cuantización con `imatrix` para ajuste fino de calidad/tamaño.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin filtros de rechazo para analizar sesgos, riesgos y diferencias frente a la versión alineada.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 (2,3-4,2 GB) permiten ejecutar el modelo en GPU de 4-6 GB o en CPU con llama.cpp, útil para prototipos y pruebas locales.
- Generación de texto conversacional en inglés en entornos offline: con Q4_K_M (4,9 GB) se obtiene un equilibrio razonable entre calidad y velocidad para asistentes locales.
- Evaluación comparativa de cuantizaciones: la colección completa permite medir el impacto de cada nivel de cuantización en perplejidad y calidad de respuesta.
- Fine-tuning o destilación sobre el modelo base en bfloat16: el repositorio base permite partir de los pesos sin cuantizar para experimentos de ajuste.
- Aplicaciones donde los filtros del modelo original resultan demasiado restrictivos: redacción creativa, generación de contenido sensible en contextos controlados o simulaciones de diálogo.
- Integración en pipelines de `transformers` mediante los archivos GGUF y el soporte de `endpoints_compatible`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - IQ1_S: ~1,9 GB de pesos; ~3-4 GB de VRAM total con contexto moderado.
  - IQ2_M: ~2,8 GB de pesos; ~4-5 GB de VRAM.
  - IQ3_M: ~3,7 GB de pesos; ~5-6 GB de VRAM.
  - Q4_K_M: ~4,9 GB de pesos; ~6-7 GB de VRAM.
  - Q5_K_M: ~5,7 GB de pesos; ~7-8 GB de VRAM.
  - Q6_K: ~6,6 GB de pesos; ~8-9 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las cuantizaciones mayores; A100/H100 solo si se requiere el modelo en bfloat16 o alto throughput.
- Cabe en GPU de consumo: sí, desde cuantizaciones IQ2/IQ3 en GPU de 4-6 GB hasta Q6_K en GPU de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF limitado), TGI (no confirmado para GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas (parámetros activos, contexto, benchmarks y disponibilidad de modelos comparables no están documentados). Se indica "no disponible".

## Limitaciones y advertencias

- Variante "uncensored"/"abliterated": el modelo puede generar contenido que el modelo original rechazaría; requiere supervisión y filtros externos en producción.
- Sesgos conocidos: no documentados, pero al eliminar la dirección de rechazo pueden aflorar sesgos y contenidos dañinos del corpus de entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de ~8 B suelen presentar alucinaciones en tareas de conocimiento factual.
- Limitación de idioma: solo inglés según los metadatos; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no disponible; no se debe asumir una ventana larga sin verificación.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base es una variante uncensored y el usuario asume la responsabilidad sobre el contenido generado.
- Las cuantizaciones de muy bajo bit (IQ1/IQ2) degradan notablemente la calidad; la propia model card advierte que IQ1_S es "for the desperate".
- El repositorio ocupa 89,8 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- No se documenta soporte de tool calling ni agentes; no asumir estas capacidades en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ling-3.0-tiny-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Ling-3.0-tiny-Uncensored-GGUF
- Página de descargas: https://hf.tst.eu/model#Ling-3.0-tiny-Uncensored-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
