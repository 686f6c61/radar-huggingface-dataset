# antocreadev/xlm-roberta-xstance-onnx

## Resumen

`antocreadev/xlm-roberta-xstance-onnx` es una conversión a formato ONNX de 8 bits del modelo `MatteoFasulo/xlm-roberta-xstance`, un clasificador de texto basado en XLM-RoBERTa entrenado para la tarea de detección de postura (stance detection) sobre el corpus X-Stance. El modelo recibe un par formado por un mensaje y una frase, y devuelve una etiqueta binaria que indica si la frase está a favor (`FAVOR`) o en contra (`AGAINST`) del mensaje. Está pensado para ejecutarse en el navegador mediante `transformers.js` y `onnxruntime-web`, sin necesidad de backend.

El modelo original fue desarrollado por Matteo Fasulo y esta variante ONNX la publica el usuario `antocreadev` como componente del lector de postura de un barómetro político en un proyecto denominado "Git de la pensée". La conversión no implica reentrenamiento: mantiene los mismos pesos y etiquetas, y aplica cuantización dinámica de 8 bits con cuantización por canal y rango reducido para evitar derivas numéricas en WebAssembly. El repositorio ocupa 0,6 GB y soporta tres idiomas: francés, alemán e italiano.

Su relevancia radica en que demuestra un flujo completo de despliegue de un clasificador multilingüe de stance detection en el cliente, con verificación de paridad frente al modelo PyTorch original en 6 pares franceses (6/6 coincidencias en la decisión, desviación máxima de 0,18 en probabilidad). Es un caso práctico de cómo llevar modelos XLM-RoBERTa a entornos web sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, base) |
| Parametros totales | no disponible (el modelo base XLM-RoBERTa-base tiene ~278M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Dinamica de 8 bits (QInt8), por canal, con rango reducido (`per_channel`, `reduce_range`) |
| Idiomas soportados | Frances (fr), aleman (de), italiano (it) |
| Licencia | MIT (modelo convertido); datos de entrenamiento originales x-stance bajo CC-BY-NC-4.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), tambien safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura XLM-RoBERTa, un transformer encoder multilingüe preentrenado con enmascaramiento de tokens sobre corpus multilingües. Sobre esa base, el modelo original `MatteoFasulo/xlm-roberta-xstance` fue ajustado para clasificación de pares (mensaje, frase) con dos etiquetas: `FAVOR` y `AGAINST`. Los datos de entrenamiento provienen del corpus X-Stance de Vamvas y Sennrich (2020), publicado bajo licencia CC-BY-NC-4.0, que contiene anotaciones de postura en varios idiomas.

La conversión a ONNX se realizó con la librería `optimum` para la tarea `text-classification`, seguida de una cuantización dinámica de 8 bits mediante `onnxruntime`. El detalle técnico destacable es el uso de cuantización por canal con rango reducido: según la model card, sin esa configuración el cálculo de 8 bits en `onnxruntime-web` (WebAssembly) deriva en función del tamaño del lote, con hasta 0,55 de diferencia en una probabilidad. Con la configuración aplicada, la verificación en navegador sobre 6 pares franceses mostró la misma decisión que el modelo PyTorch original en los 6 casos y una desviación máxima de 0,18 en probabilidad. No se menciona reentrenamiento, RLHF ni DPO en la información disponible.

## Capacidades

- Clasificación binaria de postura (stance detection) sobre pares (mensaje, frase), con salida `FAVOR` o `AGAINST`.
- Procesamiento multilingüe en francés, alemán e italiano.
- Ejecución en navegador mediante `transformers.js` y `onnxruntime-web` (WebAssembly), sin backend.
- Inferencia por frase individual y por lotes, con comportamiento verificado en ambos modos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.
- No se documenta soporte de audio ni otras modalidades.

## Casos de uso

