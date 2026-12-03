# alkove-ai/alkove-lex-1

## Resumen

alkove-lex-1 es un modelo de conversión grafema-fonema (G2P) desarrollado por alkove-ai, diseñado para obtener las pronunciaciones más probables de una palabra escrita junto con sus probabilidades asociadas. Forma parte de Alkove, un SDK de voz que se ejecuta íntegramente en el dispositivo (navegador o teléfono) sin enviar datos a ningún servidor. El modelo cubre 11 idiomas mediante un modelo pequeño independiente por lengua: francés, inglés, español, portugués, italiano, catalán, rumano, alemán, neerlandés, polaco y sueco.

A diferencia de los modelos de lenguaje generativos, alkove-lex-1 es un modelo especializado y extremadamente compacto: cada modelo por idioma ocupa entre 0,37 y 1,5 MB con pesos de 4 bits. Emplea una arquitectura de dos planes (encoder y decoder) con búsqueda por haces (beam search) sobre un vocabulario de 65 fonemas heredado de alkove-spot-1. Está pensado para aplicaciones de voz en el borde, como palabras de activación personalizadas, comandos de voz y consulta de pronunciación de nombres, marcas o palabras inventadas.

Su relevancia radica en que ofrece G2P multilingüe de alta precisión (89,0 % de media en la primera pronunciación correcta sobre palabras no vistas) con un coste computacional mínimo: aproximadamente 0,9-1,1 ms por palabra en un solo hilo de CPU. La licencia Apache-2.0 y su formato abierto `.alk` facilitan su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con atención (dos planes: encoder y decoder), búsqueda por haces de 3 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 33 puntos de código Unicode por palabra (entrada); hasta 39 posiciones de decodificación |
| Tipos de cuantización | Pesos de 4 bits |
| Idiomas soportados | fr, en, es, pt, it, ca, ro, de, nl, pl, sv (11 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propio documentado), con manifiestos `.json` |

## Arquitectura y entrenamiento

alkove-lex-1 utiliza una arquitectura encoder-decoder específica para G2P. El plan `encoder` procesa la palabra una sola vez: recibe los puntos de código Unicode tras normalización NFC y conversión a minúsculas (hasta 33 posiciones), un token de región (hasta 14 regiones como `fr`, `en-US`, `en-GB`, `es-ES`, `es-419`, `pt-BR`, `pt-PT`, etc.) y un indicador `caps` que señala si la palabra se escribió en mayúsculas (acrónimo). Produce las claves y valores de atención cruzada por capa y una máscara de relleno.

El plan `decoder` opera posición a posición: en cada llamada recibe el fonema actual de cada haz, el índice padre (fila de la llamada anterior de la que continúa cada haz), la posición y las salidas del encoder, y devuelve las log-probabilidades del siguiente fonema para cada uno de los 3 haces. Mantiene las claves y valores de cada haz entre llamadas. La decodificación se realiza mediante búsqueda por haces: se parte de `bos`, se extienden los haces con los mejores fonemas siguientes y se conservan los 3 mejores; un haz que alcanza `eos` finaliza, y se detiene cuando los 3 mejores han terminado o tras 39 posiciones.

El vocabulario de salida consta de 68 índices: 0 para relleno, 1-65 para fonemas, 66 para `bos` y 67 para `eos`. Cada archivo `.alk` incorpora además datos auxiliares por idioma: regiones, una lista de excepciones (palabras que el modelo solo falla, por región), palabras del diccionario con guion o apóstrofo, y géneros de sustantivos para números escritos con palabras. El SDK de Alkove gestiona las excepciones, el corte de palabras de más de 33 letras y los fenómenos fonéticos entre palabras (liaison francesa, asimilaciones en español y catalán, sonorización en neerlandés y polaco). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Conversión grafema-fonema en 11 idiomas, devolviendo las 3 pronunciaciones más probables con sus probabilidades.
- Manejo de nombres propios, marcas y palabras inventadas, no solo palabras de diccionario.
- Soporte de variantes regionales: inglés americano y británico, español de España y Latinoamérica, portugués de Brasil y Portugal.
- Tratamiento de acrónimos mediante el indicador `caps`.
- Gestión de excepciones por región y de palabras con guion o apóstrofo.
- Fenómenos fonéticos entre palabras: liaison francesa, asimilaciones en español y catalán, sonorización en neerlandés y polaco.
- Ejecución en el dispositivo: nativa o en WebAssembly, en un solo hilo, sin envío de datos a servidores.
- Integración mediante SDK para navegador (npm), Python, Android y Swift.
- No soporta generación de texto libre, razonamiento, código, matemáticas, visión ni tool calling; su alcance es exclusivamente la fonemización.

## Casos de uso

