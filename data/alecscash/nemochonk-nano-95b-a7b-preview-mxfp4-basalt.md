# alecscash/NemoChonk-Nano-95B-A7B-Preview-MXFP4-Basalt

## Resumen

NemoChonk Nano 95B A7B Preview en formato MXFP4 para Basalt es una conversión independiente, realizada por el usuario `alecscash`, del checkpoint publicado por Mistral AI (`mistralai/NemoChonk-Nano-95B-A7B-Preview`). Se trata de un modelo de mezcla de expertos (MoE) multimodal de 95.200 millones de parámetros totales, con aproximadamente 6.700 millones activos por token, empaquetado en un único fichero `.basalt` de 59.214.119.836 bytes (unos 55,15 GiB) para el motor de inferencia Basalt sobre GPU NVIDIA Blackwell.

El pack conserva los expertos en MXFP4 del checkpoint original, convierte las proyecciones soportadas a MXFP8 y mantiene el MTP draft layer, el tokenizer y el codificador de imagen embebido como tensores `v.*` en la sección `gguf` del archivo. La conversión se verificó con `convert.py --verify`, que comprobó el SHA-256 de las ocho secciones y los 1.048 tensores frente a los cuatro shards originales.

Su relevancia es acotada pero concreta: no aporta mejoras de calidad ni reentrenamiento, sino una distribución de despliegue para un runtime específico (Basalt v0.9.0 o superior, recomendado v0.10.0) y hardware específico (Blackwell). Es útil para quienes quieren ejecutar el modelo con pesos de baja precisión sin depender de Transformers ni de GGUF, aunque la licencia del modelo base impone restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, base `mistral5` |
| Parametros totales | 95,2 B |
| Parametros activos | ~6,7 B por token |
| Longitud de contexto | Depende de VRAM, RAM y ajustes del runtime; ejemplo de lanzamiento con `--max-context 32768` |
| Tipos de cuantizacion | Expertos en MXFP4; proyecciones soportadas en MXFP8; KV cache configurable (ejemplo `--kv int8`) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | `.basalt` (Basalt model file v2); no es GGUF ni checkpoint de Transformers |
| Tamano del fichero | 59.214.119.836 bytes (~55,15 GiB) |
| Entrada / salida | Texto e imagen como entrada; texto como salida |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Runtime | Basalt v0.9.0 o superior; v0.10.0 recomendado |
| Hardware objetivo | NVIDIA Blackwell con RAM de sistema suficiente para los expertos que no caben en VRAM |
| Codificador de imagen | Embebido como tensores `v.*` en la seccion `gguf` (no hay `vision/mmproj` separado) |

## Arquitectura y entrenamiento

El modelo subyacente es una arquitectura de mezcla de expertos de Mistral AI, identificada en el pack como variante `mistral5`, con 95,2 B de parámetros totales y en torno a 6,7 B activos por token. El pack incluye además una capa de borrador MTP (multi-token prediction), el tokenizer (`tekken.json`) y el codificador de imagen necesario para la modalidad image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO u otras) empleadas por Mistral AI.

En términos de conversión, el paquete no aplica entrenamiento ni ajuste alguno: parte de cuatro shards `consolidated-*.safetensors`, `params.json` y `tekken.json` del checkpoint original, preserva los valores MXFP4 de los expertos y convierte a MXFP8 las proyecciones soportadas. La herramienta empleada fue Basalt v0.10.0 (`tools/convert/convert.py --workers 16`), con verificación posterior de integridad mediante SHA-256 sección a sección y comparación tensor a tensor contra los shards de origen, con resultado `OK`. Esa verificación acredita fidelidad de la conversión, no rendimiento ni calidad.

## Capacidades

