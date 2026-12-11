# jth01/parakeet-ultra

## Resumen

Parakeet Ultra es un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Parakeet-TDT de NVIDIA, concretamente en la variante de 0,6 mil millones de parámetros `nvidia/parakeet-tdt-0.6b-v3`. El repositorio `jth01/parakeet-ultra` no contiene los pesos originales en formato estándar, sino una conversión al formato Cactus CQ4 (cuantización de 4 bits) empaquetada para inferencia en dispositivo (on-device) dentro de la aplicación Android Pebble, desarrollada por Core Devices. El modelo base fue ajustado y reexportado por moondream, manteniendo arquitectura, configuración y tokenizador idénticos al original.

La relevancia de esta ficha radica en que ejemplifica el patrón actual de distribución de modelos ASR ligeros para entornos móviles: un modelo de 0,6B parámetros cuantizado a 4 bits que ocupa unos 355 MB comprimidos y cubre 25 idiomas europeos. Frente a soluciones basadas en la nube, permite transcripción local sin enviar audio a servidores externos, lo que resulta crítico por privacidad y latencia.

El paquete incluye 16 grafos de componentes (ventanas del codificador en streaming, decodificador TDT y red conjunta), archivos de pesos cuantizados con mapeo por mmap y un manifiesto con filas de alias que reconcilian los nombres de módulos de NeMo con los de transformers. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet-TDT (Token-and-Duration Transducer) sobre encoder de audio tipo FastConformer; decodificador TDT con red conjunta |
| Parametros totales | 0,6 mil millones (arquitectura parakeet-tdt-0.6b-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa ventanas de audio en streaming, sin contexto de texto definido) |
| Tipos de cuantizacion | CQ4 (4 bits, formato Cactus); pesos en archivos externos ligados por mmap |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt (25 idiomas europeos) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Cactus CQ4 (archivos `*.weights` / `*.bias` con `weights_manifest.json`); bundle `.zip` de ~355 MB; tokenizador sentencepiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Parakeet-TDT, un transductor Token-and-Duration que combina un encoder de audio con un decodificador que predice simultáneamente tokens y duraciones. El encoder se organiza en 16 grafos de componentes dentro del bundle: una ventana base de streaming (`audio_encoder`) y variantes ventaneadas (`audio_encoder_100` hasta `audio_encoder_37700`), más un grafo de decodificador que integra el predictor TDT y la red conjunta. Esta fragmentación permite ejecutar la transcripción en streaming sobre dispositivos con memoria limitada, cargando solo las ventanas necesarias.

La conversión se realizó con el motor cactus 2.2.2 mediante `cactus convert --bits 4`, aplicando cuantización CQ4. Un detalle técnico relevante es la reconciliación de nombres: el pipeline TDT captura el grafo con nombres de módulos estilo NeMo, mientras que el checkpoint de transformers usa nombres como `q_proj` o `subsampling`; por ello el manifiesto incluye filas de alias (nombre NeMo → mismo archivo cuantizado) para que el transpilador enlace externamente cada peso del checkpoint. Los grafos de componentes ocupan unos 4 MB en total y solo embeben constantes calculadas pequeñas. Los archivos del tokenizador son byte-idénticos a los del modelo base, verificado por hash.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. El autor indica que el modelo base de moondream mejora el WER respecto a `nvidia/parakeet-tdt-0.6b-v3`, pero no se aportan cifras concretas.

## Capacidades

- Transcripción automática del habla (ASR) en 25 idiomas europeos: inglés, alemán, francés, español, italiano, portugués, ruso, ucraniano, croata, esloveno, letón, lituano, estonio, finés, sueco, danés, neerlandés, polaco, checo, eslovaco, húngaro, rumano, búlgaro, griego y maltés.
- Procesamiento en streaming mediante ventanas de encoder, adecuado para transcripción incremental.
- Decodificación TDT con predicción conjunta de tokens y duraciones, lo que reduce el número de pasos de decodificación frente a transductores clásicos.
- Ejecución local en dispositivo (on-device) sin dependencia de servidores externos.
- Integración como modelo STT en la aplicación Pebble, con función de fallback local cuando un servidor de transcripción personalizado no está disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio generativo o thinking mode: no disponible.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede convertir audio de reuniones en texto directamente en el dispositivo, sin enviar grabaciones a la nube, gracias a su naturaleza on-device y a su empaquetado de ~355 MB que cabe en almacenamiento móvil.
- Subtitulado en tiempo real de contenido audiovisual: las ventanas de encoder en streaming permiten generar subtítulos incrementales en aplicaciones de vídeo o videollamada para los 25 idiomas europeos soportados.
- Dictado por voz en aplicaciones de productividad: integrado como STT local en apps de notas o correo, evita la latencia de red y protege la privacidad del dictado.
- Asistentes de voz sin conexión: en entornos con conectividad intermitente o restringida, el modelo sirve como motor de reconocimiento local para comandos y consultas.
- Accesibilidad para personas con discapacidad auditiva: transcripción de conversaciones presenciales en el móvil, con soporte multilingüe para usuarios europeos.
- Cumplimiento normativo y privacidad: sectores como sanidad, legal o administración pública pueden transcribir audio sensible sin transferir datos a terceros, apoyándose en la licencia CC-BY-4.0 para despliegues internos.
- Investigación en ASR multilingüe: el bundle CQ4 permite experimentar con Parakeet-TDT en hardware de bajos recursos y comparar el impacto de la cuantización de 4 bits frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una mejora del WER respecto a `nvidia/parakeet-tdt-0.6b-v3` según la model card del modelo base, pero no se aportan cifras concretas ni tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el bundle comprimido ocupa ~355 MB y los pesos CQ4 se cargan por mmap, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no disponible. El destino principal es hardware móvil Android (aplicación Pebble), no GPU de servidor.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño del modelo (0,6B parámetros en 4 bits); no se especifican modelos concretos.
- Opciones de despliegue: runtime Cactus (motor cactus 2.2.2) y aplicación Pebble; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| jth01/parakeet-ultra (esta ficha) | 0,6B | no disponible | 25 europeos | CC-BY-4.0 | Cactus CQ4 | Hugging Face (0 descargas) |
| moondream/parakeet-ultra (base) | 0,6B | no disponible | 25 europeos | CC-BY-4.0 | no disponible en la información | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | no disponible | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face (referencia) |

No se dispone de datos de rendimiento comparativo (WER, latencia) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y sin validación comunitaria amplia.
- Es una conversión de cuantización CQ4 de 4 bits; la cuantización puede degradar el WER respecto al modelo base en precisión completa, aunque no se aportan métricas.
- El bundle está empaquetado específicamente para el runtime Cactus y la app Pebble; no es un checkpoint estándar de transformers ni un GGUF, por lo que su uso fuera de ese ecosistema requiere adaptación.
- El modelo cubre únicamente 25 idiomas europeos; no soporta otras lenguas.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribución a `moondream/parakeet-ultra` y `nvidia/parakeet-tdt-0.6b-v3` al redistribuir.
- Al ser un modelo ASR, no ofrece generación de texto libre, razonamiento, código ni capacidades de agente; su alcance se limita a la transcripción.
- El autor advierte que la información de la model card es material de referencia y no debe interpretarse como instrucciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jth01/parakeet-ultra
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Motor Cactus: https://github.com/cactus-compute/engine
- Aplicación Pebble (Core Devices): https://github.com/coredevices/mobileapp
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
