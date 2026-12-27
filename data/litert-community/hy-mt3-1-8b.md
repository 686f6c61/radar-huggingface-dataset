# litert-community/Hy-MT3-1.8B

## Resumen

Hy-MT3-1.8B es la conversión al formato LiteRT-LM del modelo de traducción tencent/Hy-MT3-1.8B, publicada por la comunidad litert-community para su ejecución en dispositivos (on-device) y entornos edge. El modelo original procede de Tencent y está especializado en traducción automática multilingüe, cubriendo el pipeline `translation` con más de 90 idiomas declarados en los metadatos.

La relevancia de esta publicación radica en que empaqueta el modelo en archivos `.litertlm` cuantizados a int8, verificados sobre dispositivos reales (Galaxy S26 con GPU Adreno, Pixel 11 Pro con GPU PowerVR, iPhone 18 Pro, Mac arm64 y Linux x86_64 con CPU Intel Xeon Platinum 8488C). Esto permite ejecutar traducción multilingüe completamente en local, sin depender de servicios en la nube, con una ventana de contexto de 4096 tokens en la variante principal.

Con 1.800 millones de parámetros y licencia Apache 2.0, se posiciona como una opción práctica para aplicaciones móviles, traductores offline y sistemas embebidos que necesitan cobertura lingüística amplia con requisitos de memoria reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Tencent, familia Hy-MT3) |
| Parametros totales | 1.800 millones (1.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (variante principal); 2048 tokens en variantes gpu_composite y mac_gpu dedicadas |
| Tipos de cuantizacion | int8 (todas las variantes publicadas) |
| Idiomas soportados | Más de 90 idiomas, entre ellos zh, en, es, fr, de, it, pt, ru, ar, ja, ko, hi, vi, th, tr, nl, pl, uk, he, ca, gl, eu, yue y otros |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), con variantes específicas por plataforma |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base tencent/Hy-MT3-1.8B más allá de su condición de modelo de traducción de 1.8B parámetros. No se especifica si emplea transformer denso, variantes de atención lineal u otras optimizaciones, ni el número de tokens de entrenamiento, composición del dataset o si se aplicaron técnicas de RLHF o DPO.

Lo que sí documenta la model card es la infraestructura de despliegue: el modelo se distribuye en cuatro archivos `.litertlm` cuantizados a int8 con distintos niveles de contexto y backends. La variante `Hy-MT3-1.8B_int8.litertlm` soporta CPU y GPU con contexto de 4096 tokens y requiere LiteRT-LM 0.20.0 o superior. La variante `Hy-MT3-1.8B_int8_long_prompt_fix.litertlm` corrige la gestión de prompts largos en GPU con contexto de 4096 y requiere LiteRT-LM 0.21.0. Las variantes `mac_gpu_v0200` y `gpu_composite_v0200` limitan el contexto a 2048 tokens. Los parámetros de muestreo por defecto son top_k 20, top_p 0.6 y temperatura 0.7.

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, con especial cobertura de lenguas asiáticas (zh, ja, ko, vi, th, my, km) y europeas (en, es, fr, de, it, pt, ru, pl, uk, nl, entre otras).
- Ejecución completamente en dispositivo (on-device) mediante el runtime LiteRT-LM, sin necesidad de conectividad.
- Backends CPU y GPU según la variante y la plataforma (Android, iOS, macOS, Linux).
- Capacidades de visión: no declaradas (vision: false).
- Capacidades de audio: no declaradas (audio: false).
- Modo de razonamiento explícito (thinking): no declarado ni controlable (declared: false, control: never).
- Compatibilidad verificada en dispositivos concretos: Galaxy S26 (Snapdragon SM8850, GPU Adreno), Pixel 11 Pro (GPU PowerVR), iPhone 18 Pro (iOS 27.2), Mac arm64 (macOS 27.0), Mac Studio M4 Max, Apple M5 Max y Linux x86_64 con Intel Xeon Platinum 8488C.

## Casos de uso

