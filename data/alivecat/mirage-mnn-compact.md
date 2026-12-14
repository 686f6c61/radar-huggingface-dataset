# alivecat/mirage-mnn-compact

## Resumen

Mirage Compact para MNN es una edición empaquetada y cuantizada del modelo Mirage de Cactus-Compute, distribuida por el usuario alivecat. Se trata de un modelo multimodal orientado a convertir fotografías en JSON estructurado: descripciones de escena, cajas delimitadoras de objetos, máscaras de instancia, texto impreso (OCR) y extracción de campos con nombre. El paquete está diseñado específicamente para ejecutarse en dispositivo (on-device) mediante el runtime MNN, con un tamaño de datos de modelo de solo 26,64 MiB en su forma empaquetada.

La relevancia de esta edición radica en su huella mínima: frente a los 209,51 MiB de la edición Standard, Compact ocupa 7,86 veces menos almacenamiento y reduce el pico de memoria, a costa de requerir un runtime compatible con grafos comprimidos con Zstandard, pesos de visión en formato MZW, un decodificador incremental MDK y tablas de búsqueda específicas. No es un modelo nuevo, sino una representación alternativa de los mismos pesos cuantizados del modelo base.

El modelo hereda la licencia Apache 2.0 del modelo base y está pensado para aplicaciones de visión por computador en entornos con recursos limitados, donde el texto y la estructura importan más que la generación libre de lenguaje. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de Cactus-Compute; empaquetado para MNN) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.536 tokens (decodificador incremental A8) |
| Tipos de cuantización | pesos cuantizados (hereda la cuantización del modelo base); empaquetado con grafos Zstandard y decodificador A8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN empaquetado (grafos Zstandard, pesos de visión MZW, tablas de búsqueda NPZ) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Cactus-Compute/mirage en la documentación proporcionada. La model card describe un pipeline de inferencia compuesto por seis grafos MNN, un grafo de visión con pesos externos en formato MZW y un decodificador incremental con contexto de 1.536 tokens. La edición Compact mantiene los grafos comprimidos con Zstandard y utiliza tablas de búsqueda (`artifacts/lookups.npz`) junto al decodificador A8.

El modelo base es multimodal: procesa imágenes y produce salidas estructuradas (texto OCR con cajas y puntuaciones, cajas de objetos, máscaras en formato bitmap o polígonos, y campos de formulario). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La edición Compact no introduce entrenamiento adicional: es una reempaquetación de los mismos pesos cuantizados, y la propia model card advierte que la expansión de los códigos empaquetados no restaura la precisión perdida por la cuantización.

## Capacidades

- OCR de texto impreso: devuelve cadenas de texto con cajas delimitadoras y puntuaciones de confianza.
- Detección de objetos: genera cajas delimitadoras para objetos presentes en la imagen.
- Segmentación de instancias: produce máscaras en formato bitmap o como contornos de polígono.
- Descripción de escena: genera una descripción estructurada de la imagen, incluyendo relaciones entre objetos.
- Extracción de campos con nombre: a partir de una definición de formulario (`form.json`), devuelve valores estructurados, distinguiendo entre valor desconocido (`null`) y cero.
- Salida en JSON estructurado: todas las modalidades producen JSON consumible por pipelines.
- Ejecución offline: una vez instalados los ficheros y dependencias, la inferencia no requiere red.
- Control granular de la salida: parámetros como `max_tokens`, `max_objects`, `max_text_lines` y `mask_format` permiten ajustar el coste y la forma del resultado.

## Casos de uso

- Digitalización de documentos en dispositivo: el modelo puede leer texto impreso y devolver líneas con coordenadas, adecuado para escanear facturas o formularios en móviles sin conexión gracias a su huella de 26,64 MiB.
- Extracción de campos de formularios: definiendo un `form.json` con los campos deseados, el modelo devuelve valores estructurados listos para bases de datos, útil en procesos de onboarding o KYC offline.
- Análisis de escenas en robótica de bajo consumo: la generación de cajas y máscaras permite a un robot identificar objetos y sus contornos con un pico de memoria reducido.
- Moderación o catalogación de imágenes en el borde: la descripción de escena estructurada permite etiquetar contenido sin enviar imágenes a la nube.
- Accesibilidad: lectura de texto en imágenes (carteles, etiquetas) con salida JSON que puede convertirse a voz o a texto en aplicaciones móviles.
- Automatización de inventario: detección de objetos y conteo mediante `max_objects`, integrable en aplicaciones de almacén con dispositivos de gama baja.
- Preprocesado para pipelines de visión mayores: el JSON de cajas y máscaras sirve como entrada a modelos posteriores más pesados, ejecutándose en el dispositivo para filtrar y reducir el tráfico de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta comparativas de tamaño y almacenamiento entre ediciones: 26,64 MiB de datos de modelo empaquetados frente a 209,51 MiB extraídos en Standard (factor de 7,86 veces), y afirma generación de escena más rápida y menor pico de memoria para Compact en su comparación interna, sin cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para ejecución en dispositivo (CPU/NPU) y su huella de datos es de 26,64 MiB, por lo que la memoria de trabajo vendrá dominada por el runtime y los buffers de imagen.
- GPU recomendadas: no aplica de forma clara; el despliegue objetivo es MNN en dispositivos, no GPU de servidor.
- ¿Cabe en GPU de consumo? Sí, con enorme margen por tamaño, aunque el runtime MNN empaquetado no está orientado a GPU de escritorio.
- Opciones de despliegue: runtime MNN con soporte de grafos Zstandard, pesos MZW, decodificador incremental MDK y tablas de búsqueda; la edición Standard usa el paquete oficial MNN de Python (versión 3.6.2 referenciada) junto con NumPy y Pillow.
- Latencia y throughput: no disponibles; la model card menciona generación de escena más rápida para Compact sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Almacenamiento de modelo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mirage Compact (MNN) | no disponible | 1.536 tokens | 26,64 MiB empaquetado | Apache 2.0 | Hugging Face, requiere runtime compatible |
| Mirage Standard (MNN) | no disponible | no disponible | 209,51 MiB extraído | Apache 2.0 | Hugging Face, paquete MNN oficial |
| Cactus-Compute/mirage (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (OCR y segmentación on-device) en la documentación proporcionada.

## Limitaciones y advertencias

- La edición Compact requiere un runtime específico con soporte de grafos Zstandard, pesos MZW, decodificador MDK y tablas de búsqueda; el paquete oficial MNN por sí solo no puede descomprimirla, y el script de Standard espera otro diseño de ficheros.
- Renombrar un fichero empaquetado a `.mnn` no cambia su codificación; no es una vía válida para usarlo con el runtime estándar.
- La cuantización y el empaquetado no restauran precisión: la expansión de los códigos empaquetados no recupera la precisión perdida respecto al modelo original.
- El contexto del decodificador está limitado a 1.536 tokens, lo que restringe la longitud de las salidas estructuradas.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación; la salida estructurada puede contener valores incorrectos, y la propia model card recomienda distinguir `null` de cero en la extracción de campos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base Cactus-Compute/mirage, no detalladas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alivecat/mirage-mnn-compact
- Edición Standard: https://huggingface.co/alivecat/mirage-mnn-standard
- Modelo base: https://huggingface.co/Cactus-Compute/mirage
- Paquete MNN en PyPI: https://pypi.org/project/MNN/3.6.2/
- ZIP de Standard v1.0.0: https://huggingface.co/alivecat/mirage-mnn-standard/resolve/bundle-v1.0.0/Mirage-MNN-v1.0.0.zip?download=true
