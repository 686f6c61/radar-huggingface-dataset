# desert-ant-labs/title

## Resumen

Title es un modelo de lenguaje especializado en generar títulos y descripciones cortas para cualquier pasaje de texto, desarrollado por Desert Ant Labs. Se trata de un fine-tune de un modelo base con arquitectura GraniteMoEHybrid, con 352 millones de parámetros totales, diseñado específicamente para ejecutarse en dispositivo (on-device) en plataformas Apple (iOS, macOS, tvOS, visionOS) mediante MLX y en Android mediante LiteRT-LM. Su propósito es acotado: dado un fragmento de texto, devuelve un título factual de tres a ocho palabras y una descripción de una o dos frases, en el mismo idioma del pasaje de entrada.

El modelo resuelve un problema concreto de producto: la generación automática de metadatos (título y descripción) para clips de transcripción, párrafos de noticias, descripciones de productos y correos electrónicos, sin depender de la nube. Su relevancia actual radica en que demuestra que tareas de generación de texto estructurado pueden ejecutarse íntegramente en un teléfono móvil con latencias de alrededor de 1,2 segundos por tarjeta en CPU, lo que habilita casos de uso donde la privacidad y la ausencia de conectividad son requisitos.

La versión publicada es la v0.2.0, con pesos cuantizados a 6 bits en safetensors para Apple y un bundle LiteRT de 364 MB (modelo int8 más tokenizador) para Android. La longitud de contexto declarada en el SDK de Android es de 1.280 tokens, con un límite de 96 tokens por respuesta. La licencia es propietaria de tipo source-available, no open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (transformer con componentes MoE e híbridos, según tag del repo) |
| Parametros totales | 352.379.904 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.280 tokens (límite del SDK en Android); no se especifica contexto nativo del modelo base |
| Tipos de cuantizacion | 6 bits (Apple, safetensors); int8 (Android, LiteRT-LM) |
| Idiomas soportados | Multilingüe (la descripción se genera en el idioma del pasaje de entrada) |
| Licencia | desert-ant-labs-source-available (propietaria, source-available) |
| Formato de pesos | safetensors (MLX), litertlm (LiteRT-LM para Android) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GraniteMoEHybrid, un diseño de transformer con mezcla de expertos y componentes híbridos, según la etiqueta de arquitectura del repositorio. Con 352 millones de parámetros totales, es un modelo compacto orientado a inferencia en dispositivo. No se dispone de información sobre el número de parámetros activos, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El fine-tune está entrenado sobre clips de transcripción, con un registro deliberadamente plano: sin emojis, sin hashtags y sin clickbait, y con descripciones que identifican el pasaje concreto en lugar de su tema general. El modelo espera un formato de respuesta con dos líneas etiquetadas (`TITLE:` y `DESC:`), y el SDK incluye un parser tolerante para cuando el modelo se desvía del formato. Se recomienda mantener la plantilla de chat tal como se distribuye, ya que una plantilla distinta cambia la tarea que realiza el modelo. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de títulos factuales de tres a ocho palabras, sin puntuación final, para cualquier pasaje de texto.
- Generación de descripciones de una o dos frases que identifican el contenido específico del pasaje, no su tema.
- Generación en el idioma del texto de entrada (soporte multilingüe).
- Procesamiento por lotes de clips con alineación de índices mediante `cards(for:)` en el SDK de Swift.
- Ejecución en dispositivo: GPU vía MLX en Apple, CPU vía LiteRT-LM en Android.
- Gestión de ciclo de vida en iOS: `suspend()` y `resume()` para liberar y recuperar el acceso a la GPU en segundo plano.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Generación de metadatos para podcasts y vídeos: el SDK acepta una lista de clips de transcripción y devuelve una tarjeta (título y descripción) por clip, alineada por índice. Es el caso de uso principal para el que se entrenó el modelo y el escenario del benchmark publicado.
- Etiquetado automático de notas de voz en apps móviles: tras transcribir una grabación, el modelo genera un título y una descripción en el propio dispositivo, sin enviar el audio ni la transcripción a un servidor, lo que reduce el riesgo de privacidad.
- Resumen de correos electrónicos en clientes de correo: el modelo produce una descripción de una o dos frases para correos, uno de los tipos de texto en los que el autor declara mayor precisión.
- Fichas de producto en catálogos de comercio electrónico: a partir de la descripción de un producto se genera un título corto y una descripción normalizada, útil para homogeneizar metadatos en lotes.
- Titulares de párrafos de noticias en agregadores o lectores RSS: el modelo genera títulos factuales sin clickbait, adecuados para resúmenes editoriales automatizados.
- Preprocesamiento de datasets para entrenamiento: generación de títulos y descripciones para grandes volúmenes de texto antes de indexarlos o almacenarlos, ejecutable localmente en un portátil Apple o en un dispositivo Android.
- Funcionalidad offline en apps de notas: al ejecutarse en dispositivo, funciona sin conectividad, lo que lo hace adecuado para aplicaciones de campo o entornos con red intermitente.

