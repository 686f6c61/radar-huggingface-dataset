# nectec/Pathumma-vision-3.1.0-LightOnOCR

## Resumen

Pathumma-vision-3.1.0-LightOnOCR es un modelo de OCR y parseo de documentos tailandeses desarrollado por NECTEC (Tailandia) mediante fine-tuning completo de `lightonai/LightOnOCR-3-0.8B`. Recibe una imagen de página (escaneo, foto o página de PDF renderizada) y devuelve Markdown: texto corrido en orden de lectura, encabezados y tablas convertidas a HTML conservando celdas combinadas. Está orientado a documentos en tailandés con inglés intercalado.

El modelo tiene 852.985.920 parámetros (aproximadamente 0,9B), se distribuye en formato safetensors con licencia Apache-2.0 y se integra en el ecosistema `transformers` (pipeline `image-text-to-text`). Su relevancia radica en cubrir un nicho poco atendido: la digitalización fiable de documentos tailandeses con tablas complejas, un caso habitual en administración pública, banca y archivos en Tailandia donde los OCR genéricos fallan con la segmentación de caracteres tailandeses y la reconstrucción de tablas.

La model card documenta una evaluación sobre cinco conjuntos de test tailandeses con métricas de precisión de texto (distancia de edición normalizada) y TEDS para tablas, además de dos ajustes críticos de inferencia (reescalado de imágenes pequeñas y un guardia contra bucles de repetición) que elevan la precisión media de texto de 77,0 a 90,0 en ThaiOCRBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en `qwen3_5`, heredada de `lightonai/LightOnOCR-3-0.8B`; incluye torre de visión y atención lineal con ruta rápida vía `flash-linear-attention` |
| Parametros totales | 852.985.920 (aproximadamente 0,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de entrada; límite de generación de 8.192 tokens nuevos por página |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Tailandés (th) con inglés intercalado (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3,4 GB; librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `lightonai/LightOnOCR-3-0.8B`, un modelo multimodal de tipo image-text-to-text con arquitectura `qwen3_5` que combina una torre de visión con un decodificador de lenguaje y dispone de una ruta rápida de atención lineal activable instalando `flash-linear-attention`. El fine-tuning fue completo (todos los pesos), durante 3 épocas, con learning rate de 2e-5 (la torre de visión a la mitad), una página por paso de GPU en 4 GPU con acumulación de 2 pasos.

El conjunto de entrenamiento consta de 83.547 páginas: 72.090 páginas de documentos tailandeses con objetivos Markdown/HTML y 11.457 páginas sintéticas con objetivos de cajas (formato `grounding` del modelo base). Los objetivos se limpiaron antes del entrenamiento: se acortaron los rellenos de puntos (dot leaders) a `...`, se eliminaron atributos de estilo en línea de las etiquetas de tabla, se quitaron caracteres invisibles y se descartaron dos fuentes de baja calidad. Los pesos publicados son una media simple del 70% de los pesos fine-tuned y el 30% de los pesos base, mezcla que obtuvo mejor puntuación en tablas que el fine-tuned puro. El prompt `grounding` del modelo base se incluyó en el entrenamiento solo para páginas sintéticas, pero la salida de cajas no se ha evaluado en este modelo.

## Capacidades

- OCR de una página por inferencia: extrae texto en orden de lectura, encabezados y estructura de documento.
- Reconocimiento de tablas con salida en HTML, conservando celdas combinadas (merged cells).
- Parseo de documentos tailandeses con inglés intercalado (documentos bilingües th/en).
- Salida directa en Markdown, lista para pipelines de extracción y conversión documental.
- Modo conversacional mediante plantilla de chat, con `enable_thinking=False` y turno de usuario solo con imagen (sin prompt de texto) en la configuración evaluada.
- Guardia contra bucles de repetición integrado en el script de referencia (`thai_ocr.py`), que prohíbe el token que continuaría un ciclo repetitivo.
- Normalización de caracteres tailandeses: unificación de sara am (ำ) en un único carácter.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- La salida de cajas delimitadoras (`grounding`) no está evaluada en este modelo; para cajas se recomienda el modelo hermano.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo convierte escaneos de expedientes y formularios en Markdown estructurado, manteniendo encabezados y orden de lectura, lo que facilita la indexación posterior en sistemas de búsqueda documental.
- Extracción de tablas de documentos financieros y contables: al devolver tablas en HTML con celdas combinadas preservadas, permite reconstruir balances, facturas y estados de cuenta tailandeses sin post-procesado manual de la estructura.
- Pipeline de conversión PDF a Markdown en producción: renderizando cada página de PDF a imagen y pasándola por el modelo, se obtiene texto y tablas listos para alimentar un RAG o un almacén de conocimiento, con detección de páginas truncadas mediante el campo `truncated` del script de referencia.
- Procesamiento de documentos bilingües th/en: contratos, manuales y normativas que mezclan tailandés e inglés se procesan en una sola pasada sin cambiar de modelo ni de idioma.
- Automatización de back-office en banca y seguros: extracción de datos de pólizas, recibos y formularios escaneados con tablas de importes, usando el guardia de bucles para evitar fallos en documentos con rellenos de puntos o tablas largas.
- Digitalización de material de archivo histórico con escaneos de baja resolución: el reescalado a 1.540 px del lado mayor en `thai_ocr.py` eleva la precisión media de texto de 77,0 a 90,0 en ThaiOCRBench y reduce las páginas con puntuación inferior a 50 de 32/211 a 6/211, lo que lo hace apto para fondos heterogéneos.
- Evaluación comparativa de sistemas OCR en tailandés: los scripts y conjuntos de evaluación (SEA-DocBench, ThaiOCRBench, Pathumma DocBench/TableBench) permiten usarlo como referencia en estudios de calidad de OCR tailandés.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuaciones del equipo de NECTEC con sus propios scripts, no oficiales de los benchmarks; mayores es mejor):

| Conjunto de test | Metrica | Tamano | Este modelo | Pathumma-vision-3.1.0 | OpenThai2.2-OCR-Markdown |
|---|---|---|---|---|---|
| SEA-DocBench (Thai) | texto | 1.405 paginas | 88,7 | **89,6** | 88,7 |
| ThaiOCRBench, document parsing | texto | 211 paginas | 88,9 | **91,3** | 88,8 |
| ThaiOCRBench, document parsing | tabla (TEDS) | 144 tablas | **79,8** | 78,2 | 73,9 |
| ThaiOCRBench, tables | tabla (TEDS) | 217 tablas | 71,5 | **74,3** | 70,8 |
| Pathumma DocBench | texto | 299 paginas | 93,8 | **95,4** | 95,0 |
| Pathumma TableBench | tabla (TEDS) | 360 tablas | 81,6 | **83,9** | 79,4 |

Definiciones de métrica: la puntuación de texto es 100 x (1 - distancia de edición total / caracteres de referencia totales) sobre el conjunto completo, con las tablas eliminadas de ambos lados y la distancia de cada página limitada a la longitud de su referencia. La puntuación de tabla es TEDS (implementación de ThaiOCRBench), con mejor emparejamiento uno a uno entre tablas predichas y de referencia por página, ponderado por número de celdas; una tabla de referencia sin emparejamiento puntúa 0.

Antes del cálculo se normalizan de forma idéntica para todos los modelos y referencias: sara am unificado en un carácter, rellenos de puntos colapsados a `...`, símbolos de casilla unificados, y se excluye una página de Pathumma DocBench con referencia corrupta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación; con 0,9B parámetros en safetensors el peso en fp16 ronda los 1,7 GB, más el coste de la torre de visión y las activaciones de imagen de hasta 2.048 px de lado mayor.
- GPU recomendadas: la model card reporta mediciones en una A100; no se documentan pruebas en otras GPU.
- GPU de consumo: no se documenta si cabe en RTX 4090 u otras GPU de consumo; por tamaño de parámetros es plausible, pero no hay datos publicados.
- Opciones de despliegue: `transformers` (>=5.19) con `torch` y `pillow`, usando el script `thai_ocr.py` del repositorio; se recomienda instalar `flash-linear-attention` para activar la ruta rápida de la arquitectura base. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 15 a 35 segundos por página en una A100 con `transformers` estándar, más tiempo en tablas densas; mediciones realizadas con `flash-linear-attention` instalado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pathumma-vision-3.1.0-LightOnOCR (este) | 0,9B | 8.192 tokens nuevos por pagina | Apache-2.0 | Hugging Face (nectec) | Mejor TEDS en ThaiOCRBench document parsing (79,8); sin cajas evaluadas |
| Pathumma-vision-3.1.0 (hermano) | No disponible | No disponible | No disponible | Hugging Face (nectec) | Mismo dato de entrenamiento, base distinta; puntúa más alto en la mayoría de tests, 2 a 4 veces más rápido y devuelve cajas por bloque |
| OpenThai2.2-OCR-Markdown | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Inferior en TEDS en las cuatro pruebas de tabla; competitivo en texto (88,7 en SEA-DocBench) |
| lightonai/LightOnOCR-3-0.8B (base) | 0,9B | No disponible | No disponible en la informacion proporcionada | Hugging Face (lightonai) | Modelo base del fine-tuning; soporta formato `grounding` con cajas |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento se centra en documentos tailandeses, por lo que el rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: la model card advierte explícitamente que en escaneos pequeños el modelo "misreads and invents text" si no se reescala la imagen; el reescalado a 1.540 px del lado mayor es obligatorio en la práctica.
- Bucles de repetición: en páginas con rellenos de puntos o tablas largas el modelo puede repetir una secuencia corta hasta agotar el límite de tokens; el guardia de bucles de `thai_ocr.py` es necesario y todas las puntuaciones publicadas se midieron con él activo.
- Límite de salida: 8.192 tokens nuevos por página; las páginas que lo alcanzan se marcan con `truncated=True` y pueden quedar incompletas.
- Normalización de caracteres: si se invoca el modelo fuera de `thai_ocr.py` hay que aplicar `text.replace("ํา", "ำ")` para unificar sara am; de lo contrario las métricas y la calidad del texto se degradan.
- Salida de cajas no evaluada: el prompt `grounding` se entrenó solo con páginas sintéticas y no se ha evaluado; para cajas se recomienda el modelo hermano.
- Idiomas: solo tailandés con inglés intercalado; no hay soporte documentado para otros idiomas.
- Licencia: Apache-2.0, permisiva para uso comercial, con las obligaciones estándar de atribución y aviso de licencia.
- Benchmarks no oficiales: las puntuaciones son del equipo de NECTEC con sus propios scripts y no son comparables con resultados oficiales de los benchmarks; además, la model card está truncada en la sección de evaluación, por lo que puede faltar información sobre la comparabilidad.
- Despliegue: no se documentan cuantizaciones ni soporte en motores de inferencia de alto rendimiento (vLLM, TGI); el único camino validado es `transformers` con el script del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nectec/Pathumma-vision-3.1.0-LightOnOCR
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Modelo hermano: https://huggingface.co/nectec/Pathumma-vision-3.1.0
- Script de inferencia incluido en el repo: `thai_ocr.py` (descargable desde el repositorio de Hugging Face del modelo)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios adicionales ni demos.
