# HarfStudio/Unlimited-OCR-2-GGUF

## Resumen
Unlimited-OCR-2-GGUF es la conversión a formato GGUF del modelo de OCR y parsing de documentos Unlimited-OCR-2, desarrollado originalmente por Baidu y convertido por HarfStudio para su uso en su aplicación de OCR y edición de PDF offline (HarfStudio) en macOS y Windows. El modelo está pensado para tareas de reconocimiento óptico de caracteres y extracción estructurada de información a partir de imágenes de documentos.

La conversión incluye dos cuantizaciones del modelo de lenguaje (Q8_0 y Q6_K) más un proyector de visión en F16, con un total de aproximadamente 2.930 millones de parámetros en el modelo de lenguaje. La característica técnica más destacable es que Unlimited-OCR-2 emplea una rotación de atención basada en posiciones 2D conscientes de la página ("page2d"), una innovación que llama.cpp no soporta de forma nativa, por lo que estos ficheros requieren una versión parcheada de llama.cpp para funcionar correctamente.

La relevancia de esta publicación es doble: por un lado, ofrece una vía para ejecutar un modelo de OCR de Baidu en local con llama.cpp; por otro, su carácter de repositorio de verificación (con hashes SHA-256 publicados para cada fichero) permite auditar exactamente qué modelo ejecuta la aplicación HarfStudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención densa (el original usa atención dispersa con indexador y router; la conversión GGUF descarta esos 109 tensores) y rotación de atención "page2d" |
| Parametros totales | 2.934.734.080 (modelo de lenguaje); el proyector de visión es adicional |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (8 bits), Q6_K (6 bits); proyector de visión en F16 |
| Idiomas soportados | No disponible |
| Licencia | MIT (licencia de Baidu, sin modificar) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es Unlimited-OCR-2 de Baidu, un modelo multimodal de OCR y parsing de documentos. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` (modelo de lenguaje a bf16, proyector a F16) y `llama-quantize` (Q8_0 y Q6_K) a partir de los pesos oficiales `baidu/Unlimited-OCR-2` en la revisión `cb16b920ec2249c4b280f3aa67942e00b5099122`, compuestos por dos ficheros safetensors de 4.998.430.312 y 1.689.875.264 bytes respectivamente.

La innovación técnica clave del modelo original es la rotación de atención por posiciones 2D conscientes de la página ("page2d"), que permite al modelo razonar sobre la disposición espacial del documento. Esta característica no está soportada por llama.cpp estándar, por lo que HarfStudio publica un parche (`patches/llama.cpp/0001-unlimited-ocr2-page2d.patch`) sobre el commit `5f490d7bfe78844e6390c869454c149fd7e003a8`. El conversor elimina los 109 tensores del indexador y router de atención dispersa, ya que llama.cpp ejecuta atención densa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Parsing de documentos: extracción de texto y estructura a partir de páginas.
- Procesamiento multimodal: el modelo combina un proyector de visión con el modelo de lenguaje.
- Conversacional: la etiqueta `conversational` indica soporte para interacción por turnos.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.

## Casos de uso
- Digitalización de archivos offline: la aplicación HarfStudio descarga estos GGUF y verifica tamaño y SHA-256 antes de usarlos, permitiendo OCR local sin conexión en macOS y Windows.
- Extracción de texto de PDF escaneados: el modelo procesa imágenes de páginas y devuelve texto, útil para pipelines de digitalización documental en entornos con requisitos de privacidad.
- Parsing estructurado de facturas y formularios: la atención "page2d" consciente de la disposición espacial facilita la extracción de campos en documentos con estructura tabular.
- Integración en aplicaciones de escritorio: al ejecutarse con llama.cpp, puede embeberse en apps nativas sin depender de servicios en la nube.
- Auditoría de modelos en producción: los hashes SHA-256 publicados permiten verificar la integridad de los pesos antes de desplegarlos.
- Procesamiento por lotes en servidores: con la cuantización Q8_0 y 16 GB de memoria, puede ejecutarse en máquinas de gama media para digitalización masiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: Q8_0 requiere 16 GB de memoria o más; Q6_K está pensado para equipos con menos memoria y GPU de 8 GB. El proyector de visión F16 ocupa 825 MB adicionales.
- GPU recomendadas: no se especifican modelos concretos; el autor indica GPU de 8 GB para Q6_K.
- Compatibilidad con GPU de consumo: sí, Q6_K está diseñado para GPU de 8 GB.
- Opciones de despliegue: llama.cpp parcheado (commit `5f490d7bfe78844e6390c869454c149fd7e003a8` más el parche page2d). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base es `baidu/Unlimited-OCR-2`, del que esta publicación es una conversión a GGUF con cuantizaciones Q8_0 y Q6_K; no se han facilitado datos de rendimiento de alternativas.

## Limitaciones y advertencias
- Requiere llama.cpp parcheado: una versión sin parche carga los ficheros pero "no lee nada útil", según el autor.
- La conversión descarta los 109 tensores del indexador y router de atención dispersa; el modelo se ejecuta con atención densa, lo que puede afectar al rendimiento respecto al original.
- La cuantización Q6_K puede producir bytes distintos según la plataforma; los ficheros publicados se generaron en macOS.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- Licencia MIT, sin restricciones conocidas para uso comercial, si bien el autor aclara que HarfStudio no está afiliado ni respaldado por Baidu.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (diciembre de 2026).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/HarfStudio/Unlimited-OCR-2-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- HarfStudio (GitHub): https://github.com/dbugom/harfstudio
- Baidu Unlimited-OCR (GitHub): https://github.com/baidu/Unlimited-OCR