## Benchmarks y rendimiento

El autor publica un único dato de rendimiento, no de calidad:

| Metrica | Valor |
|---|---|
| Latencia por tarjeta (Android, CPU) | 1,20 s de mediana |
| Dispositivo del benchmark | Nothing Phone (3) |
| Conjunto de prueba | 220 clips de transcripción |
| Exclusiones | Carga del modelo no incluida |

En el mismo benchmark, el 99,4% de los 180 clips en escritura latina y el 17,5% de los 40 clips en escritura no latina produjeron ambos campos (el texto de la model card se interrumpe en este punto). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo está pensado para memoria unificada en Apple y memoria de sistema en Android. El bundle LiteRT ocupa 364 MB y, junto con su caché de pesos en CPU, consumió unos 720 MB en ARM64.
- Apple: ejecución en GPU mediante MLX en iOS, macOS, tvOS y visionOS. No se especifican modelos de dispositivo ni versiones mínimas del sistema.
- Android: ejecución en CPU mediante LiteRT-LM. El benchmark se realizó en un Nothing Phone (3).
- GPU de escritorio: no se documentan requisitos ni soporte para A100, H100 o RTX 4090; el modelo está orientado a dispositivos móviles y Apple Silicon.
- Opciones de despliegue: SDK propietario de Desert Ant Labs para Swift (con trait MLX) y Kotlin (BOM `ai.desertant:bom:6.0.1`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,20 s de mediana por tarjeta en CPU Android para clips de transcripción. No se publica throughput en Apple ni en otros dispositivos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Title es un fine-tune especializado y propietario, con un SDK propio, por lo que una comparación directa con modelos generalistas requeriría datos de calidad que el autor no publica.

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Title (desert-ant-labs) | 352 M | 1.280 tokens (SDK Android) | source-available propietaria | MLX (Apple), LiteRT-LM (Android) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo a veces abre la descripción con una frase de relleno que su propia instrucción prohíbe; el autor recomienda revisar cada tarjeta antes de mostrarla a un usuario.
- Puede equivocarse en detalles sobre prosa general; es más preciso en clips de transcripción, párrafos de noticias, descripciones de productos y correos electrónicos.
- Con entradas inusuales puede seguir generando hasta alcanzar el límite de tokens de respuesta (96 por defecto); en Swift se puede ajustar con `maxTokens`.
- El rendimiento en escrituras no latinas es muy inferior: solo el 17,5% de los clips no latinos produjeron ambos campos, frente al 99,4% de los latinos.
- El modelo se desvía ocasionalmente del formato de dos líneas etiquetadas, por lo que el parseo de la respuesta debe ser tolerante.
- La licencia es source-available y propietaria, con enlace a los términos en license.desertant.com; no es una licencia open source y pueden existir restricciones para uso comercial que deben verificarse antes de producción.
- El uso está ligado al SDK del fabricante; cambiar la plantilla de chat altera la tarea del modelo.
- En iOS, la GPU se revoca en segundo plano; es necesario llamar a `suspend()` y `resume()` para gestionar el ciclo de vida.
- Las generaciones en paralelo no son más rápidas y añaden calor en móviles, lo que provoca throttling en vídeos largos.
- No se documentan sesgos conocidos ni evaluaciones de alucinación más allá de las advertencias anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/title
- Pesos v0.2.0: https://huggingface.co/desert-ant-labs/title/tree/v0.2.0
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos de Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos de Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Licencia: https://license.desertant.com/
- Documentación de origen del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core (archivo docs/models/title.md)
