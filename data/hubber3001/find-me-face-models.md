# hubber3001/find-me-face-models

## Resumen

Find me: face models es un repositorio de modelos ONNX en precisión fp16 publicado por el usuario hubber3001, pensado para ser consumido por la aplicación web "Find me". Su función es localizar a una persona concreta dentro de una carpeta de fotografías, ejecutando toda la inferencia en el navegador del visitante. No se trata de un modelo de lenguaje ni de un modelo generativo, sino de un par de redes convolucionales especializadas en visión por computador.

El repositorio agrupa dos componentes: un detector de rostros RetinaFace con backbone ResNet-34, procedente del proyecto yakhyo/retinaface-pytorch bajo licencia MIT, y un reconocedor de identidad facial basado en una red IR-50 de Tencent TFace, bajo licencia Apache-2.0. Ambos artefactos se han convertido a ONNX en fp16 para reducir el tamaño y permitir su ejecución en entornos web mediante WebAssembly o WebGPU.

La relevancia de este paquete es fundamentalmente práctica: demuestra un pipeline completo de detección y reconocimiento facial que no requiere backend, lo que simplifica el despliegue y evita enviar imágenes a un servidor. El repositorio ocupa aproximadamente 0,1 GB y no cuenta con descargas ni interacciones registradas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN: RetinaFace con backbone ResNet-34 (detección) e IR-50 (reconocimiento) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | fp16 (ONNX) |
| Idiomas soportados | no aplica (procesamiento de imágenes) |
| Licencia | other (agregada); componentes MIT y Apache-2.0 |
| Formato de pesos | ONNX (retinaface_r34.fp16.onnx, tface_ir50.fp16.onnx) |

## Arquitectura y entrenamiento

El pipeline se compone de dos etapas secuenciales. La primera es RetinaFace, un detector de rostros de una sola etapa que emplea un backbone ResNet-34 y que predice cajas delimitadoras, puntos faciales (landmarks) y puntuaciones de confianza a varias escalas. La segunda etapa es un reconocedor IR-50 de Tencent TFace, una red ResNet de 50 capas entrenada para producir embeddings de identidad facial comparables mediante distancia coseno.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre procesos de ajuste fino posteriores en la información proporcionada. Los pesos originales provienen de los proyectos citados y el autor del repositorio únicamente indica que ambos se convirtieron a fp16, sin detallar el procedimiento de conversión ni posibles recalibraciones. No se documentan innovaciones técnicas adicionales más allá de la propia conversión a ONNX fp16 para inferencia en navegador.

## Capacidades

- Detección de rostros en imágenes con RetinaFace ResNet-34, incluyendo cajas delimitadoras y landmarks faciales.
- Extracción de embeddings de identidad facial con IR-50 de Tencent TFace para comparación y búsqueda de una persona concreta.
- Ejecución íntegra en el navegador del cliente mediante ONNX Runtime Web (WebAssembly o WebGPU), sin backend.
- Flujo de búsqueda sobre una carpeta de fotografías: detectar caras, calcular embeddings y emparejar contra una referencia.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües ni de generación de texto.
- No incluye modo de razonamiento (thinking), visión general, audio ni otras modalidades más allá del análisis facial.

## Casos de uso

- Búsqueda de una persona en un álbum familiar: el usuario carga una carpeta de fotos y una imagen de referencia; el detector localiza rostros y el reconocedor compara embeddings para devolver las coincidencias, todo en el navegador.
- Organización automática de archivos fotográficos por persona: agrupar imágenes por identidad detectada sin subir contenido a un servidor, lo que reduce riesgos de privacidad.
- Aplicaciones de escritorio o web con requisitos de privacidad estrictos: al ejecutarse en cliente, las fotos nunca salen del dispositivo, lo que encaja en contextos con normativa de protección de datos exigente.
- Prototipado rápido de sistemas de control de acceso o verificación presencial: el pipeline permite validar la viabilidad de detección y reconocimiento antes de invertir en infraestructura de servidor.
- Filtrado previo en herramientas de edición fotográfica: detectar y contar rostros para aplicar recortes, etiquetado o censura automática.
- Demostraciones educativas de visión por computador: el par de modelos ONNX sirve para ilustrar un pipeline de detección más reconocimiento con pesos ligeros y ejecución en el navegador.
- Aplicaciones de kiosco o instalaciones sin conectividad: al no requerir backend, el modelo puede operar en entornos con red limitada siempre que los pesos se sirvan localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de modelos ONNX fp16 de tamaño reducido (repositorio de 0,1 GB), la huella de memoria es moderada, pero no se especifican cifras.
- GPU recomendadas: no disponible. El diseño apunta a ejecución en navegador, por lo que el hardware objetivo es el del cliente (CPU con WebAssembly o GPU integrada/discreta con WebGPU).
- Compatibilidad con GPU de consumo: previsiblemente sí en equipos con WebGPU, aunque no se documenta una lista concreta de modelos soportados.
- Opciones de despliegue: ONNX Runtime Web (WebAssembly o WebGPU) es el entorno previsto; también podría ejecutarse con ONNX Runtime nativo en servidor, aunque no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| Find me: face models (este repo) | Detección + reconocimiento | ResNet-34 / IR-50 | other (MIT y Apache-2.0 en componentes) | ONNX fp16 | no aplica |
| yakhyo/retinaface-pytorch | Detección | ResNet-34 | MIT | PyTorch | no aplica |
| InsightFace (paquete) | Detección + reconocimiento | Varios (RetinaFace, ArcFace, etc.) | MIT en gran parte | ONNX, PyTorch | no aplica |
| Tencent TFace | Reconocimiento | IR-50 | Apache-2.0 | PyTorch | no aplica |

La comparación se limita a los proyectos de origen y a alternativas ampliamente conocidas, ya que la información disponible no incluye métricas de precisión ni comparaciones cuantitativas. No se dispone de datos de rendimiento para establecer una comparativa numérica fiable.

## Limitaciones y advertencias

- La licencia del repositorio se declara como "other", lo que obliga a revisar los ficheros LICENSE-retinaface.txt y LICENSE-tface.txt antes de cualquier uso comercial.
- Los componentes tienen licencias distintas (MIT y Apache-2.0); la combinación y redistribución deben respetar ambas.
- No se documentan sesgos demográficos del detector ni del reconocedor; los sistemas de reconocimiento facial presentan habitualmente disparidades de precisión entre grupos, pero no hay datos específicos en la información disponible.
- Riesgo de falsos positivos y falsos negativos en la identificación, especialmente con rostros parcialmente ocluidos, ángulos extremos o baja resolución.
- El reconocimiento facial biométrico está sujeto a regulación estricta en muchas jurisdicciones (por ejemplo, RGPD en la Unión Europea); su uso requiere base legal y evaluación de impacto.
- No se especifican limitaciones de idioma ni de contexto porque el modelo no procesa texto.
- No hay información sobre el proceso de conversión a fp16 ni sobre posibles pérdidas de precisión derivadas del mismo.
- El repositorio no registra descargas ni validación por parte de la comunidad, por lo que su fiabilidad en producción no está contrastada.
- No se documenta el mantenimiento, la fecha de los pesos originales ni posibles actualizaciones futuras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hubber3001/find-me-face-models
- Proyecto de origen del detector: https://github.com/yakhyo/retinaface-pytorch
- Tencent TFace: no disponible (no se proporciona URL en la información)
- Paper de RetinaFace: no disponible en la información proporcionada
- Aplicación "Find me": no disponible (no se proporciona URL en la información)
