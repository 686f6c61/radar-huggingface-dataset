# dtt-jp/sweet-ime-lite-assets

## Resumen

`dtt-jp/sweet-ime-lite-assets` no es un modelo de lenguaje en sentido estricto, sino un repositorio de recursos auxiliares (diccionarios y copias de pesos) para SweetIME Lite, un IME japonés (conversor kana-kanji) orientado a terminales Android 8.1/ARMv7 con poca memoria, como el AQUOS Keitai 3. Lo mantiene el usuario dtt-jp y deriva del modelo base `Miwa-Keita/zenz-v3.1-xsmall`.

El repositorio aloja principalmente tres diccionarios en formato `SWDICT02` derivados del diccionario OSS de Mozc, filtrados por coste de palabra y comprimidos mediante co-clustering de etiquetas POS. Además, conserva copias byte a byte idénticas de modelos ZenzLite cuantizados en formato `SWZENZ02` (`.swz`) para no romper versiones antiguas de la aplicación; las versiones actuales se han movido a repositorios dedicados dentro de la colección SweetIME Lite.

Su relevancia es acotada y de nicho: sirve como fuente de verdad para las descargas de la app (verificación SHA-256 integrada) y como punto de entrada documentado a los modelos cuantizados ZenzLite. El tamaño total del repositorio es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de red neuronal propio; repositorio de diccionarios y copias de modelos ZenzLite derivados de `Miwa-Keita/zenz-v3.1-xsmall` (arquitectura del base no disponible en la información) |
| Parametros totales | No disponible (los modelos base ZenzLite se etiquetan como "xsmall" y "sweet-zenz small", sin cifras) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4 (IQ4XS / IQ4 wte, con variantes p192 y p384), mixta Q8 wte; diccionarios `SWDICT02` cuantizados por filtrado de coste y co-clustering POS |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 para el repositorio; diccionarios `SWDICT02` y `d7000_k1024r.dict` bajo Apache-2.0; modelo heredado `.swz` bajo CC BY-SA 4.0 |
| Formato de pesos | `.swz` (formato propietario `SWZENZ02`), `.dict` (formato `SWDICT02`) |

## Arquitectura y entrenamiento

El repositorio en sí no contiene un modelo entrenado: agrupa activos. Por un lado, tres diccionarios `SWDICT02` (y un diccionario heredado `d7000_k1024r.dict`) derivados del diccionario OSS de Mozc, filtrados por coste de palabra para cubrir distintos presupuestos de memoria (509.260, 148.069 y ~74.000 palabras) y comprimidos con co-clustering de etiquetas POS. Se muestran tamaños de archivo entre 2.171.528 y 14.175.519 bytes (el heredado llega a 17.242.768 bytes).

Por otro lado, el repositorio conserva copias de los modelos ZenzLite v3 cuantizados (`v3_xsmall-iq4wte-p192.swz` de 12.394.176 bytes y `v3_sweetzenz-iq4wte-p384.swz` de 49.399.232 bytes) para compatibilidad con versiones v3.0.0–v3.0.2. Esos modelos se derivan del base `Miwa-Keita/zenz-v3.1-xsmall` y se publican ahora en repositorios dedicados. No se documentan en la información disponible la arquitectura interna, el número de tokens de entrenamiento ni técnicas de ajuste (RLHF/DPO) del modelo base.

## Capacidades

- Conversión kana-kanji para IME japonés (predicción de candidatos en entrada de texto).
- Diccionarios de distinto tamaño (estándar, ligero y ultraligero) para seleccionar según presupuesto de memoria.
- Modelos cuantizados ZenzLite optimizados para dispositivos Android 8.1 / ARMv7 con poca RAM.
- Variantes con distinta precisión: IQ4XS, IQ4 wte (p192/p384) y mixta Q8 wte.
- Verificación de integridad mediante SHA-256 en las descargas in-app y en el script de build.
- No se documentan capacidades generales de generación de texto, razonamiento, tool calling, agentes o visión más allá del propósito específico de IME.

## Casos de uso

- Integración en SweetIME Lite: la aplicación descarga diccionarios y modelos desde estos repositorios con verificación SHA-256, permitiendo seleccionar el diccionario estándar, ligero o ultraligero según el terminal.
- Terminales de baja memoria (AQUOS Keitai 3, Snapdragon 210, Android 8.1): los modelos ZenzLite cuantizados y los diccionarios ultrafiltrados encajan en el presupuesto de RAM del dispositivo.
- Compatibilidad con versiones antiguas (v3.0.0–v3.0.2): las copias byte a byte de los `.swz` mantienen funcionando instalaciones anteriores que aún apuntan a este repositorio.
- Script de construcción reproducible: `scripts/fetch-assets.sh` permite obtener diccionarios y modelos desde un base URL configurable (`ASSETS_BASE_URL`), útil en pipelines de compilación del APK.
- Distribución de diccionarios derivados de Mozc: el filtrado por coste y la compresión por co-clustering POS ofrecen un diccionario japonés más pequeño que el original para entornos restringidos.
- Evaluación/eción de configuraciones de cuantización: las distintas variantes (IQ4XS, IQ4 wte, Q8 wte, sweet-zenz small) permiten comparar precisión frente a tamaño de archivo (puntuaciones AJIMEE-Bench documentadas entre 71,0% y 81,5%).

