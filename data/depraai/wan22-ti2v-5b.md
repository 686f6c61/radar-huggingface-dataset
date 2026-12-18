# DepraAI/wan22-ti2v-5b

## Resumen

DepraAI/wan22-ti2v-5b es un espejo (mirror) del modelo Wan 2.2 TI2V 5B, publicado por el usuario DepraAI con la etiqueta `bekai` y `mirror`, destinado a que la aplicación BekAI pueda descargar el modelo. No es un modelo original: el repositorio contiene una copia byte a byte de un fichero GGUF cuantizado procedente de QuantStack/Wan2.2-TI2V-5B-GGUF, con SHA256 idéntico al original.

El modelo de origen, Wan 2.2 TI2V 5B, es un modelo de generación de vídeo a partir de texto e imagen (text-to-video / image-to-video) de aproximadamente 5.000 millones de parámetros. El repositorio espejo solo distribuye la variante cuantizada Q4_K_M en formato GGUF, de 3,43 GB, bajo licencia Apache 2.0.

Su relevancia es limitada: al tratarse de un espejo sin modificaciones, todo el mérito técnico corresponde al modelo original de Wan y a la cuantización de QuantStack. Este repositorio es útil únicamente como punto de descarga alternativo para integraciones concretas (BekAI) o para verificar la integridad del fichero mediante su hash SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de video, inferido del nombre TI2V) |
| Parametros totales | 4.999.787.712 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Por el nombre del repositorio (Wan 2.2 TI2V 5B) se trata de un modelo de generacion de video condicionado por texto e imagen, con aproximadamente 5.000 millones de parametros, pero no se especifican el tipo de backbone (difusion, transformer de difusion, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico dato tecnico verificable de este repositorio es el proceso de cuantizacion: el fichero `Wan2.2-TI2V-5B-Q4_K_M.gguf` (3.433.116.000 bytes) proviene de QuantStack/Wan2.2-TI2V-5B-GGUF en el commit `57437632dd` y conserva el SHA256 original `95b19697b7f98e65b0a543640e9ca7b4dfec32e2a6e3731e8e10708be52655e2`. No se ha modificado ningun byte respecto al original.

## Capacidades

- Generacion de video a partir de texto (text-to-video) y de imagen (image-to-video), segun la denominacion TI2V del modelo original.
- Distribucion en formato GGUF cuantizado Q4_K_M, orientado a inferencia con menor huella de memoria.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada arbitraria, audio ni modo thinking.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- Descarga integrada en la aplicacion BekAI: el proposito declarado del repositorio es servir como copia exacta para que BekAI pueda descargar el modelo sin depender del repositorio original; se usaria como fuente de fichero GGUF en el instalador o gestor de modelos de la aplicacion.
- Verificacion de integridad en pipelines de distribucion: el SHA256 publicado permite comprobar que el fichero descargado coincide con el original de QuantStack antes de cargarlo en produccion.
- Generacion de clips de video cortos en local: con 3,4 GB en Q4_K_M, el modelo puede cargarse en equipos con GPU de consumo para prototipar text-to-video o image-to-video sin depender de APIs externas.
- Espejo de respaldo ante caidas del repositorio original: util para organizaciones que necesitan una fuente alternativa del mismo artefacto con hash verificable.
- Evaluacion comparativa de cuantizaciones: al ser un fichero Q4_K_M estandar de QuantStack, sirve como referencia para medir calidad y velocidad frente a otras cuantizaciones del mismo modelo.
- Reproducibilidad de experimentos: al conservar identico el fichero original, permite reproducir resultados de investigacion sobre Wan 2.2 TI2V 5B sin riesgo de deriva de versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el fichero GGUF Q4_K_M ocupa 3,43 GB, por lo que se necesita al menos esa cantidad de memoria mas el overhead de carga y de generacion (no cuantificado en la informacion disponible).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del fichero (3,4 GB), aunque no se especifican modelos concretos ni requisitos minimos.
- Opciones de despliegue: al estar en formato GGUF, es compatible con runners que soporten GGUF (por ejemplo llama.cpp u Ollama), aunque no se documenta en la informacion proporcionada un runtime concreto para este modelo de video.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepraAI/wan22-ti2v-5b (este repositorio) | ~5,0 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Espejo en Hugging Face |
| QuantStack/Wan2.2-TI2V-5B-GGUF | ~5,0 B | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Repositorio original de la cuantizacion |
| Wan 2.2 TI2V 5B (modelo base) | ~5,0 B | no disponible | no disponible | Apache 2.0 | Repositorio oficial de Wan |

La unica diferencia relevante entre este repositorio y QuantStack/Wan2.2-TI2V-5B-GGUF es que aqui solo se incluye la variante Q4_K_M y que el fichero es identico byte a byte. No se dispone de datos de rendimiento para comparar con otros modelos de generacion de video.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no aporta mejoras, correcciones ni soporte respecto al original; cualquier incidencia debe reportarse al repositorio de origen (QuantStack o Wan).
- Solo se distribuye la cuantizacion Q4_K_M; no hay versiones en mayor precision (Q8, FP16) en este repositorio.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda consultar la licencia y condiciones del modelo base Wan 2.2 TI2V 5B en su repositorio original antes de desplegarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye model card tecnica propia (solo una nota de espejo en turco), por lo que la documentacion operativa debe obtenerse del origen.
- No se especifica el runtime recomendado para inferencia de video en GGUF; verificar compatibilidad con el motor elegido antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/wan22-ti2v-5b
- Repositorio original de la cuantizacion: https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF
- Fichero original referenciado (commit `57437632dd`): https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF/blob/57437632ddd08bdcbd1508c866aa22e126ed51d2/Wan2.2-TI2V-5B-Q4_K_M.gguf
