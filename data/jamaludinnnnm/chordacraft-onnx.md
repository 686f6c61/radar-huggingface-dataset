# Jamaludinnnnm/chordacraft-onnx

## Resumen
ChordaCraft v1 es un modelo generativo de musica simbolica (MIDI) publicado en formato ONNX por el desarrollador Jamaludinnnnm. Se distribuye como un conjunto de cuatro artefactos autonomos de un solo fichero con operaciones de tipo opset 17, disenados especificamente para inferencia 100% en el navegador mediante onnxruntime-web, tanto con el backend WASM SIMD como con WebGPU. El modelo se compone de dos submodelos independientes, Harmonia y Groove, que trabajan sobre un vocabulario REMI+ bloqueado y versionado.

La relevancia del proyecto reside en su enfoque de despliegue: incluye tensores planos explicitos de cache KV (past_key_values hacia present_key_values), lo que permite generacion autorregresiva con cache en cliente sin necesidad de backend. Los tamanos son muy reducidos (entre 4 y 50 MB segun artefacto), lo que facilita su integracion en aplicaciones web musicales interactivas.

No se dispone de informacion sobre el numero de parametros, la arquitectura interna de la red, el volumen de datos de entrenamiento ni los resultados de evaluacion. La model card se limita a describir los artefactos, sus precisiones, tamanos y hashes SHA-256, junto con los ficheros de manifiesto y vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo generativo de musica simbolica sobre tokens REMI+; estructura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dynamic hybrid y fp16 (pesos fp16 con E/S fp32) |
| Idiomas soportados | no disponible (no aplica: genera eventos MIDI, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), ficheros unicos autonomos con cache KV explicita |
| Version de release | 1.0.0 (commit 48f3c75) |
| Submodelos | Harmonia (vocabulario 383) y Groove (vocabulario 196) |
| Vocabulario | REMI+ bloqueado, definido en vocab.json |
| Tamano del repo | 0.1 GB |

Artefactos publicados:

| Fichero | Precision | Tamano | Tier objetivo |
|---|---|---|---|
| harmonia-int8.onnx | int8_dynamic_hybrid | 27.144 MB | wasm por defecto en movil y escritorio |
| harmonia-fp16.onnx | fp16_weights_fp32_io | 50.426 MB | WebGPU de escritorio con RAM alta |
| groove-int8.onnx | int8_dynamic_hybrid | 4.013 MB | por defecto en todos los dispositivos |
| groove-fp16.onnx | fp16_weights_fp32_io | 6.655 MB | WebGPU de escritorio opcional |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna de la red neuronal (no se confirma si es un transformer, un modelo recurrente o una variante hibrida). Lo que si se documenta es la interfaz de inferencia: cada fichero ONNX expone tensores planos de cache KV con nombres past_key_values y present_key_values, lo que implica un mecanismo de generacion autorregresiva con cache de atencion. Esto es coherente con una arquitectura basada en atencion, aunque el autor no lo explicita.

El modelo opera sobre un vocabulario REMI+ cerrado y versionado (vocab.json), con un tamano de 383 tokens para el submodelo Harmonia y 196 para Groove. No se aportan datos sobre el corpus de entrenamiento, el numero de tokens musicales procesados, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones de decodificacion mas alla de la cache KV explicita orientada a onnxruntime-web.

## Capacidades
- Generacion de musica simbolica en formato MIDI a partir de un vocabulario REMI+ bloqueado.
- Dos submodelos especializados: Harmonia (probablemente orientado a armonia y acordes, dado el vocabulario de 383 tokens) y Groove (probablemente orientado a ritmo y percusion, con 196 tokens).
- Inferencia completamente en cliente en el navegador, sin backend, mediante onnxruntime-web con WASM SIMD y WebGPU.
- Generacion autorregresiva con cache KV explicita, lo que reduce el coste computacional por paso en secuencias largas.
- Despliegue en movil y escritorio gracias a las variantes int8 de bajo tamano (4 MB y 27 MB).
- No se documentan capacidades de tool calling, agentes, vision, audio, texto ni razonamiento multilingue.

## Casos de uso
- Aplicacion web de composicion asistida: el usuario dibuja una progresion de acordes y el submodelo Harmonia completa la armonia en el navegador, sin enviar datos a un servidor, gracias a los 27 MB del artefacto int8.
- Generador de ritmos en tiempo real: Groove int8 (4 MB) puede cargarse en movil y generar patrones de percusion mientras el usuario interactua con una interfaz web, con latencia baja al ejecutarse en WASM SIMD.
- Herramienta educativa de teoria musical: integracion de Harmonia en un sitio web para que estudiantes experimenten con armonizaciones generadas localmente, sin coste de infraestructura.
- Plugin de DAW basado en navegador (por ejemplo, mediante Web Audio y WebMIDI): Groove y Harmonia pueden generar clips MIDI que se reproducen directamente en la sesion del usuario.
- Demo publica de investigacion en generacion musical: el modelo sirve como referencia reproducible (hashes SHA-256 y vocabulario bloqueado) para comparar tecnicas de inferencia en navegador.
- Prototipado rapido de ideas musicales: un desarrollador puede integrar el manifiesto models.json y alternar entre variantes int8 y fp16 segun el hardware del visitante, sin gestionar servidores GPU.
- Aplicacion offline o PWA: al ser ficheros autonomos y ligeros, pueden cachearse en el service worker y funcionar sin conexion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no aplica en el sentido tradicional; la inferencia ocurre en el navegador. El artefacto mayor (harmonia-fp16) ocupa 50.426 MB en disco y requiere memoria RAM del cliente comparable para cargarlo.
- GPU recomendadas: no se especifican modelos concretos. La variante fp16 esta pensada para WebGPU de escritorio con RAM alta; la variante int8 para WASM SIMD en movil y escritorio.
- Compatibilidad con GPU de consumo: si, cualquier GPU con soporte WebGPU en navegador puede ejecutar las variantes fp16; las int8 funcionan en CPU mediante WASM SIMD.
- Opciones de despliegue: onnxruntime-web (WASM SIMD y WebGPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato y dominio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La categoria (generacion musical simbolica en ONNX para navegador) es poco comun y el autor no ofrece referencias a alternativas ni metricas que permitan una comparacion rigurosa.

## Limitaciones y advertencias
- No se documentan sesgos conocidos, pero al ser un modelo musical entrenado con un corpus no descrito, puede reproducir estilos o patrones limitados al genero de sus datos de entrenamiento.
- Riesgo de alucinacion no evaluable: no hay metricas de calidad musical ni validacion humana publicada.
- El vocabulario REMI+ esta bloqueado; cualquier uso requiere respetar exactamente vocab.json, lo que limita la interoperabilidad con otras herramientas MIDI que usen tokenizaciones distintas.
- No se especifica la longitud maxima de secuencia ni el contexto soportado, lo que impide garantizar generaciones largas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la procedencia de los datos de entrenamiento ni sobre derechos de las obras generadas.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni mantenimiento continuado.
- La fecha de creacion indicada (2026-11-28) es futura respecto a la mayoria de referencias, lo que conviene verificar antes de adoptar el modelo.
- No hay informacion sobre el rendimiento en navegadores concretos ni sobre el consumo de memoria en dispositivos de gama baja.

## Enlaces
- Hugging Face: https://huggingface.co/Jamaludinnnnm/chordacraft-onnx
- Manifiesto: https://huggingface.co/Jamaludinnnnm/chordacraft-onnx/resolve/main/models.json
- Vocabulario: https://huggingface.co/Jamaludinnnnm/chordacraft-onnx/resolve/main/vocab.json
