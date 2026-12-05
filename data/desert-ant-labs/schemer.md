# desert-ant-labs/schemer

## Resumen

Schemer es un modelo de extracción estructurada desarrollado por Desert Ant Labs que convierte texto libre en JSON tipado conforme a un esquema proporcionado por el llamador. A diferencia de los extractores generativos, el esquema no es una sugerencia de prompt sino la entrada real del modelo: cada campo se decodifica según su tipo declarado (string, label, number, datetime, boolean, array). El modelo no genera texto libre, lo que elimina por diseño la alucinación de cadenas y garantiza que los valores extraídos sean subcadenas literales del texto de entrada.

Con aproximadamente 230 MB por plataforma, Schemer está diseñado para ejecutarse íntegramente en dispositivo, sin conexión: en el Neural Engine de dispositivos Apple y en CPU en el resto. Soporta 13 idiomas con una dispersión de precisión entre idiomas de 0,075. La ventana compartida entre esquema y texto es de 1216 tokens, lo que permite procesar documentos de hasta unos 1100 tokens (aproximadamente 3 páginas).

Su relevancia actual radica en tres garantías que los extractores generativos no ofrecen: tipado por construcción (etiquetas restringidas a las opciones declaradas, números acotados al rango, fechas en ISO 8601 y expresiones relativas resueltas contra la hora del dispositivo), detección de ausencia (campos no mencionados devuelven null, con una puntuación de 0,91 frente a 0,18–0,43 de los LLM evaluados) y verbatim (las cadenas extraídas son subcadenas del input, lo que reduce la auditoría de alucinaciones a una comprobación de subcadena).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de extracción estructurada con encoder y decodificador por campo; no es un LLM generativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1216 tokens compartidos entre esquema y texto (aproximadamente 1100 tokens de texto útil); entradas de 256 tokens o menos usan una ruta corta |
| Tipos de cuantizacion | 8 bits (Core ML compilado), int8 (TFLite/LiteRT); otros formatos no disponibles en la información proporcionada |
| Idiomas soportados | da, de, en, es, fr, it, ja, nl, no, pl, pt, sv, zh (13 idiomas) |
| Licencia | desert-ant-labs-source-available (código fuente disponible, no open source; enlace: https://license.desertant.com/) |
| Formato de pesos | Core ML compilado (.mlmodelc), TFLite/LiteRT (.tflite), ONNX (según tags), otros no disponibles |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el modelo se compone de varios artefactos: un encoder de 114 MB (Core ML, 8 bits), un decodificador de 20 MB y un modelo de etiquetas de 3 MB, con equivalentes en TFLite de 117 MB para Android, Linux, Windows y Node. El funcionamiento descrito indica que el modelo se ejecuta una vez por campo, de modo que el coste escala con el número de campos del esquema, no solo con la longitud del documento. Existe una ruta corta para entradas de 256 tokens o menos.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Las garantías de tipado, detección de ausencia y verbatim sugieren un diseño de decodificación restringida por tipo más que una generación autoregresiva libre, pero los detalles técnicos de ese mecanismo no están disponibles.

## Capacidades

- Extracción de JSON tipado conforme a un esquema declarado por el llamador, con tipos string, label (hasta 16 valores), number (con min, max y unit opcionales), datetime, boolean, array de strings y array de objetos planos.
- Detección de ausencia: los campos no mencionados en el texto devuelven null (o array vacío), con una puntuación de 0,91 en esta tarea.
- Garantía de verbatim: las cadenas y elementos de array extraídos son subcadenas literales del input.
- Resolución de expresiones temporales relativas ("mañana a las 3", "i morgen kl 15") contra la hora del dispositivo, con tolerancia a errores tipográficos.
- Conversión de unidades en campos numéricos (por ejemplo, "una hora" a 60 minutos) y acotación al rango declarado.
- Soporte multilingüe en 13 idiomas con una dispersión de precisión entre idiomas de 0,075.
- Ejecución en dispositivo y sin conexión: Neural Engine en Apple, CPU en el resto de plataformas.
- No genera texto libre; no se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Extracción de datos de correos y mensajes: convertir el cuerpo de un correo en un registro tipado (remitente, fecha de reunión, duración, recurrencia) sin enviar datos a la nube, gracias a la ejecución totalmente en dispositivo.
- Procesamiento de documentos en móvil: digitalizar facturas, albaranes o notas de gastos de hasta unas 3 páginas en Android o iOS, con campos numéricos acotados y fechas en ISO 8601 listos para insertar en una base de datos.
- Cumplimiento y privacidad: extraer entidades de textos sensibles (salud, legal, RR. HH.) en local, sin que el contenido salga del dispositivo, con auditoría de alucinaciones reducida a una comprobación de subcadena.
- Automatización de formularios: rellenar campos estructurados a partir de texto libre introducido por usuarios, con detección fiable de campos ausentes para no inventar valores.
- Enrutado y clasificación: usar campos de tipo label (hasta 16 valores) para categorizar tickets, correos o incidencias de forma determinista, donde la etiqueta siempre es una de las declaradas.
- Asistentes de agenda y tareas: interpretar expresiones temporales relativas y errores tipográficos en 13 idiomas para crear eventos con hora de inicio y duración correctas.
- Procesamiento por lotes en el borde: ejecutar la extracción en Node o en el navegador con el runtime TFLite/ONNX, sin dependencia de red, para pipelines de ingesta en tiempo real.

## Benchmarks y rendimiento

La información proporcionada solo incluye métricas internas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Schemer | Extractores comparados (según el autor) |
|---|---|---|
| Detección de ausencia | 0,91 | 0,18–0,43 (LLM y extractores de spans, cualquier tamaño) |
| Dispersión de precisión entre idiomas | 0,075 | no disponible |
| Latencia en M1, registro corto de 4 campos | aproximadamente 85 ms | no disponible |
| Latencia en M1, documento largo | aproximadamente 1,2 s | no disponible |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Tamaño en disco: aproximadamente 230 MB por plataforma (encoder de 114 MB, decodificador de 20 MB y modelo de etiquetas de 3 MB en Core ML; encoder TFLite de 117 MB más los archivos restantes).
- VRAM/RAM estimada: no disponible con precisión; por el tamaño de los artefactos, la inferencia cabe holgadamente en dispositivos móviles y equipos de consumo.
- GPU recomendadas: no requiere GPU; usa el Neural Engine en Apple y la CPU en el resto de plataformas.
- Cabe en GPU de consumo: sí, aunque no es su objetivo; el despliegue previsto es en dispositivo.
- Opciones de despliegue: SDKs oficiales con Swift (Apple, Linux, Windows), Kotlin (Android) y JavaScript (navegador y Node); formatos Core ML, TFLite/LiteRT y ONNX. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en un M1, aproximadamente 85 ms para un registro corto de 4 campos y aproximadamente 1,2 s para un documento largo; el coste escala con el número de campos del esquema.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con modelos concretos. La información solo menciona de forma agregada a "LLM y extractores de spans de cualquier tamaño" como referencia en la tarea de detección de ausencia, sin nombrar modelos ni publicar sus cifras individuales.

| Criterio | Schemer | LLM generativos (referencia agregada) | Extractores de spans (referencia agregada) |
|---|---|---|---|
| Enfoque | Esquema como entrada, decodificación por tipo | Generación libre guiada por prompt | Extracción de spans |
| Detección de ausencia | 0,91 | 0,18–0,43 | 0,18–0,43 |
| Garantía de verbatim | Sí (subcadena del input) | No | Parcial |
| Ejecución en dispositivo | Sí (aproximadamente 230 MB) | No disponible en la información | No disponible en la información |
| Licencia | Source-available | Varía | Varía |

## Limitaciones y advertencias

- El modelo no genera texto libre; solo extrae campos conforme a un esquema. No sirve para resumen, redacción ni diálogo.
- Ventana limitada: esquema y texto comparten 1216 tokens; las entradas más largas se truncan, por lo que documentos de más de unas 3 páginas requieren troceado previo.
- El coste de inferencia escala con el número de campos del esquema, no solo con la longitud del documento.
- Los arrays de objetos solo admiten propiedades planas; no se documenta anidamiento profundo.
- Los campos numéricos opcionales deben declararse como nullable; en caso contrario, el modelo compone un valor.
- Licencia source-available (no open source): es necesario revisar los términos en https://license.desertant.com/ antes de un uso comercial o de redistribución.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni evaluación independiente; las métricas de rendimiento proceden del propio autor.
- La dispersión de precisión entre idiomas (0,075) es una media; el rendimiento por idioma concreto no está disponible.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/schemer
- Demo en vivo: https://huggingface.co/spaces/desert-ant-labs/schemer-demo
- Página del modelo: https://desertant.com/models/schemer/
- GitHub de Desert Ant Labs: https://github.com/Desert-Ant-Labs
- Documentación del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/schemer.md
- Licencia: https://license.desertant.com/
