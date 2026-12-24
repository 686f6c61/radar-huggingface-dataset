# CrimsonMartin/unfiglet

## Resumen

unfiglet es un modelo de reconocimiento óptico de caracteres (OCR) especializado en leer banners de arte ASCII generados con FIGlet y devolver el texto plano correspondiente. Lo desarrolla Michael Folz dentro del proyecto ASCII Guard y se publica en Hugging Face bajo el identificador CrimsonMartin/unfiglet. Su propósito es resolver un problema concreto de búsqueda: un buscador de texto convencional no encuentra la cadena "hello world" dentro de un banner FIGlet, pero unfiglet lee directamente los caracteres dibujados y devuelve la transcripción.

El modelo es una red convolucional pequeña (764.156 parámetros según los metadatos del Hub, 762.748 según la model card) entrenada con PyTorch y distribuida en formato safetensors. No es un transformer ni un pipeline de Transformers: es un módulo PyTorch personalizado con una función `read_banner`. Está entrenado sobre una o dos palabras en inglés en minúsculas, de 3 a 10 letras cada una, renderizadas en 48 fuentes FIGlet, con un alfabeto limitado a `a`-`z` y espacio.

Su relevancia es acotada pero clara: cubre un nicho (colecciones de banners FIGlet cortos que se quieren hacer indexables) con un modelo minúsculo que puede ejecutarse en CPU y con una licencia MIT permisiva. No debe confundirse con un OCR generalista: no lee dígitos, puntuación, mayúsculas, párrafos ni imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) con decodificador CTC greedy |
| Parámetros totales | 764.156 (metadatos del Hub); 762.748 según la model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada en rejilla de hasta 12 filas × 184 columnas; rejilla de 16 × 192 con márgenes en entrenamiento) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (alfabeto `a`-`z` y espacio) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), con código Python acompañante |

## Arquitectura y entrenamiento

unfiglet es una red convolucional que lee a lo largo de la rejilla de caracteres del banner y decodifica con CTC greedy, sin corrección de palabras ni modelo de lenguaje posterior. La entrada se procesa como una rejilla de texto (hasta 12 filas por 184 columnas en el cargador de ejemplo; en entrenamiento se usó una rejilla de 16 × 192 con márgenes). No hay mecanismo de atención ni decodificación especulativa documentado.

El entrenamiento se realizó con pyfiglet 1.0.4 renderizando palabras de la lista filtrada Google 10,000 English (US, sin palabras malsonantes). El split contenía 6.927 palabras de entrenamiento, 883 de validación y 919 de test, y las parejas de palabras se muestrearon aleatoriamente, no extraídas de frases naturales. Se usó AdamW, 10 épocas, 655.360 ejemplos, semilla 20261217 y una única RTX A4500; la época 9 fue la de menor CER de validación. El archivo `model.safetensors` contiene solo los tensores de inferencia seleccionados, con digest propio en `SHA256SUMS` y un SHA-256 del checkpoint fuente indicado en la model card.

## Capacidades

- Reconocimiento de texto en banners FIGlet: devuelve la cadena de texto a partir del arte ASCII, siempre que se conserven los saltos de línea y los espacios.
- Alfabeto restringido a `a`-`z` y espacio; no devuelve dígitos, puntuación ni mayúsculas.
- Entrada de una o dos palabras en minúsculas de 3 a 10 letras cada una.
- Funciona sobre 48 fuentes FIGlet vistas en entrenamiento (listadas en `config.json`).
- No requiere etiqueta de fuente, captura de pantalla ni diccionario.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión sobre imágenes: trabaja sobre texto plano con la rejilla del banner.

## Casos de uso

- Indexación de colecciones de banners FIGlet: extraer el texto de cada banner para añadirlo a un índice de búsqueda, de modo que una consulta como "hello world" encuentre el banner aunque el arte ASCII no contenga esa cadena literal.
- Búsqueda y deduplicación en repositorios de arte ASCII: transcribir banners almacenados en ficheros de texto para agruparlos o etiquetarlos automáticamente.
- Catalogación de firmas y cabeceras en documentación técnica: convertir cabeceras FIGlet de READMEs o ficheros de ayuda en metadatos legibles.
- Detección de contenido en foros o chats con arte ASCII: recuperar el texto subyacente de banners cortos para moderación o filtrado básico.
- Limpieza de corpus para entrenamiento: normalizar banners FIGlet que aparecen en datos de texto y sustituirlos por su transcripción plana.
- Herramienta de línea de comandos para desarrolladores: integrar `read_banner` en scripts que procesen directorios de banners y generen un índice JSON con la transcripción de cada fichero.
- Verificación de pipelines de renderizado: comprobar que un banner generado con una fuente concreta se corresponde con la palabra esperada (con la cautela de que fuentes como `mini` pueden producir salidas idénticas para palabras distintas como `clay` y `day`).

