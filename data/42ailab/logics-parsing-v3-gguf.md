# 42ailab/Logics-Parsing-V3-GGUF

## Resumen

Logics-Parsing-V3 es un modelo de visión-lenguaje de 0,8 mil millones de parámetros especializado en el análisis y la extracción estructurada de documentos. Fue desarrollado por el equipo Logics de Alibaba sobre una arquitectura de la familia Qwen3.5 y se publica bajo licencia Apache-2.0. Su función es convertir imágenes de páginas (escaneos, artículos, fotografías de documentos) en texto estructurado, preservando la jerarquía de encabezados, el contenido del cuerpo, las tablas y las fórmulas matemáticas en lugar de aplanarlo todo en un flujo de caracteres.

El repositorio que nos ocupa, 42ailab/Logics-Parsing-V3-GGUF, no es un modelo nuevo: es una conversión cuantizada a formato GGUF producida por 42ailab para que el modelo original pueda ejecutarse de forma totalmente local y offline en macOS, Windows y Linux mediante llama.cpp. El paquete incluye el decodificador de texto en Q8_0 (774 MB) y el codificador visual en F16 (195 MB), de modo que el conjunto completo ocupa menos de 1 GB y cabe en un portátil convencional.

La relevancia actual del modelo reside en su relación entre tamaño y capacidad: con solo 752 millones de parámetros aborda un problema —el parseo de documentos con estructura compleja— que habitualmente se resuelve enviando los archivos a servicios en la nube. Al ejecutarse en local, resulta adecuado para contratos, documentación interna y borradores no publicados que no deberían salir de la máquina del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basada en la familia Qwen3.5; decodificador de texto más codificador visual |
| Parámetros totales | 752.393.024 (aproximadamente 0,8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 para el decodificador de texto; F16 para el codificador visual (se comparó Q8_0 frente a Q4_K_M con resultado idéntico) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Logics-Parsing-V3-Q8_0.gguf y mmproj-Logics-Parsing-V3-f16.gguf) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de visión-lenguaje de la familia Qwen3.5, con un decodificador de texto de 0,8B parámetros y un codificador visual separado que en esta conversión se mantiene en F16 para no degradar la lectura de imágenes. La innovación técnica que destaca el autor original es el parseo con estado recurrente entre páginas: en lugar de forzar un documento completo dentro de una única ventana de contexto, el modelo transporta un estado estructural compacto de una página a la siguiente, de forma que la calidad se degrada más lentamente a medida que el documento crece. Además, la jerarquía de encabezados, la fusión de contenido entre páginas y la asociación entre figuras y texto se generan en una sola pasada del modelo, sin una cadena de reglas añadida a posteriori.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a GGUF realizada por 42ailab no modifica los pesos más allá de la cuantización: el autor verificó carácter a carácter que la salida de Q8_0 y Q4_K_M era idéntica en una misma página y, por ello, decidió distribuir Q8_0 para no asumir ningún riesgo de precisión.

## Capacidades

- Extracción de texto estructurado a partir de imágenes de páginas: encabezados como encabezados, cuerpo como cuerpo, tablas como tablas y fórmulas como fórmulas.
- Reconocimiento óptico de caracteres (OCR) sobre escaneos de libros, artículos científicos y fotografías de documentos.
- Preservación de notación matemática y conversión a LaTeX, incluidos superíndices y expresiones con negación lógica.
- Detección y delimitación de regiones de layout mediante cajas (figuras, ilustraciones y gráficos).
- Procesamiento multimodal imagen-texto a texto (pipeline image-text-to-text).
- Ejecución conversacional a través de llama.cpp.
- Capacidades multilingües limitadas a chino e inglés.
- No se documenta soporte de tool calling ni de razonamiento agéntico multi-paso.

## Casos de uso

- Digitalización de contratos y documentación interna: el modelo convierte fotografías o escaneos de páginas en texto estructurado sin que el archivo abandone la máquina del usuario, lo que resulta adecuado para material confidencial que no debe subirse a servicios en la nube.
- Extracción de tablas de informes financieros: al devolver las tablas como tablas en lugar de aplanar las celdas combinadas en una sola fila, permite alimentar directamente pipelines de análisis de datos con la estructura preservada.
- Procesamiento de artículos científicos: conserva fórmulas matemáticas y superíndices en LaTeX, de modo que el texto extraído puede reutilizarse en editores científicos o en repositorios de publicaciones sin retoques manuales.
- Archivado y búsqueda de libros escaneados: con menos de 1 GB de pesos y ejecución en CPU o Apple Silicon, se puede integrar en un flujo local de digitalización por lotes que procese página a página y genere índices de texto consultables.
- OCR de campo en dispositivos sin conectividad: al ejecutarse offline en macOS, Windows y Linux, sirve para fotografiar documentos en entornos sin red y obtener el texto estructurado en el propio portátil.
- Preprocesado para sistemas RAG sobre documentación escaneada: la salida estructurada (encabezados, cuerpo, tablas) facilita la fragmentación semántica previa a la indexación, en lugar de trocear un flujo de texto plano sin jerarquía.
- Verificación de calidad de digitalizaciones: la comprobación de fidelidad de cuantización y las pruebas sobre páginas concretas permiten usar el modelo como referencia para validar otras herramientas de OCR en un mismo lote de documentos.

