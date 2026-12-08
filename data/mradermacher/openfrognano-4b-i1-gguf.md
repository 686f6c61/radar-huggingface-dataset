# mradermacher/OpenFrogNano-4B-i1-GGUF

## Resumen

OpenFrogNano-4B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Tiiny/OpenFrogNano-4B, un modelo de aproximadamente 4.200 millones de parámetros (4.205.751.296 según los pesos en safetensors) orientado a tareas de agente de código y razonamiento multi-paso. La cuantización la ha realizado mradermacher, un perfil conocido en Hugging Face por generar versiones GGUF con calibración imatrix de modelos populares, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base se etiqueta con las familias qwen3_5 y se ha entrenado mediante técnicas de aprendizaje por refuerzo (DPPO, GRPO) según los tags de la model card, con un enfoque explícito hacia SWE-agent y coding-agent. Esto lo sitúa en la categoría de modelos pequeños especializados en resolución de tareas de ingeniería de software, donde el razonamiento estructurado y el uso de herramientas importan más que el conocimiento enciclopédico.

La relevancia de esta ficha radica en que ofrece un modelo de 4B con licencia Apache 2.0, cuantizado en múltiples niveles (desde IQ1_S de 1,6 GB hasta Q6_K de 3,6 GB), lo que facilita su despliegue local en entornos de desarrollo sin depender de infraestructura en la nube. La información publicada sobre el modelo base es escasa, por lo que varios apartados de esta ficha indican "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según tags de la model card); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix, i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | inglés (según campo language de la model card); no se detallan más idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base está en safetensors según los datos de parámetros |
| Tamano del repo | 54,3 GB (incluye todas las variantes de cuantización) |
| Modelo base | Tiiny/OpenFrogNano-4B |
| Cuantizador | mradermacher (imatrix/weighted) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia qwen3_5 según los tags de la model card, lo que sugiere una arquitectura transformer derivada de la línea Qwen 3.5, aunque no se detallan en la información disponible el número de capas, la dimensión oculta, el mecanismo de atención ni la longitud de contexto nativa. Los tags indican entrenamiento mediante aprendizaje por refuerzo con DPPO (probablemente una variante de PPO distribuido o con preferencias) y GRPO (Group Relative Policy Optimization), técnicas habituales para alinear modelos en tareas de razonamiento y agentes.

El énfasis declarado en SWE-agent y coding-agent indica que el entrenamiento se ha orientado a la resolución de issues de repositorios, uso de herramientas y razonamiento multi-paso sobre código. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de SFT previas al RL. La model card menciona que es un modelo de visión y que los ficheros mmproj, si existen, se encuentran en el repositorio estático (mradermacher/OpenFrogNano-4B-GGUF), aunque no se confirma la disponibilidad efectiva de capacidades multimodales.

La cuantización realizada por mradermacher emplea calibración imatrix (importance matrix), lo que mejora la calidad de las cuantizaciones de baja precisión respecto a las estáticas. Se ofrecen desde variantes extremas (IQ1_S, 1,6 GB) hasta Q6_K (3,6 GB), pasando por las recomendadas Q4_K_M (2,8 GB) y Q4_K_S (2,7 GB).

## Capacidades

