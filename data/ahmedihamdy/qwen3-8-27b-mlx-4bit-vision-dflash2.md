# ahmedihamdy/Qwen3.8-27B-MLX-4bit-vision-DFLASH2

## Resumen

Qwen3.8-27B-MLX-4bit-vision-DFLASH2 es una compilación comunitaria para Apple Silicon del modelo Qwen 3.8 27B en cuantización de 4 bits, publicada por el usuario ahmedihamdy. Empaqueta en un único repositorio los pesos del build MLX de TensorFold (incluyendo la torre de visión) junto con el modelo borrador DFlash2 de z-lab, de modo que una sola descarga proporciona tanto el modelo objetivo como su decodificador especulativo. No es un modelo oficial de Qwen ni un reentrenamiento: los pesos se conservan byte a byte respecto a sus fuentes originales.

El modelo resuelve un problema concreto: la inferencia de un transformer denso de 27.000 millones de parámetros en hardware de consumo resulta lenta porque todos los parámetros se activan en cada token. La inclusión del borrador DFlash2 permite decodificación especulativa con árbol de candidatos, acelerando la generación sin alterar la distribución de salida, ya que cada token aceptado se muestrea de las probabilidades del modelo grande. Está pensado para ejecutarse con la aplicación Astronomical en Macs con chip M5 y al menos 36 GB de memoria unificada.

La relevancia actual radica en que demuestra un patrón de despliegue local completo —multimodal, con contexto de 262.144 tokens, tool calling y aceleración especulativa— sobre hardware de escritorio, sin depender de servicios en la nube. La licencia Apache 2.0 facilita su uso comercial, aunque el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de visión (familia Qwen 3.8) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (MLX); no se documentan otras variantes en este repositorio |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `astronomical-build.json` de verificación |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 19,9 GB (descarga de aproximadamente 18,6 GB) |
| Modelos base | TensorFold/Qwen3.8-27B-MLX-4bit (commit 22d8d53), z-lab/Qwen3.8-27B-DFlash2 |
| Descargas | 175 |
| Fecha de creacion | 2026-11-20 |

## Arquitectura y entrenamiento

El modelo objetivo es un transformer denso de 27.000 millones de parámetros con 64 capas y una torre de visión acoplada que le permite procesar entradas image-text-to-text. Al ser denso, todos los parámetros participan en el cálculo de cada token, lo que encarece cada paso de decodificación y justifica el uso de decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original en la documentación proporcionada.

La innovación técnica de esta compilación es la integración del borrador DFlash2, entrenado por sus autores específicamente contra Qwen 3.8 27B. El borrador lee los estados ocultos de 5 de las 64 capas del modelo objetivo y comparte su anchura y vocabulario. En cada ronda propone un bloque de hasta 7 tokens mediante un árbol de candidatos: profundiza donde tiene confianza y ramifica alternativas donde no la tiene, hasta 15 tokens candidatos en total. El modelo grande verifica todos los candidatos en un solo paso con un kernel matricial de 4 bits para la GPU M5, de modo que comprobar 16 filas cuesta aproximadamente 1,3 veces un paso simple. Se conservan los tokens aceptados más uno generado por el propio modelo objetivo, muestreado a la temperatura de la petición. No se ha reentrenado ni recuantizado ningún peso.

## Capacidades

- Generación de texto y razonamiento: el modelo razona antes de responder, según la model card.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión integrada.
- Tool calling / function calling: soportado según la documentación del autor.
- Contexto largo: ventana de hasta 262.144 tokens para conversaciones extensas.
- Decodificación especulativa: borrador DFlash2 con árbol de hasta 15 candidatos y bloques de 7 tokens.
- Integración con agentes: la aplicación Astronomical permite lanzar agentes de código (`claude`, `codex`, `opencode`) contra el modelo local.
- API compatible con OpenAI y Anthropic: cualquier cliente que hable estos protocolos puede conectarse al servidor local.
- Capacidades multilingües: limitadas al inglés según el campo `language` del repositorio.

## Casos de uso

