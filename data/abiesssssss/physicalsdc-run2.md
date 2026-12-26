# abiesssssss/PhysicalSDC-run2

## Resumen

PhysicalSDC-run2 es un modelo de reconstrucción física para datos lidar atmosférico desarrollado por el autor de Hugging Face abiesssssss y vinculado al trabajo académico *The Floor Is Not the Limit: Representing Physics-Aligned Weak LiDAR Returns* (KDD 2027, arXiv:2507.11085). El modelo estima el coeficiente de retrodispersión no atenuado («unattenuated backscatter») a partir de una cortina lidar de un único canal, operando en las longitudes de onda de 355 nm o 532 nm.

Su rasgo diferenciador es que incorpora un canal de entrada sin parámetros que preserva las devoluciones positivas débiles por debajo del suelo nominal del sensor, un régimen donde los métodos convencionales pierden información. El backbone de recuperación se adapta de AdaIR y se entrena desde cero sobre el dataset AtmosBench. Pertenece a un conjunto de tres ejecuciones emparejadas (runs) documentadas en la Tabla 1 del artículo.

La relevancia actual es metodológica más que de despliegue masivo: se trata de un modelo de investigación pequeño (repo de 0,1 GB) orientado a teledetección y ciencia atmosférica, con el código de inferencia y los pesos publicados bajo CC BY 4.0, lo que permite reproducir experimentalmente la reconstrucción de perfiles de retrodispersión en simulaciones y, con máscaras de validez adecuadas, en datos medidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de recuperación adaptado de AdaIR (red de tipo imagen para reconstrucción/restauración), entrenado desde cero sobre AtmosBench |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (entrada fija de rejilla 200 × 200; no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo numérico, sin capacidades de lenguaje) |
| Licencia | CC BY 4.0 (pesos); el código de inferencia y componentes upstream mantienen sus propias licencias |
| Formato de pesos | PyTorch (`physicalsdc_run2.pt`) |

## Arquitectura y entrenamiento

El modelo recibe como entrada una rejilla de 200 × 200 de retrodispersión total atenuada, orientada de abajo arriba y expresada en m⁻¹ sr⁻¹, y devuelve el coeficiente de retrodispersión en la misma rejilla y unidades. El backbone de recuperación está adaptado de AdaIR y se ha entrenado desde cero sobre AtmosBench, sin inicialización desde pesos preentrenados según lo indicado. Un canal de entrada sin parámetros añade la información de las devoluciones positivas débiles que quedan por debajo del suelo nominal del sensor, de modo que el modelo puede reconstruir señal útil en ese régimen.

El entrenamiento se documenta para una semilla concreta (20260714) y con selección de época sobre validación; para este run se eligió la época 8. El conjunto de test completo contiene 3 024 pares procedentes de cuatro eventos de simulación no vistos en entrenamiento. El artículo reporta media y desviación típica muestral sobre tres semillas emparejadas, cada una con su época seleccionada por validación. No se han publicado en la información disponible detalles sobre número de tokens o pasos, composición del dataset más allá de ser perfiles simulados, ni sobre uso de RLHF o DPO (no procede en este tipo de modelo). Las constantes de normalización utilizadas son las de entrenamiento.

## Capacidades

- Estimación del coeficiente de retrodispersión no atenuado a partir de cortinas lidar de un canal en 355 nm o 532 nm.
- Reconstrucción de devoluciones positivas débiles por debajo del suelo nominal del sensor gracias al canal de entrada sin parámetros.
- Procesamiento de entradas en rejilla de 200 × 200 con orientación bottom-up y unidades físicas consistentes de entrada y salida.
- Ejecución sobre CPU mediante el script de evaluación del repositorio AtmosBench (modo `--smoke`).
- Evaluación reproductible sobre ocho pares de muestra y sobre el split de test de 3 024 pares.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, visión genérica, tool calling, agentes ni multilingüismo; es un modelo numérico específico de dominio.

## Casos de uso

