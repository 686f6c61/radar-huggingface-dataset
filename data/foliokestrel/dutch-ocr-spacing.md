# foliokestrel/dutch-ocr-spacing

## Resumen

`foliokestrel/dutch-ocr-spacing` es un modelo ligero de segmentación de palabras orientado a corregir errores de espaciado en OCR de prensa histórica neerlandesa (siglo XVII). Lo publica el usuario `foliokestrel` junto con el conjunto de datos `foliokestrel/dutch-newspaper-ocr-lines` y un conjunto de scripts de apoyo (`repair.py`, `find_words.py`, `features.py`, `spelling.py`) para ejecutarlo localmente sobre CPU.

El problema que aborda es concreto: el OCR de impresos antiguos une palabras (`vanAmsterdam`) o las parte por la mitad (`Amster dam`), de modo que una búsqueda de «Amsterdam» no recupera ninguna de las dos variantes. El modelo propone inserciones o eliminaciones de espacio entre letras y dígitos, y la herramienta de búsqueda incluida comprueba ambas lecturas de cada línea.

Es relevante por su coste mínimo (el repositorio ocupa 0,0 GB y la model card cita un modelo de 634 kB exportado a ONNX, con 153.177 parámetros según los metadatos del Hub) y porque funciona completamente en local sobre texto UTF-8, una línea impresa por fila, sin necesidad de GPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal exportada a ONNX; clasificador de fronteras de palabra a nivel de carácter) |
| Parametros totales | 153.177 (según metadatos del Hub); la model card cita 634 kB de modelo |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (procesa una línea de texto por vez; sin ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible; el modelo se distribuye en ONNX sin cuantizaciones alternativas documentadas |
| Idiomas soportados | Neerlandés (`nl`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`model.onnx`); el repo incluye también etiqueta `safetensors` |

Detalles adicionales de configuración: umbral de puntuación 0,85 para aceptar una edición; cada edición devuelve desplazamientos de carácter `[start, end)`, la cadena de reemplazo y una puntuación sin calibrar. Las ediciones pueden insertar un espacio ordinario o eliminar espacios horizontales (incluidos tabuladores) entre letras o dígitos.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo (número de capas, tipo de atención, tamaño de embedding ni función de pérdida). Lo que sí se documenta explícitamente es la tarea y su interfaz: el modelo actúa como detector de fronteras de palabra por carácter, emitiendo ediciones de espaciado sobre una línea de OCR. El artefacto distribuido es `model.onnx`, ejecutado con `onnxruntime` en CPU, y la integración Python se hace mediante la clase `Spacer` de `repair.py`, con los métodos `repair(line)` y `batch(lines)`.

No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no disponibles). El dataset asociado es `foliokestrel/dutch-newspaper-ocr-lines`, con líneas OCR de prensa neerlandesa histórica. La model card documenta además un proceso de revisión cualitativo: una revisión ciega con asistencia de IA sobre 30 ediciones aleatorias encontró 14 respaldadas por la línea impresa, 13 contradichas y 3 poco claras. También se menciona una comparación adicional de búsqueda realizada después de la selección del modelo.

## Capacidades

- Detección e inserción de espacios omitidos por el OCR (`vanAmsterdam` → `van Amsterdam`).
- Eliminación de espacios espurios introducidos por el OCR (`Amster dam` → `Amsterdam`).
- Eliminación de espacios horizontales, incluidos tabuladores, entre letras o dígitos.
- Salida explicable por edición: desplazamientos de carácter, reemplazo y puntuación sin calibrar.
- Procesamiento por lotes (`batch`) y entrada por `stdin` (`-`) con preservación de finales de línea CR, LF y CRLF.
- Herramienta de búsqueda (`find_words.py`) que normaliza mayúsculas, s larga y ligaduras comunes y compara por palabras completas.
- Búsqueda sobre ambas lecturas (original y reparada), con salida JSONL opcional con número de línea, versiones coincidentes y registro completo.
- Requisito de coincidencia de múltiples términos dentro de la misma versión de la línea, en cualquier orden.
- Ejecución offline sobre UTF-8, una línea impresa por fila, íntegramente en CPU.
- No corrige letras mal leídas, no recompone palabras partidas por salto de línea ni moderniza la ortografía.

