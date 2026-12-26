# mikegao/magic-keys-mrt3-mlx

## Resumen

Magic Keys MRT3 MLX es una conversión a 4 bits del modelo de generación musical en streaming Magenta RealTime 3 (`mrt3_base`) de Google DeepMind, realizada por el usuario mikegao para que la aplicación MIGAMO Magic Keys FX pueda tocar en directo sobre ordenadores con Apple Silicon de gama más modesta. No es una versión oficial de Google: se trata de un derivado cuantizado del checkpoint original publicado en Hugging Face, sin reentrenamiento ni ajuste fino posterior.

El problema que resuelve es de despliegue: el checkpoint original en precisión completa ocupa varios gigabytes y resulta pesado para inferencia local en chasis con memoria unificada limitada, mientras que esta versión reduce los pesos a 4 bits con grupo de cuantización de 64 mediante el exportador MLX que Google mantiene en el repositorio `magenta/magenta-realtime`. El repositorio pesa aproximadamente 1,6 GB en total y se distribuye en dos ficheros, uno de pesos y otro de estado.

Es relevante ahora porque demuestra el flujo de trabajo típico de cuantización y exportación a MLX sobre un modelo generativo de audio en tiempo real, y permite ejecutar generación musical condicionada por texto y por audio en Macs con chip Apple, además de servir de referencia para quien quiera reproducir la cuantización con otros tamaños de grupo o precisión. La información disponible no detalla arquitectura, longitud de contexto ni número de parámetros del modelo base, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/magenta-realtime-3, modelo de música en streaming) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits con group size 64 |
| Idiomas soportados | no disponible (condicionamiento por texto y audio; idiomas no especificados) |
| Licencia | CC-BY 4.0 (heredada del modelo base) |
| Formato de pesos | MLX (`mrt3_light.mlxfn` + `mrt3_light_state.safetensors`) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo base Magenta RealTime 3: la model card de este derivado no indica si se trata de un transformer, de un modelo híbrido o de otra familia, ni detalla la composición del entrenamiento, el número de tokens o muestras de audio, ni si hubo fases de ajuste por preferencias. Lo único que se documenta de forma explícita es que el sistema procesa texto y audio como entradas y genera audio musical, y que el modelo base se publica como `mrt3_base`.

El único procesamiento aplicado sobre los pesos originales es la cuantización a 4 bits con grupo de 64, seguida de exportación mediante el exportador MLX del repositorio `magenta/magenta-realtime` (licencia Apache 2.0). El autor indica de forma explícita que no hubo reentrenamiento ni ajuste fino: el derivado es una transformación de los pesos oficiales del checkpoint `checkpoints/mrt3_base.safetensors` en la revisión `mrt3-3.0.0`. Los codificadores de texto y audio no se incluyen y deben obtenerse del repositorio de Google.

## Capacidades

- Generación de audio musical en streaming a partir de condicionamiento por texto y por audio, según la función declarada del modelo base Magenta RealTime 3.
- Ejecución local en Apple Silicon mediante MLX, lo que permite integrarlo en aplicaciones de escritorio y de directo.
- Integración con MIGAMO Magic Keys FX para interpretación musical en vivo con acompañamiento generado.
- Almacenamiento reducido: el repositorio completo ocupa aproximadamente 1,6 GB frente al tamaño del checkpoint en precisión completa.
- Cuantización configurable como referencia reproducible: el proceso de exportación del repositorio oficial permite repetir el procedimiento con otros ajustes.
- Capacidades multilingües: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible, no es un modelo de ese tipo.
- Modo de razonamiento extendido (etiquetas think): no aplica en la información disponible.

## Casos de uso

