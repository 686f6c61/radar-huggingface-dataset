# HeOCR/heocr-table-models

## Resumen

HeOCR table models v1.0 es un repositorio de artefactos para el reconocimiento de estructura de tablas dentro del proyecto HeOCR, una herramienta de análisis documental y OCR. El repositorio lo publica la organización HeOCR y combina un fichero propio, `numeric_lattice.json` (6.252 bytes, licencia Apache-2.0), con dos subdirectorios que contienen modelos de terceros sin modificar: TableFormer en su variante accurate (Docling, CDLA-Permissive-2.0) y Layout Heron (Docling, Apache-2.0).

El componente propio no es una red neuronal entrenada de forma convencional en el sentido de un transformer de lenguaje, sino un conjunto de tres clasificadores lineales que puntúan posiciones de separadores horizontales y verticales y estiman el orden lógico de las columnas, con el objetivo de refinar tablas impresas densas. Se entrenó con geometría transferida de 20 escaneos impresos de entrenamiento y no contiene imágenes ni transcripciones OCR.

Su relevancia es acotada: se trata de un repositorio auxiliar de 0,4 GB con 0 descargas y 0 likes en el momento de la consulta, pensado para integrarse en el flujo de HeOCR mediante verificación de SHA-256, no como modelo de propósito general. La ruta opcional con TableFormer añade unos 384 MB y se activa de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres clasificadores lineales (scoring de separadores horizontales/verticales y orden lógico de columnas) en `numeric_lattice.json`; modelos auxiliares TableFormer (Docling) y Layout Heron (Docling) en subdirectorios |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (componente propio y Layout Heron); CDLA-Permissive-2.0 (TableFormer accurate) |
| Formato de pesos | safetensors (según tags del repositorio); `numeric_lattice.json` en JSON con factores de escala y coeficientes; manifiesto `manifest.json` con SHA-256, tamaño y licencia |

## Arquitectura y entrenamiento

El componente propio, `numeric_lattice.json`, contiene factores de escala y coeficientes para tres clasificadores lineales que puntúan la posición de separadores horizontales y verticales y estiman el orden lógico de las columnas. El entrenamiento utilizó geometría transferida de 20 escaneos impresos de entrenamiento. El fichero no incluye imágenes ni transcripciones OCR, y el lector automático de rejilla numérica no descarga ninguna red neuronal.

La ruta opcional `heocr[tables]` incorpora dos modelos de Docling sin modificar: TableFormer accurate (CDLA-Permissive-2.0) y Layout Heron (Apache-2.0), fijados a revisiones concretas del repositorio upstream. El manifiesto registra SHA-256, tamaño y licencia de cada fichero, y HeOCR comprueba el SHA-256 fijado antes de usar los artefactos. Para activar esta ruta hay que descargar el repositorio en la revisión fijada por la versión de HeOCR, preservar la estructura de directorios y pasar la raíz como `--tables-models DIR` junto con `--tables tableformer`.

## Capacidades

- Reconocimiento de estructura de tablas impresas densas mediante rejilla numérica y puntuación de separadores.
- Estimación del orden lógico de columnas a partir de los clasificadores lineales.
- Refinamiento de tablas combinando la rejilla con las palabras OCR ya extraídas por HeOCR.
- Ruta opcional de detección de layout y estructura de tabla con TableFormer accurate y Layout Heron.
- Verificación de integridad de artefactos mediante SHA-256 fijado.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Digitalización de tablas numéricas en documentos escaneados: el lector automático de rejilla numérica usa `numeric_lattice.json` para localizar separadores y reconstruir filas y columnas sin descargar redes neuronales, lo que reduce el coste de despliegue en entornos con conectividad limitada.
- Extracción de datos financieros de informes impresos: la estimación del orden lógico de columnas permite asociar importes y etiquetas en tablas densas, aunque los valores y direcciones de celda deben verificarse contra la página original.
- Pipeline de OCR documental con HeOCR: el repositorio se integra como dependencia auxiliar verificada por SHA-256, de modo que el pipeline puede auditar qué artefactos exactos se están usando en producción.
- Procesamiento de tablas con estructura compleja mediante la ruta `heocr[tables]`: al activar `--tables tableformer` se añaden detección de layout (Layout Heron) y reconocimiento de estructura (TableFormer accurate) para tablas que la rejilla numérica no resuelve bien.
- Auditoría de licencias en entornos corporativos: el manifiesto separa explícitamente los artefactos Apache-2.0 de los CDLA-Permissive-2.0, lo que facilita revisar la procedencia y las condiciones de cada fichero antes de desplegarlo.
- Reproducibilidad de resultados de extracción: al fijar revisiones upstream y hashes, un equipo puede reproducir exactamente la misma configuración de modelos de tabla entre entornos de desarrollo y producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El componente propio es un fichero JSON de 6.252 bytes con clasificadores lineales, por lo que su coste de cómputo es despreciable; los modelos opcionales de Docling añaden unos 384 MB en disco.
- GPU recomendadas: no disponible. No se documenta requisito de GPU para el lector automático de rejilla numérica.
- Cabe en GPU consumer: no disponible como dato explícito; por el tamaño de los artefactos (0,4 GB de repositorio, 384 MB adicionales en la ruta opcional) es razonable esperar que quepa en cualquier GPU consumer, aunque el autor no lo confirma.
- Opciones de despliegue: integración dentro de HeOCR (repositorio GitHub del proyecto) con verificación de SHA-256; ruta opcional mediante `--tables-models DIR --tables tableformer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR table models v1.0 | Clasificadores lineales + modelos Docling opcionales | no disponible | no disponible | Apache-2.0 y CDLA-Permissive-2.0 | Hugging Face (0 descargas, 0 likes) |
| Docling TableFormer accurate | Modelo de estructura de tablas | no disponible | no disponible | CDLA-Permissive-2.0 | Incluido sin modificar en este repositorio; upstream en docling-project/docling-models |
| Docling Layout Heron | Modelo de detección de layout | no disponible | no disponible | Apache-2.0 | Incluido sin modificar en este repositorio; upstream en docling-project/docling-layout-heron |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Las tablas dispersas, los encabezados combinados y las filas en blanco siguen siendo propensos a errores, según advierte el propio autor.
- Los valores numéricos y las direcciones de celda deben comprobarse contra la página original antes de usarlos en producción.
- El componente propio se entrenó con geometría transferida de solo 20 escaneos impresos, una base de entrenamiento muy reducida.
- El repositorio no contiene imágenes ni transcripciones OCR; no debe interpretarse como un modelo OCR completo.
- La ruta con TableFormer requiere descargar el repositorio en la revisión fijada por la versión de HeOCR y preservar la estructura de directorios; un desajuste de revisión puede romper la integración.
- Conviven dos licencias distintas (Apache-2.0 y CDLA-Permissive-2.0); hay que revisar `LICENSE.CDLA-Permissive-2.0` y `LICENSE` antes de un uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El repositorio presenta 0 descargas y 0 likes, sin pipeline declarado, lo que indica ausencia de validación comunitaria pública.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HeOCR/heocr-table-models
- Proyecto HeOCR en GitHub: https://github.com/HeOCR/heocr
- Docling TableFormer accurate (upstream): https://huggingface.co/docling-project/docling-models/tree/fc0f2d45e2218ea24bce5045f58a389aed16dc23/model_artifacts/tableformer/accurate
- Docling Layout Heron (upstream): https://huggingface.co/docling-project/docling-layout-heron/tree/8f39ad3c0b4c58e9c2d2c84a38465abf757272d8