## Casos de uso

- Digitalización de prensa histórica neerlandesa: aplicar `repair.py` sobre el fichero de líneas OCR para separar palabras unidas antes de indexar el corpus en un motor de búsqueda.
- Recuperación de información en archivos: usar `find_words.py` con nombre y lectura reparada para localizar topónimos como «Amsterdam» que el OCR presenta como `vanAmsterdam` o `Amster dam`.
- Control de calidad de pipelines OCR: comparar F1 por palabras y CER antes y después de la reparación para decidir si merece la pena aplicar la corrección en un lector concreto (en la evaluación publicada, la F1 pasa de 53,13 a 54,31 con el lector Archive y de 66,31 a 68,75 con el lector Folio en Haarlem 1681–83).
- Limpieza previa de corpus para entrenamiento de modelos lingüísticos históricos: normalizar el espaciado de transcripciones ruidosas antes de tokenizar, evitando que se aprendan formas unidas espurias.
- Integración en herramientas de consulta de bibliotecas: búsqueda sobre las dos versiones de cada línea cuando prima la cobertura sobre la precisión (el documento muestra un aumento de exhaustividad del 65,83 % al 68,63 % en 63.264 líneas, a costa de bajar la precisión del 66,78 % al 65,40 %).
- Flujos de revisión humana asistida: presentar al editor las ediciones con su tramo de caracteres (`[start, end)`) y puntuación para aceptar o rechazar cada frontera de palabra individualmente, lo que encaja con el enfoque de revisión de una sola frontera por vez descrito por el autor.
- Ejecución en entornos sin GPU: procesar lotes completos de líneas en una máquina CPU con un modelo ONNX de 634 kB, sin descargas adicionales ni servicios externos.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todos los valores son porcentajes; F1 más alto y CER medio más bajo indican mayor acuerdo con la transcripción de la biblioteca.

| Lote de prueba, 1681–83 | Fuente OCR | F1 original | F1 regla de frecuencia | F1 modelo | CER original | CER modelo |
|---|---|---|---|---|---|---|
| Haarlem, 178 | Archive | 53,13 | 53,49 | 54,31 | 15,24 | 15,00 |
| Haarlem, 178 | Folio | 66,31 | 67,59 | 68,75 | 9,37 | 9,16 |
| Haarlem, 178 | Haarlem 1675 | 80,57 | 80,06 | 81,19 | 6,18 | 6,20 |
| Amsterdam, 20 | Archive | 53,94 | 53,94 | 55,31 | 13,54 | 13,25 |
| Amsterdam, 20 | Folio | 67,12 | 68,10 | 70,22 | 8,80 | 8,51 |
| Amsterdam, 20 | Haarlem 1675 | 81,16 | 80,09 | 82,05 | 5,78 | 5,75 |

Métricas de búsqueda sobre 63.264 líneas posteriores de Haarlem leídas con el modelo general Folio OCR, buscando ambas versiones de cada línea: la exhaustividad por palabra única sube del 65,83 % al 68,63 % y la precisión baja del 66,78 % al 65,40 %. La segunda versión añadió 10.627 pares palabra-línea presentes en la lectura de la biblioteca y 13.553 ausentes. En las seis comparaciones con los lectores posteriores, mantener ambas versiones aumentó la exhaustividad y redujo la precisión; la F1 combinada bajó ligeramente para los lectores Archive y Haarlem 1675.

Cifras de conteo: las métricas se calculan contando cada palabra normalizada distinta de al menos cuatro caracteres una vez por línea, frente a una transcripción de biblioteca ruidosa. La comparación adicional de búsqueda se hizo después de la selección del modelo. El conjunto de Amsterdam tiene solo 7.503 líneas.

## Requisitos de hardware

