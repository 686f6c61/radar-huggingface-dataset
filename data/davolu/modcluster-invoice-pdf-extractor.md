# davolu/modcluster-invoice-pdf-extractor

## Resumen

ModCluster Invoice and PDF Structured Extractor v1 es un sistema compuesto por cuatro modelos especializados de muy pequeño tamaño, diseñados por el autor davolu, que convierten texto de facturas o recibos (o PDFs de texto) en JSON estricto compatible con sistemas ERP, y después validan la aritmética monetaria. El conjunto está pensado para inferencia exclusivamente en CPU, sin GPU ni acceso a red, lo que lo hace adecuado para entornos con requisitos estrictos de privacidad o recursos limitados.

El sistema combina dos etiquetadores de secuencias BiGRU-CRF en int8 (para cabeceras y líneas de factura), un validador tabular basado en LightGBM con cinco boosters sobre características de aritmética decimal exacta, y un clasificador de convenciones basado en una CNN 1D sobre caracteres que alimenta un escritor determinista de JSON estricto. Los pesos no están en este repositorio, sino en el repositorio de Hugging Face del mismo autor bajo `v1/<model>/`.

Es relevante porque propone una alternativa determinista y ligera a los LLM generativos para extracción documental estructurada: al etiquetar spans en lugar de generar texto libre, elimina el riesgo de alucinación en los campos extraídos y garantiza la validez del esquema de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de 4 modelos: 2 BiGRU-CRF, 1 LightGBM (5 boosters), 1 CNN 1D sobre caracteres + escritor determinista |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (todos los modelos neuronales) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos alojados en el repo HF `davolu/modcluster-invoice-pdf-extractor`, carpeta `v1/<model>/`) |

## Arquitectura y entrenamiento

El sistema se compone de cuatro especialistas. El parser de cabeceras (`invoice-header-vendor-parser`) es un etiquetador BiGRU-CRF con embeddings de palabra, CNN sobre caracteres y características de layout, cuantizado a int8; se eligió esta arquitectura porque los campos de cabecera son spans del texto y el etiquetado de secuencias copia únicamente lo presente, sin generar contenido nuevo. El parser de líneas (`invoice-line-item-parser`) es otro BiGRU-CRF int8 que etiqueta líneas y totales en orden de lectura. El validador (`invoice-tax-total-validator`) es un modelo LightGBM con cinco boosters entrenados sobre características de aritmética decimal exacta. El formateador (`invoice-json-formatter`) es un clasificador de convenciones (orden de fecha, estilo de importe, moneda) con CNN 1D sobre caracteres en int8, acoplado a un escritor determinista de JSON estricto.

Los datos de entrenamiento provienen de CORD v2, ICDAR2019 SROIE y facturas de katanaml (mychen76 OCR) descargados del Hub, complementados con PDFs sintéticos generados localmente y leídos con `pdftotext -layout`, incluyendo tres layouts de test nunca vistos en entrenamiento. Los etiquetadores se entrenaron en Modal con CRF de etiquetas parciales y exportación a int8. Se entrenó también un generador Mamba+Copy de 63 MB como alternativa para el formateo JSON, pero su benchmark en CPU no se completó. El runtime de inferencia es NumPy puro sobre int8, con un script de paridad CPU int8 frente a GPU fp32 para los etiquetadores.

## Capacidades

- Extracción de campos de cabecera de facturas y recibos mediante etiquetado de spans (proveedor, fechas, importes, etc.).
- Extracción de líneas de detalle y totales en orden de lectura.
- Validación aritmética exacta de impuestos y totales con veredicto LightGBM y bandera de acuerdo.
- Clasificación de convenciones de formato (orden de fecha, estilo de importe, moneda).
- Generación de JSON estricto conforme a esquema ERP garantizada por el escritor determinista.
- Procesamiento de PDFs de texto mediante `pdftotext -layout`.
- Servicio HTTP local con endpoints `/health`, `/v1/models`, `/v1/invoice/extract` y `/v1/invoice/validate`.
- Inferencia exclusivamente en CPU, sin GPU ni red.

## Casos de uso

- Automatización de cuentas a pagar: el pipeline extrae cabecera, líneas y totales de facturas recibidas en PDF y devuelve JSON conforme al esquema ERP, listo para conciliación contable sin intervención manual.
- Validación previa a la contabilización: el validador LightGBM con aritmética decimal exacta detecta discrepancias entre subtotales, impuestos y totales antes de que la factura entre en el sistema, reduciendo errores de cuadre.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con pesos int8 y runtime NumPy, el sistema puede desplegarse en máquinas modestas o contenedores sin acelerador para digitalizar archivos históricos de facturas.
- Entornos con requisitos de privacidad: la ausencia de acceso a red en inferencia permite procesar documentos financieros sensibles en instalaciones aisladas, sin enviar datos a servicios externos.
- Integración en pipelines de digitalización documental: el endpoint `/v1/invoice/extract` acepta texto, base64 o cuerpo PDF crudo y devuelve tiempos por etapa, facilitando la monitorización y el encaje en flujos ETL existentes.
- Extracción de recibos de gastos: el parser de líneas y el clasificador de convenciones manejan recibos con formatos variados (distintos órdenes de fecha y estilos de importe) y normalizan la salida a un esquema común.
- Verificación de extracciones de terceros: el endpoint `/v1/invoice/validate` permite pasar un objeto de factura ya extraído por otro sistema y obtener el veredicto del validador como control de calidad independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados medidos se encuentran en `eval/results/` y en `SUMMARY.json` del repositorio, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU.
- Memoria estimada: no disponible (los pesos están en int8 y el runtime es NumPy puro; el generador alternativo descartado ocupaba 63 MB, pero no se indica el tamaño de los cuatro modelos en producción).
- GPU recomendadas: no aplica; el sistema está diseñado para CPU.
- Cabe en cualquier equipo consumer con CPU moderna; no se especifican requisitos mínimos de RAM.
- Opciones de despliegue: servidor HTTP local incluido (`app/server.py`, puerto 8710 por defecto) y runtime NumPy int8 propio; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (la API devuelve tiempos por etapa, pero no se publican cifras).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (extracción estructurada de facturas en CPU) ni datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias

- Los pesos no están en el repositorio de Hugging Face indicado; deben descargarse del repositorio `davolu/modcluster-invoice-pdf-extractor` bajo `v1/<model>/`, lo que añade un paso de configuración manual.
- Solo procesa PDFs de texto mediante `pdftotext -layout`; no se menciona soporte para PDFs escaneados ni OCR de imágenes.
- Los idiomas soportados no están documentados; los datasets de entrenamiento (CORD, SROIE, katanaml) son mayoritariamente en inglés, por lo que el rendimiento en otros idiomas es incierto.
- El generador Mamba+Copy alternativo para formateo JSON se entrenó pero su benchmark en CPU no se completó, por lo que su viabilidad en producción no está verificada.
- No se han publicado métricas de precisión, recall ni benchmarks en la información disponible; la evaluación en un dominio concreto requeriría pruebas propias.
- El sistema está orientado a facturas y recibos; su uso fuera de ese dominio no está validado.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia antes de integrarlo en producto.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/davolu/modcluster-invoice-pdf-extractor
- Repositorio de pesos (referenciado en la model card): https://huggingface.co/davolu/modcluster-invoice-pdf-extractor (carpeta `v1/<model>/`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
