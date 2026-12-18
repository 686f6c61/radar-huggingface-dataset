# Glebglb/productcut-rmbg14-onnx

## Resumen

`Glebglb/productcut-rmbg14-onnx` es un repositorio de conversión a ONNX del modelo de segmentación de primer plano `briaai/RMBG-1.4` de BRIA AI, publicado por el usuario Glebglb en el contexto del proyecto universitario ProductCut. Su propósito es facilitar la eliminación de fondos de imágenes en CPU mediante ONNX Runtime, evitando la dependencia de PyTorch y reduciendo el peso del despliegue.

El repositorio incluye dos variantes: un export FP32 con entrada fija de 1×3×1024×1024 y un modelo cuantizado estáticamente a INT8 (QDQ, pesos por canal) calibrado con 50 imágenes de DUTS-TE. Está pensado para tareas de recorte de producto y generación de fichas de producto, no para segmentación genérica.

Su relevancia radica en que ofrece una alternativa ligera y ejecutable en CPU para un modelo de segmentación de fondo de alta calidad, con una aceleración medida de 3,1× en INT8 frente a FP32 y una pérdida de calidad reducida (IoU de 0,963 respecto al FP32). No obstante, hereda la licencia no comercial del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: briaai/RMBG-1.4; red de segmentación de imagen) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada fija 1×3×1024×1024) |
| Tipos de cuantizacion | FP32 y INT8 estático (QDQ, pesos por canal) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | bria-rmbg-1.4 (uso no comercial; requiere acuerdo con BRIA AI para uso comercial) |
| Formato de pesos | ONNX (opset 17) |
| Tamano del repo | 0,2 GB |
| Entrada | Imagen RGB redimensionada a 1024×1024 (bilineal), normalizada `x / 255 - 0,5`, formato NCHW float32 |
| Salida | Máscara 1×1×1024×1024 en rango [0, 1] |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna ni sobre el entrenamiento del modelo original `briaai/RMBG-1.4` en la información proporcionada. El repositorio es un export a ONNX del modelo base, no un modelo entrenado desde cero.

La conversión a ONNX se realizó con opset 17 y entrada fija de 1×3×1024×1024, con una única salida correspondiente a la máscara principal tras la función sigmoide. La variante INT8 emplea cuantización estática con esquema QDQ y pesos por canal, calibrada sobre 50 imágenes del conjunto DUTS-TE. No se mencionan técnicas de destilación, poda ni reentrenamiento.

## Capacidades

- Segmentación de primer plano y eliminación de fondo en imágenes RGB.
- Generación de máscaras de segmentación binaria/continua en rango [0, 1] a resolución 1024×1024.
- Inferencia en CPU mediante ONNX Runtime, sin requisito de GPU.
- Ejecución en dos precisiones: FP32 (máxima fidelidad) e INT8 (mayor velocidad, pérdida mínima de calidad).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.
- No incluye modo de razonamiento ni capacidades de audio o vídeo.

## Casos de uso

- Recorte de producto para fichas de e-commerce: el modelo genera una máscara de primer plano que permite sustituir el fondo de fotografías de producto por fondo blanco o transparente, ejecutándose en CPU en servidores sin GPU.
- Generación automática de tarjetas de producto: integrado en un pipeline de procesamiento por lotes que recibe imágenes de catálogo, aplica la máscara y compone la ficha final; la variante INT8 reduce el coste de cómputo en entornos de CPU.
- Procesamiento en el borde o en dispositivos sin GPU: al ser ONNX, puede desplegarse con ONNX Runtime en portátiles (medido en Apple M1) o servidores modestos, con latencias de 378 ms en INT8.
- Preprocesado para modelos de visión posteriores: la máscara permite aislar el objeto antes de pasarlo a un clasificador o modelo de descripción, reduciendo el ruido de fondo.
- Herramientas de edición de imagen en aplicaciones de escritorio: el export FP32 sirve cuando se prioriza la calidad de la máscara y la latencia no es crítica.
- Investigación académica en segmentación: el repositorio documenta el proceso de export y cuantización, útil como referencia para reproducir conversiones ONNX de modelos de segmentación.

## Benchmarks y rendimiento

| Metrica | FP32 | INT8 |
|---|---|---|
| Latencia en Apple M1 (ONNX Runtime 1.32, CPU) | 1174 ms | 378 ms |
| Aceleración respecto a FP32 | 1× | 3,1× |
| IoU de la máscara INT8 frente a FP32 | — | 0,963 |

No se han publicado resultados de benchmarks estándar (por ejemplo, en DUTS-TE o en conjuntos de segmentación de primer plano) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está orientado a ejecución en CPU con ONNX Runtime.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU y, potencialmente, en GPU mediante los proveedores de ejecución de ONNX Runtime, aunque no hay datos de rendimiento en GPU.
- Cabe en consumer GPU: sí, previsiblemente, dado el tamaño del repositorio (0,2 GB) y la entrada fija de 1024×1024, aunque no se aportan mediciones.
- Opciones de despliegue: ONNX Runtime (CPU verificado en Apple M1 con la versión 1.32); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 1174 ms en FP32 y 378 ms en INT8 sobre Apple M1 en CPU; no hay datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Glebglb/productcut-rmbg14-onnx | ONNX (FP32/INT8) de RMBG-1.4 | 1024×1024 fija | bria-rmbg-1.4 (no comercial) | Hugging Face |
| briaai/RMBG-1.4 | Modelo original (PyTorch) | No disponible | bria-rmbg-1.4 (no comercial) | Hugging Face |
| Otros modelos de eliminación de fondo (p. ej. U2-Net, IS-Net) | Segmentación de primer plano | Variable | Variable (algunos permisivos) | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: el uso comercial requiere un acuerdo con BRIA AI; el repositorio es un trabajo derivado para educación e investigación.
- Entrada fija de 1024×1024: no admite resoluciones arbitrarias sin redimensionar, lo que puede afectar a la calidad en imágenes muy grandes o con relaciones de aspecto extremas.
- La cuantización INT8 introduce una pérdida de calidad medible (IoU 0,963 frente a FP32), aceptable para muchos casos pero no para aplicaciones que exijan máscaras de máxima precisión.
- Calibración con solo 50 imágenes de DUTS-TE: el rendimiento de la variante INT8 puede degradarse en dominios alejados de ese conjunto.
- Riesgo de alucinación o errores de segmentación en objetos con bordes difusos, fondos complejos o transparencias, aunque no se documentan casos concretos.
- No se especifican sesgos conocidos ni limitaciones idiomáticas (el modelo no procesa texto).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del export.
- No se documenta el proceso de export en detalle dentro de la model card; las instrucciones completas remiten a `docs/benchmark.md` del repositorio ProductCut, no incluido en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Glebglb/productcut-rmbg14-onnx
- Modelo base: https://huggingface.co/briaai/RMBG-1.4
- Licencia BRIA RMBG-1.4: https://bria.ai/bria-huggingface-model-license-agreement/
