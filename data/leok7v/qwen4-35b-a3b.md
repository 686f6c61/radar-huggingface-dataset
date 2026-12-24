# leok7v/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba Cloud), aquí redistribuido por el usuario leok7v como un único fichero GGUF empaquetado con extensión propia `.ggxf`. El modelo combina un tronco híbrido de 40 bloques con un brazo de visión (image-text-to-text) y una tabla de n-gramas de 160 millones de filas, lo que lo sitúa como una propuesta multimodal orientada a inferencia en dispositivo.

La relevancia de este repositorio no está en el modelo en sí (sigue siendo el mismo Qwen4-35B-A3B de Alibaba, sin conversiones), sino en el formato de empaquetado: el autor fusiona en un solo fichero la red cuantizada, la tabla de n-gramas, la cabeza borrador DFlash para decodificación especulativa y el codificador de visión, con alineación de 16 KB pensada para Apple Silicon. Esto facilita despliegues reproducibles en macOS e iOS a través de su aplicación ChatOKF, escrita en Swift sobre Metal.

Con 35.000 millones de parámetros totales y 3.000 millones activos por token, una ventana de contexto entrenada de 1.048.576 tokens y licencia Apache 2.0, el modelo es relevante para desarrolladores que necesitan capacidades multimodales de contexto largo sin depender de infraestructura en la nube. Esta ficha documenta el re-host porque condiciona el formato de pesos, las cifras de rendimiento y las opciones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (`general.architecture = qwen4exp`): 40 bloques, oculto 2048, grupos de 3 bloques Gated DeltaNet + 1 bloque de atención dispersa; residual de 4 streams (hyper-connections de rango 256) |
| Parametros totales | 35B (35.000 millones, denominación del modelo) |
| Parametros activos | 3B (3.000 millones, denominación del modelo); 8 de 256 expertos por token más 1 experto compartido |
| Longitud de contexto | 1.048.576 tokens (entrenada); la atención dispersa lee los 512 mejores bloques de 4 claves a partir de la posición 2051 |
| Tipos de cuantizacion | UD-Q4_K_M: 591 tensores F32, 462 Q8_0, 134 BF16, 66 Q5_K, 48 Q4_K, 16 IQ4_XS, 8 Q6_K, 1 F16, 1 IQ4_NL (tabla de n-gramas). Variante adicional Q8_0 |
| Idiomas soportados | Inglés (`en`) únicamente según la metadata de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como `.ggxf` (GGUF + tensores extra `dflash.*` y `clip.*`, alineación `general.alignment = 16384`); incompatibilidad con llama.cpp en este formato |
| Vocabulario | 248.320 tokens |
| Tamano de fichero | 36,51 GB (UD-Q4_K_M) / 61,32 GB (Q8_0) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un MoE con tronco híbrido que alterna bloques de Gated DeltaNet (atención lineal recurrente) y bloques de atención dispersa: 10 grupos compuestos por 3 bloques Gated DeltaNet y 1 bloque de atención. Cada bloque enruta el token a 8 de 256 expertos, más un experto compartido, sobre un estado residual de 4 streams mediante hyper-connections de rango 256. A partir de la posición 2051, un indexador selecciona los 512 mejores bloques de 4 claves, reduciendo el coste cuadrático en secuencias muy largas. El bloque 40 actúa como capa MTP (multi-token prediction) integrada, y la cabeza de borrador DFlash añadida en el fichero soporta decodificación especulativa.

En la capa 1 el modelo suma filas de una tabla de n-gramas de 160 millones de filas, particionada en 16 cabezas de unos 10 millones de filas cada una y alimentada por hash de los últimos tokens. La cuantización UD-Q4_K_M y Q8_0 proviene de Unsloth y se ha portado byte a byte sin conversión. No hay en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Sí contiene un codificador de visión de 334 tensores en BF16 (prefijo `clip.*`) y la cabeza DFlash de 81 tensores en Q8_0, valores de muestreo heredados de upstream (temperature 1.0, top_p 0.95, top_k 20).

## Capacidades

- Generación de texto en inglés y razonamiento de contexto largo (hasta 1.048.576 tokens entrenados).
- Procesamiento de imagen-texto (`image-text-to-text`) gracias al codificador de visión BF16 incluido.
- Mezcla de expertos con 256 expertos y 8 activos por token, más expertos compartidos.
- Predictivo multi-token (capa MTP) y decodificación especulativa con cabeza DFlash para reducir latencia en decodificación.
- Atención dispersa indexada a partir de 2051 tokens para mantener viabilidad computacional en secuencias muy largas.
- Uso de tabla de n-gramas para refuerzo de predicción de tokens; estructuralmente funciona como memoria estadística externa.
- Ejecución en dispositivo (tags `on-device`, `quantized`, `gguf`, `mixture-of-experts`).
- Capacidad de salida en formato de chat (pipeline chat), aunque no consta explícitamente tool calling ni function calling en la model card.

## Casos de uso