- Análisis de opinión en foros políticos: dado un mensaje de un usuario y una frase candidata, el modelo clasifica si la frase apoya o se opone al mensaje, permitiendo agregar posturas en hilos de discusión multilingües (fr/de/it).
- Moderación de comentarios en comunidades: integrado en el cliente web, permite etiquetar automáticamente intervenciones como favorables o contrarias a una propuesta antes de mostrarlas o priorizarlas.
- Barómetros de opinión en tiempo real: el modelo alimenta el "lector de postura" del barómetro descrito por el autor, clasificando respuestas ciudadanas en encuestas abiertas sin enviar datos a un servidor.
- Aplicaciones de privacidad diferencial en el navegador: al ejecutarse en WebAssembly, el texto del usuario no sale del dispositivo, lo que resulta adecuado para encuestas sensibles o contextos con requisitos de RGPD.
- Detección de contraargumentos en educación cívica: el modelo puede señalar si una frase de un estudiante se posiciona a favor o en contra de una afirmación dada, como apoyo a actividades de debate estructurado.
- Enrutamiento de consultas en asistentes conversacionales: clasificar la postura de una frase respecto a un mensaje previo permite decidir si derivar la conversación a un flujo de aclaración o de confirmación.
- Análisis de redes sociales multilingües: procesar lotes de pares (tuit, afirmación) en francés, alemán o italiano para medir polarización en torno a temas concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de rendimiento documentada es la verificación de paridad en navegador: misma decisión que el modelo PyTorch original en 6 de 6 pares franceses, con desviación máxima de 0,18 en una probabilidad. No se proporcionan métricas de precisión, recall, F1 ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB; el archivo cuantizado `onnx/model_quantized.onnx` en QInt8 debería situarse en torno a decenas o pocos cientos de MB, aunque el tamaño exacto del archivo no está disponible en la información proporcionada.
- GPU recomendadas: no disponible. El modelo está diseñado para ejecutarse en CPU mediante WebAssembly en el navegador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer, aunque no se documenta un requisito mínimo.
- Opciones de despliegue: `transformers.js` y `onnxruntime-web` (navegador); también puede ejecutarse con `onnxruntime` en Python o con `optimum` en servidor, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `antocreadev/xlm-roberta-xstance-onnx` | XLM-RoBERTa (ONNX QInt8) | no disponible | fr, de, it | MIT (datos CC-BY-NC-4.0) | ONNX | Conversion para navegador, verificada frente al original |
| `MatteoFasulo/xlm-roberta-xstance` | XLM-RoBERTa | no disponible | fr, de, it | no disponible en la ficha | safetensors (presumible) | Modelo base PyTorch del que deriva la conversion |
| Clasificadores de stance multilingues basados en XLM-R | XLM-RoBERTa | no disponible | multilingue | variable | safetensors / ONNX | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos comparativos de benchmarks entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo original se entrenó con el corpus X-Stance, publicado bajo CC-BY-NC-4.0; aunque la conversión se distribuye con licencia MIT, el uso comercial de los pesos derivados de datos no comerciales puede estar restringido y conviene revisarlo legalmente antes de producción.
- Solo cubre tres idiomas (francés, alemán, italiano); el rendimiento en castellano u otros idiomas no está documentado.
- Es un clasificador binario de postura: no genera explicaciones ni justifica sus decisiones, y no debe usarse como único criterio en moderación o decisiones sensibles.
- La cuantización de 8 bits introduce una desviación máxima documentada de 0,18 en probabilidad frente al modelo original; en casos límite la etiqueta podría cambiar.
- El comportamiento de la cuantización se verificó específicamente en `onnxruntime-web` (WebAssembly) con la configuración `per_channel` y `reduce_range`; otros runtimes o configuraciones podrían presentar derivas distintas.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de longitud de contexto en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La fecha de creación y actualización indicada (diciembre de 2026) es posterior a la fecha habitual de consulta; conviene verificar la integridad del repositorio antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antocreadev/xlm-roberta-xstance-onnx
- Modelo base: https://huggingface.co/MatteoFasulo/xlm-roberta-xstance
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Corpus X-Stance (Vamvas y Sennrich, 2020): no se proporciona enlace directo en la información disponible.