- Reconstrucción de perfiles de retrodispersión en simulaciones atmosféricas: aplicar el modelo a cortinas simuladas a 355 o 532 nm para recuperar el coeficiente no atenuado y validar la física del proceso frente a la referencia del simulador, aprovechando la disponibilidad de 3 024 pares de test de cuatro eventos retenidos.
- Procesamiento de señales lidar por debajo del umbral nominal: analizar devoluciones débiles que los algoritmos convencionales descartan como ruido, empleando el canal sin parámetros que conserva la señal positiva cerca del suelo.
- Investigación en teledetección atmosférica: como línea base reproducible (tres semillas emparejadas) para comparar métodos de recuperación física en condiciones controladas de simulación.
- Asimilación en modelos de transporte de aerosoles: generar campos de retrodispersión no atenuada en rejillas 200 × 200 que alimenten estudios de dispersión y validación de esquemas ópticos.
- Estudio de eventos atmosféricos simulados: procesar pares de eventos retenidos del split de test para analizar sensibilidad del modelo a condiciones de atenuación extremas en 355 nm y 532 nm.
- Validación metodológica de restauración de imágenes físicas: usar el backbone AdaIR adaptado como referencia para comparar técnicas de restauración de rejillas en un contexto con unidades físicas y normalización de entrenamiento conocidas.
- Uso sobre datos medidos con preprocesado específico: aplicar el modelo a cortinas lidar reales únicamente tras el registro del producto y la construcción de máscaras de validez propias, tal como advierten los autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de evaluación incluido en la model card es una MAE logarítmica aproximada de 0,02490 dex sobre el conjunto de ocho pares de muestra (modo `--smoke`, CPU). El artículo reporta media y desviación típica muestral sobre tres semillas emparejadas, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,1 GB, lo que sugiere un checkpoint pequeño y compatible con CPU para inferencia en lote reducido.
- GPU recomendadas: no disponibles. No hay requisitos publicados; el procedimiento documentado se ejecuta en CPU con `--device cpu`.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint, pero no se han publicado requisitos oficiales.
- Opciones de despliegue: script `code/scripts/evaluate.py` del repositorio AtmosBench, con PyTorch como librería y descarga de pesos vía `huggingface_hub`. No se documentan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp) porque no proceden para este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PhysicalSDC-run2 | Backbone AdaIR adaptado, recuperación lidar | No disponible (repo 0,1 GB) | Rejilla 200 × 200 | Log MAE ≈ 0,02490 dex en muestra de 8 pares | CC BY 4.0 | Hugging Face y release v1.1.3 |
| PhysicalSDC (otros runs) | Igual, semillas emparejadas | No disponible | Rejilla 200 × 200 | Resultados por semilla reportados en el artículo | CC BY 4.0 | Repositorio AtmosBench |
| AdaIR (backbone original) | Restauración de imágenes | No disponible | Genérico | No evaluado aquí | Licencia upstream propia | Repositorio upstream |

No disponible un modelo comparable de terceros en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre perfiles simulados: los autores advierten que las comparaciones sobre datos lidar medidos requieren registro específico del producto y máscaras de validez.
- Uso previsto de investigación: la model card lo califica explícitamente como modelo de investigación.
- Dominio estrecho: solo un canal, longitudes de onda 355 nm o 532 nm y rejilla fija 200 × 200; no es extrapolable a otras configuraciones sin entrenamiento.
- Selección de época por validación: el rendimiento depende del checkpoint y la semilla; la evaluación reproducible requiere usar el mismo run y constantes de normalización de entrenamiento.
- Licencia de los datos/weights: CC BY 4.0 exige atribución (Tianchi Xu y coautores), enlace al artículo e identificación del checkpoint; el código de inferencia y los componentes de terceros conservan sus propias licencias, que deben revisarse por separado.
- No se documentan sesgos de tipo lingüístico ni de alucinación de texto; los riesgos se circunscriben al ámbito físico y de dominio de datos.
- Riesgo de sobreajuste a las características de los simuladores de entrenamiento, dado que todos los datos proceden de perfiles simulados.
- No se especifican semillas adicionales ni criterios de seguridad para uso operativo.

## Enlaces

- Hugging Face: https://huggingface.co/abiesssssss/PhysicalSDC-run2
- Paper (arXiv): https://arxiv.org/abs/2507.11085
- Código fuente (AtmosBench): https://github.com/TianchiXu1/AtmosBench
- Guía de reproducibilidad: https://github.com/TianchiXu1/AtmosBench/blob/main/code/REPRODUCIBILITY.md
- Licencias de terceros del backbone: https://github.com/TianchiXu1/AtmosBench/blob/main/code/THIRD_PARTY.md
- Quickstart en CPU: https://github.com/TianchiXu1/AtmosBench#cpu-quickstart
- Release de pesos v1.1.3: https://github.com/TianchiXu1/AtmosBench/releases/tag/v1.1.3
- Licencia de datos de AtmosBench: https://github.com/TianchiXu1/AtmosBench/blob/main/atmosbench/LICENSE-DATA.md
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset: https://huggingface.co/datasets/abiesssssss/AtmosBench
