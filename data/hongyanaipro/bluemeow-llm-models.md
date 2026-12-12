# hongyanaipro/BlueMeow-LLM-Models

## Resumen

BlueMeow-LLM-Models es un paquete multimodal publicado por el usuario hongyanaipro bajo la denominación interna Capoo-LLM / LFM3-Omni (v1.0.0). Se presenta como un modelo "omni" de voz sintética y conversación por personajes, con pipeline declarado de text-to-speech, capacidades de clonación de voz y cuatro perfiles de personaje (Capoo, Spider, Zizi y Fish) implementados como adaptadores LoRA sobre un modelo base de unos 1.728 millones de parámetros. El repositorio incluye pesos en GGUF cuantizados (Q4_K_M para el modelo principal y un codificador multimodal en precisión mixta q8/f16), perfiles de locutor a 24 kHz y un SDK en C con formato de empaquetado propio (.pak).

El modelo resuelve el caso de asistentes conversacionales con identidad de personaje y voz sintetizada, orientado a aplicaciones de character-AI en chino e inglés. Su propuesta diferencial es la integración de un motor de inferencia con ABI en C, carga por mmap sin copia y un paquete único que agrupa pesos, LoRA y perfiles de voz, lo que facilita el despliegue en entornos embebidos o de escritorio.

La relevancia actual es limitada: el repositorio tiene 246 descargas y 1 like, no se han publicado resultados de benchmarks en la información disponible y la model card está mayoritariamente en chino. La ficha se basa exclusivamente en los datos del repositorio y de la model card; cualquier dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal "omni" (LFM3-Omni) con codificador de audio y visión; detalles de capas y atención no disponibles |
| Parametros totales | 1.728.801.600 (según safetensors del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (modo inmersión) y 32K tokens (modo baja latencia), según model card |
| Tipos de cuantizacion | GGUF Q4_K_M (modelo principal); codificador multimodal en precisión mixta q8/f16; empaquetado .pak de 64 bytes de alineación |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, .pak (contenedor propio), safetensors (según metadatos del repo), perfiles de locutor .pt/.json/.wav |

## Arquitectura y entrenamiento

La información disponible describe un transformer multimodal denominado LFM3-Omni, con un modelo principal de lenguaje y un codificador separado de características de audio y visión en precisión mixta. El paquete incluye cuatro LoRA de personaje entrenados sobre el modelo base, cada uno con su perfil de voz a 24 kHz (archivos .pt, .json y una referencia .wav). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones; estos datos figuran como no disponibles.

La innovación técnica destacable es el formato de despliegue: un contenedor único .pak alineado a 64 bytes con carga por mmap sin copia, una ABI en C (lfm3_c_api.h) y un parser en C++ (lfm3_pak.hpp). El repositorio incluye también el código fuente de la herramienta de empaquetado (pack_omni_assets.cpp) y un manifiesto con hashes SHA-256 para verificación de integridad. No se documentan técnicas de decodificación especulativa, atención lineal ni otras optimizaciones de inferencia más allá de la cuantización GGUF.

## Capacidades

- Generación de voz sintética (text-to-speech) con perfiles de locutor a 24 kHz y clonación de voz a partir de referencias de audio.
- Conversación por personajes con cuatro LoRA diferenciados: Capoo (estilo kawaii), Spider (superhéroe parlanchín), Zizi (enérgico) y Fish (filosófico y desganado).
- Procesamiento multimodal: el codificador mmproj sugiere entrada de audio y visión, aunque la model card no detalla las tareas concretas de visión.
- Conversación multi-turno con contexto largo (hasta 256K tokens en modo inmersión).
- Modo full-duplex con interrupción de voz según la tabla de configuración de hardware.
- Soporte bilingüe chino-inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Integración mediante SDK en C (ABI) y mediante llama.cpp con --mmproj y --lora.

## Casos de uso

- Asistentes de personaje para aplicaciones de entretenimiento: el modelo permite asignar uno de los cuatro LoRA y su perfil de voz para construir un personaje con identidad sonora y de estilo coherente, con contexto de hasta 256K tokens para mantener memoria de conversaciones largas.
- Voice cloning para doblaje o audiolibros: los perfiles de locutor a 24 kHz y los archivos de referencia permiten generar voz sintética con timbre consistente en producciones de audio.
- Atención al cliente con voz: en modo de baja latencia (32K de contexto, 4-6 GB de VRAM) puede desplegarse en equipos modestos para respuestas habladas con interrupción por parte del usuario.
- Integración en aplicaciones de escritorio o embebidas: el SDK en C con carga por mmap y el paquete .pak facilitan incorporar el modelo en binarios nativos sin dependencias de Python.
- Prototipado de agentes conversacionales con identidad: los LoRA permiten experimentar con estilos de personalidad sin reentrenar el modelo base.
- Investigación en TTS multimodal: el repositorio separa pesos, codificador y perfiles de voz, lo que facilita estudiar el efecto de cada componente en la calidad de la síntesis.
- Despliegue local con llama.cpp: la combinación de GGUF Q4_K_M (1.048 MB) y mmproj permite ejecutar el modelo en GPU de consumo con -ngl 99.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un informe de "production_ready_report.md" con métricas de rendimiento de hardware, pero su contenido no se incluye en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 4-6 GB para el modo de baja latencia (32K de contexto, GTX 1660 / RTX 2060 o portátil) y 12 GB o más para el modo inmersión (256K de contexto, RTX 3060 / 4060 Ti o superior), según la model card.
- El modelo principal en Q4_K_M ocupa 1.048,69 MB y el codificador multimodal 665,60 MB; el paquete completo .pak ocupa 1.777,34 MiB.
- GPU recomendadas: RTX 3060, RTX 4060 Ti para el modo inmersión; GTX 1660 o RTX 2060 para el modo de baja latencia. No se indican requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, según las cifras de VRAM indicadas por el autor.
- Opciones de despliegue: llama.cpp (llama-cli con --mmproj y --lora), SDK propio en C con el formato .pak, y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; la model card solo indica configuraciones de hilos (4-8 threads) sin cifras medidas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de TTS o conversacionales, ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un modelo de personajes con estilos marcados, puede reproducir estereotipos asociados a los arquetipos definidos en los LoRA.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni estudios de fiabilidad publicados.
- Idiomas: solo chino e inglés; no se declara soporte de castellano ni de otras lenguas.
- Contexto: las cifras de 256K y 32K tokens provienen de la model card del autor y no están verificadas de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio no aclara la procedencia de los datos de entrenamiento ni las condiciones de los perfiles de voz incluidos, lo que puede afectar a la clonación de voces de terceros.
- Advertencia de producción: el modelo tiene muy poca tracción (246 descargas, 1 like), la documentación está mayoritariamente en chino y no hay informe de benchmarks verificable; conviene validar la calidad de la síntesis y la coherencia de los personajes antes de usarlo en producción.
- El formato .pak y el SDK en C son propietarios del autor; su mantenimiento y compatibilidad futura no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/hongyanaipro/BlueMeow-LLM-Models
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
