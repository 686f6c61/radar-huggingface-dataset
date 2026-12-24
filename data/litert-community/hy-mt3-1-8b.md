# litert-community/Hy-MT3-1.8B

## Resumen

Hy-MT3-1.8B es un modelo especializado en traducción automática desarrollado originalmente por Tencent (bajo el paraguas de la familia Hunyuan) y redistribuido por la comunidad litert-community en formato LiteRT-LM para su ejecución en dispositivos. El modelo resuelve la necesidad de traducción multilingüe de alta calidad en entornos con recursos computacionales limitados, como smartphones, tablets y equipos de escritorio sin GPU dedicada. Con 1.800 millones de parámetros y una ventana de contexto de 4096 tokens, ofrece un equilibrio entre capacidad y eficiencia que permite su despliegue en hardware de consumo. Su relevancia actual radica en la combinación de una licencia permisiva Apache 2.0 con un formato optimizado para inferencia local en el borde, cubriendo más de 90 idiomas. La versión cuantizada a int8 publicada por litert-community está verificada en dispositivos como Galaxy S26, Pixel 11 Pro, iPhone 18 Pro y Apple Silicon, lo que facilita su integración en aplicaciones móviles sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.800 millones (1.8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (variantes de 2048 tokens en algunos archivos) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Más de 90 idiomas (zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, y muchos más) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento

La arquitectura específica del modelo base Hy-MT3-1.8B, desarrollado por Tencent, no está disponible en la información proporcionada. Se trata de un modelo denso de 1.800 millones de parámetros, especializado en traducción automática multilingüe, derivado de la familia Hunyuan de Tencent. La versión redistribuida por litert-community es una cuantización a int8 del modelo original, empaquetada en el formato LiteRT-LM optimizado para ejecución en el borde. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal de esta distribución es la conversión al formato LiteRT-LM, que permite la ejecución en dispositivos móviles y equipos de escritorio con backends de CPU y GPU. El repositorio incluye múltiples variantes optimizadas para diferentes plataformas, con artefactos específicos como `long_prompt_fix` para mitigar un problema conocido en prompts largos y `mac_gpu_v0200` y `gpu_composite_v0200` para aceleración gráfica en macOS y Android. La configuración de sesión predeterminada recomienda top_k de 20, top_p de 0.6 y temperatura de 0.7.

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, incluyendo pares como español-inglés, chino-inglés, hindi-inglés y combinaciones menos comunes como georgiano, maltés, galés o córnico.
- Generación de texto orientada a la traducción, con la tarea principal definida como pipeline de traducción.
- No soporta visión ni audio según la configuración declarada (`vision: false`, `audio: false`).
- No dispone de modo de razonamiento extendido o modo "thinking" declarado (`thinking.declared: false`).
- No está documentado el soporte de tool calling o function calling.
- No está documentado el soporte de agentes o razonamiento multi-paso.
- Ejecución en el borde mediante el runtime LiteRT-LM, con backends CPU y GPU.
- Capacidades multilingües verificadas en dispositivos reales, incluyendo traducción con contexto de hasta 4096 tokens.

## Casos de uso

- Traducción en tiempo real en aplicaciones móviles sin conexión: el modelo puede integrarse en apps Android o iOS mediante LiteRT-LM para traducir texto entre más de 90 idiomas sin requerir conectividad ni servicios en la nube, gracias a su tamaño de 1.8B parámetros y formato int8.
- Asistentes de traducción para viajeros: la ejecución local en smartphones flagship (Galaxy S26, Pixel 11 Pro, iPhone 18 Pro) permite traducción instantánea de conversaciones, menús o carteles mediante texto, con una ventana de 4096 tokens suficiente para conversaciones multi-turno.
- Procesamiento de documentos multilingües en escritorio: usando los backends CPU o GPU en macOS o Linux, el modelo puede traducir párrafos o secciones de documentos técnicos y contractuales, con la variante `long_prompt_fix` recomendada para prompts extensos que superen los 2048 tokens.
- Traducción para atención al cliente en entornos de privacidad: empresas que gestionan datos sensibles pueden desplegar el modelo en sus propios dispositivos o servidores locales sin enviar texto a servicios externos, gracias a la licencia Apache 2.0 y la ejecución en CPU.
- Traducción en aplicaciones de accesibilidad: el modelo puede integrarse en dispositivos de asistencia para personas con discapacidad auditiva o del habla, traduciendo texto entre idiomas locales e internacionales en tiempo real sobre hardware móvil.
- Herramientas de desarrollo para traducción en lote: desarrolladores pueden usar el modelo en pipelines de procesamiento por lotes en Linux x86_64 con backend CPU para traducir grandes volúmenes de texto, aprovechando la licencia permisiva y la ausencia de restricciones comerciales.
- Traducción de contenido para comunidades minorizadas: la cobertura de más de 90 idiomas, incluyendo lenguas con menos recursos como yoruba, jemer, birmano o tibetano, permite aplicaciones de preservación y acceso cultural en dispositivos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Las pruebas documentadas en el repositorio son de verificación funcional de ejecución (runs de 1 o 3 ejecuciones con top_k=1) en dispositivos concretos como Galaxy S26 (SM-S942Q, Snapdragon SM8850, GPU Adreno), Pixel 11 Pro (GPU PowerVR), iPhone 18 Pro (iOS 27.2), Mac arm64 (macOS 27.0), Mac Studio (M4 Max), Apple M5 Max y Linux x86_64 (Intel Xeon Platinum 8488C), pero no incluyen métricas de calidad de traducción como BLEU, COMET o METEOR.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 1.8B parámetros en int8 requiere aproximadamente 1.8 GB de memoria para los pesos, más las memorias adicionales del runtime y el almacenamiento KV cache. No se proporcionan cifras exactas en la información disponible.
- GPU recomendadas: los dispositivos verificados incluyen GPU Adreno (Snapdragon SM8850 en Galaxy S26), GPU PowerVR (Pixel 11 Pro), Apple Silicon (M4 Max y M5 Max) y backend GPU en macOS y Linux. No se especifican modelos de GPU de servidor como A100 o H100.
- Cabe en consumer GPU: sí, el tamaño cuantizado a int8 de aproximadamente 1.8 GB permite su ejecución en GPUs de consumo con al menos 2-4 GB de VRAM dedicada o compartida, así como en móviles flagship y Apple Silicon.
- Opciones de despliegue: exclusivamente LiteRT-LM con runtime mínimo 0.20.0 (algunas variantes requieren 0.21.0). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. Las pruebas realizadas son ejecuciones únicas con top_k=1, sin mediciones de velocidad publicadas.
- Variantes de archivo:
  - `Hy-MT3-1.8B_int8.litertlm`: backends CPU y GPU, contexto 4096, runtime mínimo 0.20.0.
  - `Hy-MT3-1.8B_int8_long_prompt_fix.litertlm`: backend GPU, contexto 4096, runtime mínimo 0.21.0, recomendado si los prompts superan los 2048 tokens.
  - `Hy-MT3-1.8B_int8_mac_gpu_v0200.litertlm`: macOS GPU, contexto 2048, runtime mínimo 0.20.0.
  - `Hy-MT3-1.8B_int8_gpu_composite_v0200.litertlm`: backends CPU y GPU, contexto 2048, runtime mínimo 0.20.0.
- Repositorio de 7.3 GB, que incluye todas las variantes empaquetadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B (litert-community) | 1.8B | 4096 | Apache 2.0 | LiteRT-LM | Hugging Face, 1255 descargas |
| No disponible | — | — | — | — | — |

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo base es tencent/Hy-MT3-1.8B, pero no se detallan sus características de despliegue ni métricas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Problema conocido en `Hy-MT3-1.8B_int8.litertlm`: en GPU con configuración predeterminada puede alterar nombres propios y números largos en traducciones cuando el prompt (instrucción, texto de fondo, términos y texto a traducir) supera aproximadamente los 2048 tokens, sin emitir errores. Se recomienda usar `Hy-MT3-1.8B_int8_long_prompt_fix.litertlm` en esos casos.
- El contexto máximo de 4096 tokens limita la longitud de los documentos o conversaciones que se pueden traducir de una vez.
- No hay documentación sobre sesgos del modelo, riesgo de alucinación o calidad por idioma.
- El soporte se limita al runtime LiteRT-LM; no hay integración documentada con frameworks de inferencia estándar como vLLM, TGI o llama.cpp.
- Algunas variantes tienen contexto reducido a 2048 tokens (`mac_gpu_v0200` y `gpu_composite_v0200`), lo que puede ser insuficiente para tareas de traducción con prompts extensos.
- El modelo base fue desarrollado por Tencent; aunque la redistribución por litert-community está bajo Apache 2.0, se recomienda verificar la licencia del modelo base `tencent/Hy-MT3-1.8B` antes de uso comercial, aunque el campo de licencia del repositorio indica Apache 2.0.
- No se ofrecen métricas de calidad de traducción ni benchmarks; no se recomienda su evaluación comparativa sin medir previamente el rendimiento en el par de idiomas de interés.
- Las capacidades de visión, audio, razonamiento extendido, tool calling y agentes están explícitamente desactivadas o no documentadas.

## Enlaces

- [Hugging Face: litert-community/Hy-MT3-1.8B](https://huggingface.co/litert-community/Hy-MT3-1.8B)
- [Modelo base: tencent/Hy-MT3-1.8B](https://huggingface.co/tencent/Hy-MT3-1.8B) (referenciado en los metadatos; no se proporciona URL directa en la información, pero corresponde al identificador estándar de Hugging Face)
