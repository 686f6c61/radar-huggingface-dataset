# jenila-ai/skey-onnx

## Resumen

S-KEY (ONNX) es un detector automático de tonalidad musical (musical key detection) exportado a formato ONNX. El modelo original, S-KEY, es un desarrollo de Deezer basado en aprendizaje autosupervisado, y esta versión concreta es una copia del export ONNX publicado por `musetric/skey-onnx`, replicada por el autor `jenila-ai` para que sus descargas no dependan de otra cuenta de Hugging Face. El archivo es idéntico byte a byte al del commit `9d90d2a9` del repositorio original.

El modelo resuelve una tarea clásica de recuperación de información musical (MIR): dada una señal de audio monofónica, determinar en qué tonalidad (de las 24 posibles, 12 mayores y 12 menores) está compuesta la pieza. El grafo ONNX es autocontenido: recibe audio a 22.050 Hz normalizado por pico con forma `[1, N]`, calcula internamente su transformada VQT armónica y devuelve 24 probabilidades de tonalidad.

Se trata de un modelo muy ligero (338.482 bytes, aproximadamente 0,34 MB) orientado a despliegue en producción y en entornos con recursos limitados, no a generación de texto. Su relevancia radica en la combinación de una tarea MIR especializada con un empaquetado ONNX listo para `onnxruntime`, lo que facilita su integración en pipelines de análisis musical sin dependencias pesadas de frameworks de deep learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal autocontenida con extracción interna de VQT armónica (detalles de capas no disponibles) |
| Parametros totales | no disponible (pesos en 338.482 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio `[1, N]` a 22.050 Hz (longitud variable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de audio, no lingüístico) |
| Licencia | MIT (Deezer SA) |
| Formato de pesos | ONNX (`skey.onnx`) |

## Arquitectura y entrenamiento

La model card indica que S-KEY es un detector de tonalidad musical entrenado con aprendizaje autosupervisado (self-supervised) por Deezer. El grafo ONNX exportado es autocontenido: integra el cálculo de la transformada VQT (Variable-Q Transform) armónica como parte del propio grafo, de modo que el consumidor solo debe proporcionar audio mono a 22.050 Hz normalizado por pico. La salida son 24 probabilidades, una por cada tonalidad mayor y menor.

No se dispone en la información proporcionada de detalles sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron etapas de ajuste fino supervisado. Tampoco se detallan innovaciones técnicas más allá del uso de aprendizaje autosupervisado y de la incorporación de la VQT dentro del grafo para simplificar el despliegue.

## Capacidades

- Detección de tonalidad musical: clasifica una pieza de audio en una de las 24 tonalidades (12 mayores + 12 menores) y devuelve probabilidades por clase.
- Extracción interna de características: calcula la VQT armónica dentro del grafo, sin necesidad de preprocesado externo más allá de la normalización por pico.
- Entrada de audio mono a 22.050 Hz con longitud variable (`[1, N]`).
- Ejecución en `onnxruntime`, lo que permite inferencia en CPU y en múltiples plataformas.
- No soporta tool calling, agentes, generación de texto, visión ni capacidades multilingües; es un modelo especializado de MIR.

## Casos de uso

- Catalogación musical automática: etiquetar grandes bibliotecas de audio con su tonalidad para facilitar búsquedas y filtrados por clave, aprovechando el reducido tamaño del modelo para procesar lotes en CPU.
- Recomendación armónica y mezcla DJ: determinar la tonalidad de cada pista para sugerir transiciones armónicamente compatibles (por ejemplo, mediante la rueda de Camelot) en herramientas de DJ.
- Análisis musicológico y educativos: extraer la tonalidad de grabaciones para estudios de corpus, análisis de repertorio o herramientas de aprendizaje musical.
- Sincronización y generación musical asistida: usar la tonalidad detectada como metadato para alinear samples, loops o acompañamientos en herramientas de producción.
- Preprocesado en pipelines de MIR: servir como etapa de features para tareas posteriores (detección de acordes, análisis estructural) dentro de un pipeline ONNX unificado.
- Despliegue en dispositivos con recursos limitados: al ocupar menos de 0,4 MB, puede integrarse en aplicaciones de escritorio, móviles o embebidos que usen `onnxruntime` para análisis de audio local sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del modelo (0,34 MB) es despreciable y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeño para ejecutarse en CPU sin GPU.
- Cabe en cualquier GPU de consumo (y en CPU); no requiere aceleración dedicada.
- Opciones de despliegue: `onnxruntime` (librería indicada en la model card); compatible con entornos Python, C++, móvil y web a través de los runtimes de ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Tamaño | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S-KEY (ONNX, este repo) | Detección de tonalidad | 338.482 bytes | ONNX | MIT | Hugging Face (`jenila-ai/skey-onnx`) |
| S-KEY (original, Deezer) | Detección de tonalidad | no disponible | no disponible (repo GitHub) | MIT | GitHub (`deezer/skey`) |
| musetric/skey-onnx | Detección de tonalidad | 338.482 bytes (idéntico) | ONNX | MIT | Hugging Face (`musetric/skey-onnx`) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; las tres referencias apuntan al mismo modelo base de Deezer.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en detección de tonalidad; no sirve para otras tareas de audio o texto.
- Requiere audio mono a 22.050 Hz normalizado por pico; un preprocesado incorrecto (estéreo, otra frecuencia de muestreo o sin normalizar) puede degradar los resultados.
- No se documentan en la información disponible los sesgos del modelo respecto a géneros musicales, culturas o tipos de grabación.
- Riesgo de errores en piezas con modulaciones, tonalidades ambiguas, música atonal o grabaciones de baja calidad; no se aportan métricas de precisión.
- Licencia MIT, que permite uso comercial, pero se recomienda conservar el aviso de copyright de Deezer SA incluido en el archivo LICENSE.
- Esta copia es un espejo de un export de terceros; conviene verificar la integridad mediante el SHA-256 indicado (`5113c1378c1007c8559fcb767593366ba9794397b060535eb80a113db50530fc`).

## Enlaces

- Hugging Face (este repo): https://huggingface.co/jenila-ai/skey-onnx
- Export ONNX original: https://huggingface.co/musetric/skey-onnx
- Repositorio de Deezer: https://github.com/deezer/skey
- Licencia: https://huggingface.co/jenila-ai/skey-onnx/blob/main/LICENSE
- Sitio del autor: https://www.jenila.com
