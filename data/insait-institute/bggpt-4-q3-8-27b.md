# INSAIT-Institute/BgGPT-4-Q3.8-27B

## Resumen

BgGPT-4-Q3.8-27B es un modelo de lenguaje búlgaro desarrollado por INSAIT (Instituto de Ciencias de la Computación, Inteligencia Artificial y Tecnología de Sofía) mediante ajuste fino (finetune) sobre Qwen/Qwen3.8-27B. Forma parte de la familia BgGPT 4, que incluye también una variante basada en Gemma 4 31B. El modelo está orientado a chat, redacción y conocimiento en búlgaro, manteniendo las capacidades en inglés del modelo base.

Con 27.781.427.952 parámetros y una ventana de contexto de hasta 262.144 tokens, el modelo incorpora una cabeza de multi-token prediction (MTP) propia que vLLM utiliza para decodificación especulativa. Según la model card, esta cabeza acepta aproximadamente el doble de tokens redactados que la cabeza original de Qwen en búlgaro, lo que se traduce en una generación unas 3 veces más rápida sin cambiar la distribución de salida del modelo.

El modelo soporta cuatro modos de razonamiento (off, low, medium y xhigh), tool calling, entrada de imágenes y vídeo heredada del modelo base, y se distribuye bajo licencia Apache 2.0 con pesos en BF16 y cuantizaciones GGUF publicadas en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B) con cabeza MTP para decodificacion especulativa |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | BF16 (pesos originales); FP8 en carga via vLLM; GGUF en repositorio separado |
| Idiomas soportados | Bulgaro (bg), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27,8 mil millones de parámetros. La innovación técnica principal es la incorporación de una cabeza de multi-token prediction (MTP) entrenada específicamente para este modelo, que vLLM emplea como drafter en decodificación especulativa con `method: mtp` y `num_speculative_tokens: 5`. Según la model card, la cabeza acepta aproximadamente el doble de tokens redactados que la cabeza original de Qwen en búlgaro, y un stream alcanza unas 3 veces más velocidad que sin drafting, sin alterar la distribución de salida.

El modelo soporta cuatro niveles de razonamiento configurables mediante el chat template: `enable_thinking=False` (off), `reasoning_effort="low"`, `reasoning_effort="medium"` y `reasoning_effort="xhigh"` (por defecto). El parser `qwen3` de vLLM separa el razonamiento (etiquetas think) de la respuesta final. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en búlgaro e inglés.
- Razonamiento configurable en cuatro modos (off, low, medium, xhigh), con el razonamiento devuelto en un campo separado cuando se usa el parser `qwen3`.
- Tool calling y function calling con el formato heredado del modelo base (`qwen3_coder` como tool-call parser en vLLM).
- Entrada multimodal de imágenes y vídeo (pipeline `image-text-to-text`), heredada de Qwen3.8-27B.
- Generación acelerada mediante decodificación especulativa con la cabeza MTP incluida.
- Capacidades multilingües limitadas a búlgaro e inglés según los metadatos del modelo.
- Compatible con endpoints de la API de OpenAI a través de vLLM.

## Casos de uso

- Atención al cliente en búlgaro: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentación de referencia en la misma ventana sin truncar.
- Generación de código en producción: soporta tool calling con el parser `qwen3_coder` y puede integrarse en pipelines de CI/CD para autocompletado, revisión o generación de tests, manteniendo el inglés del modelo base.
- Razonamiento matemático y exámenes: con `reasoning_effort="xhigh"` y temperatura 0.6, el modelo está orientado a problemas complejos; la model card recomienda 32k o más tokens nuevos en este modo.
- Procesamiento de documentos con imágenes: al aceptar entrada de imágenes y vídeo, puede extraer información de capturas, formularios o vídeos junto con texto en búlgaro.
- Asistentes de escritura y redacción en búlgaro: con `enable_thinking=False` y temperatura baja (0 o 0.2), ofrece respuestas directas para chat y redacción breve.
- Servicio de inferencia de alto rendimiento: desplegado con vLLM y la cabeza MTP activada, logra aproximadamente 3 veces más velocidad en un stream que sin drafting, adecuado para aplicaciones interactivas con requisitos de latencia.
- Investigación en PLN búlgaro: como modelo base ajustado con licencia Apache 2.0, sirve para experimentos de evaluación y ajuste adicional en tareas búlgaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos (27,78B parámetros × 2 bytes), más memoria para KV cache y activaciones; el tamaño del repositorio es de 55,6 GB.
- Con cuantización FP8 en carga (`--quantization fp8` en vLLM) la memoria de los pesos se reduce a la mitad, unos 27,8 GB, sin necesidad de un checkpoint separado.
- Con cuantizaciones GGUF del repositorio INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF se puede reducir aún más la huella para llama.cpp, aunque no se especifican los tamaños exactos en la información disponible.
- GPU recomendadas: para BF16 se necesitan GPUs de centro de datos como A100 80 GB o H100; para FP8 se requiere soporte FP8, es decir, Hopper, Ada o Blackwell (por ejemplo H100, L40S, RTX 4090 en Ada).
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); con FP8 tampoco cabe en 24 GB; sería necesario recurrir a GGUF de baja precisión, cuyos tamaños no están disponibles en la información proporcionada.
- Opciones de despliegue: vLLM (probado con vLLM 0.34, modo servidor y offline), llama.cpp mediante los GGUF publicados. No se mencionan Ollama ni TGI en la información disponible.
- Latencia y throughput: la model card indica que un stream con MTP activado es aproximadamente 3 veces más rápido que sin drafting en búlgaro; no se proporcionan cifras absolutas de tokens por segundo.
- La configuración de ejemplo de vLLM usa `--max-model-len 32768` para ahorrar memoria, aunque el modelo acepta hasta 262.144 tokens.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| BgGPT-4-Q3.8-27B | Qwen3.8-27B | 27,78B | 262.144 | Apache 2.0 | Cabeza MTP propia; búlgaro e inglés |
| BgGPT-4-G4-31B | Gemma 4 31B | no disponible | no disponible | no disponible | Variante de la misma familia; dispone de drafter separado (BgGPT-4-G4-31B-assistant) |
| Qwen/Qwen3.8-27B | — | ~27B | 262.144 | no disponible | Modelo base; la cabeza MTP original acepta menos tokens redactados en búlgaro según la model card |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un ajuste fino de Qwen3.8-27B, hereda los del modelo base.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en conocimiento factual búlgaro.
- Limitaciones de idioma: los idiomas soportados son únicamente búlgaro e inglés; el rendimiento en otros idiomas no está garantizado.
- Razonamiento: no se recomienda ejecutar razonamiento largo con temperaturas muy bajas; en modo xhigh, temperaturas de 0.2 o inferiores hacen que el modelo se repita con más frecuencia. La temperatura de evaluación es 0.6.
- La decodificación especulativa con MTP no cambia la distribución de salida, pero requiere vLLM con soporte de `speculative_config` y `method: mtp`.
- FP8 en carga requiere GPU con soporte FP8 (Hopper, Ada o Blackwell).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.8-27B, cuyo licenciamiento no se detalla en la información disponible.
- El modelo tiene pocas descargas (17) y likes (4) en el momento de la consulta, lo que indica una adopción todavía limitada.

## Enlaces

- Hugging Face: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B
- Blog de lanzamiento: https://models.bggpt.ai/blog/bggpt-4-release-en/
- Web de INSAIT: https://insait.ai
- Variante Gemma 4 31B: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B
- Drafter para la variante Gemma 4 31B: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B-assistant
- GGUF de este modelo: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF
- GGUF de la variante Gemma 4 31B: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
