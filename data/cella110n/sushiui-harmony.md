# cella110n/SushiUI-Harmony

## Resumen

SushiUI-Harmony es un conjunto de modelos ligeros orientados a la recuperación de información musical (MIR), concretamente a la estimación de acordes, notas de bajo y extensiones armónicas en audio. Lo publica el autor cella110n bajo el identificador `cella110n/SushiUI-Harmony` y está pensado para ejecutarse en CPU como componente del sistema SushiUI, que se encarga de la decodificación de secuencias y de las lecturas funcionales.

El repositorio distribuye dos versiones en formato safetensors: v2, que agrupa cinco redes y un detector independiente de posibles apilamientos de cuartas, y v1, un ensamble original de tres redes. Cada fichero funciona de forma autónoma y el servidor de SushiUI lo descarga bajo demanda verificando su hash SHA-256. El modelo no es un modelo de lenguaje: es un estimador acústico-armónico especializado que requiere el decodificador Harmony de SushiUI para producir resultados finales.

La relevancia actual reside en su enfoque de bajo coste computacional: procesa audio a 22,05 kHz, agrupa cinco bandas de croma en tramas de 100 ms y aplica suavizado temporal sobre 3, 7 y 15 tramas, lo que permite reconocimiento de acordes en tiempo real o casi real sin GPU. La licencia Apache 2.0 cubre únicamente los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP compartido sobre características de croma (5 bandas, tramas de 100 ms, suavizado a 3/7/15 tramas); v2 incluye cinco redes más un detector de apilamientos de cuartas; v1 es un ensamble de tres redes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventana de análisis de 100 ms por trama con suavizado temporal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 (solo pesos; excluye grabaciones fuente, datos de entrenamiento, charts, estado del optimizador y código ejecutable) |
| Formato de pesos | safetensors (`harmony-v1.safetensors`, `harmony-v2.safetensors`) |

## Arquitectura y entrenamiento

SushiUI-Harmony opera sobre saliencias de notas afinadas estimadas a 22,05 kHz. El pipeline agrupa cinco bandas de croma en tramas de 100 ms y las suaviza con ventanas de 3, 7 y 15 tramas. Un MLP compartido puntúa las 12 rotaciones de altura; cada rotación produce 17 logits de calidad, un logit de bajo y siete logits de extensión. La decodificación de secuencias emplea penalizaciones de transición y la evidencia de inversión del estimador existente de SushiUI. La tonalidad, el compás y las lecturas funcionales provienen de SushiUI, no de estos ficheros.

El entrenamiento combinó ejercicios sintéticos, música generada y extractos de grabaciones con anotaciones alineadas temporalmente, incluyendo material de Isophonics y JAAH, cifrados de acordes y ejemplos instructivos. Algunas alineaciones de cifrado son aproximadas. Para la evaluación se agruparon interpretaciones distintas de una misma obra, evitando fugas entre particiones.

## Capacidades

- Estimación de acordes por rotación de altura: 17 logits de calidad por cada una de las 12 rotaciones.
- Detección de nota de bajo mediante un logit dedicado por rotación.
- Predicción de extensiones armónicas: siete logits de extensión por rotación.
- Detección de posibles apilamientos de cuartas (solo en v2, mediante red independiente).
- Decodificación de secuencias con penalizaciones de transición y evidencia de inversión.
- Procesamiento de audio a 22,05 kHz con análisis en tramas de 100 ms.
- Ejecución en CPU sin necesidad de GPU.
- Integración con el decodificador Harmony de SushiUI para tonalidad, compás y lecturas funcionales.
- Verificación de integridad mediante SHA-256 en la descarga bajo demanda.

## Casos de uso

- Análisis armónico en tiempo real de directos: el modelo procesa audio a 22,05 kHz en CPU con tramas de 100 ms, adecuado para mostrar acordes sincronizados durante una actuación sin depender de hardware gráfico.
- Generación automática de cifrados para archivos de audio: a partir de grabaciones con anotaciones aproximadas, el sistema puede producir charts de acordes y bajo para uso en aplicaciones de práctica musical.
- Herramientas educativas de armonía: la detección de extensiones y la evidencia de inversión permiten señalar funciones armónicas y voicings, útil en plataformas de enseñanza de teoría musical.
- Indexación y búsqueda musical por contenido armónico: al extraer secuencias de acordes y bajos, se pueden construir índices para recuperar piezas por progresión armónica.
- Acompañamiento automático y sistemas de práctica: la salida de acordes y bajo alimenta motores que generan acompañamiento o pistas de referencia en aplicaciones de estudio.
- Análisis de corpus musicológicos: el procesamiento por lotes en CPU permite analizar grandes colecciones de grabaciones para estudios de progresiones, extensiones y uso de inversiones.
- Integración en el servidor SushiUI: como componente de Harmony, el modelo se descarga bajo demanda y se verifica su hash, lo que simplifica el despliegue en instalaciones locales y entornos offline.

## Benchmarks y rendimiento

| Metrica | v1 | v2 (mezcla fija) |
|---|---|---|
| Raíz y calidad correctas simultáneamente (% del tiempo anotado, 28 grabaciones retenidas) | 36,21 % | 37,79 % |

Estos valores describen únicamente la colección local de evaluación indicada por el autor. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el autor describe explícitamente los modelos como "small CPU models"; no se especifica VRAM porque no requiere GPU.
- GPU recomendadas: no aplica; no disponible información sobre aceleración GPU.
- Cabe en cualquier equipo consumer: el procesamiento se realiza sobre audio a 22,05 kHz con tramas de 100 ms y un MLP compartido, sin requisitos de memoria gráfica.
- Opciones de despliegue: servidor SushiUI con decodificador Harmony; descarga bajo demanda con verificación SHA-256; uso offline colocando el fichero en `models/harmony/` del servidor SushiUI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de reconocimiento de acordes en la información proporcionada. Las alternativas habituales del ámbito MIR (como estimadores basados en redes convolucionales o transformers de audio) no aparecen referenciadas en la model card, por lo que no se ofrece tabla comparativa.

## Limitaciones y advertencias

- Los arreglos densos, las inversiones de bajo, las extensiones alteradas y las blue notes son fuentes frecuentes de error según el propio autor.
- Un apilamiento de cuartas es un voicing posible y no determina por sí solo la función armónica.
- Algunas alineaciones de los cifrados de entrenamiento son aproximadas, lo que puede introducir ruido en las etiquetas.
- Los ficheros requieren el decodificador Harmony de SushiUI; no son autónomos para producir tonalidad, compás ni lecturas funcionales.
- Las métricas publicadas (36,21 % en v1 y 37,79 % en v2) corresponden a una colección local de 28 grabaciones y no deben generalizarse a otros corpus.
- La licencia Apache 2.0 cubre solo los pesos: quedan excluidas las grabaciones fuente, los datos de entrenamiento, los charts, el estado del optimizador y el código ejecutable.
- No se especifican parámetros totales, cuantizaciones ni idiomas soportados; el modelo no es lingüístico.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cella110n/SushiUI-Harmony
- Índice de versiones y hashes: `versions.json` (referenciado en la model card del repositorio)
- Licencia: `LICENSE` (Apache 2.0, incluido en el repositorio)
- Isophonics (anotaciones de referencia): https://isophonics.net/content/reference-annotations
- JAAH: https://github.com/MTG/JAAH
