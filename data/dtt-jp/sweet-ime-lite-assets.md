# dtt-jp/sweet-ime-lite-assets

## Resumen

`dtt-jp/sweet-ime-lite-assets` es un repositorio de activos (assets) para SweetIME Lite, un fork de teclado/IME japonés para Android 8.1 y ARMv7 con memoria muy limitada, orientado a terminales como AQUOS Keitai 3. No es un modelo en sentido estricto, sino un paquete de dos ficheros listos para distribuir: un diccionario ligero derivado de Mozc y un reranker de conversión kana-kanji (ZenzLite v2) repackado a partir de `Miwa-Keita/zenz-v3.1-xsmall`.

El problema que resuelve es la conversión kana-kanji en hardware con pocos recursos: la suma de ambos ficheros es de 30,03 MB y el proceso completo cabe en ~50 MiB de RSS en un host x86_64. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño de repo reportado por Hugging Face es de 0,0 GB (los activos se distribuyen mediante los ficheros enlazados).

El componente principal es un modelo XSmall de Zenz v3.1 cuantizado a IQ4_XS en todas las matrices, con matriz de embeddings (`wte`) compartida y longitud de contexto de 384 posiciones, en un formato propietario denominado `SWZENZ02`. La licencia del repositorio es CC BY-SA 4.0, mientras que el diccionario derivado de Mozc queda bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (derivado de zenz-v3.1-xsmall), reranker de conversión kana-kanji |
| Parametros totales | no disponible (no indicado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 posiciones (`n_positions=384`) |
| Tipos de cuantizacion | IQ4_XS en todas las matrices, con `wte` compartida |
| Idiomas soportados | Japones (`ja`) |
| Licencia | CC BY-SA 4.0 (repositorio y modelo derivado); diccionario bajo Apache-2.0 |
| Formato de pesos | `SWZENZ02` (modelo, empaquetado como `.swz`); `.dict` binario para el diccionario |

## Arquitectura y entrenamiento

El modelo de reranking parte de `Miwa-Keita/zenz-v3.1-xsmall`, un transformer de la familia Zenz v3.1 para conversión kana-kanji. La modificación aplicada en este repositorio es de despliegue, no de entrenamiento: todas las matrices se cuantizan a IQ4_XS, se comparte la matriz de embeddings `wte`, se recorta el contexto a 384 posiciones y se repacka todo en el formato `SWZENZ02`, optimizado para el motor de inferencia embebido de SweetIME Lite. No se describe en la model card ningún reentrenamiento, ajuste fino adicional ni etapa de RLHF/DPO tras el modelo base.

El diccionario `d7000_k1024r.dict` es un componente separado: parte del diccionario OSS de Mozc, lo filtra a las 509.260 entradas con `cost <= 7000` y lo comprime mediante co-clustering por categoría gramatical (1.015 clústeres y una matriz de conexión de 2,06 MB). El conjunto funciona como un sistema híbrido diccionario + modelo neuronal de reranking.

## Capacidades

- Conversión kana-kanji (IME japonés) como reranker sobre candidatos proporcionados por el diccionario.
- Generación de texto y probabilidades por token en el contexto de la tarea de conversión, con ventana de 384 posiciones.
- Uso en Android 8.1 / ARMv7 con bajo consumo de memoria (perfil de ~49 MiB de RSS reportado en host x86_64).
- Empaquetado orientado a propósito: un único fichero `.swz` y un único `.dict` con SHA-256 público.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Soporte multilingüe: únicamente japonés.

## Casos de uso

- Teclado japonés en terminales de gama baja o feature phones: integrar el diccionario y el modelo `.swz` en SweetIME Lite para conversión kana-kanji con memoria muy reducida (suma de 30,03 MB), apto para Android 8.1 y ARMv7.
- Reemplazo de IMEs pesados en dispositivos con poca RAM: el perfil de ~49 MiB de RSS permite ejecutar el IME en paralelo a otras aplicaciones sin agotar el presupuesto de memoria.
- Evaluación de calidad de conversión kana-kanji con AJIMEE-Bench (JWTD_v2/v1, 200 casos): el repositorio publica Acc@1 de 70,50 %, Mean MinCER de 4,55 % y Top-5 de 81,0 %, útil como referencia reproducible en integraciones internas.
- Pipelines de descarga y verificación: `scripts/fetch-assets.sh` con `ASSETS_BASE_URL` y hashes SHA-256 permite construir una cadena de suministro reproducible (por ejemplo, en GitHub Actions).
- Prototipado de autonomía offline: el modelo y el diccionario funcional sin red, de modo que se pueden integrar en entornos aislados o con conectividad intermitente.
- Investigación y experimentación con cuantización IQ4_XS en modelos pequeños de conversión japonesa: el repack a `SWZENZ02` sirve de caso de estudio para reducir tamaño de artefacto manteniendo una tasa razonable de acierto.

## Benchmarks y rendimiento

Evaluación con AJIMEE-Bench (`JWTD_v2/v1`, 200 casos completos, en host x86_64):

| Metrica | Valor |
|---|---|
| Acc@1 | 70,50 % (141/200) |
| Mean MinCER | 4,55 % |
| Top-5 | 81,0 % |
| Top-10 | 83,0 % |
| MRR@10 | 0,743 |
| Host Peak RSS | ~48,9–49,9 MiB |

No se han publicado mediciones en dispositivo (AQUOS Keitai 3 con Snapdragon 210 / Android 8.1), según la propia model card.

## Requisitos de hardware

- VRAM/RAM estimada: el perfil de ejecución medido es de ~48,9–49,9 MiB de RSS en x86_64; en el móvil no se ha verificado.
- GPU recomendadas: no se requiere GPU; el diseño apunta a CPU ARMv7.
- Cabe en cualquier dispositivo actual por consumo de memoria, siempre que disponga de almacenamiento para los 30,03 MB de activos.
- Opciones de despliegue: motor embebido de SweetIME Lite con cargador para `.dict` y `.swz` (`SWZENZ02`). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no medidos en dispositivo).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| `dtt-jp/sweet-ime-lite-assets` | Repack cuantizado + diccionario | 384 posiciones | CC BY-SA 4.0 / Apache-2.0 | `ja` | Hugging Face + GitHub |
| `Miwa-Keita/zenz-v3.1-xsmall` | Modelo base original | no disponible | CC BY-SA 4.0 | `ja` | Hugging Face |
| Mozc (diccionario OSS) | Diccionario | no aplica | Apache-2.0 | `ja` | GitHub |