- Generación de texto conversacional en inglés, según el campo language de la model card.
- Razonamiento multi-paso orientado a tareas de agente (tags swe-agent, coding-agent).
- Resolución de tareas de ingeniería de software: interpretación de issues, navegación de repositorios y generación de parches (según la orientación declarada del modelo base).
- Entrenamiento con aprendizaje por refuerzo (DPPO, GRPO), lo que sugiere capacidad de razonamiento estructurado y seguimiento de instrucciones complejas.
- Posible soporte de visión según la nota de la model card sobre mmproj; no confirmado en la información disponible.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos; no se declaran otros idiomas.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Agente de resolución de issues en repositorios: el modelo puede recibir un issue de GitHub junto con fragmentos del código y proponer un parche, aprovechando su entrenamiento orientado a SWE-agent para razonar sobre la estructura del proyecto y localizar los ficheros relevantes.
- Asistente de código en el IDE: integrado mediante llama.cpp u Ollama, puede completar funciones, explicar fragmentos y sugerir refactorizaciones en local, sin enviar código propietario a servicios externos gracias a su licencia Apache 2.0 y su tamaño de 4B.
- Automatización de revisiones de código en CI/CD: el modelo puede analizar diffs y generar comentarios de revisión o detectar patrones problemáticos, ejecutándose en runners con GPU modesta o incluso en CPU con cuantizaciones Q4.
- Generación de tests unitarios: a partir de una función o de un módulo, el modelo puede proponer casos de prueba, aprovechando su entrenamiento en tareas de código y su capacidad de razonamiento multi-paso para cubrir ramas condicionales.
- Prototipado de agentes multi-paso en investigación: al ser un modelo pequeño con entrenamiento RL explícito (GRPO, DPPO), resulta útil como banco de pruebas para estudiar dinámicas de agentes y recompensas sin el coste de modelos de mayor tamaño.
- Despliegue en entornos con recursos limitados: con cuantizaciones de 1,6 a 3,6 GB, puede ejecutarse en portátiles con GPU de 4-8 GB de VRAM o en CPU, lo que permite experimentar con agentes de código en estaciones de trabajo sin aceleradores dedicados.
- Educación y demostraciones de RL aplicado a código: su licencia permisiva y su tamaño permiten usarlo en cursos y talleres para ilustrar cómo un modelo de 4B entrenado con GRPO puede abordar tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, incluyendo overhead de contexto):
  - i1-IQ1_S / IQ1_M: ~1,6 GB de pesos, ~2-2,5 GB de VRAM en total.
  - i1-IQ2_XXS a IQ2_M: ~1,7-1,9 GB de pesos, ~2,5-3 GB de VRAM.
  - i1-IQ3_XXS a IQ3_M: ~2,0-2,3 GB de pesos, ~3-3,5 GB de VRAM.
  - i1-Q4_K_S / Q4_K_M (recomendadas): ~2,7-2,8 GB de pesos, ~3,5-4,5 GB de VRAM.
  - i1-Q5_K_M: ~3,2 GB de pesos, ~4,5-5 GB de VRAM.
  - i1-Q6_K: ~3,6 GB de pesos, ~5-5,5 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para cuantizaciones Q4-Q6; A100/H100 no son necesarias para este tamaño, aunque pueden usarse para servir múltiples instancias.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM usando cuantizaciones IQ3 o Q4; las variantes IQ1/IQ2 caben en 2-3 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; los tags indican endpoints_compatible. Para vLLM o TGI sería necesario usar el modelo base en safetensors, no las variantes GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenFrogNano-4B-i1-GGUF | 4,2B | no disponible | Apache 2.0 | GGUF (multiples quants) | Especializado en agentes de código; entrenamiento RL (DPPO, GRPO) |
| Qwen2.5-Coder-3B / 7B | 3B / 7B | 32K (serie Qwen2.5-Coder) | Apache 2.0 | safetensors, GGUF | Referencia en código de tamano similar; contexto documentado |
| CodeLlama-7B | 7B | 16K | Llama 2 (uso comercial con restricciones) | safetensors, GGUF | Modelo de código ampliamente usado, sin entrenamiento RL específico para agentes |
| DeepSeek-Coder-6.7B | 6,7B | 16K | DeepSeek License | safetensors, GGUF | Buen rendimiento en código; licencia con condiciones |

La comparación con Qwen2.5-Coder es la más directa por familia y licencia, aunque no se dispone de datos de benchmarks de OpenFrogNano-4B que permitan una comparación cuantitativa. Los datos de contexto de los modelos alternativos provienen de sus documentaciones públicas y pueden variar según la versión.

## Limitaciones y advertencias

- Información muy escasa sobre el modelo base: no se publican detalles de arquitectura, contexto, dataset ni benchmarks, lo que dificulta evaluar su calidad real frente a alternativas establecidas.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- Riesgo de alucinación: como todo modelo generativo, puede inventar APIs, funciones o rutas de ficheros; en tareas de código esto es especialmente crítico y requiere validación con tests.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base (Tiiny/OpenFrogNano-4B) por si hubiera restricciones adicionales no reflejadas en los metadatos.
- Cuantizaciones extremas (IQ1, IQ2): la propia model card advierte de calidad baja ("for the desperate", "very low quality"); no se recomiendan para producción.
- Capacidades multimodales inciertas: la nota sobre mmproj sugiere visión, pero no se confirma en el repositorio i1; verificar antes de asumir soporte de imágenes.
- Soporte de tool calling no confirmado: aunque el modelo esté orientado a agentes, no se documenta el formato de llamadas a herramientas.
- Fecha de creación del repositorio (2026-12-04) y número de likes (1) sugieren un modelo muy reciente y con poca validación comunitaria; usar con cautela en producción.
- El repositorio pesa 54,3 GB por incluir todas las cuantizaciones; descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face (cuantización i1): https://huggingface.co/mradermacher/OpenFrogNano-4B-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/OpenFrogNano-4B-GGUF
- Modelo base: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#OpenFrogNano-4B-i1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafo de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