## Benchmarks y rendimiento

Se han publicado puntuaciones de AJIMEE-Bench (200 ítems, medidos en x86_64, con `sw02_d7000_k1024r.dict`) para las variantes de modelo en sus repositorios dedicados:

| Modelo (repositorio dedicado) | Cuantización | Tamaño (bytes) | AJIMEE-Bench 200 |
|---|---|---:|---:|
| `DTT-JP/zenzlite-v3-xsmall-iq4xs` (baseline) | IQ4 wte, p192 | 12.394.176 | 71,0% |
| `DTT-JP/zenzlite-v3-xsmall-iq4xs` (optimizado w3_apf) | IQ4XS, p192, imatrix | 12.394.176 | 72,0% (KL −12,0%) |
| `DTT-JP/zenzlite-v3-xsmall-q8wte` | mixta Q8 wte, p192 | 14.026.176 | 72,5% |
| `DTT-JP/zenzlite-v3-sweetzenz-small-iq4xs` | IQ4 wte, p384 | 49.399.232 | 81,5% |

No se han publicado mediciones de memoria o latencia en dispositivo (AQUOS Keitai 3, Snapdragon 210, Android 8.1) en la información disponible.

## Requisitos de hardware

- VRAM/Host: no se documentan requisitos específicos de VRAM; los tamaños de archivo de los modelos cuantizados van de ~12,4 MB a ~49,4 MB.
- GPU recomendadas: no disponible. El objetivo declarado son terminales Android 8.1 / ARMv7 de baja memoria (p. ej., Snapdragon 210).
- Cabida en consumer GPU: prácticamente irrelevante dado el tamaño (12–49 MB), pero no hay cifras de memoria en ejecución.
- Opciones de despliegue: integración en la app SweetIME Lite vía descarga con SHA-256 y `scripts/fetch-assets.sh` para construcción; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (los formatos `.swz`/`.dict` son propietarios).
- Latencia y throughput: no medidas; las puntuaciones AJIMEE-Bench son de calidad, no de velocidad.

## Comparativa con modelos similares

| Aspecto | sweet-ime-lite-assets | zenz-v3.1-xsmall (base) | Mozc OSS dictionary |
|---|---|---|---|
| Tipo | Repositorio de diccionarios y copias de modelos | Modelo base | Diccionario OSS Kana-kanji |
| Tamaño | 0,1 GB (repo) | No disponible | No disponible |
| Licencia | CC BY-SA 4.0 / Apache-2.0 (por archivo) | No disponible | Apache-2.0 (según se cita) |
| Contexto | No disponible | No disponible | No aplica |
| Idiomas | ja | ja | ja |
| Uso | IME japonés Android de baja memoria | Base de ZenzLite | Base del que derivan los diccionarios |

No se dispone de datos de rendimiento de los comparables para contrastar; la única métrica cuantitativa documentada son las puntuaciones AJIMEE-Bench de los ZenzLite derivados.

## Limitaciones y advertencias

- No es un modelo de lenguaje general: limitado a conversión kana-kanji/IME japonés.
- Coexistencia de licencias: el repo se marca CC BY-SA 4.0, pero los diccionarios y el `d7000_k1024r.dict` son Apache-2.0; es necesario respetar la atribución y ShareAlike según corresponda.
- Copias heredadas en el repositorio: para nuevas descargas debe usarse la colección SweetIME Lite y los repositorios dedicados; las copias aquí se mantienen solo por compatibilidad.
- No se han verificado mediciones en dispositivo real (AQUOS Keitai 3 / Snapdragon 210 / Android 8.1): memoria y latencia en hardware objetivo son desconocidas.
- El modelo base `Miwa-Keita/zenz-v3.1-xsmall` no aporta en la información disponible detalles sobre sesgos, alucinación o límites de contexto; no se pueden evaluar desde este repositorio.
- Formato propietario (`SWZENZ02`/`SWDICT02`): no es directamente utilizable en stacks estándar (llama.cpp, vLLM, etc.) sin conversión, que no se documenta.
- Descargas y likes del repositorio son 0 en el momento consultado, lo que indica un uso muy temprano o limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dtt-jp/sweet-ime-lite-assets
- Colección SweetIME Lite: https://huggingface.co/collections/dtt-jp/sweetime-lite-6b2e3657d9826b02a58eca7a
- Proyecto SweetIME Lite (GitHub): https://github.com/DTT-JP/sweet-ime-lite
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.1-xsmall
- Repositorio dedicado (xsmall IQ4XS): https://huggingface.co/DTT-JP/zenzlite-v3-xsmall-iq4xs
- Repositorio dedicado (xsmall Q8 wte): https://huggingface.co/DTT-JP/zenzlite-v3-xsmall-q8wte
- Repositorio dedicado (sweet-zenz small): https://huggingface.co/DTT-JP/zenzlite-v3-sweetzenz-small-iq4xs
- Mozc OSS dictionary: https://github.com/google/mozc