No se dispone de comparativas cuantitativas entre estos tres elementos en la información proporcionada más allá de la relación de derivación.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: requiere el cliente SweetIME Lite para cargar `.dict` y `.swz` en el formato `SWZENZ02`; no es portable a otros motores.
- Solo cubre japonés; no apto para tareas multilingües.
- Ventana de contexto fija en 384 posiciones, insuficiente para historiales largos de conversación.
- La cuantización IQ4_XS introduce error de cuantización; las métricas de calidad publicadas (Acc@1 70,50 %) son las únicas disponibles, y solo sobre 200 casos del AJIMEE-Bench.
- Sin mediciones en dispositivo objetivo (Snapdragon 210 / Android 8.1); latencia y RAM reales en el terminal no están verificadas.
- Licencia CC BY-SA 4.0 en el modelo derivado: obliga a atribución y a compartir mejoras bajo la misma licencia, por lo que afecta a productos comerciales que modifiquen el modelo. El diccionario queda bajo Apache-2.0, con obligaciones independientes.
- El repositorio reporta 0 descargas y 0 likes en la fecha de consulta; se trata de un proyecto reciente (12 de diciembre de 2026) sin adopción pública registrada.
- Riesgo de alucinación relevante en IME: el reranker puede preferir candidatos plausibles sobre la lectura literal correcta, especialmente con nombres propios o vocabulario fuera del diccionario filtrado a `cost <= 7000`.

## Enlaces

- Hugging Face: https://huggingface.co/dtt-jp/sweet-ime-lite-assets
- URL corta para descarga de assets: https://hf.co/DTT-JP/sweet-ime-lite-assets/resolve/main
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.1-xsmall
- Repositorio del cliente SweetIME Lite: https://github.com/DTT-JP/sweet-ime-lite
- Fork original: https://github.com/frost-1256/sweet-ime
- Diccionario Mozc: https://github.com/google/mozc
