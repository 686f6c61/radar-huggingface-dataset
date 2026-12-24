# CristianRojaas/dpdfnet2-48khz-hr-onnx

## Resumen
`CristianRojaas/dpdfnet2-48khz-hr-onnx` es una réplica sin cambios del modelo DPDFNet2 en su variante de 48 kHz (`dpdfnet2_48khz_hr`), distribuida en formato ONNX para la mejora de voz y la supresión de ruido de fondo en grabaciones fullband. El modelo original lo desarrolla Ceva-IP y combina un modelo DPD (directional/panning differentiation) con una red neuronal ligera. Este repositorio concreto fue creado por un particular para fijar una URL estable de descarga (SHA-256 `7f0575a5...`) en su proyecto AI-Voice-InterConnector.

El modelo resuelve una tarea puntual: eliminar ruido de fondo de audio de voz a 48 kHz manteniendo la calidad fullband (hasta 24 kHz de ancho de banda). Al ser una copia byte a byte del original con licencia Apache-2.0, es relevante para desarrolladores que necesiten un artefacto ONNX reproducible y con hash fijo, siempre que no requieran las demás variantes ni la documentación del proyecto Ceva-IP.

El repositorio no aporta modelos de lenguaje, papelera de parámetros en texto ni ventana de contexto; es un modelo de audio-a-audio de tipo señal, y la información disponible se limita a los metadatos de la model card y a los enlaces al proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPDFNet (procesado de senal orientado a supresion de ruido de voz, según nomenclatura del autor original; detalles no disponibles en esta ficha) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo audio-a-audio, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible; el repositorio contiene un artefacto ONNX |
| Idiomas soportados | no disponibles (modelo de senal de voz, independiente del idioma en sentido estricto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`dpdfnet2_48khz_hr.onnx`) |

## Arquitectura y entrenamiento
El repositorio es una copia sin cambios del archivo `onnx/dpdfnet2_48khz_hr.onnx` del repositorio `Ceva-IP/DPDFNet`, en la revisión `dd6818d00f50c836fed43a6243ebe49116de5964`. Según la model card, DPDFNet se describe en el artículo arXiv 2512.16420 y su código está en `github.com/ceva-ip/DPDFNet`. La ficha no aporta detalles sobre el número de capas, el tipo de bloques internos, el dataset de entrenamiento ni la duración total de los datos de audio utilizados; esa información debe consultarse en el artículo y en el repositorio original.

No hay información sobre entrenamiento con RLHF, DPO ni ajuste por preferencias, ni sobre técnicas de decodificación especulativa o atención lineal, dado que se trata de un modelo de audio y no de un transformer de lenguaje. Lo único destacable a nivel técnico es la variante "hr" a 48 kHz (fullband), que trabaja con audio de banda ancha y reduce el ruido de fondo.

## Capacidades
- Supresión de ruido de fondo en grabaciones de voz a 48 kHz (fullband).
- Mejora de calidad de audio (audio-to-audio) en un único artefacto ONNX.
- Procesado independiente del contenido lingüístico; útil con cualquier idioma hablado, aunque la model card no lo declare formalmente.
- Integración mediante runtime de ONNX; la model card no da información sobre tool calling, agentes, visión, audio de entrada adicional ni modo de razonamiento.
- No dispone de etiquetas think ni de modos especiales de inferencia mencionados.

## Casos de uso
- Limpieza de grabaciones de voz para podcasts o entrevistas: el modelo procesa audio a 48 kHz y elimina el ruido de fondo antes de la publicación, manteniendo el ancho de banda fullband.
- Preprocesado en pipelines de reconocimiento automático de voz (ASR): aplicar la supresión antes de pasar el audio a Whisper u otros sistemas puede mejorar la señal en entornos ruidosos.
- Integración en aplicaciones de comunicación en tiempo real: el artefacto ONNX se puede cargar desde un runtime ligero (onnxruntime) para limpiar la entrada de micrófono en llamadas o grabación de notas de voz.
- Reproducción de un entorno de desarrollo: el propósito explícito del repositorio es que AI-Voice-InterConnector pueda descargar siempre el mismo archivo mediante SHA-256, útil para pipelines que requieren trazabilidad de artefactos.
- Eliminación de ruido en flujos de ingesta de audio: por ejemplo, en archivos de clientes (grabaciones de soporte) antes de almacenarlos o transcribirlos.
- Evaluación comparativa de modelos de supresión: sirve como referencia fija (mismo archivo, mismo hash) en pruebas A/B frente a otras soluciones de denoising.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye métricas (ni PESQ, ni STOI, ni MOS, ni comparativas) y remite al artículo arXiv 2512.16420 y al repositorio original para obtener datos.

## Requisitos de hardware
- VRAM estimada: no disponible. Al ser un modelo ONNX de audio, es probable que quepa en CPU y en GPUs modestas, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles; cualquier GPU compatible con ONNX Runtime puede ejecutarlo, aunque no se especifican requisitos mínimos.
- Ejecución en GPU de consumo: no confirmada explícitamente; por el tipo de modelo y los tags (speech_enhancement, fullband) es presumible que sea viable, pero no hay datos publicados.
- Opciones de despliegue: ONNX Runtime (inferencia directa del `.onnx`); no hay información sobre vLLM, llama.cpp ni Ollama, que no aplican a un modelo de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye comparaciones con otros modelos de supresión de ruido (e.g. DeepFilterNet u otros), ni tampoco se mencionan alternativas en la model card. El modelo original Ceva-IP/DPDFNet sí puede servir como referencia, pero no hay datos de contraste en esta ficha.

## Limitaciones y advertencias
- El repositorio no es el proyecto canónico: es una copia sin cambios creada por un tercero; para documentación, variantes y ejemplos hay que acudir a `Ceva-IP/DPDFNet`.
- La información técnica disponible en la ficha es mínima: no constan parámetros, dataset, latencias ni benchmarks.
- No hay evidencia en la model card de soporte multilingüe explícito ni de comportamiento verificado en entornos muy ruidosos.
- Riesgo de artefactos en la voz tras la supresión: no se documenta en la ficha; conviene validar en el caso de uso concreto.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación de avisos; el repositorio incluye un archivo LICENSE propio, según la model card.
- Sin datos de sesgos: al ser un modelo de señal, el sesgo relevante sería de tipo acústico (tipo de ruido, calidad de micrófono), no documentado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/CristianRojaas/dpdfnet2-48khz-hr-onnx
- Modelo original: https://huggingface.co/Ceva-IP/DPDFNet
- Repositorio de código original: https://github.com/ceva-ip/DPDFNet
- Artículo: https://arxiv.org/abs/2512.16420
- Proyecto que justifica la copia: https://github.com/CristianRojas-SoftwareEngineer/AI-Voice-InterConnector