- Inferencia en CPU: es el escenario previsto por el autor. El modelo ONNX ocupa 634 kB y el repositorio 0,0 GB, por lo que cabe en cualquier máquina; la dependencia principal es `onnxruntime` (véase `requirements.txt` del repositorio).
- VRAM estimada para GPU: no disponible; la model card no documenta ejecución en GPU ni requisitos de memoria de vídeo.
- GPU recomendadas: no disponibles; no se especifica ninguna GPU (A100, H100, RTX 4090 ni otras).
- Compatibilidad con GPU de consumo: no aplica según la documentación, al estar diseñado para CPU.
- Opciones de despliegue: `onnxruntime` en local mediante los scripts `repair.py`, `features.py`, `find_words.py` y `spelling.py`; no hay integraciones publicadas con vLLM, llama.cpp, Ollama ni TGI.
- Entorno probado: Python 3.10 o 3.11 en un entorno limpio con la CLI de Hugging Face (`hf download`).
- Latencia y throughput: no disponibles; no se publican tiempos de proceso por línea ni por lote.

## Comparativa con modelos similares

No hay, en la información disponible, modelos comparables de segmentación de palabras para OCR de prensa histórica neerlandesa. El único término de comparación publicado por el propio autor es una regla de frecuencia sobre el mismo conjunto de datos, incluida como columna «Rule F1» en la tabla de benchmarks: el modelo supera a la regla en cinco de los seis cruces evaluados (por ejemplo, 54,31 frente a 53,49 con Archive en Haarlem) y queda por debajo en Haarlem 1675 (80,06 frente a 81,19 con Haarlem y 80,09 frente a 82,05 con Amsterdam).

| Elemento comparado | Tipo | F1 Haarlem/Archive | F1 Haarlem/Folio | F1 Amsterdam/Folio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dutch-ocr-spacing` | Modelo ONNX | 54,31 | 68,75 | 70,22 | CC BY-SA 4.0 | Hugging Face |
| Regla de frecuencia | Heurística | 53,49 | 67,59 | 68,10 | No aplica | Incluida en la evaluación del autor |
| Otros modelos de segmentación histórica | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La revisión ciega de 30 ediciones aleatorias encontró 14 respaldadas por la línea impresa, 13 contradichas y 3 poco claras: la precisión no es alta y el autor recomienda mirar el escaneo antes de citar. Ejemplos citados: acierto en `teontwapenen` y error al unir dos palabras visiblemente distintas en `schepen ferck`.
- En el ejemplo de 1683, el modelo separa también `overal` en `over al` en conflicto con la lectura de la biblioteca; la revisión juzga una sola frontera cada vez.
- En el lector más fuerte (Haarlem 1675) se pierde algo de precisión de caracteres aunque la F1 por palabras mejore.
- El texto de la biblioteca usado como referencia contiene errores y puede compartir la fuente del conjunto de entrenamiento.
- El modelo no corrige letras mal leídas, no recompone palabras partidas por salto de línea y no moderniza la ortografía.
- No debe aplicarse a tablas, documentos con formato ni identificadores donde el espaciado sea significativo; el texto de entrada debe ser plano.
- La evaluación se limita a líneas de prensa neerlandesa del siglo XVII y a consultas de al menos cuatro caracteres; las consultas más cortas funcionan en la herramienta pero quedan fuera de la evaluación.
- La puntuación de cada edición no está calibrada; el umbral fijo es 0,85.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribución y compartir bajo la misma licencia las obras derivadas, un requisito relevante si se integra en productos de pago o se redistribuyen modelos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline en el Hub.
- Las ediciones se devuelven con desplazamientos sobre la línea original; si se reconstruye la salida deben aplicarse de derecha a izquierda.
- La CLI se niega a sobrescribir un fichero de salida existente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/dutch-ocr-spacing
- Dataset asociado: https://huggingface.co/datasets/foliokestrel/dutch-newspaper-ocr-lines
- Página original del ejemplo de 1683 (Biblioteca Real de los Países Bajos): https://resolver.kb.nl/resolve?urn=ddd:011224886:mpeg21:p001
- Código y documentación en el repositorio: `repair.py`, `features.py`, `model.onnx`, `requirements.txt`, `find_words.py`, `spelling.py`, `try_scans.py`
- Paneles y datos de revisión: `print-check/README.md`, `print-check/reveal.json`, `print-check/group0.png` a `print-check/group4.png`
- Evaluación: `evaluation/README.md`
- Pruebas previas y ejemplos de escaneo: `earlier/README.md`
