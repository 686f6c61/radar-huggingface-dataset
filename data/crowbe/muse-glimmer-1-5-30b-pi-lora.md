# CrowBe/Muse-Glimmer-1.5-30B-pi-lora

## Resumen

CrowBe/Muse-Glimmer-1.5-30B-pi-lora es un adaptador LoRA de PEFT publicado por el usuario CrowBe sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Se trata de una adaptación específica para el harness Pi Coding Agent (`pi`), entrenada con SFT response-only y una política de razonamiento `dual` (razonamiento conciso de nivel alto combinado con llamadas a herramientas directas de nivel bajo) con el objetivo de reducir la fricción en las llamadas a herramientas y el consumo excesivo de tokens en hardware local Apple Silicon.

El modelo base Muse-Glimmer-1.5-30B es un modelo de 29,6B parámetros totales (LM denso de 27,8B en texto más un codificador visual ViT-G/14 de unos 1,8B) con capacidad multimodal de visión. El adaptador LoRA se distribuye como safetensors (0,4 GB) y también existe una versión GGUF F16 independiente para su uso con llama.cpp. La licencia declarada es Apache 2.0.

Su relevancia radica en que demuestra un patrón de adaptación de bajo coste (LoRA sobre un modelo de 30B) orientado a agentes de codificación, con métricas publicadas por el autor que muestran mejoras en evaluación de herramientas multilingüe (inglés y chino) a cambio de una reducción significativa en la longitud de las trazas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso multimodal (LM denso + ViT-G/14) |
| Parametros totales | 29,6B en el modelo base (27,8B texto denso + ~1,8B ViT-G/14 visión); el adaptador LoRA es de 0,4 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `-c 65536`) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors y en GGUF F16 independiente; el base oficial dispone de INT4-Q4_K (QAD) |
| Idiomas soportados | No disponible (las evaluaciones cubren inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) y GGUF F16 (repositorio complementario) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse-Glimmer-1.5-30B, un modelo de lenguaje denso de 27,8B parámetros en su rama de texto, complementado con un codificador visual ViT-G/14 de aproximadamente 1,8B parámetros. La adaptación se realizó mediante LoRA con TRL y PEFT (el autor menciona QLoRA en las etiquetas de entrenamiento), con SFT response-only sobre trazas del agente de codificación Pi.

La innovación destacable es la política de razonamiento `dual`: el adaptador aprende a emitir razonamiento conciso de nivel alto emparejado con llamadas a herramientas directas de nivel bajo, lo que reduce la verbosidad de las trazas. Los pesos de visión permanecieron congelados durante el entrenamiento. El autor recomienda un escalado de LoRA de 0,6 como valor por defecto para orquestación multi-paso, y 1,0 para máxima concisión.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable (`thinking: true`).
- Llamada a herramientas (tool calling) y orquestación multi-paso orientada a agentes de codificación.
- Codificación agéntica (agentic coding) dentro del harness Pi Coding Agent.
- Capacidad multimodal de visión y vídeo heredada del modelo base (pesos de visión congelados en el adaptador).
- Decodificación especulativa DFlash-2 disponible en el despliegue con llama.cpp (heredada del base).
- Capacidades multilingües: evaluado en inglés y chino; no se detalla la lista completa de idiomas.
- Razonamiento conciso configurable mediante el escalado del LoRA.

## Casos de uso