- Acompañamiento musical en directo: la aplicación integra el modelo para generar audio en streaming mientras el intérprete toca, y la cuantización a 4 bits reduce la huella en memoria unificada para que quepa en Macs con Apple Silicon de gama inferior.
- Prototipado de aplicaciones de creación musical en escritorio: un desarrollador puede cargar los pesos MLX desde Python con la librería `mlx` y conectar el decodificador de audio local al bucle de reproducción, con tiempos de carga notablemente menores al usar un checkpoint de 4 bits.
- Investigación sobre cuantización de modelos generativos de audio: el par de ficheros y los hashes SHA-256 publicados permiten verificar reproducibilidad y medir el impacto de la cuantización groupwise sobre la calidad percibida del audio generado.
- Empaquetado de demos portables: el tamaño total de 1,6 GB permite distribuir la demo junto a la aplicación sin depender de descargas en tiempo de ejecución, siempre que se añadan aparte los codificadores de texto y audio de Google.
- Integración en flujos MIDI o DAW: al ejecutarse en local y con latencia de inferencia no dependiente de la red, el modelo puede recibir eventos de control en tiempo real desde un teclado MIDI y devolver audio generado al mezclador.
- Evaluación comparativa de modelos de música en streaming: sirve como punto de partida para comparar, sobre hardware de sobremesa, la calidad y el coste computacional de distintos niveles de cuantización del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad de audio, latencia, throughput ni comparaciones cuantitativas; únicamente proporciona tamaños de fichero y sumas de verificación SHA-256:

| Fichero | Tamaño (bytes) | SHA-256 |
|---|---|---|
| `models/mrt3_light/mrt3_light.mlxfn` | 1.546.192.737 | `4c0b0051781f5b20198fce2e9df7ba77c4673258d709c735e3d540db13e1c426` |
| `models/mrt3_light/mrt3_light_state.safetensors` | 23.083.512 | `2d119f9625e49883a646852b2bea53c57cf442f38653410939cd9713e98ee4b1` |

## Requisitos de hardware

- VRAM equivalente (memoria unificada): aproximadamente 1,6 GB para los pesos más las activaciones y el búfer de audio del generador en streaming; no se especifica el consumo adicional exacto.
- Hardware objetivo: ordenadores con Apple Silicon, ya que los ficheros usan el formato MLX y no son cargables sin conversión en GPUs NVIDIA o AMD.
- Compatibilidad con GPU de consumo: diseñado para Macs con memoria unificada modesta; no se detalla la lista de chips soportados.
- Opciones de despliegue: librería `mlx` en Python o en Swift; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles; al ser un modelo de música en streaming, los requisitos de tiempo real dependen del backend de audio y del chip, y no se han publicado cifras.
- Dependencias: hay que obtener los codificadores de texto y audio del repositorio oficial de Google, dado que no se incluyen en este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Magic Keys MRT3 MLX (este modelo) | no disponible | no disponible | CC-BY 4.0 | MLX 4 bits | Hugging Face, repo mikegao/magic-keys-mrt3-mlx |
| google/magenta-realtime-3 (`mrt3_base`) | no disponible | no disponible | CC-BY 4.0 | safetensors (precisión completa) | Hugging Face, repo oficial de Google |
| Otros modelos de generación musical en streaming | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones numéricas de comparación en la información proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Es un derivado no oficial: no ha sido publicado ni validado por Google, y el autor lo indica de forma explícita.
- La licencia CC-BY 4.0 exige atribución a Google LLC / Google DeepMind y a la revisión `mrt3-3.0.0` del checkpoint original; además se deben cumplir los términos de uso de Magenta RealTime 3, que piden un uso responsable y no generar contenido que infrinja derechos de terceros.
- La cuantización a 4 bits introduce degradación de calidad potencial en el audio generado; no se publican mediciones que cuantifiquen esa pérdida.
- No incluye los codificadores de texto y audio: sin ellos el repositorio no es funcional por sí solo.
- Repositorio sin trayectoria de uso (0 descargas, 0 likes en el momento de la consulta) y fecha de creación y actualización muy reciente, lo que implica ausencia de validación comunitaria.
- Idiomas y soporte multilingüe del condicionamiento por texto: no disponible; no se puede asumir cobertura de idiomas concretos.
- No se documentan sesgos, límites de longitud de contexto ni comportamiento del modelo ante entradas largas o condiciones poco frecuentes.
- Al estar en formato MLX, no es portable a entornos con CUDA sin reconversión, lo que restringe su uso en producción fuera de hardware Apple.
- No hay información sobre estabilidad en producción, gestión de errores ni estrategias de streaming recomendadas más allá del uso previsto en la aplicación del autor.

## Enlaces

- Hugging Face: https://huggingface.co/mikegao/magic-keys-mrt3-mlx
- Modelo base: https://huggingface.co/google/magenta-realtime-3
- Revisión del checkpoint base: https://huggingface.co/google/magenta-realtime-3/tree/mrt3-3.0.0
- Repositorio oficial de exportación (Apache 2.0): https://github.com/magenta/magenta-realtime
- Texto de la licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
