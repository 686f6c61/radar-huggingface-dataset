# mradermacher/OneJev1.6-0.8B-GGUF

## Resumen

OneJev1.6-0.8B es un modelo de decisión multimodal de tipo system-one desarrollado por OmniJev, orientado a tareas de calibración, agentes de interfaz gráfica (GUI) y procesamiento de vídeo. Esta ficha describe la versión cuantizada en GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y compatibles. El modelo base cuenta con 752.393.024 parámetros (aproximadamente 0,8 mil millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para inferencia eficiente.

La relevancia de este modelo radica en su enfoque "system-one" y en su especialización como modelo de decisión con capacidades multimodales (texto, imagen y vídeo), además de su uso previsto en agentes GUI. La licencia Apache 2.0 facilita su adopción tanto en investigación como en productos comerciales. La versión GGUF de mradermacher ofrece un abanico amplio de cuantizaciones estáticas (desde Q2_K hasta f16, además de complementos mmproj para la parte multimodal), lo que facilita el despliegue en entornos con recursos limitados.

La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa; esta ficha recoge los datos verificables de la model card y del repositorio, e indica explícitamente "no disponible" cuando no hay información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal, según tags: multimodal, gui-agent, video) |
| Parametros totales | 752.393.024 (dato real de safetensors) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; complementos multimodales mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (versión cuantizada); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base OmniJev/OneJev1.6-0.8B. Los tags del repositorio indican que se trata de un modelo multimodal (texto, imagen y vídeo) con capacidades de agente GUI y de modelo de decisión ("system-one", "decision-model", "calibration"). El tamaño de 752 millones de parámetros sugiere un transformer compacto, pero no se confirma la topología exacta ni si emplea mecanismos de atención lineal o híbridos.

Tampoco se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio cuantizado no incluye información sobre el proceso de entrenamiento del modelo base; únicamente documenta el proceso de cuantización estática realizado por mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se dispone de información sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en inglés (tag "conversational").
- Procesamiento multimodal: los tags "multimodal" y "video" y la presencia de ficheros mmproj indican soporte de entrada de imagen y vídeo junto con texto.
- Modelo de decisión y calibración ("decision-model", "calibration"): orientado a tareas de toma de decisiones y estimación de confianza.
- Agente GUI ("gui-agent"): uso previsto para interacción con interfaces gráficas.
- Enfoque "system-one" (tag "system-one"): paradigma de razonamiento rápido/intuitivo, en contraposición a modelos de razonamiento extendido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no confirmado explícitamente, aunque el tag "gui-agent" sugiere uso agéntico.
- Capacidades multilingües: limitadas al inglés según el campo language.

## Casos de uso

- Agente de automatización de interfaz gráfica: el modelo puede emplearse para interpretar capturas de pantalla y decidir la siguiente acción en un flujo de automatización de escritorio, gracias a su orientación "gui-agent" y a su soporte multimodal con los ficheros mmproj.
- Análisis de vídeo con decisiones calibradas: su tag "video" y "calibration" lo hacen adecuado para pipelines que requieren clasificar o decidir sobre fragmentos de vídeo con estimación de confianza.
- Componente de decisión en sistemas multiagente: al ser un modelo de 0,8B, puede actuar como "router" o decisor rápido dentro de un sistema mayor, seleccionando herramientas o siguientes pasos con bajo coste de inferencia.
- Despliegue en dispositivos de borde: las cuantizaciones Q4_K_S y Q4_K_M (0,6 GB) permiten ejecutarlo en portátiles y mini-PC sin GPU dedicada mediante llama.cpp u Ollama.
- Prototipado rápido de aplicaciones multimodales: la disponibilidad de cuantizaciones desde Q2_K hasta f16 facilita experimentar con distintos equilibrios de calidad y memoria en entornos de desarrollo.
- Filtrado y calibración de respuestas en pipelines de datos: su orientación a "calibration" permite usarlo como modelo auxiliar que asigna puntuaciones de confianza a salidas de otros modelos.
- Investigación en modelos system-one: su tamaño reducido y licencia Apache 2.0 lo hacen útil para estudiar paradigmas de razonamiento rápido en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB para cuantizaciones Q2_K a Q8_0; 1,6 GB para f16. Los complementos mmproj añaden 0,2-0,3 GB adicionales para la parte multimodal.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar las cuantizaciones pequeñas; una RTX 3060 o superior ofrece margen holgado. Para f16, una GPU de 4 GB o más es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 1650, RTX 3050, RTX 4060, etc.), e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El repositorio incluye el tag "endpoints_compatible" y la librería transformers para el modelo base.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.6-0.8B (esta ficha) | 752 M | no disponible | Sí (imagen/vídeo según tags) | Apache 2.0 | GGUF y safetensors |
| Qwen2.5-0.5B | 494 M | 32 K | No | Apache 2.0 | Múltiples formatos |
| SmolVLM-256M | 256 M | no disponible | Sí (imagen) | Apache 2.0 | Safetensors, GGUF |
| Moondream2 | ~1,9 B | no disponible | Sí (imagen) | Apache 2.0 | Safetensors, GGUF |

La comparación con modelos de visión-lenguaje pequeños es aproximada, ya que no se dispone de benchmarks del modelo evaluado. OneJev1.6-0.8B se distingue por su orientación a agentes GUI, vídeo y calibración, facetas no cubiertas por los alternativas citadas.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: al ser un modelo pequeño (0,8B), la probabilidad de errores factuales y de decisiones incorrectas es mayor que en modelos de mayor tamaño; no se han publicado evaluaciones al respecto.
- Sesgos: no se dispone de información sobre sesgos conocidos ni sobre el proceso de alineación del modelo base.
- Contexto: se desconoce la longitud máxima de contexto, lo que limita la planificación en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base OmniJev/OneJev1.6-0.8B por si hubiera términos adicionales.
- Producción: al no haber benchmarks ni documentación sobre robustez, no se recomienda su uso en producción crítica sin una evaluación previa propia.
- Cuantizaciones: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Multimodalidad: los ficheros mmproj son necesarios para las capacidades de imagen/vídeo; sin ellos, el modelo funciona solo con texto.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/OneJev1.6-0.8B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev1.6-0.8B
- Página de descargas del cuantizador: https://hf.tst.eu/model#OneJev1.6-0.8B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