## Benchmarks y rendimiento

El autor del repositorio remite a las cifras oficiales del repositorio original para MPDocBench y OmniDocBench v1.6. La única tabla con números publicada por el proyecto original y reproducida en esta model card es la de eficiencia en MPDocBench (420 documentos, 3.135 páginas, H100, batch size 1):

| Modelo | Tiempo total (min) | Tiempo por página (s) |
|---|---:|---:|
| Logics-Parsing-V3 | 72,46 | 1,39 |

Las comprobaciones propias del autor de la conversión (macOS, Apple Silicon, Q8_0 con codificador visual F16) son cualitativas y no constituyen un perfil de capacidades generalizable:

| Comprobación | Resultado |
|---|---|
| Fidelidad de cuantización (Q8_0 frente a Q4_K_M, misma página, carácter a carácter) | Idéntica |
| Página de libro en chino, palabra fácilmente confundible | Leyó correctamente «你来代入» |
| Página de libro en chino, notación matemática | Leyó correctamente «P(E｜¬H)» y la representó como `\neg` |
| Página de artículo en inglés | Superíndices LaTeX del bloque de autores y URL de proyecto y dataset preservados literalmente |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB de pesos en total (774 MB del decodificador Q8_0 más 195 MB del codificador visual F16), más el overhead del runtime de llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de memoria libre; también funciona en CPU y en Apple Silicon.
- GPU recomendadas: no se especifican modelos concretos; el proyecto original reporta sus cifras de eficiencia sobre H100, pero la conversión GGUF está pensada para hardware de consumo y portátiles.
- Opciones de despliegue: llama.cpp; el paquete se distribuye empaquetado para 42model, con aplicación de escritorio (Model Library → OCR) y CLI (`42model download logics-parsing-v3`).
- Latencia y throughput: el proyecto original reporta 1,39 segundos por página en MPDocBench sobre H100 con batch size 1; no se han publicado cifras de latencia para la ejecución local en CPU o Apple Silicon.
- Verificación de integridad: los valores sha256 por archivo están disponibles en la página de archivos del repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Logics-Parsing-V3 (esta conversión GGUF) | 0,8B | no disponible | Parseo de documentos con estado entre páginas | Apache-2.0 | Hugging Face, ModelScope, 42model |
| Logics-Parsing-V3 original | 0,8B | no disponible | Parseo de documentos con estado entre páginas | Apache-2.0 | Hugging Face, ModelScope, GitHub |
| Alternativas de OCR y parseo de documentos de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Solo está operativo el modo de página única en local: el modo de documento largo que transporta estado estructural entre páginas no está conectado en el motor local, por lo que no aparecen niveles de encabezado ni marcadores de continuación entre páginas.
- Las figuras y los gráficos devuelven una caja de localización, no su contenido; al no existir un almacén local de imágenes, esos bloques se omiten. El texto no se ve afectado.
- Las pruebas de palabras confundibles y notación matemática se basan en una única página cada una y no deben generalizarse como perfil de capacidades.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano ni de otras lenguas.
- Riesgo de alucinación y de errores de lectura en documentos con baja calidad de escaneo, tipografías poco habituales o layouts muy densos; no se han publicado tasas de error.
- No se documentan sesgos conocidos del modelo ni evaluaciones de sesgo.
- La licencia Apache-2.0 permite uso comercial, pero la capacidad pertenece al equipo Logics de Alibaba y esta conversión es una redistribución cuantizada; conviene conservar los avisos de atribución correspondientes.
- El repositorio tiene un volumen de adopción muy bajo (257 descargas y 1 like en el momento de la consulta), por lo que la validación comunitaria es escasa.
- La fecha de creación del repositorio (2026-09-22) es posterior a la fecha de referencia habitual de los modelos Qwen3.5; conviene verificar la procedencia y las sumas sha256 antes de desplegarlo en producción.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/42ailab/Logics-Parsing-V3-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Logics-MLLM/Logics-Parsing-V3
- Repositorio GitHub del proyecto original: https://github.com/alibaba/Logics-Parsing
- ModelScope: https://modelscope.cn/models/42ailab/Logics-Parsing-V3-GGUF
- Sitio del autor de la conversión: https://42ailab.com
- Plataforma de distribución: https://42model.com
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencia arXiv citada en los tags: arxiv:2603.09677 (no verificada en la información disponible)
