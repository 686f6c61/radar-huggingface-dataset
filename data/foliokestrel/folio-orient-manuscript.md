# foliokestrel/folio-orient-manuscript

## Resumen

Folio Orient for manuscripts es un modelo de visión por computador de muy pequeño tamaño (108.180 parámetros, 432 KB en disco) desarrollado por foliokestrel. Su tarea es estimar qué giro de 90 grados en sentido horario hace legible un manuscrito escaneado, es decir, resolver la orientación de documentos históricos digitalizados. Se distribuye como grafo ONNX y se ejecuta en CPU a través de onnxruntime, sin necesidad de GPU.

El modelo es una adaptación de foliokestrel/folio-orient, un modelo original orientado a documentos impresos. La adaptación se realizó sobre 26 pliegos manuscritos de registros de Freyung, y el autor reporta una mejora sustancial frente al modelo base en la aceptación correcta de rotaciones sobre pliegos manuscritos no vistos. La relevancia actual está en la digitalización masiva de archivos históricos: una parte importante de los escaneos llega con orientación incorrecta y el filtrado manual es costoso.

La arquitectura concreta no se detalla en la información disponible; el autor describe un esquema de inferencia a dos escalas que promedia predicciones sobre parches de escritura y calcula un valor de "agreement" (media de las puntuaciones por parche) que sirve para derivar páginas a revisión humana cuando la confianza es baja. El umbral de aceptación por defecto es 0,70.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (red convolucional o similar; solo se indica grafo ONNX) |
| Parámetros totales | 108.180 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (se menciona un checkpoint "quantized" del modelo base, pero no se detalla el esquema) |
| Idiomas soportados | no disponible (no es un modelo lingüístico; opera sobre escritura manuscrita occidental) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (model.onnx); el repo incluye además safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna (capas, tipo de bloque, función de activación). El modelo se ejecuta como grafo ONNX mediante onnxruntime en CPU y el autor documenta que la inferencia opera a dos escalas: se analizan parches de escritura, se promedia su predicción y se calcula un valor de agreement. El fichero config.json registra el digest SHA-256 de los pesos y las formas de entrada y salida del grafo.

El ajuste se realizó sobre 26 pliegos manuscritos de registros de Freyung. El etiquetado de la dirección de escritura lo hizo un único revisor con IA sobre escaneos rotados aleatoriamente e identificados de forma neutra, antes de abrir la clave de rotación. Los 82 escaneos fuente legibles estaban en posición vertical en los archivos originales; los cuartos de giro experimentales son sintéticos. Los 26 escaneos de Freyung se usaron para el ajuste y los 57 restantes quedaron fuera del ajuste y de la selección del modelo de orientación. El corpus son pliegos occidentales de dos páginas; hojas sueltas, otras escrituras, reflejos y sesgos finos requieren evaluación separada.

## Capacidades

- Estimación de la orientación de documentos: predice el cuarto de giro en sentido horario (0, 90, 180 o 270 grados) que hace legible un escaneo.
- Puntuación de confianza por parche ("agreement") para decidir si la predicción se acepta o se envía a revisión humana.
- Modo sin corrección de inclinación (`--no-deskew`): al aceptar un giro, permuta píxeles sin interpolación.
- Procesamiento de PDF multipágina: el revisor de PDF genera una hoja de decisiones separada por tabuladores para revisión página a página.
- Ejecución en CPU: no requiere GPU ni aceleradores.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües; es exclusivamente un modelo de visión para orientación documental.

## Casos de uso

- Digitalización de archivos históricos: procesar lotes de escaneos de registros parroquiales y aplicar el giro aceptado automáticamente cuando el agreement supera 0,70, reduciendo la revisión manual a los casos dudosos.
- Control de calidad en pipelines de escaneo: integrar el modelo como paso previo a OCR para garantizar que las páginas llegan en orientación correcta, evitando errores de reconocimiento por rotación.
- Triaje de colecciones manuscritas: usar el valor de agreement para separar páginas que requieren intervención humana de las que pueden procesarse sin supervisión.
- Revisión de PDF con páginas en orientaciones mixtas: el revisor de PDF permite inspeccionar cada página de un documento y aplicar las decisiones sobre una copia del original.
- Preprocesado de corpus para investigación: normalizar la orientación de un conjunto de pliegos antes de tareas posteriores como localización de encuadernación o transcripción.
- Verificación de transferencia a impresos: el autor evalúa el modelo sobre Scan Recovery Bench, por lo que puede emplearse también como filtro de orientación en libros impresos digitalizados, con la cautela de que esa validación es limitada (seis libros de historia natural).

## Benchmarks y rendimiento