- Atención al cliente y chat multi-turno: la ventana de 1.048.576 tokens permite arrastrar historiales extensos e información de soporte sin truncar, y el formato chat de la model card cubre el diálogo por turnos.
- Razonamiento sobre documentos largos en un único fichero: al empaquetar red, tabla de n-gramas y visión en un solo `.ggxf` se simplifica la carga en entornos controlados (por ejemplo, auditoría interna o procesos reproducibles con hash verificable).
- Aplicaciones móviles con inferencia local: el repack está orientado a Metal/Apple Silicon (alineación de 16 KB), por lo que encaja en apps macOS/iOS como ChatOKF que no quieren depender de red ni de APIs externas.
- Descripción y clasificación de imágenes: el codificador de visión BF16 permite etiquetar o resumir imágenes en pipelines de archivado, control de calidad o accesibilidad sin salir del dispositivo.
- Decodificación especulativa en producción embebida: la cabeza DFlash Q8_0 incluida en el fichero permite acelerar la generación con predicción multi-token en entornos donde llama.cpp no está disponible (por ejemplo, bindings propios como ChatOKF).
- Experimentación con MoE cuantizado (Q4_K_M vs Q8_0): el repositorio publica ambos ficheros con hashes, lo que permite comparar calidad y velocidad antes de fijar una cuantización en un producto.
- Investigación reproducible: los 1327 tensores se verificaron byte a byte contra los repositorios upstream y los hashes SHA-256 se publican por fuente, útil para trabajos que requieran trazabilidad de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí incluye una medición de rendimiento de inferencia en un MacBook Pro M5 Max de 48 GB (una ejecución por punto):

| Profundidad (tokens) | Prompt Q8_0 (tok/s) | Prompt UD-Q4_K_M (tok/s) | Decode Q8_0 (tok/s) | Decode UD-Q4_K_M (tok/s) |
|---|---:|---:|---:|---:|
| 512 | 1728 | 2069 | 83,6 | 86,8 |
| 4096 | 2633 | 2905 | 11,1 | 76,2 |

La caída de decodificación de Q8_0 a 4096 tokens (11,1 frente a 76,2 tok/s de UD-Q4_K_M) se atribuye a que la red sola ocupa 38 GB y la GPU no puede retener todo sin paginar.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero UD-Q4_K_M ocupa 36,51 GB y el Q8_0 61,32 GB. En un Mac de 48 GB, Q8_0 apenas deja margen; UD-Q4_K_M es la opción viable en esa configuración.
- GPU recomendadas: el repositorio se orienta explícitamente a Apple silicon (página de 16 KB, Metal). No se documentan estimaciones para A100, H100 ni RTX.
- ¿Cabe en una GPU de consumo? No hay datos; por tamaño (36,5 GB en Q4_K_M), requeriría tarjetas con al menos ~40 GB de VRAM o paginación por capas.
- Opciones de despliegue:
  - ChatOKF (app en Swift sobre Metal, macOS/iOS), única ruta documentada para el formato `.ggxf`.
  - llama.cpp no carga `.ggxf` por los tensores extra (`dflash.*`, `clip.*`); el autor remite a los ficheros originales de Unsloth para ese runtime.
  - vLLM, TGI y Ollama no se mencionan en la información disponible para este repack.
- Latencia y throughput: los únicos datos disponibles son los de la tabla de benchmarks (83,6-86,8 tok/s de decodificación a 512 tokens y 11,1-76,2 a 4096 en M5 Max de 48 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (re-host `leok7v`) | 35B total / 3B activos | 1.048.576 | Apache 2.0 | `.ggxf` único (Q4_K_M / Q8_0) | Incluye tabla n-gramas, MTP DFlash y visión; no carga en llama.cpp |
| `Qwen/Qwen4-35B-A3B` (upstream) | 35B total / 3B activos | 1.048.576 | Apache 2.0 | Safetensors | Fuente autorizada; documentación completa y evaluaciones |
| `unsloth/Qwen4-35B-A3B-GGUF` | 35B total / 3B activos | 1.048.576 | Apache 2.0 | GGUF multi-fichero (UD-Q4_K_M, Q8_0) | Compatible con llama.cpp; la cuantización de este repack procede de aquí |

No se proporcionan datos de benchmarks para comparar rendimiento con otros modelos de tamaño o tarea similar; esa parte de la comparativa queda como no disponible.

## Limitaciones y advertencias

- Idioma: la model card solo declara inglés (`en`); no se garantiza calidad fuera de ese idioma, incluido español.
- Formato propietario: el fichero `.ggxf` no es compatible con llama.cpp (los tensores de la cabeza DFlash y del codificador de visión harían fallar la carga). Para llama.cpp hay que usar los ficheros originales de Unsloth.
- Autoridad de la fuente: el repositorio es un re-host no oficial de una cuantización ajena; se remite de forma explícita a `Qwen/Qwen4-35B-A3B` y `unsloth/Qwen4-35B-A3B-GGUF` para la model card completa y las evaluaciones.
- El fichero Q8_0 es experimental; el propio autor advierte de que la degradación en decodificación a partir de pocos miles de tokens lo hace lento en Mac de 48 GB, y no ha medido si la calidad mejora respecto a UD-Q4_K_M.
- No hay datos de evaluación publicados en esta información, por lo que no es posible estimar riesgo de alucinación ni sesgos conocidos.
- Sin detalles de entrenamiento (tokens, composición de datos, alineación con RLHF/DPO), lo que dificulta auditar el modelo para producción.
- Aunque la licencia es Apache 2.0, la disponibilidad de la fuente autorizada y las condiciones de uso dependen de Qwen y Unsloth como fuentes originales.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, con última actualización el 2026-12-20; sin evidencia de uso en producción.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/leok7v/Qwen4-35B-A3B
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Aplicación ChatOKF (repositorio en GitHub): https://github.com/leok7v/ChatOKF