- Agente de codificación local en Apple Silicon: el adaptador está optimizado para el harness Pi Coding Agent y reduce la longitud de las trazas de razonamiento entre un 16% y un 50%, lo que disminuye el consumo de tokens y la latencia en Mac Studio con memoria unificada.
- Orquestación de herramientas multi-paso: con escalado 0,6 el modelo alcanza 85,53% en `t_eval` en inglés y 79,93% en chino, resolviendo 21/25 tareas, lo que lo hace adecuado para pipelines agénticos que encadenan varias llamadas a herramientas.
- Asistencia de programación en IDE o CLI: integrado mediante llama-server o vLLM, puede atender peticiones de generación y edición de código con llamadas a herramientas en flujos de desarrollo interactivos.
- Automatización de tareas de repositorio: su entrenamiento sobre trazas de agente de codificación lo orienta a tareas como navegación de ficheros, ejecución de comandos y edición de código en entornos locales.
- Evaluación y prototipado de agentes: sirve como banco de pruebas para comparar políticas de razonamiento (escalado 0,6 frente a 1,0) en tareas de tool calling con métricas publicadas.
- Despliegue multimodal con visión: al conservar el `mmproj` del base, puede emplearse en tareas que requieran interpretar imágenes o vídeo junto con texto, aunque el adaptador no se entrenó específicamente para visión.
- Servicio de inferencia con vLLM o llama.cpp: el adaptador GGUF F16 se apila sobre el base INT4-Q4_K oficial, permitiendo servir el modelo en un único endpoint compatible con la API de OpenAI.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en Apple Mac Studio (M1 Max, 64 GB de RAM unificada) con `thinking: true`, `llama-server` (Metal + DFlash-2 + mmproj) y `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`:

| Benchmark | Metrica | Base | Adaptado (scale=0.6) | Adaptado (scale=1.0) |
|---|---|---|---|---|
| `eval:t_eval` | `overall_en` | 82,81% | 85,53% (+2,72) | 72,36% (-10,45) |
| `eval:t_eval` | `overall_zh` | 71,06% | 79,93% (+8,87) | 79,77% (+8,71) |
| `eval:t_eval` | `tasks_solved` | 19/25 | 21/25 | 18/25 |
| `eval:t_eval` | `avg_reasoning_chars` | 3.568 | 2.644 (-25,9%) | 1.765 (-50,5%) |
| `eval:golden_set` | `passed / evaluated` | 11/13 (2 fail) | 10/12 (2 fail) | 13/13 (0 fail) |
| `eval:gorilla_apibench` | `0_shot_accuracy` | 66,67% (16/25) | 33,33% (13/25) | 50,00% (15/25) |
| `eval:gorilla_apibench` | `avg_reasoning_chars` | 11.075 | 9.302 (-16,0%) | 7.338 (-33,7%) |

## Requisitos de hardware

- VRAM estimada: el ejemplo de despliegue del autor usa el base en INT4-Q4_K (QAD) más el adaptador F16, ejecutado en Mac Studio M1 Max con 64 GB de memoria unificada; no se publican cifras de VRAM por cuantización.
- GPU recomendadas: no se especifican; el despliegue documentado es Apple Silicon (M1 Max). El base de 30B en INT4-Q4_K debería caber en GPUs con 24 GB o más, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: no confirmado en la información proporcionada.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora-scaled`), vLLM (mencionado en el repositorio) y PEFT/TRL para carga del adaptador en safetensors.
- Latencia y throughput: no disponibles; el autor reporta reducciones de longitud de traza de razonamiento (-16% a -50,5%) como proxy de eficiencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. La única comparación proporcionada es frente al modelo base Muse-Glimmer-1.5-30B sin adaptador, cuyos resultados figuran en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Tradeoff conocido en `gorilla_apibench`: la precisión 0-shot cae de 66,67% (base) a 50,00% con scale=1.0 y a 33,33% con scale=0.6, porque el adaptador se entrenó solo con trazas de Pi Coding Agent sin datos de replay de APIs generales de HuggingFace, TorchHub o TFHub.
- Con scale=1.0 se registró 1 error de endpoint (`rru_json`) en `t_eval`, que reduce `overall_en` a 72,36%.
- El adaptador está especializado en un harness concreto (Pi Coding Agent); su rendimiento fuera de ese contexto puede degradarse.
- Los pesos de visión permanecieron congelados durante el entrenamiento: el adaptador no aporta mejoras específicas en tareas multimodales.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Idiomas soportados: no se detalla la lista completa; las evaluaciones solo cubren inglés y chino.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos derivados.
- El repositorio tiene 13 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/CrowBe/Muse-Glimmer-1.5-30B-pi-lora
- Repositorio GGUF complementario: https://huggingface.co/CrowBe/Muse-Glimmer-1.5-30B-pi-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
