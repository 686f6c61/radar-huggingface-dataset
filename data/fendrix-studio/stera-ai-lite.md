# Fendrix-Studio/Stera-AI-Lite

## Resumen

Stera-AI-Lite es una cuantizacion GGUF del modelo Qwen/Qwen3-VL-4B-Instruct, publicada por Fendrix-Studio, un equipo frances sin animo de lucro formado por menores de 17 anos. El modelo se distribuye en formato Q4_K_M para el modelo de lenguaje y F16 para el proyector de vision, lo que permite ejecutar un modelo multimodal (texto e imagen) en hardware de consumo. La version publicada es la 14.0.8, con fecha de actualizacion de diciembre de 2026.

El modelo resuelve el problema de desplegar inferencia multimodal de 4B parametros en equipos sin GPU de datacenter, empaquetando los pesos en GGUF listos para llama.cpp y LM Studio. Al derivar directamente de Qwen3-VL-4B-Instruct, hereda la arquitectura transformer con vision encoder del modelo original, aunque el autor no documenta cambios de fine-tuning sobre la base.

La relevancia actual radica en su compatibilidad con endpoints y su bajo coste de ejecucion, si bien la documentacion tecnica es escasa: la model card se centra en instrucciones de uso y en una tabla de benchmarks "estimados" sin metodologia publicada. Los safetensors del repositorio suman 1.728.801.600 parametros, coherente con un modelo de aproximadamente 1,7B en el fichero de pesos, inferior al 4B que sugiere el nombre del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Qwen3-VL-4B-Instruct |
| Parametros totales | 1.728.801.600 (safetensors); el nombre comercial indica 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), F16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-Stera_V14-Q4_K_M.gguf, mmproj-Stera_V14-f16.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer con encoder de vision acoplado mediante un proyector multimodal, y se redistribuye como cuantizacion GGUF. El repositorio incluye dos artefactos: el modelo de lenguaje cuantizado en Q4_K_M y el proyector de vision en F16, necesario para el procesamiento de imagenes en llama.cpp. No se documenta ningun proceso de fine-tuning, RLHF o DPO adicional por parte de Fendrix-Studio; la model card solo indica que es un "modelo multimodal personal entrenado y desarrollado" por el estudio, sin detallar datos de entrenamiento, numero de tokens ni composicion del dataset.

La innovacion tecnica atribuible al publicador es exclusivamente la cuantizacion y el empaquetado para despliegue local; las capacidades de razonamiento, vision y tool calling provienen del modelo base de Qwen. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones propias.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes mediante el proyector de vision F16 (analisis visual, descripcion, respuesta a preguntas sobre imagenes).
- Razonamiento y respuesta a instrucciones heredadas de Qwen3-VL-4B-Instruct.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en la model card).
- Capacidades agenticas y de razonamiento multi-paso (referenciadas en los benchmarks estimados del autor).
- Capacidades multilingues: no documentadas explicitamente; se asume herencia del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistencia visual en local: analisis de capturas de pantalla, documentos escaneados o fotografias desde un portatil sin GPU dedicada, gracias a la cuantizacion Q4_K_M y al proyector F16.
- Chat conversacional en escritorio: integracion en LM Studio para conversaciones multi-turno con texto e imagen, adecuado para prototipado rapido por equipos pequenos.
- Automatizacion de soporte con imagenes: atencion al cliente que recibe capturas de error o productos y necesita una primera respuesta, usando el modelo como capa de triaje local.
- Procesamiento de documentos en entornos con privacidad estricta: al ejecutarse en local, permite extraer informacion de imagenes sin enviar datos a la nube.
- Educacion y experimentacion: modelo ligero para ensenar conceptos de vision-language y cuantizacion a estudiantes, dado su bajo requisito de hardware.
- Prototipos de agentes con tool calling: base para pipelines agenticos sencillos en los que el coste de API es prohibitivo, aceptando menor precision que modelos mayores.
- Pruebas de concepto de vision en dispositivos de borde: despliegue en equipos con poca VRAM o incluso CPU mediante llama.cpp.

## Benchmarks y rendimiento

Los unicos datos disponibles son los "benchmarks estimados" publicados por el autor, sin metodologia ni verificacion independiente. Se reproducen tal cual:

| Metrica / Benchmark | Stera-AI (4B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---|---|---|---|
| Agentic coding (DeepSWE 1.1) | 21.8 | 31.5 | 54.4 | 57.2 |
| Agentic coding (SWE-bench Pro) | 31.2 | 55.8 | 56.0 | 58.1 |
| SWE-bench Multilingual | 39.4 | 75.8 | -- | 79.4 |
| NL2Repo-Bench | 27.6 | 41.1 | 54.2 | 50.8 |
| CoWorkBench | 38.1 | 65.1 | 45.1 | 71.3 |
| JobBench | 24.6 | 27.6 | 41.3 | 39.8 |
| Agents' Last Exam | 20.9 | 33.6 | -- | 38.5 |
| Toolathlon Verified | 40.7 | 50.6 | 70.3 | 73.1 |

Advertencia: estos valores son estimaciones del autor y no deben tratarse como resultados reproducibles.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para el modelo Q4_K_M mas el proyector F16, con overhead de contexto adicional.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070); tambien cabe en iGPU y CPU.
- Cabe en GPU consumer: si, en practicamente toda la gama actual.
- Opciones de despliegue: llama.cpp, LM Studio (soporte oficial en la model card), Ollama mediante importacion del GGUF, y aplicacion propia Stera AI (anunciada como "coming soon").
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Stera-AI-Lite (este) | 1,7B en safetensors (nombre indica 4B) | no disponible | GGUF Q4_K_M + mmproj F16 | Apache 2.0 | Cuantizacion de Qwen3-VL-4B-Instruct |
| Qwen3-VL-4B-Instruct | 4B | no disponible en esta ficha | safetensors | Apache 2.0 | Modelo base oficial, sin cuantizar |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 | Alternativa multimodal ligera de la generacion anterior |
| Llama 3.2 3B Instruct | 3B | 128k (segun model card oficial) | safetensors, GGUF | Llama 3.2 Community License | Solo texto; vision en la variante 11B |

## Limitaciones y advertencias

- Los benchmarks publicados son "estimados" por el autor, sin metodologia, sin semilla ni verificacion; no son fiables para decisiones de produccion.
- Existe una discrepancia entre el nombre comercial (4B) y los parametros reales en safetensors (1,7B); conviene verificar el modelo base antes de desplegar.
- La model card no documenta idiomas soportados, longitud de contexto ni datos de entrenamiento.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de codigo agentico y razonamiento largo.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base en F16/BF16.
- El proyector de vision en F16 es obligatorio para entrada de imagen; sin el, el modelo solo procesa texto.
- No hay informacion sobre sesgos; se heredan los del modelo base Qwen.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El proyecto lo mantiene un equipo de menores de 17 anos sin animo de lucro; la continuidad y el mantenimiento no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Web del estudio: https://fendrixstudio.netlify.app/
- Aplicacion Stera AI (anunciada): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai
