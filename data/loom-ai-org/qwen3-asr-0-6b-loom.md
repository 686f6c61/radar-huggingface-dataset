# loom-ai-org/qwen3-asr-0.6b-loom

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Alibaba (familia Qwen) y exportado a formato GGUF por loom-ai-org para su uso con el runtime loom.cpp. El modelo original es un sistema de transcripcion de voz multilingue que cubre 30 idiomas, incluyendo chino, ingles, cantonés, arabe, aleman, frances, espanol, portugues, japones, coreano y una larga lista adicional. Esta ficha describe la version empaquetada por loom-ai-org, que conserva los pesos sin modificar y anade el grafo de computo, el tokenizer y el driver necesarios para ejecutarse en el ecosistema loom.

El modelo resuelve el problema de la transcripcion de audio a texto en entornos donde se prefiere un unico artefacto autocontenido (un GGUF que transporta su propia topologia y script de ejecucion) frente a un despliegue basado en Transformers. Con 782.463.967 parametros reales (etiquetado comercialmente como 0.6B), es un modelo compacto orientado a inferencia eficiente en CPU/GPU de gama media. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia actual radica en la combinacion de cobertura multilingue amplia (30 idiomas), licencia permisiva y un formato de despliegue ligero. El modelo decodifica en un unico idioma por ejecucion (no acepta el argumento `language=`) y no emite tokens de timestamp, por lo que los segmentos devueltos cubren el clip completo. Estas caracteristicas condicionan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-0.6B, exportado a GGUF con grafo propio) |
| Parametros totales | 782.463.967 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene un unico GGUF; no se detallan variantes) |
| Idiomas soportados | zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro (30 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un unico archivo autocontenido: `qwen3-asr-0.6b.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3-ASR-0.6B en la informacion proporcionada. Se trata de un modelo de reconocimiento automatico del habla de la familia Qwen3, entrenado por Alibaba para transcripcion multilingue. El export de loom-ai-org no modifica los pesos: los empaqueta en un GGUF que incluye las topologias de grafo, el tokenizer (si aplica) y el driver de ejecucion, generado con loom-exporter.

El modelo decodifica en un unico idioma por ejecucion, determinado por el entrenamiento, y no acepta un argumento de seleccion de idioma: si se pasa `language=`, el runtime emite un aviso y lo ignora. Tampoco emite tokens de timestamp, de modo que `result.timestamped` es False y `segments` contiene un unico intervalo que cubre el clip completo. No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento (RLHF/DPO).

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en 30 idiomas, incluyendo chino, ingles, cantonés, arabe, espanol, portugues, japones, coreano, hindi y lenguas europeas.
- Procesamiento de audio mono en formato float a 16 kHz.
- Decodificacion por streaming: el metodo `stream()` permite empujar audio por fragmentos (por ejemplo, un segundo cada vez) y leer la transcripcion a medida que crece, con indicador `update.revised` cuando el texto previo cambia.
- Interfaz de alto nivel `model.speech2text.infer(audio, timestamps=True)` con ventanado, muestreo y ensamblado ya aplicados.
- Acceso al driver embebido mediante `model.infer(...)` para parametros no expuestos por la interfaz de alto nivel.
- Inspeccion del driver con `model.driver_source`, que documenta todos los argumentos aceptados.
- No soporta seleccion de idioma en tiempo de inferencia ni emision de timestamps reales por segmento.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio mono a 16 kHz en texto con una unica llamada a `speech2text.infer`, adecuado para actas automaticas en ingles, espanol, aleman o frances sin infraestructura de GPU dedicada.
- Subtitulado de contenido audiovisual multilingue: al cubrir 30 idiomas, permite generar transcripciones para videos en chino, japones, arabe o portugues con el mismo artefacto GGUF, simplificando el pipeline de localizacion.
- Atencion al cliente por voz: la decodificacion por streaming permite transcribir llamadas en tiempo real y alimentar sistemas de analisis de sentimiento o busqueda en transcripciones, con la salvedad de que no hay timestamps por segmento.
- Archivo y busqueda de grabaciones: transcripcion por lotes de grandes volumenes de audio para indexacion full-text; el formato GGUF autocontenido facilita el despliegue en contenedores sin dependencias de Transformers.
- Asistentes de voz en dispositivos de gama media: con menos de 800 millones de parametros, el modelo puede ejecutarse en CPU o GPU consumer, lo que lo hace viable para prototipos de asistentes locales en ingles o espanol.
- Investigacion en ASR multilingue: como punto de partida reproducible con licencia Apache 2.0, sirve para experimentos de evaluacion comparativa entre idiomas o para fine-tuning sobre el checkpoint original de Qwen.
- Transcripcion de entrevistas y material de campo: el streaming permite procesar audio segun llega desde un microfono, util en entornos con conectividad limitada donde se prefiere inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 782 millones de parametros, una cuantizacion en FP16 requeriria aproximadamente 1,6 GB solo para pesos, mas overhead de activaciones y buffers de audio.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, el modelo es compatible con GPU consumer (RTX 3060, RTX 4060, RTX 4090) y con GPU de datacenter (A100, H100) para despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, dado el tamano del modelo (sub-1B parametros), aunque no se detallan requisitos oficiales.
- Opciones de despliegue: runtime loom-py (`pip install -U "loom-py-rt[hub]>=1.0.0"`) sobre el motor loom.cpp; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales conocidas:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (loom export) | 782.463.967 | no disponible | 30 | apache-2.0 | GGUF |
| Whisper large-v3 (referencia) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |
| Otros modelos ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo decodifica en un unico idioma por ejecucion; pasar `language=` produce un aviso y se ignora, por lo que no se puede forzar el idioma de salida en tiempo de inferencia.
- No emite tokens de timestamp: `result.timestamped` es False y `segments` contiene un unico intervalo que cubre el clip completo. No deben interpretarse los limites de segmento como fronteras elegidas por el modelo.
- El audio debe ser mono en formato float a 16 kHz; otra frecuencia o numero de canales requiere preprocesado externo.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni limitaciones especificas por idioma en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen/Qwen3-ASR-0.6B; conviene verificar los terminos del modelo original para usos concretos.
- El modelo se distribuye unicamente como GGUF para loom.cpp; no se ofrecen pesos en safetensors ni variantes cuantizadas en este repositorio, lo que limita su uso fuera del runtime loom.
- El repositorio tiene 22 GB de tamano, aunque el archivo de pesos del modelo es un unico GGUF; el resto corresponde a artefactos del export.
- No hay datos publicados de benchmarks, latencia ni throughput que permitan estimar el rendimiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-ai-org/qwen3-asr-0.6b-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- loom.cpp (motor): https://github.com/loom-ai-org/loom.cpp
- loom-exporter (herramienta de exportacion): https://github.com/loom-ai-org/loom-exporter
- loom-py (API Python): https://github.com/loom-ai-org/loom-py
- Paquete PyPI: https://pypi.org/project/loom-py-rt/
