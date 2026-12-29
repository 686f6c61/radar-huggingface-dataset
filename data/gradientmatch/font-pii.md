# gradientmatch/font-pii

## Resumen
PII Mono es una fuente tipográfica monoespaciada (en formato WOFF2 y TTF) publicada por gradientmatch que detecta y resalta o bloquea datos personales identificativos (PII) en el momento de renderizar el texto, sin necesidad de ejecutar ningún modelo ni cargar pesos en memoria. La detección se implementa íntegramente mediante reglas OpenType del propio archivo tipográfico (`calt` y `ss01`), entre las que se incluye un pequeño modelo entrenado de reconocimiento de nombres compilado en tablas de búsqueda (lookups). El único archivo WOFF2 ocupa 198.272 bytes.

El componente de reconocimiento cubre nombres, direcciones de correo, teléfonos, tarjetas de pago, números de la Seguridad Social de EE. UU. y Canadá (SSN/SIN), direcciones postales, fechas de nacimiento y números de cuenta, salud, fiscales y de identificación. Está orientado a documentos empresariales y jurídicos en inglés de Estados Unidos y Canadá. El modelo se publica bajo la licencia OFL 1.1 y el código fuente bajo Apache 2.0.

Es relevante porque propone un enfoque alternativo a los pipelines clásicos de anonimización: cero latencia de inferencia, cero footprint de memoria y despliegue directo con una regla CSS, a cambio de una garantía de privacidad estrictamente visual (no modifica el texto subyacente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal servida: fuente OpenType con reglas de sustitución y un modelo entrenado de nombres compilado en lookups de la fuente |
| Parametros totales | No disponible (modelo de nombres embebido en la fuente; sin cifra publicada) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica: actúa sobre el texto completo en el momento del renderizado |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (`en`), orientado a Estados Unidos y Canada |
| Licencia | SIL Open Font License 1.1 (fuente); Apache License 2.0 (codigo fuente) |
| Formato de pesos | WOFF2 (`PIIMono.woff2`, 198.272 bytes) y TTF (`PIIMono.ttf`) |
| Tamano del repositorio | 0,0 GB (solo archivos tipográficos y licencia) |
| Pipeline declarado | token-classification |

## Arquitectura y entrenamiento
PII Mono no es un transformer ni un modelo de lenguaje: es una fuente tipográfica monoespaciada construida sobre IBM Plex Mono (con el nombre reservado "Plex" según la OFL) en la que la detección de PII se resuelve con características OpenType. La característica `calt` aplica las sustituciones contextuales que resaltan cada dato encontrado; combinada con `ss01` los datos se dibujan como bloques sólidos. Dentro de esas reglas hay un modelo entrenado de detección de nombres compilado en lookups, mientras que el resto de tipos de PII (correos, teléfonos, tarjetas, SSN/SIN, direcciones, fechas, números de cuenta, salud, fiscales y de identificación) se resuelven con reglas basadas en formato y etiquetas.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset del modelo de nombres ni procesos de RLHF/DPO; la model card remite al repositorio de GitHub para las fuentes y créditos de los datos con los que se entrenó el modelo de nombres. No se describe ninguna innovación adicional como decodificación especulativa o atención lineal.

## Capacidades
- Detección y resaltado visual de PII en inglés: nombres, direcciones de correo electrónico, números de teléfono, tarjetas de pago, SSN de EE. UU. y SIN de Canadá, direcciones postales, fechas de nacimiento, y números de cuenta, salud, fiscales y de identificación.
- Modo de bloqueo visual de los datos detectados activando también `ss01` (bloques sólidos).
- Funcionamiento sin ejecución de modelos: no requiere GPU, ni carga de pesos, ni latencia de inferencia; el trabajo lo hacen las reglas OpenType del archivo tipográfico.
- Integración vía CSS con `@font-face` y `font-feature-settings: "calt" 1` (y `"calt" 1, "ss01" 1` para bloqueo).
- Distribución en WOFF2 para web y TTF para escritorio y pruebas.
- No es una herramienta de redacción: no altera el contenido, solo su representación visual.

## Casos de uso
- Revisión visual de plantillas de contratos y documentos jurídicos en inglés (EE. UU. y Canadá): aplicar la fuente a previsualizaciones para que abogados o revisores vean de inmediato qué campos contienen PII antes de compartir la plantilla. Es adecuado porque no exige procesar el texto en un pipeline de NLP y se aplica con una única regla CSS.
- Presentaciones y demos en directo con datos de clientes: renderizar tablas o informes con `calt` activado para que la audiencia vea resaltados los datos sensibles sin necesidad de redactar manualmente los archivos, asumiendo que no es una redacción real.
- Herramientas internas de auditoría de documentos de empresa: usar `ss01` para bloquear visualmente correos, teléfonos, tarjetas y números fiscales en vistas de perfil o de expedientes, con bajo coste de mantenimiento al no depender de un modelo servido.
- Aplicaciones web de edición de textos legales o de RR. HH.: incorporar la fuente en campos de solo lectura o previsualizaciones para avisar de forma pasiva de que un documento contiene datos personales que no están redactados de verdad.
- Entornos restringidos (intranet, escritorio sin salida a internet): distribuir el TTF y aplicar la fuente en visores locales de documentos, aprovechando que no requiere descargar ni cargar ningún modelo.
- Pruebas y QA de herramientas de privacidad: comparar las marcas visuales de la fuente frente a detectores como Presidio o GLiNER PII sobre conjuntos de documentos de negocio, ya que el repositorio publica las tablas de benchmark del proceso.
- Maquetación de documentación interna sensible: usar la fuente en informes en inglés para EE. UU. y Canadá donde se quiera señalar visualmente identificadores (SSN, SIN, tarjetas, direcciones) sin montar un servicio de inferencia.

## Benchmarks y rendimiento
La model card publica la media sobre siete conjuntos públicos de documentos empresariales y jurídicos, evaluando la fuente tal como se dibuja:

| Herramienta | F1 medio | Recall medio | Marcas erroneas por 1.000 palabras |
|---|---|---|---|
| PII Mono | 84,9 | 78,3 | 2,3 |
| Cloaked Sans PII (fuente) | 66,7 | 56,6 | 3,6 |
| Presidio, tipos core | 71,3 | 61,5 | 4,4 |
| GLiNER PII small (Knowledgator), tipos core | 77,7 | 78,6 | 11,4 |
| GLiNER PII (NVIDIA), tipos core | 90,8 | 89,1 | 6,0 |

Nota: los valores de las alternativas se miden sobre los "tipos core" de cada herramienta; el repositorio de GitHub contiene el reglamento del benchmark, las tablas completas y los límites.

## Requisitos de hardware
- VRAM: no aplica; no se cargan pesos ni se ejecuta inferencia.
- GPU: innecesaria.
- Compatibilidad: funciona en cualquier entorno capaz de renderizar OpenType, incluidos navegadores modernos (WOFF2) y aplicaciones de escritorio con el TTF.
- Tamaño en disco: 198.272 bytes el archivo WOFF2; el TTF equivalente no se especifica.
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI; el despliegue es la inclusión de la fuente en el CSS o en el sistema de fuentes del sistema operativo.
- Latencia y throughput: no disponibles como cifras; al no haber inferencia, el coste es el propio renderizado tipográfico.

## Comparativa con modelos similares

| Herramienta | Tipo | F1 medio | Recall medio | Marcas erroneas/1.000 palabras | Licencia |
|---|---|---|---|---|---|
| PII Mono | Fuente OpenType | 84,9 | 78,3 | 2,3 | OFL 1.1 (codigo Apache 2.0) |
| Cloaked Sans PII | Fuente de privacidad | 66,7 | 56,6 | 3,6 | no disponible |
| Presidio (tipos core) | Libreria de deteccion | 71,3 | 61,5 | 4,4 | no disponible en la informacion proporcionada |
| GLiNER PII small (Knowledgator) | Modelo NER | 77,7 | 78,6 | 11,4 | no disponible en la informacion proporcionada |
| GLiNER PII (NVIDIA) | Modelo NER | 90,8 | 89,1 | 6,0 | no disponible en la informacion proporcionada |

Diferencias clave: los modelos GLiNER y Presidio operan sobre el texto y devuelven entidades que pueden usarse para redacción real; PII Mono solo cambia cómo se dibuja el texto y no sustituye ni elimina el contenido. Un detalle a tener en cuenta en la comparación es que GLiNER PII (NVIDIA) obtiene mejor F1 y recall, mientras que PII Mono destaca en la menor tasa de marcas erróneas (2,3 frente a 6,0 de NVIDIA y 11,4 de Knowledgator).

## Limitaciones y advertencias
- No es redacción: la model card advierte explícitamente de que copiar y pegar, buscar, los lectores de pantalla y el código fuente de la página siguen mostrando el texto original. Nunca debe usarse como único control de privacidad antes de compartir un documento.
- Los nombres se detectan por heurística y pueden no marcarse.
- La mayoría de números requiere una etiqueta o un formato conocido; un código o un número largo se marca independientemente de a quién pertenezca (falsos positivos incluidos).
- Cobertura geográfica e idiomática: solo inglés, con reglas pensadas para Estados Unidos y Canadá; no está validada para otros países ni idiomas.
- Un dato partido en dos líneas puede mostrarse solo parcialmente.
- Solo funciona si el texto está configurado en esta fuente y con `calt` activado; sin la fuente o sin la feature el resaltado no aparece.
- Uso comercial: la licencia OFL 1.1 permite su distribución y uso en documentos y productos, con las obligaciones propias de la OFL (incluido el nombre reservado "Plex" heredado de IBM Plex Mono); el código fuente va bajo Apache 2.0. Conviene revisar el texto íntegro de ambas licencias antes de redistribuir.
- El modelo de nombres embebido en las tablas OpenType no tiene datos publicados de entrenamiento; su rendimiento queda acotado a los siete conjuntos del benchmark.

## Enlaces
- Hugging Face: https://huggingface.co/gradientmatch/font-pii
- Repositorio de codigo fuente: https://github.com/gradientmatch/font-pii
- Model card y requisitos de uso: https://huggingface.co/gradientmatch/font-pii#readme