- Palabras de activación personalizadas: alkove-lex-1 genera la pronunciación de nombres de usuario o marcas inventadas para que alkove-spot pueda detectarlas como wake words, con la ventaja de ejecutarse en el dispositivo sin latencia de red.
- Comandos de voz en el navegador: el SDK de Alkove emplea el modelo para fonemizar comandos definidos por el desarrollador y compararlos con la entrada de audio, todo en WebAssembly en un solo hilo.
- Asistentes de voz en aplicaciones móviles: mediante los SDK de Android y Swift, el modelo permite construir interfaces de voz que respetan la privacidad al no enviar audio ni texto a servidores.
- Corrección de pronunciación en herramientas de aprendizaje de idiomas: el modelo devuelve las 3 pronunciaciones más probables con sus probabilidades, lo que permite mostrar alternativas al estudiante y comparar su producción con la referencia.
- Fonemización para síntesis de voz en el borde: aunque el modelo está fuera de alcance para frases completas, puede emplearse palabra a palabra para alimentar un sintetizador ligero en aplicaciones de lectura o accesibilidad.
- Normalización de nombres propios en sistemas de dictado: el modelo convierte nombres y marcas a fonemas para mejorar el reconocimiento o la búsqueda por voz en entornos con vocabulario abierto.
- Diccionarios de pronunciación offline: aplicaciones de consulta que necesitan pronunciaciones de palabras inventadas o préstamos sin conexión, con latencia de aproximadamente 1 ms por palabra.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre palabras retenidas de cada idioma, nunca vistas en entrenamiento, con el modelo solo y sin la lista de excepciones. Métrica: primera pronunciación correcta frente al diccionario.

| Idioma | Primera pronunciación correcta (%) | Palabras retenidas |
|---|---|---|
| fr | 87,1 | 2.112 |
| en | 75,1 | 2.296 |
| es | 97,3 | 2.850 |
| pt | 82,4 | 2.646 |
| it | 92,7 | 1.745 |
| ca | 94,0 | 955 |
| ro | 93,9 | 425 |
| de | 85,5 | 2.786 |
| nl | 88,7 | 943 |
| pl | 98,4 | 3.171 |
| sv | 83,5 | 1.082 |
| Media | 89,0 | 21.011 |

Rendimiento declarado: entre 0,37 y 1,5 MB por idioma; aproximadamente 0,9 ms por palabra en CPU nativa, un hilo, Galaxy Z Fold8 (Android 17); aproximadamente 1,1 ms por palabra en CPU nativa, un hilo, Apple M1 Max (macOS).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU. El tamaño por idioma es de 0,37 a 1,5 MB, por lo que cabe holgadamente en memoria RAM de cualquier dispositivo.
- GPU recomendadas: no requiere GPU; está diseñado para CPU de un solo hilo.
- Cabe en cualquier GPU de consumo, aunque no es necesario utilizarla.
- Opciones de despliegue: motor Alkove (Rust, Apache-2.0) de forma nativa o en WebAssembly; SDK de Alkove para navegador (npm), paquete Python, SDK de Android y paquete Swift para iOS.
- Latencia y throughput estimados: aproximadamente 0,9 ms por palabra en Galaxy Z Fold8 y 1,1 ms por palabra en Apple M1 Max, en un solo hilo de CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, los sistemas G2P tradicionales basados en reglas o en modelos seq2seq (por ejemplo, implementaciones con redes recurrentes o transformers pequeños) suelen requerir más memoria y no ofrecen ejecución en WebAssembly con pesos de 4 bits ni devolución de probabilidades por haz. No obstante, no se dispone de cifras verificables para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Ejecución en dispositivo |
|---|---|---|---|---|
| alkove-lex-1 | no disponible | 33 caracteres por palabra | Apache-2.0 | Sí (CPU, WebAssembly) |
| Alternativas G2P seq2seq | no disponible | no disponible | variable | No disponible |

## Limitaciones y advertencias

- Solo cubre los 11 idiomas indicados; una palabra se lee con las reglas del idioma seleccionado, lo que puede producir resultados incorrectos en préstamos de otras lenguas.
- No está pensado para fonemizar frases completas orientadas a síntesis de voz: funciona palabra a palabra.
- Solo admite el conjunto de 65 fonemas de alkove-spot-1; no es compatible con otros inventarios fonéticos.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El inglés obtiene el rendimiento más bajo (75,1 %), lo que puede requerir la lista de excepciones para aplicaciones sensibles a la precisión.
- El modelo devuelve las pronunciaciones más probables, no una verdad única; existe riesgo de pronunciación incorrecta en nombres poco frecuentes o palabras inventadas.
- No se dispone de información sobre sesgos lingüísticos o demográficos en los datos de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de copyright incluido en el archivo NOTICE.
- La integración requiere el motor o los SDK de Alkove; el formato `.alk` es propio y está documentado, pero no es un formato estándar de la industria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-spot-1 (referencia al conjunto de fonemas) y https://huggingface.co/alkove-ai/alkove-lex-1
- Sitio web de Alkove: https://alkove.ai
- Motor Alkove (Rust): https://github.com/alkove-ai/alkove/tree/main/crates/engine
- Documentación del formato `.alk`: https://github.com/alkove-ai/alkove/blob/main/crates/engine/FORMAT.md
- SDK para navegador (npm): https://www.npmjs.com/package/alkove
- Paquete Python: https://pypi.org/project/alkove/
- SDK de Android: https://github.com/alkove-ai/alkove/tree/main/android
- Paquete Swift para iOS: https://github.com/alkove-ai/alkove/tree/main/ios
