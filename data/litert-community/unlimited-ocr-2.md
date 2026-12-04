# litert-community/Unlimited-OCR-2

## Resumen

Unlimited-OCR-2 es un modelo de visión-lenguaje especializado en el análisis y extracción estructurada de documentos. Desarrollado originalmente por Baidu (publicado el 27 de octubre de 2026), esta versión concreta es una conversión realizada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`), pensada para ejecución on-device en dispositivos móviles y equipos de sobremesa sin aceleradores dedicados. El modelo resuelve un problema muy concreto: convertir una imagen de página en una representación estructurada de su contenido (bloques de diseño con etiqueta, caja delimitadora y contenido, tablas en HTML y fórmulas en LaTeX) sin depender de infraestructura en la nube.

La arquitectura combina un codificador visual DeepEncoder (SAM ViT-B y CLIP-L con proyector, 401 millones de parámetros) y un decodificador de texto de 12 capas basado en DeepSeek-V2 (2.9 mil millones de parámetros, con la primera capa densa y 11 capas de mezcla de expertos con 64 expertos enrutados, 6 activos por token y 2 compartidos). El decodificador incorpora DASH, una atención de bloques dispersos en la que un enrutador selecciona 12 bloques de 32 posiciones por consulta. El total ronda los 3.3 mil millones de parámetros.

La relevancia de esta conversión está en que permite ejecutar OCR de documentos de alta calidad en un iPhone 18 Pro (unos 11 segundos por página en CPU) o en un Galaxy S26 (19-25 segundos), con un archivo de 3.81 GB en cuantización int8. Frente al modelo original, que procesa varias páginas por petición, esta versión procesa una página por petición en una vista de 1024 × 1024 píxeles (273 tokens de imagen), que es la misma vista que el original aplica a cada página de un documento multipágina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador DeepEncoder (SAM ViT-B + CLIP-L + proyector) y decodificador de texto DeepSeek-V2 con MoE y atención DASH |
| Parámetros totales | ~3.3 mil millones (401 M visión + 2.9 mil millones texto) |
| Parámetros activos | 6 de 64 expertos enrutados por token en 11 de las 12 capas (más 2 expertos compartidos) |
| Longitud de contexto | 4096 tokens (279 ocupados por el prompt de página, hasta 3817 para la respuesta) |
| Tipos de cuantización | int8 en capas lineales del decodificador, int8 en tabla de embeddings, fp16 en codificador visual y proyector; router DASH y tabla de posiciones en float |
| Idiomas soportados | Multilingüe (sin listado explícito de idiomas) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo único de 3.81 GB |

## Arquitectura y entrenamiento

El modelo es un vision-language de dos torres. El codificador visual DeepEncoder integra SAM ViT-B y CLIP-L con un proyector que comprime cada página en 273 tokens de imagen a partir de una vista de 1024 × 1024. El decodificador de texto sigue el diseño DeepSeek-V2: 12 capas, la primera densa y las 11 restantes con mezcla de expertos (64 expertos enrutados, 6 activos por token, 2 compartidos). La innovación principal es DASH, una atención de bloques dispersos en la que, para cada consulta, un enrutador elige 12 bloques de 32 posiciones a los que atender, lo que reduce el coste computacional del decodificador sin renunciar a contexto largo.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo original de Baidu se publicó el 27 de octubre de 2026 y esta conversión se generó con la herramienta `hf-to-litertlm` para LiteRT-LM 0.19.0. La conversión no reentrena pesos: repaqueta los mismos pesos del modelo original en formato LiteRT-LM, con cuantización int8 en las capas lineales del decodificador y fp16 en el codificador visual. El resultado se ha validado contra el original: en 19 pruebas sobre la CPU de un Galaxy S26, esta versión produjo respuestas idénticas carácter a carácter a las de una revisión anterior del archivo.

## Capacidades

- Análisis de documentos página a página: descompone la imagen en bloques de diseño, cada uno con etiqueta (`title`, `text`, `table`, `equation`, etc.), caja delimitadora y contenido.
- Reconocimiento de tablas: las extrae como HTML estructurado.
- Reconocimiento de fórmulas: las extrae como LaTeX.
- OCR multilingüe: la model card declara soporte multilingüe sin especificar la lista de idiomas.
- Procesamiento de imágenes con orientación EXIF: el script de referencia aplica la orientación EXIF y centra la página en un cuadrado gris antes de la inferencia.
- Ejecución on-device: pensado para CPU o GPU integrada en dispositivos móviles y Mac, sin necesidad de servidores.
- Selección de backend por componente: el codificador visual y el decodificador de texto pueden ejecutarse independientemente en CPU o GPU.
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades de agente, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Digitalización de facturas y recibos en movilidad: la aplicación captura la foto, aplica la orientación EXIF, la centra en un cuadrado gris y ejecuta el modelo en CPU del teléfono; el resultado son bloques etiquetados con los importes y las líneas de detalle, útil para apps de contabilidad personal sin conexión.
- Extracción de tablas de informes financieros: el modelo devuelve las tablas como HTML, lo que permite parsearlas directamente a estructuras de datos para su carga en hojas de cálculo o bases de datos.
- Conversión de artículos científicos a Markdown o LaTeX: las fórmulas se devuelven en LaTeX y el texto en bloques etiquetados, lo que facilita la reconstrucción del documento en un formato editable.
- Procesamiento de formularios administrativos en campo: en un iPhone 18 Pro el modelo lee una página en unos 11 segundos en CPU, suficiente para flujos de trabajo de inspección o atención al ciudadano sin conectividad.
- Archivado y búsqueda de documentos escaneados: al etiquetar cada bloque (título, texto, tabla) se puede indexar el contenido por tipo de elemento y habilitar búsquedas estructuradas sobre el archivo histórico.
- Accesibilidad: conversión de documentos impresos a texto estructurado en el propio dispositivo, sin enviar imágenes a servicios externos, lo que preserva la privacidad del contenido.
- Procesamiento por lotes en Mac: con el backend GPU (WebGPU) el modelo alcanza 98-99 tokens por segundo y supera 18 de 19 pruebas de validación, adecuado para digitalizar lotes de documentos en un equipo de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones de latencia y throughput en dispositivos concretos:

| Dispositivo | Backend | Latencia por página | Notas |
|---|---|---|---|
| iPhone 18 Pro | CPU | ~11 s | Con caché del runtime ya escrita |
| iPhone 18 Pro | CPU (caché vacía) | 14.5 s (párrafo) | Primer arranque |
| iPhone 18 Pro | GPU (Metal, caché vacía) | 13.8 s (párrafo) | Primer arranque |
| Galaxy S26 | CPU | 19-25 s | Incluye creación del motor |
| Galaxy S26 | GPU (decodificador) | 25-31 s | Más lento que CPU |
| Galaxy S26 | GPU (decodificador + visión) | fallo | Memoria reducida a 0.82 GiB, proceso detenido |
| Mac | GPU (WebGPU) | 98-99 tok/s | 18 de 19 pruebas superadas |
| Mac | CPU | 55-56 tok/s | 17 de 19 pruebas superadas |

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 3.81 GB; en el Galaxy S26 con decodificador y codificador visual en GPU la memoria disponible cayó a 0.82 GiB y el proceso se detuvo, por lo que se recomienda al menos 4-6 GB libres para uso estable.
- GPU recomendadas: no se documentan GPU de escritorio concretas; el backend GPU en Mac funciona sobre WebGPU con LiteRT-LM 0.19.0 y 0.20.0.
- ¿Cabe en GPU de consumo? No hay datos específicos para RTX 4090, A100 o H100. El modelo está pensado para ejecución on-device en móviles y Mac, no para servidores con GPU dedicada.
- Opciones de despliegue: LiteRT-LM (versión 0.19.0 o 0.20.0) con Python 3.10 o superior, mediante el script `ocr_unlimited.py` del repositorio `hf-to-litertlm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. En Mac con GPU se alcanzan 98-99 tok/s; en CPU de móvil, entre 11 y 25 segundos por página según dispositivo.
- Almacenamiento: el runtime genera archivos de caché de aproximadamente 4.4 GB (CPU) y 2.8 GB (GPU) en Mac junto al modelo.
- Teléfonos Android de 8 GB: una compilación anterior no se pudo ejecutar a velocidad usable en un Pixel 8a.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo orientativo, se puede comparar con el modelo original del que deriva:

| Modelo | Parámetros | Contexto | Formato | Licencia | Ejecución |
|---|---|---|---|---|---|
| Unlimited-OCR-2 (original, Baidu) | ~3.3 mil millones | Multipágina por petición | Pesos originales | MIT | Servidor/GPU |
| Unlimited-OCR-2 LiteRT-LM (esta versión) | ~3.3 mil millones | 4096 tokens, una página por petición | `.litertlm` (3.81 GB) | MIT | On-device (CPU/GPU móvil y Mac) |

## Limitaciones y advertencias

- Una página por petición: a diferencia del original, esta conversión no procesa documentos multipágina en una sola solicitud; hay que invocar el modelo página a página.
- Sin control del prompt: la plantilla del archivo fija el prompt (`<PAGE>` más la instrucción `Multi page parsing.`); el usuario no puede personalizar las instrucciones.
- Redimensionado sin preservar aspecto: LiteRT-LM redimensiona toda imagen a 1024 × 1024 sin mantener la relación de aspecto y sin leer la orientación EXIF; el script de referencia compensa esto con relleno gris, pero una integración propia debe replicar ese preprocesado.
- Problemas de memoria en GPU móvil: en el Galaxy S26, con decodificador y codificador visual en GPU, la memoria disponible cayó a 0.82 GiB y el proceso se detuvo; se recomienda CPU en Android.
- Diferencias de correctitud entre backends: en iPhone 18 Pro la GPU falló en la foto de un recibo y la CPU en la foto de un formulario; en Mac la GPU superó 18 de 19 pruebas y la CPU 17 de 19. No hay garantía de resultados idénticos entre backends.
- Dispositivos de 8 GB: no se pudo ejecutar una compilación anterior a velocidad usable en un Pixel 8a.
- Idiomas: se declara soporte multilingüe, pero no se detalla la lista ni la calidad por idioma.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de extracción, el riesgo principal es la omisión o deformación de contenido en páginas densas o de baja calidad.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base de Baidu y de los componentes (SAM, CLIP, DeepSeek-V2) que puedan arrastrar licencias propias.
- Madurez: la conversión se publicó el 4 de noviembre de 2026 y se actualizó el 29 de noviembre de 2026; el ecosistema LiteRT-LM es reciente y la API puede cambiar entre versiones (0.19.0 y 0.20.0 ya difieren).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Unlimited-OCR-2
- Modelo base original: https://huggingface.co/baidu/Unlimited-OCR-2
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Script de inferencia `ocr_unlimited.py`: https://github.com/john-rocky/hf-to-litertlm/blob/main/unlimitedocr2_work/ocr_unlimited.py
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