El autor publica resultados sobre 224 vistas puntuadas de 56 fuentes legibles, más cuatro vistas de una apertura indeterminada. Cada fuente aporta cuatro rotaciones relacionadas. Todos los modelos usan la misma inferencia a dos escalas, las mismas imágenes y el mismo umbral de aceptación.

| Prueba de imagen completa | Print original | Continuación print | Manuscript |
|---|---:|---:|---:|
| Direcciones crudas correctas / 224 | 206 | 205 | 222 |
| Aceptadas / 224 | 85 | 88 | 186 |
| Incorrectas entre las aceptadas | 0 | 0 | 0 |
| Fuentes correctas en las cuatro / 56 | 47 | 45 | 55 |
| Fuentes correctas y aceptadas en las cuatro / 56 | 11 | 13 | 44 |
| Sugerencias aceptadas en la apertura indeterminada / 4 | 3 | 3 | 0 |

Desglose por colección (correctas y aceptadas en todas las rotaciones):

| Colección | Print original | Continuación print | Manuscript |
|---|---:|---:|---:|
| Otras parroquias de Passau (16 fuentes) | 0 | 0 | 14 |
| Registros NAF (18) | 3 | 4 | 13 |
| Marburg (18, incluido el pliego impreso) | 5 | 6 | 13 |
| Bentham (4 legibles) | 3 | 3 | 4 |

Sensibilidad a bordes: al recortar un 8 por ciento de cada borde antes de aplicar la rotación, el modelo de manuscritos logra 45 éxitos completos en las cuatro rotaciones (frente a 9 del original y 12 del control), acierta 217 de 224 direcciones crudas y acepta 193 vistas, todas correctas. Transferencia a impresos en Scan Recovery Bench: acepta giros correctos en 66 de 68 páginas impresas, frente a 65 de cada checkpoint de impresos; cada modelo acepta además una de 28 páginas marcadas para revisión.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- Tamaño en disco: aproximadamente 432 KB para los pesos ONNX.
- GPU recomendadas: ninguna; no requiere GPU.
- GPU de consumo: irrelevante, cabe en cualquier CPU moderna.
- Opciones de despliegue: onnxruntime (librería indicada), con el script folio_orient.py y requirements.txt incluidos en el repo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| foliokestrel/folio-orient-manuscript | 108.180 | ONNX | Orientación de manuscritos | CC BY-SA 4.0 | Hugging Face |
| foliokestrel/folio-orient (base) | no disponible | no disponible | Orientación de impresos | no disponible | Hugging Face |
| Continuación print-only (control del autor) | no disponible | no disponible | Orientación de impresos | no disponible | no disponible como repo independiente |

En las pruebas del autor, el modelo de manuscritos supera al modelo base de impresos y al control de continuación solo-impresos en fuentes correctas y aceptadas en las cuatro rotaciones (44 frente a 11 y 13 sobre 56 fuentes), sin errores entre las aceptadas. No se dispone de otros modelos comparables de orientación documental en la información proporcionada.

## Limitaciones y advertencias

- El agreement es una media de puntuaciones por parche y no tiene interpretación calibrada como probabilidad para archivos nuevos; hay que comprobar el campo `accepted` antes de actuar sobre la sugerencia.
- El ajuste se hizo con 26 pliegos de una sola procedencia (Freyung); la generalización a otras colecciones se apoya en 57 escaneos no vistos, pero el tamaño muestral es reducido.
- El corpus son pliegos occidentales de dos páginas; hojas sueltas, otras escrituras, reflejos y sesgos finos requieren evaluación separada.
- Los dos errores de dirección cruda del modelo provinieron de un mismo registro NAF disperso; ambos fueron derivados a revisión, pero indican dificultad con páginas poco densas.
- Los cuartos de giro de entrenamiento son sintéticos, no rotaciones reales de escaneo.
- El etiquetado lo realizó un único revisor con IA, lo que introduce un posible sesgo sistemático en las etiquetas.
- La licencia CC BY-SA 4.0 impone compartir igual las obras derivadas; conviene revisar las condiciones antes de uso comercial.
- La arquitectura y los detalles de cuantización no están documentados, lo que dificulta auditar el modelo.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-orient-manuscript
- Modelo base: https://huggingface.co/foliokestrel/folio-orient
- Dataset Scan Recovery Bench: https://huggingface.co/datasets/foliokestrel/scan-recovery-bench
- Ejemplos y salidas por modelo: examples/examples.json (dentro del repo)
- Comandos y ejemplo de PDF: PDF.md (dentro del repo)
- Protocolo visual: evaluation/PROTOCOL.md (dentro del repo)
- Entrenamiento y comparación: training/README.md (dentro del repo)
- Resultados por vista y reproducción: evaluation/README.md (dentro del repo)