- Asistencia de código en local: mediante `astronomical launch claude` o `codex`, el modelo actúa como backend de un agente de programación que corre íntegramente en el Mac, sin enviar código a terceros; el soporte de tool calling permite leer ficheros y ejecutar comandos.
- Análisis de documentos e imágenes: con la torre de visión y 262.144 tokens de contexto, se pueden pasar capturas, diagramas o páginas escaneadas junto con instrucciones largas para extraer información estructurada.
- Conversaciones multi-turno extensas: la ventana de contexto permite mantener sesiones de trabajo prolongadas con historial completo, útil para tutoría técnica o revisión de especificaciones.
- Automatización de tareas de oficina en local: resumen y reescritura de textos en inglés con garantías de privacidad, ya que nada de lo que se escribe sale del equipo.
- Prototipado de aplicaciones con API compatible: desarrolladores que ya usan la API de OpenAI o Anthropic pueden apuntar sus clientes existentes al servidor local de Astronomical para pruebas sin coste por token.
- Investigación sobre decodificación especulativa: el repositorio documenta el árbol de borradores, los kernels y los ficheros de verificación SHA-256, lo que lo convierte en un banco de pruebas reproducible para estudiar aceleración de inferencia en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta datos de rendimiento relativos al mecanismo de decodificación: verificar 16 filas candidatas cuesta aproximadamente 1,3 veces un paso simple en GPU M5, y la decodificación especulativa solo se activa con el modelo completo y el borrador cargados en memoria (unos 19,6 GB de RAM de modelo, en la práctica un Mac de 36 GB o más).

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 19,6 GB de memoria de modelo configurada como límite máximo en Astronomical; se recomienda un Mac con 36 GB o más.
- Disco: unos 18,6 GB para la descarga.
- GPU recomendadas: Apple Silicon; la decodificación especulativa con kernels matriciales de 4 bits requiere una GPU de la familia M5 para funcionar a plena velocidad.
- En Macs sin GPU M5 o con un límite de memoria inferior, el modelo sigue funcionando pero decodifica token a token, como el build 4 bits estándar.
- Las respuestas a mensajes con imagen también decodifican token a token; el borrador se reanuda en el siguiente mensaje solo de texto.
- Opciones de despliegue: aplicación Astronomical (macOS 14 o posterior), comando `astronomical` en terminal, y servidor local compatible con las API de OpenAI y Anthropic.
- Latencia y throughput: no disponibles de forma numérica; el autor solo indica que el borrador acelera la decodificación en hardware M5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MLX-4bit-vision-DFLASH2 | 27,36 B (denso) | 262.144 | Sí | Apache 2.0 | MLX, app Astronomical |
| TensorFold/Qwen3.8-27B-MLX-4bit | 27 B (denso) | No disponible en la informacion | Sí | Apache 2.0 | MLX |
| z-lab/Qwen3.8-27B-DFlash2 | Borrador (tamano no disponible) | No aplica | No | No disponible en la informacion | Modelo borrador |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes; la diferencia principal documentada es la presencia del borrador DFlash2 y su empaquetado conjunto en este repositorio.

## Limitaciones y advertencias

- Es una compilación comunitaria, no una versión oficial de Qwen; la calidad final depende de los modelos base de TensorFold y z-lab.
- Idioma: solo se declara inglés, por lo que el rendimiento en castellano no está garantizado.
- La decodificación especulativa requiere GPU M5 y memoria suficiente; en otros equipos la ventaja de velocidad desaparece.
- Las peticiones con imágenes desactivan el borrador y decodifican token a token, con la consiguiente pérdida de velocidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad ni de sesgo en la información disponible.
- Sesgos conocidos: no disponibles.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los modelos base y del borrador antes de un despliegue comercial.
- El repositorio tiene pocas descargas (175) y ningún "like", lo que sugiere una validación comunitaria limitada.
- La verificación de integridad depende de `astronomical-build.json`; si se descargan ficheros por otras vías, esa garantía se pierde.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahmedihamdy/Qwen3.8-27B-MLX-4bit-vision-DFLASH2
- Modelo base 4 bits: https://huggingface.co/TensorFold/Qwen3.8-27B-MLX-4bit
- Modelo borrador DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Aplicación Astronomical: https://getastronomical.com/
- Descargas de Astronomical: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