## Benchmarks y rendimiento

Resultados de evaluación publicados en la model card. El split de vocabulario se hizo antes del renderizado: las palabras de test no aparecieron en entrenamiento ni validación, pero todas las fuentes de test sí se vieron en entrenamiento. Exact match incluye espacios; CER es el total de ediciones dividido por el total de caracteres objetivo.

| Entrada de test generada | Exact / total | Exact match | CER |
|---|---:|---:|---:|
| Una palabra | 4.411 / 4.467 | 98,75 % | 0,0024 |
| Dos palabras | 3.560 / 3.725 | 95,57 % | 0,0048 |
| Combinado | 7.971 / 8.192 | 97,30 % | 0,0040 |

El muestreo con reemplazo produjo 7.964 rejillas de test distintas. Tres fuentes concentraron 150 de los 221 errores: `italic` (92/170 correctas), `straight` (135/170) y `mini` (155/192). El detalle por fuente está en `test.json`. Estos resultados describen una única ejecución de entrenamiento y una distribución sintética, no banners arbitrarios del mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 764.156 parámetros en fp32 los pesos ocupan aproximadamente 3 MB, por lo que cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se requieren GPU; el entrenamiento se hizo en una RTX A4500, pero la inferencia es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 4090, RTX 3060, etc.), con un consumo de memoria despreciable.
- Opciones de despliegue: no es un pipeline de Transformers ni tiene integración documentada con vLLM, llama.cpp, Ollama o TGI. El despliegue previsto es cargar `model.py` y `model.safetensors` con PyTorch y safetensors, usando la función `read_banner`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Los OCR generalistas (por ejemplo, motores tipo Tesseract o modelos de visión-lenguaje) abordan el reconocimiento de texto en imágenes, mientras que unfiglet está especializado en arte ASCII FIGlet con un alfabeto y un formato de entrada muy restringidos; no hay datos de rendimiento de esos sistemas sobre este dominio concreto en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unfiglet | 764.156 | No disponible (rejilla 12 × 184) | MIT | Hugging Face (CrimsonMartin/unfiglet) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alfabeto limitado: solo `a`-`z` y espacio; no reconoce dígitos, puntuación ni mayúsculas.
- Entrada restringida a una o dos palabras en minúsculas de 3 a 10 letras cada una; no está validado en párrafos, pegados editados ni imágenes.
- No validado en fuentes FIGlet no vistas en entrenamiento: solo se ha evaluado con las 48 fuentes de entrenamiento.
- Ambigüedad de fuente: palabras distintas pueden renderizarse de forma idéntica en algunas fuentes (por ejemplo, `clay` y `day` en `mini`), por lo que conviene conservar el banner junto a la transcripción.
- Riesgo de error concentrado en fuentes concretas: `italic`, `straight` y `mini` acumulan la mayoría de los fallos.
- Los resultados de benchmark provienen de una única ejecución y de una distribución sintética, no de banners reales.
- La licencia MIT cubre los pesos y el código Python acompañante, pero las fuentes de terceros, las listas de palabras y las dependencias mantienen sus propios términos.
- El modelo no es un pipeline de Transformers: requiere revisar `model.py` y cargarlo con PyTorch y safetensors; no hay integración documentada con servidores de inferencia estándar.
- El cargador de ejemplo rechaza entradas mayores de 12 filas por 184 columnas en lugar de recortarlas silenciosamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CrimsonMartin/unfiglet
- Lista de palabras Google 10,000 English (US, sin palabras malsonantes): https://github.com/first20hours/google-10000-english
- Referencia bibliográfica citada: Michael Folz, *ASCII Guard: Reading Words and Pictures Drawn with Text*, Sección 2 y Apéndice A (no se proporciona URL en la información disponible).
