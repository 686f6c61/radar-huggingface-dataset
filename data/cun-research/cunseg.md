# cun-research/CunSeg

## Resumen

CunSeg es un segmentador de palabras para vietnamita desarrollado por Cun Research, distribuido como artefacto de ONNX Runtime y pensado para inferencia en CPU, sin conexion y en entornos de borde. Resuelve la tokenizacion a nivel de palabra (no de subpalabra) del vietnamita, un paso previo necesario para la mayoria de pipelines de PLN en este idioma, donde las palabras compuestas se escriben separadas por espacios y deben agruparse antes de aplicar modelos posteriores.

Tecnicamente combina dos motores: un motor nativo basado en reglas (`cun-seg.bin`, 0.17 MB) compatible con RDRsegmenter y un conjunto de perfiles neuronales ONNX (balanced INT8, lite INT8, nano INT8 y max FP32) que van de 0.68 MB a 7.98 MB. La arquitectura neuronal es ligera: embeddings de silaba, CNN multi-kernel sobre caracteres y un TCN dilatado con etiquetado B/I, destilada del RDRsegmenter de licencia Apache-2.0.

Su relevancia actual esta en el despliegue: frente a VnCoreNLP o RDRsegmenter, que requieren Java y modelos de mayor tamano, CunSeg cabe en menos de 1 MB en su perfil nano y se ejecuta en CPU sin dependencias pesadas, manteniendo un Word F1 de 0.9673 en UD Vietnamese-VTB y 0.9027 en UD Vietnamese-TueCL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings de silaba + CNN multi-kernel sobre caracteres + TCN dilatado (etiquetado B/I); motor nativo basado en reglas RDR-compatible |
| Parametros totales | No disponible (no se declara el conteo de parametros; el repo ocupa 0.0 GB y los artefactos pesan entre 0.17 MB y 7.98 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (perfiles balanced, lite y nano) y FP32 (perfil max) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | ONNX (`cun-seg.onnx`, `cun-seg-max.onnx`, `cun-seg-lite.onnx`, `cun-seg-nano.onnx`) y binario nativo (`cun-seg.bin`) |

## Arquitectura y entrenamiento

CunSeg es un modelo de etiquetado de tokens (token-classification) con esquema B/I para delimitar fronteras de palabra en vietnamita. La rama neuronal combina representaciones de silaba con una CNN multi-kernel sobre caracteres y un TCN dilatado que captura dependencias de mayor alcance dentro de la frase. El modelo se destila del RDRsegmenter (Apache-2.0, Nguyen et al., LREC 2018), de modo que su comportamiento aproxima el del profesor con una huella mucho menor.

Junto a la rama neuronal se distribuye un motor nativo (`cun-seg.bin`) que implementa reglas compatibles con RDRsegmenter y es, por construccion, identico al profesor en los corpus medidos. El wrapper de Python usa este motor nativo por defecto si el fichero esta presente. Los vocabularios son especificos por perfil (`vocab.json` para balanced y max, `vocab-lite.json` para lite, `vocab-nano.json` para nano); mezclarlos corrompe en silencio los identificadores fuera de vocabulario. No se documenta el volumen de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Segmentacion de palabras en vietnamita con etiquetado B/I sobre texto en bruto.
- Inferencia en CPU, sin conexion y en dispositivos de borde, con artefactos de entre 0.17 MB y 7.98 MB.
- Compatibilidad con VnCoreNLP y RDRsegmenter en el modo nativo, con paridad exacta respecto al profesor en los corpus medidos.
- Cuatro perfiles neuronales con distintos compromisos de tamano y precision (balanced INT8 por defecto, lite, nano y max FP32).
- Verificacion de integridad mediante `SHA256SUMS` y `manifest.json`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es exclusivamente un segmentador.

## Casos de uso

- Preprocesado de pipelines de PLN en vietnamita: antes de aplicar un modelo de clasificacion, NER o traduccion, CunSeg agrupa las silabas en palabras y evita que los modelos posteriores trabajen con unidades incorrectas.
- Tokenizacion compatible con VnCoreNLP en produccion: el modo nativo reproduce las reglas de RDRsegmenter, por lo que los identificadores de token coinciden exactamente con los de un pipeline VnCoreNLP existente sin reentrenar nada.
- Procesamiento en el borde y en movil: el perfil nano (0.68 MB, INT8) o el motor nativo (0.17 MB) permiten segmentar texto en dispositivos con pocos recursos y sin acceso a red.
- Indexacion y busqueda de texto vietnamita: segmentar antes de construir un indice invertido mejora la precision de las consultas sobre terminos compuestos.
- Analisis de opiniones y redes sociales: el modelo procesa texto informal con un Word F1 de 0.9027 en UD Vietnamese-TueCL, adecuado para normalizar comentarios antes de extraer entidades o temas.
- Servicios offline en kioscos o entornos aislados: al no depender de Java ni de descargas en tiempo de ejecucion, CunSeg se integra en aplicaciones de escritorio o contenedores minimos.
- Evaluacion y anotacion linguistica: util para generar segmentaciones preliminares en corpus vietnamitas antes de la revision humana, con la salvedad de que el modo neuronal no es identico al profesor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (Word F1, no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| UD Vietnamese-VTB (test) | Word F1 | 0.9673 |
| UD Vietnamese-TueCL (test) | Word F1 | 0.9027 |
| UDD-1 gold (92 frases) | Word F1 | 0.8239 |
| UDD-1 silver (test) | Reference agreement | 0.9689 |

Comparativa publicada en la model card (mismo texto de entrada, datos publicos):

| Sistema | VTB Gold | TueCL Gold | UDD gold92 | UDD silver* |
|---|---:|---:|---:|---:|
| CunSeg nativo (identico al profesor) | 0.9822 | 0.9042 | 0.8571 | 0.9722 |
| PyVi | 0.9743 | 0.9174 | 0.8074 | 0.9563 |
| CunSeg lite FP32 | 0.9684 | 0.9019 | 0.8273 | 0.9675 |
| CunSeg max FP32 | 0.9678 | 0.9035 | 0.8242 | 0.9691 |
| CunSeg lite INT8 | 0.9676 | 0.9024 | 0.8236 | 0.9677 |
| CunSeg balanced INT8 (por defecto) | 0.9673 | 0.9027 | 0.8239 | 0.9689 |
| CunSeg nano INT8 | 0.9638 | 0.8997 | 0.8215 | 0.9664 |
| Max-match por diccionario | 0.9611 | 0.9119 | 0.8099 | 0.9440 |
| Underthesea | 0.9570 | 0.8994 | 0.7647 | 1.0000 |
| Stanza (tokenize) | 0.9361 | 0.8673 | 0.7500 | 0.7935 |
| Espacio en blanco | 0.7525 | 0.6967 | 0.5874 | 0.5572 |

*Las etiquetas silver de UDD se generaron con el pipeline de Underthesea; su 1.0 mide acuerdo con la referencia, no precision.

Rendimiento por perfil declarado en la model card (F1 en silver-test y en Hard-12-lower):

| Fichero | Perfil | Tamano (MB) | Silver-test F1 | Hard-12-lower F1 |
|---|---|---:|---:|---:|
| `cun-seg.onnx` | balanced INT8 (por defecto) | 2.09 | 0.9992 | 0.9985 |
| `cun-seg-max.onnx` | max FP32 | 7.98 | no disponible | no disponible |
| `cun-seg-lite.onnx` | lite INT8 | 1.16 | 0.9991 | 0.9979 |
| `cun-seg-nano.onnx` | nano INT8 | 0.68 | 0.9981 | 0.996 |
| `cun-seg.bin` | nativo (reglas RDR) | 0.17 | identico al profesor en los corpus medidos | no disponible |

## Requisitos de hardware

- VRAM estimada: no aplica en la practica; el modelo esta disenado para inferencia en CPU y los pesos ocupan entre 0.17 MB y 7.98 MB.
- GPU recomendadas: no se especifican; al ser un artefacto de ONNX Runtime puede ejecutarse con el proveedor de ejecucion de CPU o, si se configura, con proveedores de GPU compatibles con ONNX Runtime.
- GPU de consumo: cabe sin dificultad en cualquier GPU de consumo, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (libreria declarada en la model card) y el wrapper de Python `cunseg` instalado desde el repositorio de GitHub; no es compatible con Transformers AutoModel.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CunSeg | Segmentador neuronal ONNX + motor de reglas | 0.17 MB a 7.98 MB | Vietnamita | Apache-2.0 | Hugging Face + GitHub |
| RDRsegmenter / VnCoreNLP | Segmentador basado en reglas (Java) | No disponible | Vietnamita | Apache-2.0 | Repositorio Java |
| PyVi | Segmentador para vietnamita | No disponible | Vietnamita | No disponible | Paquete Python |
| Underthesea | Toolkit de PLN vietnamita con segmentacion | No disponible | Vietnamita | No disponible | Paquete Python |
| Stanza (tokenize) | Tokenizador neuronal multilingue | No disponible | Multilingue | No disponible | Paquete Python |

En los datos publicados por el autor, CunSeg en modo nativo obtiene el mejor resultado en VTB Gold (0.9822) y en UDD gold92 (0.8571); PyVi supera ligeramente a CunSeg en TueCL Gold (0.9174 frente a 0.9042). El perfil balanced INT8 por defecto queda muy cerca del modo nativo en todas las metricas y pesa 2.09 MB.

## Limitaciones y advertencias

- El modo neuronal no es identico bit a bit al profesor; para compatibilidad exacta de identificadores de token con VnCoreNLP o RDRsegmenter debe usarse el modo nativo.
- Los errores residuales se concentran en silabas fuera de vocabulario y nombres propios.
- Los vocabularios son especificos por perfil: mezclar `vocab.json`, `vocab-lite.json` y `vocab-nano.json` corrompe en silencio los identificadores fuera de vocabulario.
- Solo soporta vietnamita; no hay capacidades multilingues.
- No es compatible con Transformers AutoModel; requiere ONNX Runtime y el wrapper `cunseg` o una integracion propia.
- Los resultados de benchmark declarados en el `model-index` no estan verificados por un tercero.
- La metrica de UDD silver (0.9689) mide acuerdo con la referencia de Underthesea, no precision real.
- Licencia Apache-2.0 para codigo y pesos, con el profesor RDRsegmenter tambien bajo Apache-2.0; conviene revisar `LICENSE` y `MODEL_LICENSE.md` antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cun-research/CunSeg
- Repositorio en GitHub: https://github.com/cun-research/CunSeg
- Dataset UDD-1: https://huggingface.co/datasets/undertheseanlp/UDD-1
- Paper de RDRsegmenter (Nguyen et al., LREC 2018): https://aclanthology.org/L18-1408/