- Traducción offline en aplicaciones móviles: la variante int8 de 1.80 GB cabe en dispositivos Android e iOS de gama alta, permitiendo traducir texto en local sin conexión ni costes de API, con backend GPU en Android y CPU en iOS según las recomendaciones de la model card.
- Traducción de documentos largos en escritorio: la variante `long_prompt_fix` con contexto de 4096 tokens y LiteRT-LM 0.21.0 está pensada para textos extensos en GPU de Mac, corrigiendo el comportamiento con prompts largos.
- Subtitulado y traducción en tiempo real de conversaciones: al ejecutarse en el dispositivo con latencia local, puede integrarse en apps de mensajería o asistencia en viajes para traducir mensajes entrantes entre más de 90 idiomas.
- Localización de contenidos en pipelines editoriales: un servidor Linux x86_64 con LiteRT-LM 0.20.1 (verificado sobre Intel Xeon Platinum 8488C en CPU) puede traducir lotes de cadenas de interfaz o artículos a múltiples idiomas sin enviar datos a terceros.
- Procesamiento de datos sensibles con requisitos de privacidad: al no salir el texto del dispositivo, es adecuado para traducción de documentos médicos, legales o internos en entornos regulados donde el envío a la nube no es viable.
- Prototipado y evaluación de traducción en investigación: investigadores pueden desplegar el modelo en Mac o Linux con backends CPU y GPU para comparar configuraciones de muestreo (top_k 20, top_p 0.6, temperatura 0.7) sin infraestructura cloud.
- Integración en asistentes de voz o sistemas embebidos: la cuantización int8 y los backends CPU permiten ejecutar traducción en dispositivos con recursos limitados, aunque no se declara soporte de audio nativo, por lo que la entrada sería texto previamente transcrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente registra ejecuciones de verificación (campo `checked`) con top_k 1 sobre los dispositivos mencionados, sin métricas de calidad de traducción como BLEU, COMET o chrF.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: alrededor de 1.80 GB para el archivo int8 (tamaño del propio `.litertlm`), más el overhead del runtime; el repo completo ocupa 7.3 GB.
- GPU recomendadas: no se indican GPU de servidor (A100, H100) porque el objetivo es edge; las verificaciones cubren GPU Adreno (Galaxy S26), GPU PowerVR (Pixel 11 Pro), GPU Apple en Mac arm64, Mac Studio M4 Max y Apple M5 Max.
- Cabe en GPU de consumo: sí, en GPU integradas de móviles de gama alta y en Apple Silicon; no se documentan pruebas en RTX 4090 u otras GPU de escritorio dedicadas.
- Opciones de despliegue: exclusivamente LiteRT-LM (versión mínima 0.20.0, o 0.21.0 para la variante `long_prompt_fix`), con backends CPU y GPU según la variante.
- Latencia y throughput: no disponibles; la model card solo reporta que las ejecuciones de verificación se completaron correctamente, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| litert-community/Hy-MT3-1.8B | 1.8B | 4096 (2048 en algunas variantes) | Apache 2.0 | LiteRT-LM int8 | Conversión de tencent/Hy-MT3-1.8B para edge |
| tencent/Hy-MT3-1.8B | 1.8B | no disponible | Apache 2.0 (según metadatos del modelo derivado) | Pesos originales de PyTorch/safetensors (no confirmado en la información) | Modelo base del que deriva esta conversión |
| Otros traductores edge (p. ej. NLLB-200-distilled-600M) | no disponible en la información | no disponible | no disponible en la información | no disponible en la información | No se han aportado datos comparativos en la búsqueda |

La información disponible no permite comparar rendimiento de traducción con alternativas, ya que no se publican benchmarks en la model card.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un traductor multilingüe de amplia cobertura, es esperable variabilidad de calidad entre idiomas de bajos recursos (p. ej. bo, ug, ckb, gd, yi), aunque no se aportan datos.
- Riesgo de alucinación en traducción: no se evalúa; en modelos de traducción pequeña puede aparecer contenido añadido u omisiones en segmentos largos, especialmente cerca del límite de contexto.
- El contexto máximo es de 4096 tokens en la mejor variante y de 2048 en las variantes `gpu_composite_v0200` y `mac_gpu_v0200`; textos más largos deben dividirse en fragmentos.
- La variante `long_prompt_fix` solo funciona con backend GPU y requiere LiteRT-LM 0.21.0, lo que restringe plataformas compatibles.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original y cumplir la atribución.
- La model card recomienda backend GPU en Android de gama alta y CPU en iOS; el rendimiento real y la calidad de la cuantización int8 no se han medido públicamente.
- La información sobre arquitectura y entrenamiento está ausente; para evaluaciones de seguridad o de sesgos en producción sería necesario consultar el modelo base tencent/Hy-MT3-1.8B.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Hy-MT3-1.8B
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante Mac GPU 2048: https://huggingface.co/litert-community/Hy-MT3-1.8B/blob/main/Hy-MT3-1.8B_int8_mac_gpu_v0200.litertlm
- Variante long_prompt_fix: https://huggingface.co/litert-community/Hy-MT3-1.8B/blob/main/Hy-MT3-1.8B_int8_long_prompt_fix.litertlm
- No se han encontrado papers, blogs o repos adicionales en la información proporcionada.