- Generación de texto a partir de entradas de texto, con modelado autorregresivo estándar.
- Comprensión de imágenes combinada con texto (pipeline `image-text-to-text`), gracias al codificador de imagen embebido en el pack.
- Razonamiento y generación de código: el tag de pipeline es `image-text-to-text`; no hay confirmación explícita de capacidades específicas de código o matemáticas en la documentación proporcionada.
- Decodificación especulativa o asistida por la capa MTP incluida en el paquete (el autor menciona explícitamente el MTP draft layer; no se detalla su uso en el runtime).
- Soporte multilingüe: no disponible.
- Tool calling, function calling y uso de agentes: no disponible en la información suministrada.
- Modo thinking: no disponible.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Despliegue en clusters con GPU Blackwell: el pack está pensado para Basalt sobre esta generación de GPU, lo que permite servir el modelo con pesos MXFP4/MXFP8 sin pasar por Transformers ni por un pipeline GGUF propio.
- Servicio de asistencia multimodal: con entradas de texto e imagen y una ventana configurable hasta 32.768 tokens en el ejemplo de lanzamiento, el modelo puede atender consultas sobre documentos escaneados, capturas o material técnico acompañados de texto, siempre que la RAM y la VRAM lo permitan.
- Análisis de documentación técnica con imágenes: un caso típico de image-text-to-text es revisar diagramas de arquitectura, esquemáticos o capturas de interfaces junto con preguntas en texto, aprovechando el codificador de imagen embebido.
- Estandarización de despliegues en entornos aislados: al ser un único fichero `.basalt` de 55,15 GiB con SHA-256 verificable, encaja en distribuciones internas de modelos donde se requiere integridad criptográfica del artefacto.
- Experimentación con decodificación especulativa: la presencia del MTP draft layer permite explorar configuraciones de decodificación asistida en el runtime, aunque no se publican cifras de aceleración.
- Integración en pipelines de evaluación de modelos open weight: el paquete permite comparar el mismo checkpoint de Mistral AI frente a su versión en Transformers para aislar el efecto de cuantización MXFP4/MXFP8 en calidad de salida.
- Uso como base para conversiones adicionales: al mantener estructura documentada (secciones `gguf`, tensores `v.*`, tokenizer), sirve de referencia para validar futuras versiones del conversor de Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la verificación `convert.py --verify` es una comprobación de integridad de la conversión y no un benchmark de calidad ni de velocidad, y remite a la model card de Mistral AI para evaluación, capacidades y límites del modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; el fichero completo ocupa ~55,15 GiB, y el autor indica que el contexto disponible depende de VRAM, RAM de sistema y ajustes del runtime.
- RAM de sistema: el propio autor señala que el hardware objetivo es una GPU NVIDIA Blackwell "con suficiente RAM de sistema para los expertos que no caben en VRAM", es decir, el despliegue asume posibles descargas de expertos a memoria del host.
- GPU recomendadas: NVIDIA Blackwell exclusivamente, según la orientación del pack (etiqueta `blackwell`). No se detallan modelos concretos (B100, B200, RTX 50xx) ni se mencionan A100, H100 o RTX 4090.
- GPU de consumo: no hay información sobre compatibilidad con tarjetas consumer; el formato está ligado al motor Basalt y a Blackwell.
- Opciones de despliegue: Basalt v0.9.0 o superior (v0.10.0 recomendado, y v0.8.0 no carga el pack por falta del adaptador `mistral5`). No se soportan vLLM, llama.cpp, Ollama ni TGI con este fichero, ya que no es GGUF ni un checkpoint de Transformers.
- Comando de referencia: `.\bin\basalt.exe serve models\NemoChonk-Nano-95B-A7B-Preview-MXFP4.basalt --kv int8 --max-context 32768 --vision dynamic`. El autor advierte que este comando es un punto de partida y no un perfil de rendimiento medido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (`alecscash/NemoChonk-Nano-95B-A7B-Preview-MXFP4-Basalt`) | 95,2 B totales / ~6,7 B activos | Hasta 32.768 en el ejemplo de lanzamiento, variable según memoria | Sin benchmarks publicados | Mistral 5 Ecosystem Open-Weight License | Solo runtime Basalt sobre Blackwell |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (original) | 95,2 B totales / ~6,7 B activos | No disponible | Remitirse a la model card de Mistral AI | Mistral 5 Ecosystem Open-Weight License | Safetensors, ecosistema estándar |
| Otros modelos MoE de ~90-100 B en formato GGUF | No disponible | No disponible | No disponible | Variable | llama.cpp, Ollama |
| Alternativas multimodales de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación significativa con información verificable es frente al checkpoint original de Mistral AI: mismos parámetros, misma licencia y mismo origen de pesos, con la diferencia de que este pack está cuantizado a MXFP4/MXFP8 y atado a Basalt sobre Blackwell, mientras que el original se distribuye en Safetensors. No se dispone de datos para comparar con alternativas de terceros.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos siguen bajo la Mistral 5 Ecosystem Open-Weight License, cuyos términos comerciales difieren de MIT. Debe leerse antes de distribuir el modelo o de ofrecerlo como servicio.
- No es una release oficial: el repositorio es una conversión de terceros y no cuenta con el respaldo de Mistral AI ni de Basalt.
- Verificación limitada: la comprobación SHA-256 y la comparación de tensores acreditan que la conversión es fiel al checkpoint, pero no dicen nada sobre degradación de calidad por la cuantización MXFP4/MXFP8.
- Sin datos de calidad: no hay benchmarks que permitan estimar si el empaquetado MXFP4 degrade tareas de razonamiento o visión respecto al original.
- Dependencia fuerte de plataforma: requiere Basalt v0.9.0 o superior y GPU NVIDIA Blackwell; no funciona en vLLM, llama.cpp, Ollama, TGI ni con el stack estándar de Transformers.
- Requisitos de memoria no acotados: el contexto máximo real y la viabilidad dependen de VRAM, RAM del sistema y parámetros del runtime; el valor de 32.768 es un ejemplo de configuración, no una garantía.
- Idiomas soportados no documentados: no puede asumirse cobertura multilingüe sin comprobación previa.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada; debe asumirse el comportamiento habitual de modelos de este tipo y validar en producción.
- Actualizaciones acotadas: el repositorio se creó el 20 de diciembre de 2026 y se actualizó el 21 de diciembre de 2026; es un pack con 184 descargas y 1 like, sin historial consolidado de mantenimiento.
- Posible confusión con GGUF: el fichero incluye una sección interna llamada `gguf` con los tensores del codificador de imagen, pero el archivo no es un GGUF y no debe cargarse con herramientas GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/alecscash/NemoChonk-Nano-95B-A7B-Preview-MXFP4-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación de conversión de modelos Mistral 5 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md
- Release Basalt v0.10.0: https://github.com/jesdga95/basalt/releases/tag/v0.10.0
- Imagen del pack: https://huggingface.co/alecscash/NemoChonk-Nano-95B-A7B-Preview-MXFP4-Basalt/resolve/main/assets/nemochonk-nano-basalt.png
