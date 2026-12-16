# Mahmoud-5816/camelbert-mix-did-nadi-onnx

## Resumen

CAMeLBERT-Mix DID NADI ONNX es la exportación a ONNX Runtime, cuantizada a int8, del modelo CAMeL-Lab/bert-base-arabic-camelbert-mix-did-nadi, desarrollado por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi. Se trata de un clasificador BERT base especializado en identificación de dialecto árabe a nivel de país (21 países), ajustado sobre los datos de la tarea compartida NADI (tuits). El modelo original se describe en Inoue et al., WANLP 2021.

La relevancia de esta versión concreta es práctica: al estar exportada a ONNX y cuantizada dinámicamente a int8, reduce el tamaño de los pesos a unos 110 MB y permite inferencia ligera con ONNX Runtime sin dependencia de PyTorch, lo que facilita su despliegue en entornos con CPU o recursos limitados. La licencia Apache-2.0 del modelo base se mantiene.

El repositorio tiene un tamaño aproximado de 0,1 GB y no registra descargas ni "likes" en el momento de la consulta, por lo que se trata de una publicación reciente y de bajo perfil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder), exportado a ONNX (opset 17) |
| Parametros totales | no disponible (modelo base BERT base, del orden de 110 M en precisión completa; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (per channel) mediante ONNX Runtime `quantize_dynamic` |
| Idiomas soportados | árabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), 110 MB |

## Arquitectura y entrenamiento

El modelo es un BERT base para clasificación de texto, heredado de CAMeL-Lab/bert-base-arabic-camelbert-mix-did-nadi. El modelo base CAMeLBERT-Mix se preentrenó sobre una mezcla de variantes del árabe (árabe moderno estándar, dialectos y árabe clásico), según la línea de trabajo de CAMeL Lab descrita en Inoue et al. (WANLP 2021). Sobre esa base se realizó un ajuste fino para identificación de dialecto a nivel de país (21 clases) usando los datos de la tarea compartida NADI, compuestos por tuits.

La versión aquí descrita no reentrena el modelo: aplica una exportación con `torch.onnx.export` (opset 17, entradas `input_ids`, `attention_mask`, `token_type_ids`, salida `logits`) y una cuantización dinámica a int8. Según la model card, la exportación en precisión completa coincide con el modelo PyTorch original con una diferencia de 5e-6, y la versión int8 predice el mismo país para el 82 % de los textos. El tokenizador se guarda como `tokenizer.json` y el `config.json` no se modifica.

## Capacidades

- Clasificación de texto para identificación de dialecto árabe a nivel de país (21 países).
- Salida de logits por clase, utilizable para obtener probabilidades y aplicar umbrales.
- Inferencia ligera mediante ONNX Runtime, con pesos int8 de 110 MB.
- Capacidad multilingüe limitada al árabe (no cubre otros idiomas).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento extendido: es un clasificador, no un modelo generativo.

## Casos de uso

- Moderación y enrutado de contenido por región: clasificar tuits o comentarios en árabe para dirigirlos a equipos o flujos específicos por país, usando los logits del modelo y un umbral de confianza.
- Análisis de audiencia en redes sociales: estimar la distribución geográfica de seguidores o menciones a partir de textos árabes, agrupando las 21 clases en regiones (como hace la model card al agrupar en 6 regiones).
- Enriquecimiento de datasets: etiquetar automáticamente corpus árabes con el país o dialecto probable antes de entrenar otros modelos o realizar estudios sociolingüísticos.
- Filtrado previo en pipelines de NLP: descartar o separar textos dialectales frente a textos formales antes de aplicar modelos posteriores, teniendo en cuenta que el modelo no tiene clase de árabe moderno estándar.
- Despliegue en entornos con recursos limitados: servir el clasificador en CPU con ONNX Runtime gracias a los 110 MB de pesos int8, sin necesidad de GPU ni de PyTorch.
- Monitorización de conversaciones de atención al cliente: detectar el dialecto del usuario para asignar agentes o respuestas regionalizadas, siempre con validación humana por la tasa de error observada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye mediciones propias de uso, no benchmarks estándar:

| Medición | Resultado |
|---|---|
| Coincidencia de la exportación en precisión completa con el modelo PyTorch | diferencia de 5e-6 |
| Coincidencia de la versión int8 con el país predicho por el original | 82 % de los textos |
| 336 respuestas árabes a cuentas saudíes (agrupando en 6 regiones, umbral 0,6) | 60 % Golfo, 26 % incierto |
| 10.000 tuits de Egipto, Sudán, Líbano, Libia y Marruecos | 8 % clasificados erróneamente como Golfo; ~75 % correctos cuando se nombra una región |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos int8 de 110 MB y arquitectura BERT base, el consumo es bajo y cabe holgadamente en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutarlo, aunque el modelo está pensado para inferencia ligera.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño reducido de los pesos.
- Opciones de despliegue: ONNX Runtime (incluido `quantize_dynamic` para la cuantización), con soporte de ejecución en CPU y GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de clasificador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mahmoud-5816/camelbert-mix-did-nadi-onnx | no disponible (BERT base, ~110 M en precisión completa, no confirmado) | no disponible | Identificación de dialecto árabe (21 países) | Apache-2.0 | ONNX int8, 110 MB |
| CAMeL-Lab/bert-base-arabic-camelbert-mix-did-nadi | no disponible (BERT base) | no disponible | Identificación de dialecto árabe (21 países) | Apache-2.0 | PyTorch, precisión completa |
| Otros clasificadores de dialecto árabe (p. ej. variantes MARBERT o AraBERT ajustadas a NADI) | no disponible | no disponible | Identificación de dialecto árabe | variable según modelo | no disponible en la información |

La diferencia principal frente al modelo base es el formato y la cuantización: esta versión ONNX int8 pesa 110 MB y coincide con el original en el 82 % de las predicciones de país, a cambio de una ligera pérdida de fidelidad.

## Limitaciones y advertencias

- No existe clase de árabe moderno estándar (MSA): el árabe formal suele asignarse a una región incorrecta.
- Tasa de error observada: en 10.000 tuits de cinco países, un 8 % se clasificó erróneamente como Golfo, y solo alrededor del 75 % fue correcto cuando se nombraba una región.
- En respuestas a cuentas saudíes, un 26 % quedó como "incierto" con el umbral de 0,6, lo que indica confianza limitada en muchos casos.
- La cuantización int8 introduce una pérdida de fidelidad: el 18 % de los textos recibe un país distinto al del modelo original.
- Entrenado sobre tuits (NADI), por lo que puede degradarse en otros dominios o registros.
- Solo soporta árabe; no debe usarse con otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero conviene citar a los autores originales (Inoue et al., WANLP 2021) y conservar los avisos de licencia.
- No es un modelo generativo: no debe emplearse para tareas de generación, razonamiento o diálogo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mahmoud-5816/camelbert-mix-did-nadi-onnx
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix-did-nadi
- Referencia citada en la model card: Inoue, Alhafni, Baimukan, Bouamor y Habash, *The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models*, WANLP 2021 (sin URL directa en la información proporcionada).
