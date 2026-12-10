# epfl-dlab/zip2zip-pp-Phi-3.5-mini-instruct

## Resumen

zip2zip-pp-Phi-3.5-mini-instruct es un checkpoint de investigación publicado por el laboratorio epfl-dlab (EPFL, Suiza) que aplica la técnica Zip2Zip++ de tokenización adaptativa sobre el modelo base microsoft/Phi-3.5-mini-instruct. No es un modelo nuevo entrenado desde cero, sino un ajuste fino del Phi-3.5-mini que modifica el vocabulario efectivo para comprimir secuencias de tokens frecuentes en tokens únicos, reduciendo la longitud de las secuencias de entrada y salida. Corresponde al paso de entrenamiento 8000.

El modelo resuelve el problema de la ineficiencia de los tokenizadores estáticos: en lugar de tokenizar siempre con el mismo vocabulario fijo, Zip2Zip++ aprende a fusionar secuencias de tokens en tokens compuestos de forma dinámica. Esto puede reducir el número de tokens necesarios para representar texto y, por tanto, el coste computacional y la latencia en inferencia. Es relevante para investigadores que trabajan en eficiencia de tokenización y compresión de contexto, no tanto para uso productivo general.

El repositorio (25,9 GB) mantiene en la rama `main` el checkpoint de entrenamiento original y en la rama `hf` la exportación autocontenida para inferencia con la librería zip2zip. La licencia es MIT, heredada del modelo base. No se dispone de información sobre idiomas soportados más allá de los del Phi-3.5-mini original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Phi-3.5-mini-instruct) con tokenización adaptativa Zip2Zip++ |
| Parámetros totales | no disponible (heredados de Phi-3.5-mini-instruct, ~3.8B según el modelo base; no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la información proporcionada) |
| Tipos de cuantización | no disponible (la exportación usa `dtype="auto"`; no se documentan cuantizaciones específicas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoint de entrenamiento en `main`; exportación para inferencia en `hf` (formato no especificado; librería zip2zip, no safetensors/GGUF estándar) |
| Librería de inferencia | zip2zip >= 0.2.0 |
| Paso de entrenamiento | 8000 |
| Tamaño del repositorio | 25,9 GB |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-3.5-mini-instruct, un transformer decoder-only de la familia Phi-3.5, y le aplica el esquema de tokenización adaptativa Zip2Zip++. En lugar de un vocabulario fijo, Zip2Zip++ permite que el modelo opere con tokens compuestos que representan secuencias de tokens del vocabulario original, de modo que una misma cadena de texto puede codificarse con menos unidades. El checkpoint corresponde al paso 8000 de un proceso de ajuste fino sobre el modelo base.

No se proporciona en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO adicionales sobre el ajuste de tokenización. La innovación técnica principal es la tokenización adaptativa: el modelo y el tokenizador deben usarse conjuntamente a través de la librería zip2zip, y la exportación de la rama `hf` es la única apta para inferencia con Transformers/zip2zip. La rama `main` solo debe usarse con el repositorio zip2zip-plus-plus para reanudar entrenamiento o reproducir la exportación.

## Capacidades

- Generación de texto autoregresiva, heredada de Phi-3.5-mini-instruct.
- Tokenización adaptativa con compresión de secuencias mediante tokens compuestos Zip2Zip++.
- Inferencia a través de la API `Zip2ZipModel` y `Zip2ZipTokenizer` de la librería zip2zip.
- Compatibilidad con `device_map="auto"` y `dtype="auto"` para despliegue automático.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base, no verificadas específicamente para este checkpoint.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no documentado.

## Casos de uso

- Investigación en tokenización adaptativa: comparar la longitud de secuencia y el coste computacional de Zip2Zip++ frente al tokenizador estático de Phi-3.5-mini en corpus controlados, midiendo reducción de tokens y calidad de generación.
- Compresión de contexto para prompts largos: usar los tokens compuestos para representar secuencias frecuentes con menos unidades y así aliviar la presión sobre la ventana de contexto en tareas de resumen o extracción.
- Reproducción de experimentos académicos: el checkpoint del paso 8000 permite replicar los resultados del paper de Zip2Zip++ y servir como línea base en estudios de eficiencia.
- Evaluación de latencia y throughput: medir el impacto real de la tokenización adaptativa en el tiempo por token generado frente al modelo base sin modificar.
- Ajuste fino posterior sobre dominios específicos: al ser un checkpoint intermedio con licencia MIT, sirve como punto de partida para experimentos que combinen tokenización adaptativa con datos propios.
- Docencia y formación: ilustrar en cursos de NLP cómo un tokenizador aprendido cambia la relación entre longitud de texto, número de tokens y coste de inferencia.
- Pruebas de integración con la librería zip2zip: validar pipelines de exportación e inferencia antes de adoptar la técnica en proyectos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 25,9 GB, lo que sugiere pesos en precisión alta; con cuantización a 8 bits o 4 bits el modelo base de ~3.8B cabría en GPUs de consumo, pero no se confirma para esta exportación.
- GPU recomendadas: no documentadas. Por el tamaño del modelo base, una GPU con 16-24 GB de VRAM (RTX 4090, A10G, L4) sería suficiente en precisión reducida; A100/H100 para precisión completa y lotes grandes.
- ¿Cabe en GPU de consumo? Probablemente sí en cuantización, pero no está confirmado en la información disponible.
- Opciones de despliegue: librería zip2zip >= 0.2.0 con `Zip2ZipModel.from_pretrained(..., revision="hf", device_map="auto", dtype="auto")`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokenización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zip2zip-pp-Phi-3.5-mini-instruct | ~3.8B (base, no confirmado) | no disponible | Adaptativa Zip2Zip++ | MIT | Hugging Face (rama `hf` para inferencia) |
| microsoft/Phi-3.5-mini-instruct | ~3.8B | 128K (según modelo base, no confirmado aquí) | Estática estándar | MIT | Hugging Face, ampliamente soportado |
| Modelos con tokenización adaptativa comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este checkpoint y el modelo base en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación en el paso 8000, no un modelo final pulido para producción.
- Requiere la librería zip2zip >= 0.2.0 y la rama `hf`; usar `main` para inferencia no es válido.
- No es compatible con el ecosistema estándar de Transformers, vLLM, llama.cpp u Ollama según la información disponible.
- Sesgos: heredados del modelo base Phi-3.5-mini-instruct; no documentados específicamente.
- Riesgo de alucinación: presente como en cualquier modelo generativo; no cuantificado.
- Idiomas soportados no documentados; no asumir cobertura multilingüe más allá del modelo base.
- La licencia MIT permite uso comercial, pero el modelo base y las dependencias deben verificarse por separado.
- El tamaño del repositorio (25,9 GB) implica costes de almacenamiento y descarga considerables.
- No hay datos publicados de benchmarks que permitan validar la calidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/epfl-dlab/zip2zip-pp-Phi-3.5-mini-instruct
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Repositorio zip2zip-plus-plus: https://github.com/epfl-dlab/zip2zip-plus-plus
